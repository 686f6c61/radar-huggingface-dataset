# cyttic/trocr-noise-bigram2

## Resumen

trocr-noise-bigram2 es un modelo de reconocimiento óptico de caracteres (OCR) basado en la arquitectura TrOCR (vision-encoder-decoder) y publicado por el usuario cyttic en Hugging Face. Se trata de un fine-tuning de cyttic/exp2-frozen-benyehuda-cont, orientado a la transcripción de texto en imágenes, presumiblemente en hebreo por la referencia "benyehuda" del modelo base (el Proyecto Ben-Yehuda es un corpus de hebreo histórico). El modelo tiene 299.495.168 parámetros y se distribuye en formato safetensors bajo licencia MIT.

El modelo resuelve la tarea image-text-to-text, es decir, recibe una imagen con texto y devuelve la secuencia de caracteres transcrita. Su relevancia radica en que ofrece un CER de 0,0311 y un WER de 0,0865 en el conjunto de evaluación declarado por el autor, lo que indica una precisión alta para la tarea concreta de OCR sobre la que fue ajustado. El sufijo "noise-bigram2" sugiere entrenamiento con ruido y un esquema de decodificación o modelado de bigramas, aunque la model card no detalla estas decisiones.

La información pública es escasa: la model card está generada automáticamente por el Trainer de Hugging Face y deja como "More information needed" la descripción, los usos previstos y los datos de entrenamiento. Por tanto, esta ficha se limita a los datos verificables del repo, la model card y los hiperparámetros de entrenamiento declarados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (TrOCR, transformer encoder-decoder para OCR) |
| Parámetros totales | 299.495.168 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos safetensors en fp32/fp16; cuantización GGUF no publicada por el autor) |
| Idiomas soportados | No disponible (por el modelo base, probablemente hebreo; no confirmado) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es vision-encoder-decoder, la utilizada por la familia TrOCR: un encoder de visión (típicamente un ViT o DeiT) que procesa la imagen y un decoder de texto autorregresivo que genera la transcripción token a token. El modelo deriva de cyttic/exp2-frozen-benyehuda-cont, un checkpoint intermedio del mismo autor, y ha sido ajustado con la librería Transformers 5.9.0 sobre PyTorch 2.11.0+cu128.

Los hiperparámetros declarados en la model card son: learning rate 2e-05, batch size de entrenamiento 8 con acumulación de gradiente de 2 pasos (batch efectivo 16), optimizador AdamW fused con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal con warmup del 10 %, semilla 42 y 2 épocas completas, lo que equivale a 31.000 pasos de entrenamiento. El dataset de entrenamiento no se especifica ("unknown dataset"), aunque el nombre del modelo base sugiere datos de hebreo histórico con ruido añadido. No se documenta el uso de RLHF, DPO ni innovaciones de decodificación específicas más allá de la posible modelación de bigramas implícita en el nombre.

## Capacidades

- Reconocimiento óptico de caracteres (OCR): transcripción de texto contenido en imágenes a secuencia de caracteres.
- Procesamiento image-text-to-text mediante pipeline de Transformers.
- Entrenado específicamente para robustez frente a ruido (según el nombre del modelo), lo que sugiere tolerancia a imágenes degradadas o escaneos de baja calidad.
- Soporte de decodificación autorregresiva estándar del decoder de TrOCR.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta capacidad de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no confirmadas; el modelo base apunta a hebreo.
- No se documenta modo thinking, visión general (más allá de OCR) ni audio.

## Casos de uso

- Digitalización de archivos históricos en hebreo: el modelo puede transcribir páginas escaneadas de corpus históricos (el modelo base referencia el Proyecto Ben-Yehuda), aprovechando su entrenamiento con ruido para manejar degradaciones típicas de escaneos antiguos.
- Procesamiento de documentos administrativos escaneados: integración en pipelines de extracción de texto para formularios y actas, con un CER declarado de 3,11 % que reduce la necesidad de corrección manual.
- OCR en aplicaciones móviles de digitalización: al tener ~300 M de parámetros, es viable su despliegue en servidores modestos y su uso en servicios de captura de documentos desde dispositivos.
- Enriquecimiento de bases de datos documentales: conversión masiva de imágenes a texto indexable para motores de búsqueda internos o archivos digitales.
- Preprocesado para pipelines de NLP: generar transcripciones que alimenten modelos de lenguaje o sistemas de extracción de entidades en dominios con documentos escaneados.
- Investigación en OCR robusto: servir como checkpoint de referencia para estudiar el efecto del ruido en el entrenamiento y la decodificación por bigramas, dado que el autor publica la progresión completa de métricas por paso.
- Verificación de calidad en digitalización: usar el WER de 8,65 % como umbral para marcar páginas que requieran revisión humana en flujos de control de calidad.

## Benchmarks y rendimiento

El model-index oficial no contiene resultados (`results: []`). Los únicos datos disponibles son las métricas del conjunto de evaluación declaradas en la model card:

| Métrica | Valor final (época 2, paso 31.000) |
|---|---|
| Loss (validación) | 0,5353 |
| CER | 0,0311 |
| WER | 0,0865 |

Evolución declarada durante el entrenamiento (selección):

| Paso | Validation loss | CER | WER |
|---|---|---|---|
| 2.000 | 2,0749 | 0,1892 | 0,3917 |
| 10.000 | 0,9204 | 0,0661 | 0,1640 |
| 20.000 | 0,6258 | 0,0380 | 0,1035 |
| 30.000 | 0,5368 | 0,0309 | 0,0861 |
| 31.000 | 0,5353 | 0,0311 | 0,0865 |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no son benchmarks aplicables a un modelo de OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en fp32 (299 M parámetros × 4 bytes) y unos 0,6 GB en fp16; con overhead de activaciones y del encoder de visión, entre 1,5 y 3 GB en la práctica.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; una RTX 3060, RTX 4060 o superior es suficiente. Para procesamiento por lotes a gran escala, A100 o H100 no son necesarias pero aceleran el throughput.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (GTX 1650 4 GB en adelante) e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: Transformers con pipeline `image-text-to-text`, TorchServe o FastAPI para servicio HTTP. No se han publicado pesos GGUF, por lo que llama.cpp u Ollama no son opciones directas sin conversión previa.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/trocr-noise-bigram2 | 299,5 M | No disponible | OCR (image-text-to-text) | MIT | Hugging Face |
| microsoft/trocr-base-printed | ~334 M | No disponible | OCR impreso inglés | MIT | Hugging Face |
| microsoft/trocr-large-printed | ~558 M | No disponible | OCR impreso inglés | MIT | Hugging Face |

La comparación con los TrOCR de Microsoft es la más directa por arquitectura y tamaño. Sin embargo, no se dispone de métricas comparables publicadas para este checkpoint frente a ellos en la información proporcionada, y el dominio lingüístico (probablemente hebreo) difiere del inglés de los modelos de Microsoft, por lo que la comparación de rendimiento no es directa.

## Limitaciones y advertencias

- La model card está generada automáticamente y no documenta el dataset de entrenamiento, los usos previstos ni las limitaciones; cualquier uso en producción requiere validación propia.
- El idioma y el dominio exactos no están confirmados; el nombre del modelo base sugiere hebreo, pero no se especifica en la información disponible.
- Riesgo de alucinación: como todo decoder autorregresivo, puede generar caracteres o palabras no presentes en la imagen, especialmente con entradas fuera de distribución.
- El CER de 3,11 % y el WER de 8,65 % son métricas de un conjunto de evaluación no descrito; no hay garantía de que se mantengan en otros dominios, tipografías o calidades de imagen.
- No hay información sobre sesgos; en OCR los sesgos suelen manifestarse como peor rendimiento en tipografías, idiomas o calidades no representadas en el entrenamiento.
- Licencia MIT: permite uso comercial y modificación, pero el autor no ofrece garantías; conviene conservar el aviso de copyright.
- Solo 24 descargas y 0 likes en el momento de la consulta: modelo de nicho, sin comunidad que valide su comportamiento.
- No se han publicado pesos cuantizados ni artefactos de despliegue optimizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/trocr-noise-bigram2
- Modelo base: https://huggingface.co/cyttic/exp2-frozen-benyehuda-cont
- Repositorio del Proyecto Ben-Yehuda (referencia del modelo base): https://github.com/projectbenyehuda
- Documentación de TrOCR en Transformers: https://huggingface.co/docs/transformers/model_doc/trocr
