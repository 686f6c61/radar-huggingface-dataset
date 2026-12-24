# litert-community/LFM2.5-Encoder-350M-Policy-Linter

## Resumen

LFM2.5-Encoder-350M-Policy-Linter es un modelo de clasificacion de tokens (token classification) de LiquidAI, redistribuido por la comunidad litert-community en formato LiteRT (`.tflite`) para inferencia en dispositivo. Su tarea es el "policy linting" en modo zero-shot: el usuario escribe reglas de cumplimiento en lenguaje natural y el modelo puntua cada token del documento contra cada regla en una sola pasada de CPU.

El modelo base es un encoder LFM2.5 de 350 millones de parametros. La version LiteRT incluye dos artefactos: `wi8fc` (cuantizacion int8 de rango dinamico en capas lineales y embeddings, 365 MB) y `fp16` (pesos en fp16 con computo en float, 713 MB). El modelo acepta hasta 8 reglas simultaneas y dos longitudes de secuencia fijas (128 y 512 tokens), con batch 1 y padding a la derecha.

Su relevancia radica en que permite ejecutar comprobaciones de politicas sobre documentos sin conexion, en movil o portatil, con latencias de decenas a cientos de milisegundos, evitando enviar texto potencialmente sensible a un servicio en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder LFM2.5 (token classification) |
| Parametros totales | 350M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 o 512 tokens segun firma (`lint_128`, `lint_512`) |
| Tipos de cuantizacion | int8 dynamic-range (`wi8fc`) y fp16 |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (licencia `other` con nombre `lfm1.0`) |
| Formato de pesos | TFLite (`.tflite`), tokenizer en `tokenizer.json` |
| Tamano del repo | 3.1 GB |
| Tamano de artefactos | 365 MB (`wi8fc`), 713 MB (`fp16`) |
| Reglas por pasada | Hasta 8 (`rule_pool` de forma `[1, 8, S]`) |
| Pipeline | token-classification |
| Libreria | litert (ai-edge-litert) |

## Arquitectura y entrenamiento

El modelo deriva de LiquidAI/LFM2.5-Encoder-350M-Policy-Linter, un encoder de la familia LFM2.5 de LiquidAI con 350M de parametros, adaptado a clasificacion de tokens. La inferencia se realiza mediante el runtime LiteRT con XNNPACK.

La interfaz de la red recibe `input_ids`, `attention_mask` y una matriz `rule_pool` de forma `[1, 8, S]` que codifica, para cada regla, los pesos de mean-pooling sobre los tokens de esa regla (1/n por token; filas no usadas a cero). El prompt sigue la plantilla `Policy:\n- <regla 1>\n- <regla 2>...\n\nText:\n<documento>`. La salida es un tensor `float32 [1, S, 8]` con puntuaciones por token y por regla, puestas a cero en posiciones de padding; la umbralizacion `sigmoid(score[t, r]) > 0.5` marca el token t bajo la regla r. La construccion de `rule_pool` replica la del modelo hermano LFM2.5-Encoder-350M-Prompt-Router, sustituyendo la cabecera `Categories:` por `Policy:`.

No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO. La model card solo indica la naturaleza zero-shot de la tarea y que el modelo puntua todos los tokens contra todas las reglas en una unica pasada.

## Capacidades

- Clasificacion de tokens contra hasta 8 reglas de politica expresadas en lenguaje natural (zero-shot).
- Deteccion por token de fragmentos que incumplen una regla (por ejemplo, correos personales o fechas comprometidas).
- Puntuacion simultanea de multiples reglas en una sola pasada sobre el documento.
- Ejecucion completamente en dispositivo (CPU) mediante LiteRT, sin dependencia de red.
- Firmas fijas `lint_128` y `lint_512` para documentos cortos y medios.
- Soporte de cuantizacion int8 dynamic-range para movil y escritorio, y fp16 para CPU de escritorio y compilacion AOT hacia NPU Hexagon de Snapdragon.
- No dispone de generacion de texto, tool calling, capacidades de agente, vision ni audio segun la informacion disponible.

## Casos de uso

- Revision de comunicaciones de atencion al cliente antes de su envio: se pasan reglas como "no compartir datos de contacto personales" y el modelo marca los tokens exactos del borrador que las incumplen, en local y sin exportar el texto.
- Cumplimiento de politicas internas en correos corporativos: analisis por lotes de borradores o documentos de hasta 512 tokens con hasta 8 reglas, integrable en un cliente de correo mediante LiteRT.
- Filtrado de respuestas de agentes LLM en produccion: verificacion posterior a la generacion para marcar fechas comprometidas, importes o promesas antes de mostrarlas al usuario.
- Deteccion de datos personales en notas de campo o formularios: la regla se escribe en texto libre ("no incluir identificadores personales") y las puntuaciones por token localizan el fragmento a redactar.
- Analisis de contratos o clausulas breves en movil: con la firma `lint_512` y el artefacto `wi8fc` (365 MB), el modelo funciona en telefono o portatil sin conexion.
- Triaje de mensajes entrantes frente a una politica de moderacion: multiples reglas en una sola pasada (128 tokens) con latencias de decenas de milisegundos en CPU.
- Auditoria offline en entornos regulados: el procesamiento íntegro en dispositivo evita enviar informacion sensible a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card incluye mediciones de latencia de una pasada sobre secuencia paddeada con el artefacto int8 (`wi8fc`) en CPU:

| Dispositivo | Hilos | `lint_128` | `lint_512` |
|---|---|---|---|
| Apple M4 Max (macOS) | 8 | 35,1 ms | 114,6 ms |
| iPhone 17 Pro | 6 | no medido | 143 ms |

Las cifras de Mac son la mediana de 20 ejecuciones en caliente (`ai-edge-litert` 2.1.6, XNNPACK, sistema en reposo).

## Requisitos de hardware

- VRAM/RAM: aproximadamente 365 MB para `wi8fc` y 713 MB para `fp16` (pesos del artefacto); el overhead de XNNPACK anade memoria adicional.
- GPU: no se emplea GPU; la inferencia de referencia es en CPU. El artefacto `fp16` es el que ejecuta la NPU Hexagon de Snapdragon tras compilacion AOT.
- Consumidor: cabe en CPU de movil y escritorio; en CPU de telefono, `fp16` esta limitado por memoria (desempaquetado fp32 por firma en XNNPACK), por lo que se recomienda `wi8fc` en movil.
- Despliegue: runtime `ai-edge-litert` con `SignatureRunner` (`lint_128` / `lint_512`), uso de `tokenizer.json` de Hugging Face; en Android/iOS, APIs SignatureRunner equivalentes.
- Latencia y throughput: 35,1 ms / 114,6 ms en M4 Max (8 hilos) y 143 ms para `lint_512` en iPhone 17 Pro, segun la tabla anterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| litert-community/LFM2.5-Encoder-350M-Policy-Linter (este) | 350M | 128/512 tokens | Policy linting token-level, hasta 8 reglas | lfm1.0 | LiteRT en Hugging Face |
| LiquidAI/LFM2.5-Encoder-350M-Policy-Linter | 350M | no disponible | Policy linting (modelo base) | lfm1.0 | Hugging Face |
| litert-community/LFM2.5-Encoder-350M-Prompt-Router | 350M | 128/512 tokens (por analogia de firma) | Enrutado de prompts por categorias | no disponible en la informacion | LiteRT en Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la model card.
- Riesgo de alucinacion: al ser un clasificador de tokens, el riesgo es de falsos positivos o negativos, no de texto inventado; el umbral fijo 0.5 puede no ser adecuado para todas las reglas.
- Longitud: los documentos deben caber en 128 o 512 tokens junto con la cabecera y las reglas; la firma `lint_512` no necesariamente admite 512 tokens de documento completo.
- Reglas: maximo 8 reglas por pasada; las filas no usadas de `rule_pool` deben ir a cero.
- Interpretacion de scores: solo deben leerse las marcas de reglas reales y dentro del rango de tokens del documento, ya que la cabecera y las reglas comparten secuencia.
- Idiomas soportados: no disponibles; debe validarse el comportamiento en castellano.
- Licencia `lfm1.0`: consultar los terminos del archivo LICENSE antes de uso comercial; es una licencia no estandar.
- En telefonos CPU, `fp16` puede superar limites de memoria; usar `wi8fc`.
- Tarea especifica: el modelo no es de proposito general; no genera texto ni ejecuta razonamiento libre.

## Enlaces

- https://huggingface.co/litert-community/LFM2.5-Encoder-350M-Policy-Linter
- https://huggingface.co/LiquidAI/LFM2.5-Encoder-350M-Policy-Linter
- https://huggingface.co/spaces/LiquidAI/policy-linting (demo)
- https://huggingface.co/litert-community/LFM2.5-Encoder-350M-Prompt-Router (modelo hermano)
