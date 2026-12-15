# kingjones777/XLL-Acts-Qwen3.5-9B-SuperRoc-GGUF

## Resumen

XLL-Acts-Qwen3.5-9B-SuperRoc-GGUF es una cuantizacion GGUF en formato ROCm-FP4 del modelo multimodal thurstonpowers/xll-acts-qwen3.5-9b, publicada por el usuario kingjones777. El paquete incluye dos ficheros: los pesos del modelo en Q4_0 con cuantizacion ROCm-FP4 optimizada para la arquitectura gfx1151 de los chips Strix Halo (Ryzen AI Max+ 395) y un proyector multimodal mmproj en BF16 para tareas de imagen-texto-a-texto. El objetivo es ofrecer una build de baja huella de memoria (5,39 GB de pesos) que aproveche las capacidades FP4 de las APU AMD Strix Halo, con un contexto configurable de hasta 131.072 tokens.

La relevancia de esta publicacion radica en que esta empaquetada especificamente para Super Roc, un motor de inferencia local desarrollado por el mismo autor para Strix Halo, y se distribuye con metricas de rendimiento medidas en hardware real: 1.899,8 tok/s de procesamiento de prompt y 46,92 tok/s de generacion en un Ryzen AI Max+ 395 con 128 GB de memoria. El modelo base es un Qwen3.5 de 9B con capacidades de vision, etiquetas think para modo de razonamiento y soporte de tool calling, bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5), con proyector multimodal para vision |
| Parametros totales | 9B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 131.072 tokens (configurado en el comando de ejemplo) |
| Tipos de cuantizacion | Q4_0 con ROCm-FP4 (STRIX_LEAN-imatrix); proyector mmproj en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos ficheros: modelo principal y mmproj) |

## Arquitectura y entrenamiento

El modelo base thurstonpowers/xll-acts-qwen3.5-9b pertenece a la familia Qwen3.5, un transformer de 9.000 millones de parametros con soporte multimodal (pipeline image-text-to-text) y modo de razonamiento activable mediante etiquetas think. Esta publicacion concreta no entrena el modelo: aplica una cuantizacion Q4_0 con el formato ROCm-FP4 (desarrollado por el equipo ROCmFPX) y una matriz de importancia imatrix (STRIX_LEAN-imatrix), junto con un proyector multimodal en BF16 de 921,7 MB. El resultado son 5,39 GB de pesos para el LLM y 0,92 GB para el proyector.

La innovacion tecnica principal es el uso de formatos ROCm-FP4, que explotan las unidades de calculo de precision reducida de las APU AMD Strix Halo (gfx1151). Segun la model card, la perplejidad sobre un documento tecnico en ingles de 11.000 tokens con contexto de 4.096 es de 9,68, frente a 9,49 del Q4_K_M estandar del mismo modelo, lo que indica una degradacion minima por la cuantizacion. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento, con modo de pensamiento activable por peticion mediante chat_template_kwargs.enable_thinking (etiquetas think).
- Comprension de imagenes (pipeline image-text-to-text): la model card reporta "Vision: pass" en las pruebas realizadas.
- Soporte de tool calling / function calling: 7/8 en llamadas requeridas y 7/8 en modo automatico segun las metricas medidas.
- Generacion de codigo: 41,6 tok/s de media en dos prompts de codigo.
- Procesamiento de contexto largo: 131.072 tokens cargados en las pruebas, con cache de prompt (6.961 de 6.985 tokens reutilizados en el segundo turno).
- Capacidades multilingues: no disponible (el campo de idiomas de la model card no esta cumplimentado).
- No se mencionan capacidades de audio ni de agente multi-paso mas alla del tool calling.

## Casos de uso

- Asistente de vision por computador en local: el modelo acepta imagenes y texto, por lo que puede usarse para describir capturas, extraer informacion de documentos escaneados o responder preguntas sobre imagenes sin enviar datos a la nube, algo relevante en entornos con requisitos de privacidad.
- Generacion de codigo en estaciones de trabajo con APU AMD: con 41,6 tok/s en prompts de codigo y soporte de tool calling, es viable integrarlo en editores o pipelines locales de CI/CD sobre maquinas Strix Halo.
- Procesamiento de documentos tecnicos largos: el contexto de 131.072 tokens y la cache de prompt permiten analizar manuales, informes o bases de codigo extensas con reutilizacion de contexto entre turnos.
- Agentes locales con function calling: las metricas de tool calling (7/8) indican que el modelo puede orquestar llamadas a herramientas en un asistente de escritorio o un bot interno.
- Razonamiento con modo think para tareas de matematicas y logica: activando enable_thinking por peticion, el modelo puede emplearse en resolucion de problemas donde se requiere una cadena de razonamiento explicita.
- Despliegue en portatiles o mini-PC con Ryzen AI Max+ 395: con 6,3 GB de repo total y carga en 2 segundos, es adecuado para inferencia local en hardware de consumo de gama alta sin GPU dedicada.
- Prototipado con Lemonade: la model card documenta la integracion via lemonade pull y lemonade chat, lo que facilita pruebas rapidas en entornos de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card incluye metricas de rendimiento de inferencia medidas en un Ryzen AI Max+ 395 con 128 GB y Super Roc 0.20.3:

| Metrica | Valor |
|---|---|
| Tiempo de carga | 2 s |
| Prompt tok/s (p1k) | 1.899,8 |
| Prompt tok/s (p8k) | 1.982,7 |
| Generacion tok/s (p1k) | 46,92 |
| Generacion tok/s (p8k) | 129,9 |
| Generacion de codigo tok/s | 41,6 (media de 2 prompts) |
| Tool calls (requeridas / auto) | 7/8 / 7/8 |
| Cache de prompt turno 2 | 6.961 / 6.985 tokens |
| Contexto cargado | 131.072 tokens |
| Vision | pass |
| Perplejidad (11K tokens, ctx 4096) | 9,68 (Q4_K_M estandar: 9,49) |

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 6,3 GB para pesos y proyector; con contexto de 131.072 tokens y cache KV, el consumo real sera mayor, pero no se proporciona una cifra exacta.
- GPU recomendadas: el paquete esta optimizado para AMD Strix Halo (Ryzen AI Max+ 395, gfx1151) con soporte ROCm-FP4. No se documenta compatibilidad con NVIDIA ni con GPUs AMD de otras arquitecturas.
- Cabe en GPU de consumo: si, en APUs Strix Halo con memoria unificada (se probo con 128 GB). No hay datos para RTX 4090 u otras consumer GPU.
- Opciones de despliegue: Super Roc (motor principal, con `superroc serve`), Lemonade (via `lemonade pull`), y potencialmente llama.cpp/ggml al estar en formato GGUF, aunque la model card solo documenta Super Roc y Lemonade.
- Latencia y throughput: 46,92 tok/s de generacion en p1k y 129,9 tok/s en p8k, con una unica peticion simultanea, medido el 2026-11-24.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XLL-Acts-Qwen3.5-9B-SuperRoc-GGUF | 9B | 131.072 | Q4_0 ROCm-FP4 | Apache 2.0 | GGUF en HF |
| thurstonpowers/xll-acts-qwen3.5-9b (base) | 9B | no disponible | pesos originales | no disponible | HF |
| Q4_K_M estandar del mismo modelo | 9B | no disponible | Q4_K_M | Apache 2.0 (heredada) | GGUF |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, salvo la perplejidad del Q4_K_M estandar (9,49 frente a 9,68 de esta build).

## Limitaciones y advertencias

- La cuantizacion Q4_0 con ROCm-FP4 degrada ligeramente la perplejidad respecto al Q4_K_M estandar (9,68 frente a 9,49), aunque la diferencia es pequena.
- Compatibilidad restringida: el formato ROCm-FP4 esta pensado para Strix Halo (gfx1151); en otras GPUs o backends puede no funcionar o requerir recompilacion.
- El campo de idiomas no esta cumplimentado, por lo que no hay garantia documentada de rendimiento multilingue.
- No hay benchmarks estandar publicados (MMLU, HumanEval, GSM8K), solo metricas de inferencia y perplejidad.
- Riesgo de alucinacion: no se documenta ninguna evaluacion especifica; como cualquier LLM de 9B, es susceptible de generar contenido incorrecto, especialmente en contextos muy largos.
- El modo think esta desactivado por defecto en el comando de ejemplo; para razonamiento complejo debe activarse por peticion.
- Las metricas se midieron con una sola peticion simultanea; el throughput en concurrencia no esta documentado.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base thurstonpowers/xll-acts-qwen3.5-9b, que no se detalla en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/XLL-Acts-Qwen3.5-9B-SuperRoc-GGUF
- Modelo base: https://huggingface.co/thurstonpowers/xll-acts-qwen3.5-9b
- Repositorio Super Roc: https://github.com/kingjones30/superroc
- Documentacion de Lemonade para Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX: https://github.com/charlie12345/ROCmFPX
