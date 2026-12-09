# litert-community/LFM3-VL-2B-LiteRT

## Resumen

LFM3-VL-2B-LiteRT es la conversión al runtime LiteRT-LM del modelo vision-lenguaje LFM3-VL-2B de Liquid AI, realizada por la comunidad litert-community. El modelo original es un VLM compacto de 1,92B parámetros diseñado específicamente para comprensión visual en dispositivo (on-device), con un decodificador de lenguaje LFM3 de 1,73B parámetros, un codificador visual de 164M y un proyector de 25M. Esta conversión empaqueta los pesos en formato `.litertlm` (TFLite) para ejecución en GPUs móviles y de escritorio mediante LiteRT-LM 0.18.1.

El interés de esta ficha reside en que demuestra la viabilidad de ejecutar un VLM multimodal completo en hardware de consumo: en una GPU de Galaxy S26 el archivo int4 decodifica 37,88 tokens/s tras un prefill de 1.024 tokens, frente a 14,96 tokens/s del archivo fp16. El modelo acepta texto e imágenes (el vídeo no está incluido en esta conversión), y por defecto razona en un bloque de etiquetas think antes de responder.

La arquitectura combina convoluciones cortas con puerta (gated short convolutions), atención de ventana deslizante y atención global, lo que lo aleja del transformer denso convencional y reduce el coste computacional en secuencias largas. La licencia es LFM1.0 (marcada como "other"), lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 24 capas de texto (13 gated short convolutions, 5 sliding-window attention, 6 global attention) + codificador visual de 14 capas (8 gated depthwise 2D convolutions, 6 bidirectional attention) + proyector |
| Parametros totales | 1,92B (1,73B LM + 164M vision encoder + 25M projector) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (`LFM3-VL-2B_int4.litertlm`, `LFM3-VL-2B_f16.litertlm`) o 4.096 tokens (`LFM3-VL-2B_int4_ctx4096.litertlm`) |
| Tipos de cuantizacion | int4 (bloques de 32, proyección de salida int8, embedding int8 en tabla), fp16 (decodificador fp16, embedding int8) |
| Idiomas soportados | Inglés (en) |
| Licencia | LFM1.0 (license_name: lfm1.0, marcada como "other") |
| Formato de pesos | `.litertlm` (TFLite / LiteRT-LM) |
| Resolucion de imagen | 512 × 512, una imagen = 256 tokens |
| Tamano de los archivos | int4: 2,07 GB; int4_ctx4096: 2,07 GB; f16: 4,44 GB |
| Libreria | litert-lm 0.18.1 |
| Modelo base | LiquidAI/LFM3-VL-2B |

## Arquitectura y entrenamiento

El decodificador de texto LFM3 emplea una arquitectura híbrida de 24 capas que alterna 13 convoluciones cortas con puerta, 5 capas de atención de ventana deslizante y 6 capas de atención global. Este diseño reduce el coste cuadrático de la atención en contextos largos manteniendo capacidad de modelado global. El codificador visual tiene 14 capas con 8 convoluciones depthwise 2D con puerta y 6 capas de atención bidireccional, y proyecta las representaciones visuales al espacio del lenguaje mediante un proyector de 25M de parámetros. Cada imagen de 512 × 512 se tokeniza en 256 tokens visuales.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo base soporta razonamiento en modo thinking (bloque de etiquetas think) que puede activarse o desactivarse. La conversión a LiteRT-LM se realizó con litert-torch 0.10.0 (codificador visual) y la commit f61d0b7 de su rama main (decodificador de texto), junto con litert-lm-builder 0.18.1. En los archivos int4, el decodificador usa pesos int4 en bloques de 32 con proyección de salida int8, la tabla de embeddings es int8, el codificador visual mantiene pesos fp32 y el adaptador fp16.

## Capacidades

- Comprensión de imágenes y texto (image-text-to-text): responde preguntas sobre el contenido de fotografías, incluyendo lectura de texto en carteles y señales.
- Razonamiento multimodal con modo thinking activable o desactivable (etiquetas think).
- Generación de texto descriptivo y respuestas a preguntas visuales.
- Soporte de contexto de 2.048 o 4.096 tokens según el archivo elegido, suficiente para una imagen (256 tokens) más un razonamiento y respuesta extensos.
- Capacidad de localización espacial aproximada: el archivo ctx4096 respondió correctamente 21 de 30 solicitudes de colocación de objetos en una foto con thinking activado.
- No incluye procesamiento de vídeo en esta conversión.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- Idiomas: únicamente inglés.

## Casos de uso

- Asistencia visual en movilidad: aplicación Android que responde preguntas sobre fotos tomadas por el usuario (lectura de carteles, identificación de objetos) ejecutando el archivo int4 en la GPU del dispositivo con 37,88 tokens/s, sin conexión a red.
- Accesibilidad para personas con discapacidad visual: descripción de escenas y lectura de texto en imágenes en tiempo real desde la cámara, aprovechando el bajo consumo del modelo de 2,07 GB y su idoneidad para GPUs móviles como la del Pixel 8a.
- Verificación documental en campo: inspección de formularios, etiquetas o paneles fotografiados, usando el contexto de 4.096 tokens cuando se requiere razonamiento extendido antes de emitir la respuesta.
- Automatización de inventario visual: clasificación y descripción de productos a partir de fotografías en un pipeline local, sin enviar imágenes a servidores externos, lo que reduce riesgos de privacidad.
- Prototipado de agentes visuales en edge: integración en flujos multi-paso donde el modelo analiza una imagen, razona en el bloque think y produce una acción o respuesta estructurada, ejecutándose en Mac o en dispositivos móviles de gama alta.
- Educación interactiva: tutor que responde preguntas sobre diagramas o figuras enviadas por el estudiante, con thinking desactivado para respuestas rápidas o activado para explicaciones razonadas.
- Evaluación de modelos en investigación: banco de pruebas para estudiar el comportamiento de VLMs cuantizados en hardware de consumo, comparando precisión y velocidad entre las variantes int4 y fp16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card proporciona métricas de rendimiento en dispositivo:

| Metrica | Valor | Condiciones |
|---|---|---|
| Decodificacion int4 | 37,88 tokens/s | Galaxy S26 GPU, tras prefill de 1.024 tokens (2026-10-31) |
| Decodificacion fp16 | 14,96 tokens/s | Galaxy S26 GPU, mismas condiciones |
| Decodificacion int4_ctx4096 | 34,35 tokens/s | Galaxy S26 GPU, tras prefill de 1.024 tokens (2026-11-01) |
| Decodificacion int4 (2.048 ctx) | 37,65 tokens/s | Galaxy S26 GPU, misma serie (2026-11-01) |
| Precision en preguntas con respuesta unica | 7/7 (Galaxy S26), 7/7 (Pixel 8a), 18/18 (Mac) | Thinking on y off |
| Colocacion de objetos (ctx4096) | 21/30 correctas, 0 sin respuesta | Mac GPU, thinking on (2026-11-01) |
| Colocacion de objetos (2.048 ctx) | 17/30 correctas, 7 sin respuesta por agotar contexto | Mac GPU, thinking on (2026-11-01) |
| Memoria en Pixel 8a | int4 queda >1,4 GB por debajo del limite; fp16 en el limite | Prueba de rendimiento |

## Requisitos de hardware

- VRAM/RAM: el archivo int4 ocupa 2,07 GB en disco; el fp16, 4,44 GB. En el Pixel 8a, el int4 se mantiene más de 1,4 GB por debajo del límite de memoria de la prueba, mientras que el fp16 queda justo en el límite.
- GPU recomendadas: GPU de Galaxy S26 (referencia principal de las pruebas), GPU del Pixel 8a, GPU de Mac. No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en GPUs móviles de gama alta (Galaxy S26, Pixel 8a) y en Mac; el int4 es la opción recomendada por velocidad y huella de memoria.
- Opciones de despliegue: LiteRT-LM 0.18.1 mediante la herramienta de línea de comandos `litert-lm` (invocable con `uvx --from litert-lm==0.18.1`), con backend GPU para texto y visión (`--backend gpu --vision-backend gpu`). El modelo base dispone además de checkpoints GGUF, MLX y ONNX en repositorios separados de Liquid AI.
- Latencia y throughput: 37,88 tokens/s (int4, Galaxy S26 GPU) frente a 14,96 tokens/s (fp16); el ctx4096 decodifica un 9 % más lento en Galaxy S26 y un 11 % más lento en Mac GPU que el int4 de 2.048 tokens. En Mac CPU, el int4 decodifica más rápido que el fp16 pero hace prefill de un prompt de texto de 1.024 tokens más lentamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| LFM3-VL-2B-LiteRT (esta ficha) | 1,92B | 2.048 / 4.096 | `.litertlm` (LiteRT-LM) | LFM1.0 | Optimizado para GPU móvil; 37,88 tok/s en Galaxy S26 |
| LFM3-VL-2B (base, LiquidAI) | 1,92B | No disponible | Safetensors y variantes GGUF, MLX, ONNX | LFM1.0 | Modelo original; referencia de precisión |
| LFM3-VL-2B-GGUF | 1,92B | No disponible | GGUF (llama.cpp) | LFM1.0 | Alternativa para CPU y GPUs de escritorio |
| LFM3-VL-2B-MLX-4bit | 1,92B | No disponible | MLX 4-bit | LFM1.0 | Optimizado para Apple Silicon |
| LFM3-VL-2B-ONNX | 1,92B | No disponible | ONNX | LFM1.0 | Para despliegue con runtime ONNX |

No se dispone de datos de benchmarks comparativos con otros VLMs de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta inglés; no hay capacidades multilingües documentadas.
- No procesa vídeo en esta conversión, pese a que el modelo base lo soporta.
- LiteRT-LM 0.18.1 deforma toda imagen a 512 × 512 sin mantener la relación de aspecto ni la orientación EXIF; es necesario preprocesar las imágenes (enderezar y redimensionar) antes de la inferencia.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan evaluaciones de fidelidad factual más allá de las pruebas cualitativas de la model card.
- Con thinking activado y contexto de 2.048 tokens, el razonamiento puede agotar la ventana antes de emitir respuesta (ocurrió en 7 de 30 solicitudes de colocación de objetos); se recomienda el archivo ctx4096 en esos casos.
- La licencia LFM1.0 está marcada como "other" y condiciona el uso comercial; es necesario revisar el archivo LICENSE del repositorio antes de desplegar en producción.
- El archivo fp16 puede superar los límites de memoria en dispositivos móviles de gama media como el Pixel 8a; el int4 es la opción segura.
- No se documenta soporte de tool calling ni function calling, lo que limita su uso en pipelines de agentes que dependan de llamadas a herramientas.
- El repositorio tiene 25,7 GB de tamaño total, aunque los archivos individuales son de 2,07 GB (int4) y 4,44 GB (fp16).
- No se han publicado detalles sobre sesgos del modelo base ni sobre la composición del dataset de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/LFM3-VL-2B-LiteRT
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Checkpoint GGUF: https://huggingface.co/LiquidAI/LFM3-VL-2B-GGUF
- Checkpoint MLX 4-bit: https://huggingface.co/LiquidAI/LFM3-VL-2B-MLX-4bit
- Checkpoint ONNX: https://huggingface.co/LiquidAI/LFM3-VL-2B-ONNX
- Licencia: https://huggingface.co/litert-community/LFM3-VL-2B-LiteRT/blob/main/LICENSE
