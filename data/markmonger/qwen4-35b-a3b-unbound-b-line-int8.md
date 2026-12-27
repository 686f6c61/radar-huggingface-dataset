# markmonger/Qwen4-35B-A3B-Unbound-B-Line-int8

## Resumen

Qwen4-35B-A3B-Unbound-B-Line-int8 es una recuantizacion a 8 bits de los pesos del modelo Qwen4-35B-A3B-Unbound, un fine-tune no censurado del MoE Qwen4-35B-A3B. Lo publica el usuario markmonger en Hugging Face y esta pensado especificamente para ejecutarse sobre tarjetas Intel Arc Pro B70 y B65 (Battlemage, 32 GB) mediante el runtime B-Line de nxtlvlyt.

El modelo conserva la arquitectura del base: un transformer MoE con 35B parametros totales y unos 3B activos por token, complementado con proyecciones Gated DeltaNet y una tabla Engram de embeddings por capa de 20,5B parametros. La cuantizacion aplica un esquema w8r1 (int8 simetrico con una escala fp32 por fila de salida, round-to-nearest sin datos de calibracion) a los 40 shards de expertos enrutados y a la tabla Engram; el resto del trunk, torre de vision, router y normas se mantienen en BF16.

Su relevancia es de nicho pero concreta: permite ejecutar un MoE multimodal de 35B en hardware Intel Arc Pro con 2 tarjetas, con soporte de contexto largo (la verificacion del autor se hizo con 1.048.576 tokens e int8 KV) y decodificacion especulativa mediante el drafter DFlash2. No es un checkpoint portable: no carga en transformers, vLLM, SGLang ni llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con proyecciones Gated DeltaNet, capas de hyper-connection y tabla Engram (embedding por capa) |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B); la tabla Engram suma 20,5B adicionales |
| Parametros activos | Aproximadamente 3B (nomenclatura A3B del base) |
| Longitud de contexto | Hasta 1.048.576 tokens en las pruebas del autor (configuracion de servicio B-Line) |
| Tipos de cuantizacion | int8 w8r1 (una escala fp32 por fila de salida), W8A16 con activaciones bf16; trunk en BF16 en disco con conversion de matrices densas y lm_head a int8 al cargar |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (62 archivos, ~60,13 GB / 56,00 GiB) |

## Arquitectura y entrenamiento

El checkpoint deriva de nokeepai/Qwen4-35B-A3B-Unbound, un fine-tune del Qwen4-35B-A3B original de Qwen. La arquitectura combina un bloque MoE con 40 capas y 256 expertos enrutados, proyecciones Gated DeltaNet (mecanismo de estado lineal), modulos de hyper-connection para mezclar representaciones entre capas y una tabla Engram de embeddings por capa. Incluye torre de vision, por lo que el pipeline declarado es image-text-to-text.

La cuantizacion se aplica de forma selectiva: los expertos enrutados (40 archivos `experts-L00..L39.safetensors`) y la tabla Engram (8 archivos `ple-int8-00..07.safetensors`, 20,5B parametros) se almacenan en int8 con una escala fp32 por fila de salida, usando round-to-nearest sin calibracion. El trunk (attention, Gated DeltaNet, experto compartido, mixers, lm_head, router, normas y torre de vision) se guarda en BF16 y B-Line convierte al vuelo las matrices densas grandes y el lm_head a int8 por fila; router, gates, convoluciones y normas permanecen en BF16. El error de pesos frente a Unbound BF16 medido por el autor es del 1,26% en la capa 0 y del 1,68% en la capa 39. No se han publicado detalles sobre el dataset de entrenamiento del fine-tune Unbound (numero de tokens, composicion, uso de RLHF o DPO) en la informacion disponible.

## Capacidades

- Generacion de texto multimodal (entrada de imagen y texto; configuracion de video incluida en los ficheros de preprocesado).
- Razonamiento extendido con modo de pensamiento: la model card senala que con pensamiento activado el modelo resuelve prompts que falla con pensamiento desactivado (caso de ejemplo: invertir la palabra "engine").
- Recuperacion de informacion en contexto largo: pruebas de tipo needle a 32K, 128K y 250K con resultado 3/3.
- Decodificacion especulativa compatible con el drafter DFlash2 de RadixArk (aceptacion media de 2,88 tokens por paso especulativo).
- Capacidades de agente y flujos multi-paso: el autor reporta throughput de 237 tok/s con un mix de peticiones agenticas.
- Conserva la plantilla de chat, el tokenizador y los ajustes de generacion del checkpoint Unbound sin cambios.
- No se documentan capacidades explicitas de tool calling o function calling en la informacion disponible.

## Casos de uso

- Inferencia local de un MoE de 35B en estaciones con 2 tarjetas Intel Arc Pro B70 o B65: un escenario realista para equipos que ya disponen de hardware Intel Arc y quieren ejecutar un modelo grande sin GPUs NVIDIA.
- Analisis de documentos extensos: con soporte de contexto de hasta 1.048.576 tokens en B-Line y recuperacion verificada a 250K, permite resumir o consultar libros completos, expedientes o bases de codigo en una sola pasada.
- Procesamiento de imagenes con descripcion textual (image-text-to-text): clasificacion o generacion de descripciones sobre capturas, diagramas o documentos escaneados usando la torre de vision del checkpoint.
- Asistentes de chat para contenido sin filtros: el fine-tune Unbound elimina la censura del base, util en herramientas de escritura creativa o redaccion tecnica donde los rechazos del modelo stock son un problema.
- Servicio de inferencia con decodificacion especulativa: integrando el drafter DFlash2 se obtiene una aceptacion media de 2,88 tokens por paso especulativo y unas 244 tok/s en el mix de benchmark del autor, adecuado para aplicaciones interactivas con pocos usuarios concurrentes.
- Agentes multi-paso en local: el rendimiento reportado en mix agentico (237 tok/s) y la coherencia de cache de prefijo (2/2 en las comprobaciones) lo hacen viable para tareas encadenadas de razonamiento y edicion de ficheros sobre el contexto largo.
- Evaluacion y experimentacion en investigacion: al ser un int8 sin calibracion con layout documentado y sumas SHA256, sirve como base reproducible para estudiar el impacto de w8r1 en MoE con Gated DeltaNet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card solo aporta comprobaciones puntuales del autor, que no constituyen una suite completa:

| Comprobacion | Resultado |
|---|---:|
| Verificacion de layout de recuantizacion | 100% de codigos y escalas coincidentes |
| Error de pesos frente a Unbound BF16 (capa 0 / capa 39) | 1,26% / 1,68% |
| Recuperacion needle a 32K / 128K / 250K | 3/3 |
| Suite de calidad B-Line (34 pruebas, greedy, sin pensamiento) | 33/34 |
| Consistencia de repeticion / cache de prefijo | 2/2 |
| Aceptacion especulativa en decodificacion | 2,88 tokens por paso especulativo (26.055 pasos, 112 peticiones, 0 fallos) |
| Throughput de decodificacion, una pasada | 244 tok/s (mix de benchmark), 237 tok/s (mix agentico) |

La unica fallo de la suite de calidad fue `format-reverse` ("Write the word 'engine' backwards"): sin pensamiento responde `ANSWER: gine` y con pensamiento devuelve `enigne`. No se han medido divergencia KL ni tasa de coincidencia top-1 frente a BF16 para este build; las cifras de KL 0,0272 y 94,5-94,8% de coincidencia top-1 que cita la model card corresponden al modelo stock Qwen4-35B-A3B-B-Line-int8, no a este fine-tune.

## Requisitos de hardware

- VRAM: se necesitan 2 tarjetas Intel Arc Pro B70 o B65 de 32 GB cada una; una sola tarjeta no puede alojar todos los expertos.
- RAM de host: unos 30 GB libres, porque la tabla Engram se mantiene en memoria del sistema.
- GPU compatibles: exclusivamente Intel Arc Pro B70 y B65 (Battlemage) con Intel compute-runtime 26.44, que el instalador de B-Line configura.
- No cabe en GPUs de consumo NVIDIA; el formato no es compatible con CUDA ni con las pilas habituales.
- Runtime de despliegue: B-Line (github.com/nxtlvlyt/b-line) desde el 6 de diciembre de 2026, commit `7cf0ed9` o posterior. Las versiones anteriores no leen expertos int8.
- No es compatible con transformers, vLLM, SGLang, TGI, llama.cpp ni Ollama.
- Decodificacion especulativa: requiere descargar por separado el drafter RadixArk/Qwen4-35B-A3B-Dflash2 (Apache-2.0).
- Latencia y throughput: 244 tok/s en mix de benchmark y 237 tok/s en mix agentico, medidos en 2x Arc Pro B70 con TP2, contexto de 1.048.576 tokens e int8 KV.
- Carga: B-Line empaqueta los expertos en cada arranque; para acelerar el inicio se puede generar el paquete nativo con `build/bline-bake pack-native` (unos 32 GB).
- Ficheros: descargar los 62 archivos (~60,13 GB) y verificar con `sha256sum -c SHA256SUMS`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Despliegue |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-B-Line-int8 (este) | 35B totales / ~3B activos + 20,5B Engram | Hasta 1.048.576 tokens en B-Line | int8 w8r1 (expertos y Engram), BF16 trunk | Apache-2.0 | Solo B-Line en 2x Intel Arc Pro B70/B65 |
| Qwen4-35B-A3B-B-Line-int8 (stock) | 35B totales / ~3B activos | No disponible en la informacion | int8 w8r1, mismo layout | Apache-2.0 | B-Line en Intel Arc Pro |
| Qwen4-35B-A3B-Unbound (BF16) | 35B totales / ~3B activos + 20,5B Engram | No disponible en la informacion | BF16 | Apache-2.0 | No disponible en la informacion |
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | No disponible en la informacion | No disponible | Apache-2.0 | Ecosistema estandar Qwen (no verificado para este build) |

La diferencia principal frente al modelo stock en int8 es el fine-tune Unbound (sin censura) y la presencia de la tabla Engram cuantizada en el mismo formato; frente al Unbound BF16, este build reduce el peso en disco a unos 60 GB a costa de un error de pesos del 1,26-1,68% en las capas comprobadas.

## Limitaciones y advertencias

- Portabilidad nula: no carga en transformers, vLLM, SGLang ni llama.cpp; depende de B-Line en una version concreta (commit `7cf0ed9` o posterior).
- Requiere 2 tarjetas Intel Arc Pro B70/B65 y unos 30 GB de RAM de host; no es desplegable en un solo acelerador.
- No se han medido divergencia KL ni coincidencia top-1 frente a BF16 para este build; las cifras de calidad publicadas del modelo stock no son extrapolables.
- Las pruebas de calidad del autor (33/34) se hicieron con decodificacion greedy y sin modo de pensamiento; con pensamiento activado la latencia y el consumo de tokens aumentan considerablemente.
- Riesgo de alucinacion no cuantificado: no hay benchmarks estandar publicados sobre este checkpoint.
- El fine-tune Unbound elimina los filtros del base; en produccion conviene anadir controles propios de contenido y trazabilidad.
- Idiomas soportados no documentados: no se puede asumir un rendimiento multilingue concreto sin evaluacion propia.
- No incluye el drafter DFlash2; sin el, se pierde la decodificacion especulativa y el throughput baja respecto a las cifras reportadas.
- No incluye los paquetes nativos de expertos (`native/`, ~32 GB): el primer arranque empaqueta desde cero y tarda mas.
- El rendimiento medido corresponde a 2x Arc Pro B70 concretas; B65 o configuraciones distintas no estan verificadas.
- La model card no especifica el dataset de entrenamiento del fine-tune ni detalles de alineacion (RLHF/DPO).
- Aunque la licencia es Apache-2.0, el NOTICE del checkpoint Unbound impone terminos de atribucion que deben conservarse en cualquier redistribucion, igual que la licencia Apache-2.0 del drafter DFlash2 si se comparte.

## Enlaces

- Hugging Face: https://huggingface.co/markmonger/Qwen4-35B-A3B-Unbound-B-Line-int8
- Modelo base (Unbound): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo stock en int8 B-Line: https://huggingface.co/nxtlvltech/Qwen4-35B-A3B-B-Line-int8
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Runtime B-Line: https://github.com/nxtlvlyt/b-line
- Autor del fine-tune Unbound: https://nokeep.ai
- Documentacion de servicio (cookbook B-Line para B70): docs/b70-cookbook.md en el repositorio de B-Line
