# layeser/flickr8k-captioning-resnet50-transformer

## Resumen

`flickr8k-captioning-resnet50-transformer` es un modelo de generación de descripciones de imágenes (image captioning) desarrollado por Sekou Kaba (usuario `layeser`) como proyecto educativo dentro de su portafolio "ML from scratch". El modelo combina un codificador visual congelado ResNet-50, preentrenado en ImageNet, con un decodificador Transformer de 3 capas entrenado desde cero sobre el conjunto de datos Flickr8k. Su propósito es demostrar la implementación completa de un pipeline de captioning sin recurrir a modelos preentrenados de lenguaje.

El modelo transforma cada imagen en una rejilla de 7×7 vectores de región (49 tokens visuales de 512 dimensiones) y genera la descripción token a token mediante atención cruzada sobre esas regiones. Utiliza un tokenizador BPE a nivel de byte de 2.048 tokens, también implementado desde cero. El decodificador cuenta con 15,8 millones de parámetros entrenables, mientras que el encoder permanece congelado.

Su relevancia es fundamentalmente didáctica y de investigación: ofrece una implementación transparente, con pesos en formato ONNX listos para ejecutarse en el navegador mediante ONNX Runtime Web, y resultados BLEU documentados frente a referencias humanas. No está pensado para uso comercial ni para producción a escala, dado que su licencia es exclusivamente de investigación y educación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN encoder (ResNet-50 congelado) + Transformer decoder de 3 capas con cross-attention |
| Parametros totales | 15,8 M entrenables en el decoder (el encoder ResNet-50 congelado no se cuenta como entrenable) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 49 tokens visuales de memoria (rejilla 7×7); secuencia de caption generada hasta 30 tokens en el ejemplo de decodificación |
| Tipos de cuantizacion | Pesos almacenados en float16, cómputo en float32 (ONNX); no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible (los captions de Flickr8k están en inglés, pero no se declara formalmente) |
| Licencia | Research-only (uso exclusivo de investigación y educativo) |
| Formato de pesos | ONNX (`encoder.onnx`, `decoder.onnx`), checkpoint PyTorch (`captioner.pt`), tokenizador JSON (`tokenizer.json`) |

## Arquitectura y entrenamiento

La arquitectura sigue el esquema clásico encoder-decoder para captioning. El encoder es un ResNet-50 con pesos de ImageNet (de torchvision) que permanece congelado: las características de región se calculan una sola vez y se proyectan a 512 dimensiones con información posicional, produciendo una memoria de 49 vectores (rejilla 7×7). El decoder es un Transformer de 512 dimensiones, 3 capas, 8 cabezas de atención y dropout de 0,3, que lee esas regiones mediante atención cruzada y genera el caption token a token.

El entrenamiento se realizó sobre el split oficial de Flickr8k: 6.000 imágenes de entrenamiento (cinco captions humanos cada una), 1.000 para selección de época y 1.000 para evaluación final. Se usó teacher forcing, optimizador AdamW con warm-up y decaimiento coseno, label smoothing de 0,1 y 20 épocas, conservando la época 8 por mejor BLEU-4 en validación. El tokenizador BPE a nivel de byte (2.048 tokens) se implementó también desde cero. Los archivos ONNX almacenan pesos en float16 y computan en float32; en una prueba con 200 imágenes, 196 captions con beam search coincidieron exactamente con los de PyTorch.

## Capacidades

- Generación de descripciones de imágenes en inglés a partir de una foto RGB redimensionada a 224×224.
- Codificación visual mediante regiones 7×7 con atención cruzada palabra por palabra (se incluye visualización de atención).
- Decodificación greedy y beam search (anchura 3) para mejorar la calidad del caption.
- Ejecución en navegador mediante ONNX Runtime Web, sin enviar la imagen a ningún servidor.
- Inferencia en Python con ONNX Runtime y checkpoint PyTorch alternativo.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión avanzada, audio ni capacidades multimodales más allá de imagen→texto.
- Capacidad multilingüe: no disponible (entrenado sobre captions en inglés de Flickr8k).

## Casos de uso

- Demostración educativa de un pipeline completo de captioning: sirve para enseñar cómo se combina un CNN congelado con un decoder Transformer y un tokenizador BPE implementado desde cero, con código y tests públicos.
- Prototipo de accesibilidad web: integrado vía ONNX Runtime Web, puede generar descripciones alternativas de imágenes subidas por el usuario directamente en el navegador, sin coste de servidor ni fuga de datos.
- Prueba de concepto de inferencia en el cliente: útil para validar arquitecturas ligeras de image-to-text que deban ejecutarse en dispositivos sin GPU dedicada.
- Investigación sobre atención visual: la salida de atención cruzada por paso permite estudiar qué regiones de la imagen influyen en cada palabra generada.
- Benchmark de referencia para tareas de captioning en Flickr8k: sus métricas BLEU documentadas (frente a baselines triviales y captions humanos) sirven como línea base reproducible.
- Docencia y evaluación de tokenizadores BPE: el `tokenizer.json` y el código asociado permiten experimentar con tokenización a nivel de byte en tareas de generación.
- No es adecuado para producción real de descripción de imágenes genéricas, dado su entrenamiento limitado a 6.000 fotos de personas y animales y su licencia research-only.

## Benchmarks y rendimiento

Resultados sobre las 1.000 fotos de test de Flickr8k (BLEU calculado con implementación propia verificada contra NLTK):

| Metodo | BLEU-1 | BLEU-2 | BLEU-3 | BLEU-4 |
|---|---|---|---|---|
| Mismo caption para todas las fotos | 31,1 | 12,7 | 5,0 | 2,4 |
| Copiar caption de la foto de entrenamiento más similar | 48,0 | 28,4 | 16,7 | 9,6 |
| Este modelo, decodificación greedy | 62,2 | 44,0 | 29,8 | 19,9 |
| Este modelo, beam search (3) | 65,5 | 47,5 | 33,4 | 23,1 |
| Caption humano frente a los otros 4 | 63,7 | 44,7 | 30,6 | 21,0 |
| Este modelo, beam 3, frente a las mismas 4 referencias | 60,7 | 42,3 | 28,7 | 19,2 |

Frente a las mismas cuatro referencias que un caption humano, el modelo obtiene 19,2 BLEU-4 frente a 21,0 de una persona.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el decoder tiene 15,8 M parámetros y el encoder ResNet-50 es estándar. Cabe holgadamente en cualquier GPU consumer con 4 GB o menos.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU con ONNX Runtime. Cualquier GPU moderna (RTX 3060, RTX 4090, A100, H100) lo ejecuta sin problema, aunque el cuello de botella es el encoder visual.
- Cabe en GPU consumer: sí, en cualquier GPU consumer e incluso en CPU y en el navegador vía ONNX Runtime Web.
- Opciones de despliegue: ONNX Runtime (Python y Web), PyTorch con `captioner.pt`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles de forma numérica; el modelo card indica que 196 de 200 captions con beam search coinciden con PyTorch, pero no publica tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (layeser) | 15,8 M entrenables (decoder) + ResNet-50 congelado | 49 regiones visuales | CNN + Transformer decoder desde cero | Research-only | Hugging Face + ONNX Web |
| BLIP (Salesforce) | ~223 M (base) | Imagen completa + texto | Encoder-decoder multimodal preentrenado | BSD-3 (uso amplio) | Hugging Face |
| GIT (Microsoft) | ~177 M (base) | Imagen + texto | Transformer generativo image-to-text | MIT | Hugging Face |
| ViT-GPT2 image captioning | ~150 M | Parches ViT + GPT-2 | Vision encoder + decoder preentrenado | Apache-2.0 / MIT según variante | Hugging Face |

No se han publicado comparaciones directas con estos modelos en la información disponible; la comparativa se limita a parámetros, enfoque y licencia. Los modelos preentrenados citados ofrecen mayor calidad y licencias permisivas, mientras que este modelo destaca por su transparencia didáctica y ejecución en navegador.

## Limitaciones y advertencias

- Entrenado solo con 6.000 fotos de personas y animales de Flickr8k: falla al contar ("dos perros" para uno solo) y describe elementos desconocidos con vocabulario aprendido.
- Puede generar descripciones fluidas pero sin sentido (alucinación).
- Las características de ImageNet describen objetos, no recuentos ni relaciones espaciales; BLEU favorece frases genéricas.
- Licencia research-only: no permite uso comercial. Las fotos de Flickr8k se distribuyen solo para investigación y el encoder usa pesos de ImageNet de torchvision.
- Idiomas: no disponible formalmente; los captions de entrenamiento están en inglés, por lo que la salida esperada es en inglés.
- Longitud de caption limitada (ejemplo con máximo 30 tokens) y contexto visual fijo de 49 regiones.
- Sin soporte de tool calling, agentes ni razonamiento multi-paso; no apto para pipelines de producción generales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: escasa validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/layeser/flickr8k-captioning-resnet50-transformer
- Demo en navegador (ML from scratch): https://layeser.github.io/en/projects/ml-from-scratch/
- Repositorio de código: https://github.com/Layeser/ai-portfolio/tree/main/ml-from-scratch
- Documentación del proyecto: https://github.com/Layeser/ai-portfolio/blob/main/ml-from-scratch/docs/image_captioning.md
- Página del autor: https://layeser.github.io
- Licencia Flickr8k (referencia): https://hockenmaier.cs.illinois.edu/8k-pictures.html
