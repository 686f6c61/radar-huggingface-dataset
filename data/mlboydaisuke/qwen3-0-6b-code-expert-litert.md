# mlboydaisuke/Qwen3-0.6B-Code-Expert-LiteRT

## Resumen

Qwen3-0.6B-Code-Expert-LiteRT es la conversión al formato `.litertlm` del modelo `suayptalha/Qwen3-0.6B-Code-Expert`, un ajuste fino completo de Qwen/Qwen3-0.6B entrenado por su autor sobre el conjunto de datos `nvidia/OpenCodeReasoning`. Lo publica el usuario `mlboydaisuke` como bundle listo para ejecutarse en el runtime LiteRT-LM de Google, orientado a inferencia on-device en iOS, Android, macOS, Linux y Windows.

El modelo tiene 0,6 mil millones de parámetros, pesos cuantizados a int8 y una ventana de contexto de 4096 tokens en la caché KV. Su relevancia radica en que sirve como ejemplo reproducible de una receta completa: ajuste fino comunitario por debajo de mil millones de parámetros, licencia Apache-2.0, conversión con un solo comando y carga en una app iOS mediante swift-litert-lm. El bundle pesa 613.406.208 bytes y se distribuye como un único fichero `model.litertlm`.

Está especializado en generación de código y razonamiento sobre código, con la plantilla de chat propia de Qwen3 y canal de pensamiento (etiquetas think). Está pensado para entornos con recursos limitados donde no es viable un modelo mayor, no para cargas de trabajo de servidor de alta concurrencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-0.6B, ajuste fino completo) |
| Parametros totales | 0,6 mil millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (caché KV) |
| Tipos de cuantizacion | int8 (cuantización por defecto del conversor litert-torch) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); fichero `model.litertlm` de 613.406.208 bytes, sha256 `7a4ec53564ef677f64dcb2de88017fccd1c00aa610495b24c089493278720fe6` |
| Modelo base | suayptalha/Qwen3-0.6B-Code-Expert |
| Libreria | litert-lm |
| Revision del origen | `02c021d` (2025-05-11) |
| Tamano del repo | 1,2 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de Qwen/Qwen3-0.6B, un transformer decoder-only de 0,6 mil millones de parámetros, realizado por el autor del modelo base (suayptalha) sobre el dataset `nvidia/OpenCodeReasoning`. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO; la model card solo indica el dataset utilizado.

La conversión a LiteRT-LM se realizó con litert-torch 0.9.3, ai-edge-quantizer 0.8.0, transformers 5.14.1 y litert-lm-builder 0.15.0 el 5 de septiembre de 2026, tardando 217 segundos en un Mac Studio M4 Max. La plantilla de chat es la del propio ajuste fino de Qwen3, embebida literalmente, con canal de pensamiento (etiquetas think) y tokens de parada `<|im_end|>` (151645) y `<|endoftext|>` (151643). El 21 de septiembre de 2026 se actualizó la plantilla para aceptar la forma de partes de contenido de la versión 0.18, sin cambios en pesos, tokenizador ni metadatos del ejecutor.

## Capacidades

- Generación de texto y razonamiento sobre código, gracias al ajuste fino sobre OpenCodeReasoning.
- Modo de pensamiento (canal thought con etiquetas think), activable o desactivable mediante el parámetro `--thinking` del CLI.
- Generación de código y resolución de problemas de programación en inglés.
- Aritmética básica y preguntas de conocimiento general (en la verificación del conversor respondió correctamente a 7 de 8 preguntas fijas).
- Ejecución on-device en iOS mediante swift-litert-lm con backend Metal GPU o CPU.
- Ejecución en escritorio (macOS, Linux, Windows) mediante el CLI de LiteRT-LM.
- Compatibilidad con el formato que importa Google AI Edge Gallery en Android.
- No dispone de torre de visión ni de audio: es un modelo solo de texto.

## Casos de uso

- Asistente de código embebido en una app iOS: mediante swift-litert-lm, el modelo puede ofrecer autocompletado y explicación de fragmentos de código sin conexión a red, con un footprint de 1.411 MB en GPU y 142,7 tok/s de decodificación en un M4 Max.
- Autocompletado y sugerencias en editores móviles: con 0,6 mil millones de parámetros y cuantización int8, cabe en memoria de un dispositivo de gama alta y responde en torno a 1 segundo en la primera interacción con el CLI.
- Herramienta de aprendizaje de programación offline: el modo de pensamiento permite mostrar el razonamiento previo a la respuesta, útil en aplicaciones educativas que explican paso a paso una solución.
- Procesamiento por lotes de preguntas cortas de código en escritorio: el CLI de LiteRT-LM permite ejecutar el modelo desde línea de comandos en macOS, Linux y Windows para tareas de generación puntual.
- Prototipado de pipelines on-device en Android: al ser el formato que importa Google AI Edge Gallery, sirve como banco de pruebas para validar experiencias de IA local antes de integrar un runtime propio.
- Referencia para reproducir la receta de conversión: el repositorio hf-to-litertlm y la receta pública permiten replicar el flujo completo desde un ajuste fino de Hugging Face hasta una app iOS, útil para equipos que quieran validar su propia cadena de conversión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card solo reporta mediciones de inferencia y una verificación cualitativa del conversor:

| Prueba | Resultado |
|---|---|
| Verificación del conversor (8 preguntas fijas) | 7 de 8 correctas, sin salida degenerada |
| Fallo en la verificación | "Roses are red, violets are ___" respondió "violet" |
| Decodificación mediana durante la verificación (GPU Mac) | 138 tok/s |

Mediciones del 5 de septiembre de 2026 en Mac Studio M4 Max (128 GB, macOS 27.0) con el prompt "What is 17 + 25? Answer briefly." y respuesta `17 + 25 = 42`:

| Ruta | Backend | Decodificación | Prefill | Primer turno tras carga | Nota |
|---|---|---:|---:|---:|---|
| swift-litert-lm `LiteRTChat` (LiteRT-LM v0.15.0) | GPU | 142,7 tok/s | 469,2 tok/s | 2,2 s | footprint 1.411 MB, `prewarm: false` |
| swift-litert-lm `LiteRTChat` (LiteRT-LM v0.15.0) | CPU | 33,3 tok/s | 95,2 tok/s | 11,4 s | footprint 1.107 MB |
| litert-lm CLI 0.17.0, `--thinking false`, greedy | por defecto | no disponible | no disponible | 1,1 s de tiempo total | |
| litert-lm CLI 0.16.0, `--thinking false`, greedy | por defecto | no disponible | no disponible | 1,0 s de tiempo total | |

## Requisitos de hardware

- VRAM/memoria estimada: el fichero pesa 613 MB; el footprint medido es de 1.411 MB en GPU y 1.107 MB en CPU en un M4 Max.
- GPU recomendadas: no hay datos para GPUs de servidor (A100, H100) ni para RTX 4090; las mediciones publicadas son en Apple M4 Max con backend Metal GPU.
- Cabe en GPU de consumo: sí, por tamaño (menos de 1 GB de pesos en int8), aunque no se han publicado mediciones en GPUs NVIDIA.
- Opciones de despliegue: LiteRT-LM CLI en macOS, Linux y Windows (`pip install litert-lm`); swift-litert-lm en iOS con Metal GPU o CPU; Google AI Edge Gallery en Android (formato compatible, no probado por el autor).
- Latencia y throughput: 142,7 tok/s de decodificación y 469,2 tok/s de prefill en GPU de M4 Max; 33,3 tok/s de decodificación y 95,2 tok/s de prefill en CPU; primer turno de 2,2 s en GPU y 11,4 s en CPU.
- Advertencia de descarga: el CLI puede conservar un fichero incompleto en `~/.litert-lm/cache/huggingface/mlboydaisuke/Qwen3-0.6B-Code-Expert-LiteRT/` y reutilizarlo sin comprobar el tamaño; si aparece un bus error (código 138 en Mac) o el error `too large for file size`, hay que borrar ese fichero y repetir la descarga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-0.6B-Code-Expert-LiteRT | 0,6 mil millones | 4096 tokens (KV) | `.litertlm` int8 | Apache-2.0 | Ajuste fino sobre OpenCodeReasoning, orientado a on-device |
| suayptalha/Qwen3-0.6B-Code-Expert | 0,6 mil millones | no disponible | safetensors (Hugging Face) | no disponible | Modelo base del anterior, sin conversión a LiteRT |
| Qwen/Qwen3-0.6B | 0,6 mil millones | no disponible | safetensors | no disponible | Modelo original sin ajuste fino en código |
| Google AI Edge Gallery (modelos on-device) | variable | variable | `.litertlm` | variable | Runtime compatible; el autor no ha probado este bundle en Android |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Un solo mensaje por conversación en LiteRT-LM: según las mediciones del autor en los binarios Swift v0.15.0, litert-lm 0.17.1 y 0.18.0, el segundo mensaje de una misma conversación falla con `INTERNAL: The new rendered template string does not start with the previous rendered template string`. La causa es la plantilla de chat, no los pesos: el runtime vuelve a renderizar la conversación y exige que el nuevo render extienda el anterior, algo que esta plantilla no cumple. En la ejecución de regresión con litert-lm 0.18.0 (Mac, CPU, API de Python) falló en 6 de 6 conversaciones.
- Decodificación voraz en modo de pensamiento: con `--thinking` activado y `--temperature 0 --top-k 1`, el prompt "17 + 25" entró en bucle dentro del canal de pensamiento durante 128 s sin responder. La model card de Qwen3 desaconseja la decodificación voraz en modo de pensamiento; con el muestreador por defecto y pensamiento activado, el modelo respondió correctamente.
- Idioma: solo inglés; no hay soporte declarado de castellano ni de otros idiomas.
- Contexto limitado a 4096 tokens de caché KV, insuficiente para ficheros de código grandes o conversaciones largas.
- Riesgo de alucinación: en la verificación del conversor falló una pregunta trivial de conocimiento general, lo que indica que no debe usarse como fuente de verdad sin validación.
- Sesgos: no se han publicado análisis de sesgos en la información disponible.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y del dataset de entrenamiento.
- No es un modelo multimodal: no tiene torre de visión ni de audio.
- El soporte en Android no está probado por el autor; solo se indica que el formato es el que importa Google AI Edge Gallery.
- El CLI de LiteRT-LM puede reutilizar descargas incompletas sin comprobar el tamaño, lo que provoca fallos confusos.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/Qwen3-0.6B-Code-Expert-LiteRT
- Modelo base: https://huggingface.co/suayptalha/Qwen3-0.6B-Code-Expert
- Modelo original: https://huggingface.co/Qwen/Qwen3-0.6B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Receta de conversión a iPhone: https://github.com/john-rocky/swift-litert-lm/blob/main/docs/recipe-hf-finetune-to-iphone.md
- swift-litert-lm: https://github.com/john-rocky/swift-litert-lm
- Conversor hf-to-litertlm: https://github.com/john-rocky/hf-to-litertlm
- Dataset OpenCodeReasoning: `nvidia/OpenCodeReasoning` (referenciado en la model card)
