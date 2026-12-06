# Lucasgitguy-co/Unlimited-Vector-ONNX

## Resumen

Unlimited-Vector-ONNX es la conversión a formato ONNX del modelo Unlimited-Vector, un sistema de vectorización de imágenes a SVG desarrollado por Lucasgitguy-co. El modelo original parte de los pesos de baidu/Unlimited-SVG (Baidu, licencia MIT), a los que añade una pequeña "chart head" para detectar y reconstruir gráficas de líneas y barras. Esta versión ONNX está pensada para ejecutarse íntegramente en el navegador mediante onnxruntime-web y WebGPU, sin enviar datos a ningún servidor.

El pipeline combina un encoder SAM-B + CLIP-L que procesa la imagen de entrada a 2048 × 2048 y produce 1057 embeddings visuales, y un decoder basado en la arquitectura DeepSeek-V2 (mixture-of-experts) que genera el SVG token a token de forma autorregresiva. La chart head añade un clasificador de layout y regresores de bordes de trazo para reconstruir gráficas cuando la imagen de entrada es cuadrada.

La relevancia de esta ficha radica en que es un ejemplo poco habitual de modelo multimodal de imagen a texto (en concreto, imagen a SVG editable) empaquetado para inferencia local en el navegador, con cuantización mixta (expertos en 4 bits, resto en 8 bits) y un tamaño total de repositorio de unos 3,4 GB. No se dispone de información sobre el número de parámetros totales ni sobre datos de entrenamiento en la documentación proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder SAM-B + CLIP-L + proyector; decoder transformer MoE tipo DeepSeek-V2 con caché key/value; chart head (clasificador de layout + regresores de bordes) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (decoder MoE con expertos enrutados en 4 bits) |
| Longitud de contexto | no disponible (el decoder usa caché key/value; posiciones derivadas de la longitud de caché) |
| Tipos de cuantización | fp16 (encoder), 4 bits (expertos enrutados del decoder), 8 bits (resto del decoder), int8 por fila con escala float32 (embeddings de token) |
| Idiomas soportados | no disponible (la salida es SVG, no texto natural) |
| Licencia | MIT |
| Formato de pesos | ONNX (encoder_fp16.onnx, decoder.onnx, chart_encoder.onnx, chart_offset.onnx) + binarios embed_int8.bin, embed_scales.bin, vocab.json, config.json |

## Arquitectura y entrenamiento

El modelo se compone de tres bloques. El encoder procesa la imagen a 2048 × 2048 (aplanada sobre blanco, con padding gris 127 y normalización x/127.5 − 1) y genera 1057 embeddings de 1280 dimensiones mediante SAM-B, CLIP-L y un proyector. El decoder es un transformer MoE con la arquitectura de DeepSeek-V2, con caché key/value y decodificación greedy; los expertos enrutados están cuantizados a 4 bits y el resto a 8 bits. La chart head incluye un encoder a 512 × 512 con un clasificador de layout de 9 clases y dos regresores de bordes de trazo (línea y barra).

Según la model card, Unlimited-Vector mantiene sin cambios el encoder y el decoder de Baidu Unlimited-SVG (revisión b639846) y solo añade la chart head. La conversión a ONNX del encoder y el decoder procede de languel/Unlimited-SVG-WebGPU (revisión 9382b31, MIT). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Conversión de imagen a SVG editable: genera código SVG a partir de una imagen de entrada.
- Reconstrucción de gráficas: detecta layouts de líneas y barras (clase 8 indica "no es gráfica") y corrige los bordes de trazo con chart_offset.onnx.
- Selección de SVG: compara el SVG generado por la chart head con el del decoder mediante IoU de píxeles entintados menos error RGB medio a 256 × 256, y sustituye el del decoder solo si la mejora supera 0,002.
- Inferencia local en navegador: ejecución completa en WebGPU sin envío de datos a servidor.
- Decodificación greedy con parada en el id 1 o en el primer cierre de etiqueta svg.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni multilingüismo de texto natural.

## Casos de uso

- Vectorización de logotipos en herramientas de diseño: el modelo convierte una imagen raster de un logotipo en SVG editable directamente en el navegador, lo que permite integrarlo en editores web sin subir el archivo a un servidor.
- Digitalización de gráficas en informes: para imágenes cuadradas con gráficas de líneas o barras, la chart head reconstruye el trazado y lo compara con la imagen original, lo que resulta útil para extraer gráficas de documentos escaneados.
- Edición de diagramas en aplicaciones web: el SVG generado se puede manipular con herramientas vectoriales estándar, lo que facilita flujos de trabajo de edición posteriores.
- Herramientas de accesibilidad: convertir imágenes en SVG con estructura explícita puede servir para generar representaciones escalables y editables de contenido visual.
- Procesamiento por lotes en el cliente: al ejecutarse en WebGPU, se pueden vectorizar imágenes en local sin coste de servidor, útil para aplicaciones de conversión masiva en el navegador.
- Integración en pipelines de CI/CD de diseño: la conversión ONNX permite automatizar la generación de SVG a partir de assets gráficos en flujos de build.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta comprobaciones de fidelidad de la conversión: chart_encoder.onnx coincide con PyTorch (fp32, CPU) en las mismas top-3 clases de layout en las 32 imágenes de confirmación, con una diferencia máxima de logits de 0,006; chart_offset.onnx presenta una diferencia máxima de 1,2e-6; y la prueba end-to-end en Chrome 156 con WebGPU sobre Apple M4 reproduce exactamente el SVG de PyTorch para chart-60000, con coordenadas del decoder desviadas unas pocas unidades por la cuantización a 4 bits de los expertos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa unos 3,4 GB en disco (encoder 829 MB, decoder 1,77 GB, embeddings 166 MB, chart encoder 805 MB).
- GPU recomendadas: no disponible; la model card cita una prueba en Apple M4 con WebGPU.
- Compatibilidad con GPU de consumo: no disponible; el diseño apunta a ejecución en navegador con WebGPU, lo que incluye GPU integradas y dedicadas compatibles.
- Opciones de despliegue: onnxruntime-web con WebGPU (navegador); también existen variantes GGUF y MLX en repositorios separados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Unlimited-Vector-ONNX | SAM-B + CLIP-L + decoder MoE DeepSeek-V2 + chart head | no disponible | MIT | ONNX | Hugging Face |
| baidu/Unlimited-SVG | SAM-B + CLIP-L + decoder MoE DeepSeek-V2 | no disponible | MIT | no disponible | Hugging Face |
| languel/Unlimited-SVG-WebGPU | Conversión WebGPU del anterior | no disponible | MIT | ONNX | Hugging Face |
| Unlimited-Vector (original) | Igual que ONNX, sin conversión | no disponible | MIT | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo.
- Riesgo de alucinación en la generación de SVG: el decoder genera tokens de forma autorregresiva y puede producir geometrías incorrectas o incompletas.
- La chart head solo se ejecuta para imágenes cuadradas; para imágenes no cuadradas no se aplica la corrección de gráficas.
- La cuantización a 4 bits de los expertos introduce desviaciones de coordenadas de unas pocas unidades respecto a PyTorch.
- No se dispone de información sobre idiomas soportados ni sobre rendimiento multilingüe.
- Licencia MIT: permite uso comercial, pero se debe conservar el aviso de copyright de Baidu y de los conversores.
- La fecha de creación del repositorio (2026-12-06) y el número de descargas (0) sugieren un modelo muy reciente y sin validación comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-ONNX
- Modelo original: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-GGUF
- Variante MLX: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-MLX
- Pesos base: https://huggingface.co/baidu/Unlimited-SVG
- Conversión WebGPU: https://huggingface.co/languel/Unlimited-SVG-WebGPU
- Repositorio convert: https://github.com/Gitguy268/convert
- onnxruntime-web: https://www.npmjs.com/package/onnxruntime-web
