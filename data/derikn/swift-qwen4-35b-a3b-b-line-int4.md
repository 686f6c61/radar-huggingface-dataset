# derikn/Swift-Qwen4-35B-A3B-B-Line-int4

## Resumen

Swift-Qwen4-35B-A3B-B-Line-int4 es una cuantizacion no oficial en 4 bits (int4, grupo 128, simetrica) del modelo Swift-Qwen4-35B-A3B de UkisAI, realizada por derikn y empaquetada en el formato propio de B-Line para tarjetas Intel Arc Pro B70. El modelo base es un transformer MoE derivado de Qwen4-35B-A3B de Qwen (Alibaba Cloud), con 40 capas y 256 expertos enrutados por capa, y esta orientado a tareas de image-text-to-text. Esta cuantizacion combina los expertos enrutados calibrados con AutoRound procedentes del bake de nxtlvltech con un tronco (attention, Gated DeltaNet, shared expert, router, normas, lm_head y torre de vision) mantenido en BF16.

La relevancia de esta ficha radica en que es un ejemplo de despliegue de un MoE de gran tamano en una unica GPU de consumo profesional (Arc Pro B70 de 32 GB), con los 10.240 expertos enrutados residentes en la tarjeta y contexto de 256K. No obstante, el formato preempaquetado de B-Line impide cargarlo en transformers, vLLM, SGLang o llama.cpp, lo que limita su uso a ese runtime concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion y Gated DeltaNet, 40 capas, 256 expertos enrutados por capa, shared expert, router y torre de vision |
| Parametros totales | 35B (segun el nombre del modelo; no se detalla desglose) |
| Parametros activos | A3B (aproximadamente 3B activos, segun el nombre del modelo) |
| Longitud de contexto | 256K (verificado en una Arc Pro B70 con B-Line rc9) |
| Tipos de cuantizacion | int4 grupo 128 simetrica (expertos enrutados, AutoRound calibrado); int8 por fila (matrices densas del tronco y tabla Engram); BF16 (attention, Gated DeltaNet, shared expert, router, normas, lm_head, torre de vision) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Formato preempaquetado de B-Line (no compatible con safetensors estandar, GGUF, vLLM, SGLang, llama.cpp ni transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas y 256 expertos enrutados por capa, mas un shared expert y un router. Swift, la variante de UkisAI, mantiene los expertos enrutados, el router y el shared expert identicos byte a byte al modelo base; solo difieren las proyecciones de atencion y la cabeza MTP (multi-token prediction). Incluye tambien una Gated DeltaNet y una tabla Engram (embedding por capa). La cuantizacion de derikn copia los expertos int4 calibrados con AutoRound (grupo 128, simetrico) del bake de nxtlvltech para Qwen4-35B-A3B-B-Line-int4, aprovechando que son identicos en Swift, y reconstruye el tronco desde el BF16 de UkisAI con el script de bake de B-Line `bline-rc9` (commit `a7e4885`), ejecutado en CPU. La tabla Engram se guarda en int8 por fila con escala fp32. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo de pensamiento (`reasoning_effort` bajo, alto y xhigh; UkisAI lo entreno y probo para el nivel xhigh).
- Procesamiento de imagen y texto (pipeline image-text-to-text), con torre de vision en BF16.
- Soporte de tool calling / function calling, verificado por el autor de la cuantizacion.
- Decodificacion especulativa mediante el drafter DFlash2 de RadixArk (Qwen4-35B-A3B-Dflash2), no incluido en el repo.
- Capacidad multilingue: no disponible (no se detallan idiomas).
- Cabeza MTP (multi-token prediction) integrada en el modelo base.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 256K tokens, lo que permite mantener historiales largos y documentacion de soporte en la misma ventana.
- Generacion de codigo en produccion: con soporte de tool calling, puede integrarse en pipelines de CI/CD para generar parches, ejecutar funciones externas y razonar en varios pasos sobre el resultado.
- Agentes autonomos multi-paso: los niveles de pensamiento (high, xhigh) y la cabeza MTP con decodificacion especulativa lo hacen adecuado para tareas de planificacion y ejecucion encadenada.
- Analisis de documentos e imagenes: al ser image-text-to-text, puede extraer informacion de capturas, diagramas o formularios junto con texto de referencia en un unico contexto.
- Asistencia de investigacion con contexto largo: la ventana de 256K permite cargar papers, informes o bases de codigo extensas y hacer preguntas sobre ellas sin trocear.
- Despliegue en estaciones de trabajo con GPU Intel Arc Pro B70: es el escenario para el que se diseno esta cuantizacion, con los 10.240 expertos residentes en 32 GB y un unico proceso de inferencia.
- Prototipado de aplicaciones de vision-lenguaje en entornos con presupuesto de VRAM reducido: la cuantizacion int4 reduce el peso a aproximadamente 44,5 GB en disco (61,3 GB de repo con archivos auxiliares) frente al BF16 del modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor de la cuantizacion indica explicitamente que no publica cifras de velocidad ni de precision porque sus pruebas se ejecutaron en una maquina privada no reproducible por terceros.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor verifica carga en una unica Intel Arc Pro B70 de 32 GB con los 10.240 expertos enrutados residentes en la tarjeta y contexto de 256K. El repo ocupa 61,3 GB en disco; el contenido del modelo son unos 44,5 GB.
- GPU recomendadas: Intel Arc Pro B70 (Battlemage) con B-Line rc9. No se ha probado el serving en paralelo tensor-parallel de dos tarjetas con este bake.
- Cabe en GPU de consumo: si, en Arc Pro B70 de 32 GB. No hay datos para GPU NVIDIA de consumo.
- Opciones de despliegue: exclusivamente B-Line (`scripts/b70/serve-1card.sh`), con el drafter DFlash2 de RadixArk. No carga en transformers, vLLM, SGLang ni llama.cpp; para esos runtimes el autor remite a las releases BF16 o FP8 de UkisAI.
- Latencia y throughput estimados: no disponibles (el autor no publica cifras).
- Paquetes nativos de dos tarjetas (`native/`, 16 GB) no incluidos; se generan al cargar o con `build/xenithium-bake pack-native`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| derikn/Swift-Qwen4-35B-A3B-B-Line-int4 | 35B totales, ~3B activos | 256K | B-Line preempaquetado (int4 expertos, int8/BF16 tronco) | Apache-2.0 | Hugging Face, 60 descargas |
| ukisai/Swift-Qwen4-35B-A3B | 35B totales, ~3B activos | no disponible | BF16 / FP8, transformers y runtimes estandar | Apache-2.0 | Hugging Face |
| nxtlvltech/Qwen4-35B-A3B-B-Line-int4 | 35B totales, ~3B activos | no disponible | B-Line preempaquetado | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B totales, ~3B activos | no disponible | BF16, runtimes estandar | Apache-2.0 | Hugging Face |

La diferencia clave frente a UkisAI y Qwen es el formato: esta cuantizacion solo es ejecutable con B-Line, mientras que las versiones originales funcionan en transformers, vLLM o SGLang. Frente al bake de nxtlvltech, comparte los expertos int4 calibrados pero sustituye el tronco por el de Swift en BF16/int8.

## Limitaciones y advertencias

- No es un modelo oficial: es una cuantizacion no afiliada ni respaldada por UkisAI, Qwen ni los autores de B-Line.
- Incompatible con transformers, vLLM, SGLang y llama.cpp; solo funciona con B-Line rc9, lo que restringe portabilidad y mantenimiento.
- El autor no publica cifras de velocidad ni de precision; no hay evidencia reproducible de rendimiento.
- No se han probado con este bake el serving tensor-parallel a dos tarjetas, la entrada de vision ni contextos superiores a 256K.
- Riesgo de alucinacion y sesgos: no disponible (no se documentan en la informacion proporcionada).
- Idiomas soportados: no disponible.
- La decodificacion especulativa requiere descargar el drafter DFlash2 por separado desde RadixArk.
- Licencia Apache-2.0 permite uso comercial, pero los archivos `LICENSE` y `NOTICE` deben conservarse y respetarse las atribuciones a UkisAI, Qwen, nxtlvltech, Niluthon y RadixArk.
- El checkpoint base es la revision de UkisAI del 11 de diciembre de 2026; hasta el 12 de diciembre el repo contenia expertos round-to-nearest, aun accesibles en el historial de commits.
- UkisAI recomienda usar `reasoning_effort: "xhigh"` y los parametros de muestreo temperature 1.0, top_p 0.95, top_k 20, presence_penalty 0.

## Enlaces

- Hugging Face: https://huggingface.co/derikn/Swift-Qwen4-35B-A3B-B-Line-int4
- Modelo base (Swift): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Bake de referencia con expertos calibrados: https://huggingface.co/nxtlvltech/Qwen4-35B-A3B-B-Line-int4
- Repositorio B-Line: https://github.com/nxtlvlyt/b-line
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
