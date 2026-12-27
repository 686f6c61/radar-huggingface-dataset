# litert-community/LFM2.5-Encoder-350M-Policy-Linter

## Resumen

LFM2.5-Encoder-350M-Policy-Linter es un modelo encoder de 350 millones de parametros desarrollado por LiquidAI y convertido a LiteRT (`.tflite`) por la comunidad `litert-community` para inferencia en dispositivo (on-device) y entornos edge. Su tarea es el "policy linting" zero-shot: el usuario escribe reglas de cumplimiento en lenguaje natural y el modelo puntua cada token del documento frente a cada regla en una sola pasada de CPU, sin necesidad de reentrenamiento.

La pieza clave es un tensor auxiliar `rule_pool` de forma `[1, 8, S]` que indica, mediante pesos de mean-pooling, que tokens del prompt pertenecen a cada regla (hasta 8 reglas simultaneas). El modelo devuelve una matriz de puntuaciones `[1, S, 8]` y una sigmoid > 0.5 marca el token como infractor de esa regla. El prompt tiene la estructura `Policy:\n- <regla 1>\n- <regla 2>...\n\nText:\n<documento>`.

Su relevancia actual es doble: es una alternativa compacta (365 MB en int8) y offline a la clasificacion de texto generativa para tareas de compliance, y demuestra un patron de arquitectura para acoplar reglas dinamicas a un encoder sin modificar sus pesos. Existen dos firmas, `lint_128` y `lint_512`, con batch 1 y padding a la derecha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder (base `LiquidAI/LFM2.5-Encoder-350M-Policy-Linter`), convertido a LiteRT; detalles internos del encoder (attention, hibridacion, etc.) no disponibles |
| Parametros totales | 350M (segun nombre del modelo; no se detalla si incluye embeddings) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 o 512 tokens (dos firmas: `lint_128`, `lint_512`), batch 1 |
| Tipos de cuantizacion | int8 dynamic-range (`wi8fc`, 365 MB) y fp16 (713 MB) |
| Idiomas soportados | No disponible |
| Licencia | `lfm1.0` (licencia propietaria de LiquidAI; el hub la marca como `other`) |
| Formato de pesos | TFLite (`.tflite`); tokenizer en `tokenizer.json` |
| Pipeline | token-classification |
| Tamano del repo | 3.1 GB |
| Reglas simultaneas | Hasta 8 (8 filas en `rule_pool`, 8 canales en la salida) |

## Arquitectura y entrenamiento

El modelo es un encoder de 350M convertido con LiteRT para ejecucion en CPU de movil y escritorio. La innovacion funcional es la interfaz de "policy linting": en lugar de clasificar el texto en categorias fijas, el modelo consume un vector `rule_pool` que identifica los tokens de cada regla en el prompt y produce `[1, S, 8]` de puntuaciones por token y por regla. Para obtener la prediccion se aplica `sigmoid(score[t, r]) > 0.5` sobre los tokens del documento, ignorando los del encabezado y las reglas.

La receta `wi8fc` cuantiza a int8 las capas lineales y el embedding, manteniendo las convoluciones en float; la receta `fp16` almacena pesos en fp16 con computo float y es la que se ejecuta en los NPU Snapdragon (Hexagon, compilado AOT). Esta segunda no cabe en CPUs de movil por el unpacking fp32 por firma de XNNPACK. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificacion a nivel de token (token classification) contra hasta 8 reglas escritas en lenguaje natural, en modo zero-shot.
- Deteccion de infracciones dentro de documentos: el modelo marca tokens concretos, no solo etiqueta el texto completo.
- Ejecucion offline en CPU o NPU, sin conexion, en movil y escritorio (firmas `lint_128` y `lint_512`).
- Combinacion de multiples reglas en una sola pasada: la matriz de salida permite evaluar todas las reglas a la vez.
- Capacidad multilingue y de generacion no disponible (es un encoder de clasificacion).
- Sin soporte documentado de tool calling, agentes, vision ni audio.

## Casos de uso

- Revision de comunicaciones de atencion al cliente: el modelo marca tokens como "tom@example.com" o "March 3" bajo reglas como "no compartir datos personales" o "no prometer fechas", permitiendo bloquear o marcar borradores antes de enviarlos.
- Cumplimiento de politicas corporativas en correos y chats internos: se cargan hasta 8 reglas en lenguaje natural y el sistema filtra cada mensaje con una pasada de 35 a 115 ms en CPU de escritorio, integrándose en el flujo de envio.
- Moderacion de foros y comentarios: las reglas (insultos, doxes, promociones) se ajustan sin reentrenar el modelo, lo que permite actualizar la politica de moderacion cambiando solo el texto de las reglas.
- Filtrado de contratos y documentos legales: senalar clausulas o fragmentos que violan guias de cumplimiento (por ejemplo, plazos o responsabilidades) antes de revision humana, con la ventaja de que el modelo devuelve los fragmentos exactos marcados.
- Verificacion de respuestas de campañas o comunicaciones reguladas: las reglas sobre promesas de fechas y datos de contacto se aplican como paso previo en pipelines de publicacion.
- Pilotos de privacidad en movil: al ser un `.tflite` de 365 MB que corre en CPU de smartphone (143 ms en `lint_512` en iPhone 17 Pro), se puede ejecutar localmente y evitar enviar documentos sensibles a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos en la informacion disponible. La unica metrica de rendimiento es de latencia:

| Dispositivo | Hilos | `lint_128` | `lint_512` |
|---|---|---|---|
| Apple M4 Max (macOS, XNNPACK) | 8 | 35,1 ms | 114,6 ms |
| iPhone 17 Pro | 6 | No medido | 143 ms |

Medido con `ai-edge-litert` 2.1.6 sobre una secuencia con padding, CPU, archivo int8 (`wi8fc`), mediana de 20 ejecuciones en caliente en Mac.

## Requisitos de hardware

- VRAM/almacenamiento: 365 MB en int8 (`wi8fc`) y 713 MB en fp16. No requiere GPU: la inferencia es en CPU o NPU.
- CPU de movil: el archivo `wi8fc` es el recomendado (el fp16 no cabe en memoria de CPU de movil por el unpacking fp32 de XNNPACK por firma).
- NPU: Snapdragon (Hexagon) ejecuta el archivo fp16 compilado AOT.
- Escritorio: Apple M4 Max y cualquier CPU de escritorio con XNNPACK; no hay datos para RTX 4090, A100 u H100.
- Despliegue: LiteRT (`ai-edge-litert`), API SignatureRunner en Android/iOS; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (son entornos para LLM generativos, no para este encoder).
- Latencia: 35,1 ms (`lint_128`) y 114,6 ms (`lint_512`) en M4 Max; 143 ms (`lint_512`) en iPhone 17 Pro.

## Comparativa con modelos similares

No se han identificado modelos comparables publicados en la informacion disponible. Como referencia interna de la familia, el repo hermano `LFM2.5-Encoder-350M-Prompt-Router` comparte arquitectura y construccion de `rule_pool` (con cabecera `Categories:` en lugar de `Policy:`), pero no se dispone de sus especificaciones detalladas ni de benchmarks comparativos.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-Encoder-350M-Policy-Linter | 350M | 128 / 512 tokens | lfm1.0 | TFLite | Hugging Face + demo Space |
| LFM2.5-Encoder-350M-Prompt-Router | No disponible | No disponible | No disponible | TFLite | Hugging Face (litert-community) |
| Alternativas de clasificacion similares | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es un encoder de clasificacion por token; no genera texto ni razona de forma generativa.
- Limite de 8 reglas simultaneas y de 128 o 512 tokens totales (incluyendo el encabezado de politica y las reglas, no solo el documento); un documento largo debe fragmentarse.
- Las predicciones se leen solo sobre los tokens del documento: incluir en el rango tokens del encabezado o de las reglas produce falsos positivos.
- No se ha publicado informacion sobre sesgos, idiomas soportados ni calidad en dominios distintos de compliance.
- La licencia `lfm1.0` es propietaria de LiquidAI; el repositorio la marca como `other`. Antes de uso comercial en produccion hay que revisar los terminos del archivo `LICENSE`, que no estan transcritos en la informacion disponible.
- El archivo fp16 no es adecuado para CPU de movil; hay que elegir la variante `wi8fc`.
- El umbral `sigmoid > 0.5` es un punto de partida; no hay datos publicados de precision/recall para calibrarlo por caso de uso.
- Al ser una conversion comunitaria (`litert-community`) del modelo de LiquidAI, la exactitud de la conversion no esta verificada contra el modelo original con benchmarks comparativos.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/LFM2.5-Encoder-350M-Policy-Linter
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-Encoder-350M-Policy-Linter
- Demo Space: https://huggingface.co/spaces/LiquidAI/policy-linting
- Repo hermano Prompt-Router: https://huggingface.co/litert-community/LFM2.5-Encoder-350M-Prompt-Router
