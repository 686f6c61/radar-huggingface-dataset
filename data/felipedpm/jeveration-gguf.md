# felipedpm/Jeveration-GGUF

## Resumen

Jeveration-GGUF es la conversión al formato GGUF del modelo de generación de imágenes Jeveration, desarrollado originalmente por Yuhe Liu, Qi Li, Shihua Zhang y Xinchao Wang. Esta versión, publicada por el usuario felipedpm, permite ejecutar el modelo en CPU mediante la librería ggml, incluyendo dispositivos Android, a través de la aplicación Edge Jevification. No se ha entrenado ni ajustado nada: es una conversión de formato de los pesos originales.

El modelo sigue un enfoque de "system one": genera una imagen completa de 512 × 512 píxeles en un único forward pass, sin proceso iterativo de difusión. Para ello combina un backbone congelado Qwen3.5-4B con un adaptador LoRA de rango 256, que lee el prompt y 128 tokens de decisión; una cabeza de predicción selecciona 128 códigos TA-TiTok y un decodificador ViT reconstruye la imagen final.

La relevancia de esta ficha radica en que demuestra una vía práctica para llevar modelos generativos de imagen a hardware de gama baja mediante cuantización GGUF y decodificación en un solo paso, un contraste notable frente a los pipelines de difusión tradicionales que requieren múltiples iteraciones y mayor cómputo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone transformer (Qwen3.5-4B congelado) + LoRA rango 256 + cabeza de decisión + decodificador ViT TA-TiTok |
| Parametros totales | 923.063.124 (según safetensors del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (LoRA y matrices grandes de jev-heads), F16 y F32 (resto de tensores) |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (jev-heads.gguf, jev-lora.gguf, jev-source.gguf); backbone en GGUF aparte (Qwen3.5-4B-Q4_K_M.gguf) |

## Arquitectura y entrenamiento

Jeveration emplea un backbone Qwen3.5-4B congelado al que se le aplica un adaptador LoRA de rango 256. El proceso de generación es de un solo paso: el modelo lee el prompt junto con 128 tokens de decisión, una cabeza de predicción de 8 bloques selecciona 128 códigos del códec TA-TiTok y un decodificador ViT traduce esos códigos a una imagen de 512 × 512. Adicionalmente, una torre de texto CLIP ViT-L/14-336 procesa la entrada textual.

El modelo original fue entrenado por los autores de Jeveration (paper arXiv:2611.24738). Esta conversión GGUF no implicó entrenamiento, fine-tuning ni merging: únicamente se renombraron tensores y se almacenaron en GGUF, cuantizando a Q8_0 el LoRA y el 91 % de los bytes de jev-heads.gguf, mientras que el resto de tensores permanecen en F16 o F32. La rama de código fuente (jev-source.gguf) se extrajo de source_decoder512.pt para habilitar ediciones fotográficas.

## Capacidades

- Generación de imágenes texto-a-imagen en un único forward pass (512 × 512).
- Edición de imágenes (image-to-image) mediante la rama de código fuente y la torre de visión Qwen3.5-4B.
- Inferencia en CPU, incluidos dispositivos Android, gracias al formato GGUF y la librería ggml.
- Procesamiento de prompts en inglés (único idioma declarado).
- Reproducibilidad mediante semilla (parámetro --seed en jev_cli).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo generativo de imagen, no un LLM conversacional.
- No dispone de modo thinking, audio ni otras capacidades multimodales más allá de la edición de imagen.

## Casos de uso

- Generación de ilustraciones en dispositivos móviles: la app Edge Jevification descarga los GGUF y ejecuta el pipeline completo en un teléfono Android, permitiendo crear imágenes a partir de descripciones textuales sin conexión a servidores.
- Prototipado rápido de conceptos visuales: un desarrollador puede lanzar jev_cli en un PC con CPU para generar bocetos de 512 × 512 en un solo paso, útil para iterar sobre ideas de diseño antes de pasar a un pipeline de mayor calidad.
- Edición fotográfica ligera: usando jev-source.gguf junto con la torre de visión de Qwen3.5-4B, se pueden aplicar modificaciones guiadas por texto sobre fotografías existentes en entornos con recursos limitados.
- Educación e investigación sobre modelos "system one": sirve como banco de pruebas para estudiar generación de imagen en un solo paso frente a difusión iterativa, con pesos abiertos y licencia permisiva.
- Integración en aplicaciones de escritorio offline: al ser GGUF y ejecutarse sobre ggml, puede embeberse en herramientas de escritorio que requieran generación de imagen sin dependencia de GPU ni servicios en la nube.
- Experimentación con cuantización: investigadores pueden comparar la calidad de salida entre los tensores Q8_0 y los F16/F32 para evaluar el impacto de la cuantización en la fidelidad de la imagen generada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo ocupa 1,6 GB y el backbone Qwen3.5-4B-Q4_K_M.gguf se descarga aparte, por lo que el conjunto completo ronda varios GB en disco y RAM.
- GPU recomendadas: no disponible; el modelo está diseñado para ejecutarse en CPU mediante ggml.
- Cabe en GPU de consumo: no disponible; el enfoque principal es CPU y Android.
- Opciones de despliegue: ggml a través del motor Jeveration de Edge Jevification (native/lumenjev, C++), con jev_cli para PC o adb; el LoRA es un adaptador estándar de llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (generación de imagen en un solo paso con backend GGUF/CPU).

## Limitaciones y advertencias

- Solo soporta inglés; los prompts en otros idiomas pueden degradar la calidad de salida.
- Resolución fija de 512 × 512; no se documenta soporte para otras resoluciones.
- Riesgo de alucinación visual: al generar en un solo paso, puede producir imágenes incoherentes o con detalles incorrectos respecto al prompt.
- No incluye las cabezas de predicción densa de jeveration.pt (segmentación, profundidad, normales de superficie), por lo que esas capacidades no están disponibles en esta conversión.
- Requiere descargar el backbone Qwen3.5-4B por separado (unsloth/Qwen3.5-4B-GGUF para texto, ggml-org/Qwen3.5-4B-GGUF para edición de imagen), lo que añade dependencias externas.
- Los archivos jev-heads.gguf y jev-source.gguf usan un layout propio (arquitectura "jeveration") y solo funcionan con el motor Jeveration de Edge Jevification; no son compatibles con otros runners GGUF genéricos.
- Licencia Apache-2.0 permite uso comercial, pero esta conversión no está afiliada ni respaldada por los autores originales; conviene citar el trabajo original.
- No se documentan sesgos específicos del modelo en la información disponible.

## Enlaces

- Hugging Face (esta conversión): https://huggingface.co/felipedpm/Jeveration-GGUF
- Modelo base original: https://huggingface.co/linlinlinlinsdada/Jeveration
- Paper Jeveration: https://arxiv.org/abs/2611.24738
- Código Jeveration: https://github.com/Carol-lyh/Jeveration
- Página del proyecto: https://carol-lyh.github.io/Jeveration/
- App Edge Jevification: https://github.com/felipe-dpmedeiros/edge-jevification
- Backbone Qwen3.5-4B GGUF (unsloth): https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- Backbone Qwen3.5-4B GGUF (ggml-org, con visión): https://huggingface.co/ggml-org/Qwen3.5-4B-GGUF
- Modelo Qwen3.5-4B original: https://huggingface.co/Qwen/Qwen3.5-4B
- Codebook TA-TiTok: https://huggingface.co/turkeyju/tokenizer_tatitok_bl128_vq
- Paper TA-TiTok: https://arxiv.org/abs/2501.07730
- Repositorio 1d-tokenizer: https://github.com/bytedance/1d-tokenizer
- Torre CLIP ViT-L/14-336: https://huggingface.co/timm/vit_large_patch14_clip_336.openai
- Paper CLIP: https://arxiv.org/abs/2103.00020
