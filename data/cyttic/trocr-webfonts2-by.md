# cyttic/trocr-webfonts2-BY

## Resumen

trocr-webfonts2-BY es un modelo de reconocimiento óptico de caracteres (OCR) basado en la arquitectura TrOCR, un esquema vision-encoder-decoder de tipo transformer. Lo desarrolla el usuario cyttic y se distribuye en Hugging Face con licencia MIT. El modelo parte de un checkpoint previo del mismo autor (cyttic/exp2-frozen-benyehuda-cont) y se ha afinado para transcribir texto renderizado con fuentes web, presumiblemente en hebreo (el sufijo "BY" y la referencia a "benyehuda" apuntan a un corpus en esa lengua).

El problema que resuelve es la transcripción automática de imágenes de texto a secuencia de caracteres, con un rendimiento declarado de CER 0.0294 y WER 0.0836 sobre el conjunto de evaluación. Es relevante para proyectos de digitalización documental, extracción de texto en capturas y pipelines de OCR especializados donde los motores genéricos fallan por tipografías poco comunes.

Con 299.495.168 parámetros (aproximadamente 300 millones) y un repositorio de 3,6 GB, es un modelo de tamaño medio que puede ejecutarse en hardware modesto. La model card es escasa: el autor no documenta el dataset de entrenamiento ni los idiomas soportados, y no publica resultados de benchmarks en el model-index.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (TrOCR, transformer) |
| Parámetros totales | 299.495.168 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors, compatible con cuantización estándar de transformers) |
| Idiomas soportados | No disponible (indicios de hebreo por el nombre del checkpoint base) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el diseño TrOCR: un encoder de visión transformer que procesa la imagen de entrada y un decoder autorregresivo de tipo transformer que genera la secuencia de texto. El checkpoint base es cyttic/exp2-frozen-benyehuda-cont, lo que sugiere que el encoder o parte de la red se mantuvo congelada ("frozen") durante una fase previa y que el corpus de referencia está vinculado al Proyecto Ben-Yehuda, un repositorio de textos en hebreo.

El ajuste fino se realizó con los siguientes hiperparámetros: learning rate 2e-05, batch size de entrenamiento 8 con acumulación de gradientes de 2 (batch efectivo 16), optimizador AdamW fused con betas (0.9, 0.999) y epsilon 1e-08, scheduler lineal con 4.650 pasos de warmup y 3 épocas completas (46.500 pasos). La semilla fue 42. El entrenamiento se ejecutó con Transformers 5.15.0, PyTorch 2.11.0+cu128, Datasets 5.0.1 y Tokenizers 0.22.2. No se documenta el volumen de tokens, la composición del dataset ni si hubo RLHF o DPO; en un modelo OCR estos mecanismos no son habituales.

## Capacidades

- Reconocimiento óptico de caracteres: convierte imágenes de texto en secuencias de caracteres.
- Transcripción de texto renderizado con fuentes web, según indica el nombre del modelo.
- Manejo de tipografías variadas dentro del dominio de entrenamiento.
- Generación de texto condicionada a imagen (pipeline image-text-to-text).
- Compatible con la librería transformers y con endpoints de inferencia estándar.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documentan capacidades multimodales más allá de imagen a texto (sin audio ni vídeo).
- Capacidades multilingües: no disponibles; el nombre del checkpoint base apunta a hebreo.

## Casos de uso

- Digitalización de documentos con tipografías web: el modelo transcribe capturas o renderizados de páginas con fuentes no estándar, un escenario donde los OCR genéricos pierden precisión.
- Extracción de texto en aplicaciones de accesibilidad: convertir imágenes de interfaces o artículos en texto legible para lectores de pantalla, aprovechando su bajo coste computacional.
- Procesamiento por lotes de archivos de imagen en pipelines de datos: al ser un modelo de 300 M de parámetros, puede ejecutarse en GPU de consumo y procesar grandes volúmenes sin infraestructura dedicada.
- Verificación de calidad de renderizado de fuentes: comparar el texto generado por el modelo con el texto esperado para detectar fallos de tipografía o codificación en entornos de diseño.
- Indexación de capturas y archivos escaneados: alimentar motores de búsqueda internos con el texto extraído de imágenes almacenadas.
- Investigación en OCR sobre hebreo: servir como punto de partida o línea base para experimentos de reconocimiento de escritura en ese idioma, dado su origen en el corpus Ben-Yehuda.
- Preprocesado en sistemas de gestión documental: extraer texto de facturas, formularios o capturas antes de pasarlos a un modelo de lenguaje de mayor tamaño.

## Benchmarks y rendimiento

El model-index oficial no contiene resultados. Los únicos datos disponibles son las métricas de evaluación declaradas por el autor en la model card:

| Métrica | Valor |
|---|---|
| Loss (evaluación) | 0.5723 |
| CER | 0.0294 |
| WER | 0.0836 |

Evolución durante el entrenamiento (selección de hitos):

| Época | Paso | Validation loss | CER | WER |
|---|---|---|---|---|
| 0.129 | 2.000 | 1.4127 | 0.1299 | 0.3080 |
| 0.774 | 12.000 | 0.9154 | 0.0588 | 0.1587 |
| 1.548 | 24.000 | 0.7044 | 0.0372 | 0.1076 |
| 2.323 | 36.000 | 0.6047 | 0.0317 | 0.0905 |
| 3.000 | 46.500 | 0.5723 | 0.0294 | 0.0836 |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,2 GB solo para pesos, más memoria para activaciones y el encoder de visión; en la práctica, entre 2 y 4 GB.
- En fp16 o bf16: alrededor de 0,6 GB para pesos, con un total estimado de 1,5 a 2,5 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema.
- Cabe holgadamente en GPU de consumo, incluidas GTX 1650 o RTX 3050 portátiles.
- Opciones de despliegue: transformers con pipeline image-to-text, TGI, vLLM (soporte de encoder-decoder), ONNX Runtime y exportación a GGUF para llama.cpp si se convierte el modelo.
- Latencia y throughput: no disponibles; por el tamaño, se espera inferencia de decenas de milisegundos por imagen en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| trocr-webfonts2-BY | 299 M | No disponible | MIT | Hugging Face |
| TrOCR base (microsoft/trocr-base) | ~334 M | No disponible | MIT | Hugging Face |
| TrOCR large (microsoft/trocr-large) | ~558 M | No disponible | MIT | Hugging Face |
| Donut (naver-clova-ix/donut-base) | ~200 M | No disponible | MIT | Hugging Face |

La comparación de rendimiento con estas alternativas no está disponible, ya que el autor no publica evaluaciones cruzadas ni resultados en benchmarks estándar de OCR. La ventaja principal frente a TrOCR base es su especialización en fuentes web y su licencia MIT, idéntica a la de los modelos de Microsoft.

## Limitaciones y advertencias

- La model card está generada automáticamente y no documenta el dataset de entrenamiento, los idiomas ni los usos previstos; la evaluación es difícil de reproducir.
- El dominio parece limitado a texto renderizado con fuentes web y, probablemente, a hebreo; el rendimiento en otros idiomas o en escritura manuscrita no está verificado.
- Riesgo de alucinación en el decoder: puede generar caracteres plausibles que no aparecen en la imagen, especialmente en regiones borrosas o con poco contraste.
- No hay información sobre sesgos; al ser un modelo OCR, los sesgos se manifestarían en el reconocimiento desigual de ciertas tipografías o alfabetos.
- Aunque la licencia MIT permite uso comercial, la ausencia de documentación sobre el corpus de entrenamiento impide descartar problemas de derechos sobre los datos originales.
- El modelo tiene solo 14 descargas y ningún "like", por lo que no cuenta con validación de la comunidad.
- No se recomienda su uso en producción sin una evaluación propia sobre el dominio objetivo y sin un mecanismo de verificación posterior del texto extraído.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/trocr-webfonts2-BY
- Checkpoint base: https://huggingface.co/cyttic/exp2-frozen-benyehuda-cont
- Repositorio TrOCR (Microsoft): https://github.com/microsoft/unilm/tree/master/trocr
- Paper TrOCR: https://arxiv.org/abs/2109.10282
- Proyecto Ben-Yehuda (corpus de hebreo): https://benyehuda.org/
