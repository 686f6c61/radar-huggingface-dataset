# cyttic/trocr-bigram5-BY

## Resumen

trocr-bigram5-BY es un modelo de reconocimiento óptico de caracteres (OCR) basado en la arquitectura TrOCR (Transformer encoder-decoder para imagen a texto), desarrollado por el grupo cyttic. Se trata de un ajuste fino (fine-tuning) del modelo cyttic/exp2-frozen-benyehuda-cont, que a su vez parece derivar de un TrOCR preentrenado adaptado a escritura hebrea (por la referencia "benyehuda" en el nombre del modelo base). El modelo resuelve la tarea de transcripción automática de texto presente en imágenes a texto digital, con un pipeline de image-text-to-text.

El modelo cuenta con aproximadamente 299,5 millones de parámetros y se distribuye en formato safetensors bajo licencia MIT, lo que permite uso comercial sin restricciones significativas. Su relevancia radica en que ofrece métricas de evaluación publicadas por el autor: un CER (Character Error Rate) de 0,0292 y un WER (Word Error Rate) de 0,0838 sobre el conjunto de evaluación, lo que indica una precisión alta para la tarea de transcripción.

No obstante, la información pública es escasa: la model card está generada automáticamente por el Trainer de Hugging Face y no detalla el dataset de entrenamiento, los idiomas soportados ni los casos de uso previstos. El modelo tiene un número muy bajo de descargas (15) y ningún "like", lo que sugiere que es un experimento de investigación más que un modelo listo para producción a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (TrOCR, basado en transformer) |
| Parametros totales | 299.495.168 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | No disponible (el nombre del modelo base sugiere hebreo, sin confirmar) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repo | 6,0 GB |
| Modelo base | cyttic/exp2-frozen-benyehuda-cont |
| Libreria | transformers |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TrOCR, un esquema encoder-decoder en el que un encoder visual (habitualmente un ViT o DeiT) procesa la imagen del texto y un decoder basado en transformer genera la secuencia de caracteres o tokens correspondiente. El nombre "bigram5" sugiere alguna variante en la estrategia de decodificacion o en el modelado de bigramas, aunque la model card no lo documenta. El modelo base, exp2-frozen-benyehuda-cont, indica un entrenamiento previo con componentes congelados ("frozen") sobre un corpus relacionado con Ben-Yehuda, lo que apunta a texto en hebreo.

El ajuste fino se realizó durante 3 épocas con un total de 46.500 pasos, learning rate de 2e-5, batch size efectivo de 16 (batch de 8 con 2 pasos de acumulación de gradiente), optimizador AdamW fused, scheduler lineal con 4.650 pasos de warmup y semilla 42. Se usaron Transformers 5.15.0, PyTorch 2.11.0+cu128, Datasets 5.0.1 y Tokenizers 0.22.2. No se especifica el número de tokens de entrenamiento ni la composición del dataset, que la model card describe como "unknown dataset". No se documenta el uso de RLHF, DPO ni técnicas de alineación.

## Capacidades

- Reconocimiento óptico de caracteres (OCR): transcripción de texto presente en imágenes a texto digital, tarea principal del modelo.
- Generación de texto condicionada a imagen (image-text-to-text) mediante pipeline de transformers.
- Modelado encoder-decoder: adecuado para tareas seq2seq donde la entrada es una imagen y la salida una secuencia de texto.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el modelo base sugiere hebreo, pero no está confirmado.
- No se documentan capacidades especiales como modo thinking, visión general, audio o decodificación especulativa.

## Casos de uso

- Digitalización de documentos escaneados: el modelo puede transcribir imágenes de páginas escaneadas a texto editable, aprovechando su bajo CER (0,0292) para reducir la necesidad de corrección manual en archivos históricos o administrativos.
- Extracción de texto en aplicaciones de accesibilidad: convertir imágenes de texto en voz o texto legible para personas con discapacidad visual, integrando el modelo en pipelines de OCR en dispositivos o servidores.
- Procesamiento de formularios y facturas: transcripción de campos de texto en documentos estructurados, útil en automatización de back-office donde la precisión a nivel de carácter es crítica.
- Archivística y preservación digital: conversión de manuscritos o impresos antiguos a texto indexable, especialmente si el corpus está en hebreo, dado el linaje del modelo base.
- Automatización de entrada de datos: sustitución de la introducción manual de texto desde capturas o fotos en flujos de trabajo internos, con integración vía transformers en Python.
- Investigación en OCR: modelo de referencia para experimentos académicos sobre reconocimiento de escritura, gracias a su licencia MIT y a las métricas de entrenamiento publicadas.
- Preprocesamiento en pipelines de NLP: generar texto a partir de imágenes para alimentar etapas posteriores de análisis (búsqueda, clasificación, traducción) en sistemas documentales.

## Benchmarks y rendimiento

Los resultados declarados por el autor en el conjunto de evaluación son los siguientes. No se han publicado resultados comparativos con otros modelos en la información disponible.

| Metrica | Valor |
|---|---|
| Loss (evaluacion) | 0,5955 |
| CER | 0,0292 |
| WER | 0,0838 |

Evolución durante el entrenamiento (selección de hitos):

| Epoca | Paso | Validation Loss | CER | WER |
|---|---|---|---|---|
| 0,1290 | 2000 | 1,7102 | 0,1973 | 0,3994 |
| 1,0323 | 16000 | 0,8747 | 0,0541 | 0,1501 |
| 2,0645 | 32000 | 0,6620 | 0,0346 | 0,0994 |
| 3,0 | 46500 | 0,5955 | 0,0292 | 0,0838 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no aplican a un modelo de OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: con 299,5 M de parámetros, en fp32 se requieren aproximadamente 1,2 GB solo para pesos; en fp16 unos 0,6 GB; en int8 unos 0,3 GB. El repo ocupa 6,0 GB, probablemente por incluir múltiples checkpoints o estados del optimizador.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente para inferencia en fp16. Una RTX 3060, RTX 4060 o superior funciona sin problemas; A100/H100 no son necesarias pero aceleran el procesamiento por lotes.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (GTX 1650 4 GB en adelante) e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: transformers (pipeline image-to-text), TGI (Text Generation Inference) si se adapta el pipeline, ONNX Runtime para optimización, y servidores propios con FastAPI. No se documenta soporte nativo en llama.cpp u Ollama, al no ser un modelo de lenguaje generativo estándar.
- Latencia y throughput: no disponibles. Al ser un modelo de 300 M de parámetros, se espera latencia de decenas de milisegundos por imagen en GPU moderna, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER/WER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| trocr-bigram5-BY | 299,5 M | No disponible | CER 0,0292 / WER 0,0838 | MIT | Hugging Face |
| TrOCR base (microsoft/trocr-base) | ~334 M | No disponible | No disponible en esta ficha | MIT | Hugging Face |
| TrOCR large (microsoft/trocr-large) | ~558 M | No disponible | No disponible en esta ficha | MIT | Hugging Face |
| Tesseract (OCR clasico) | No aplica (motor) | No aplica | No disponible | Apache 2.0 | Repositorio público |

La comparación con TrOCR base y large es pertinente por compartir arquitectura, pero no se dispone de métricas comparables en la información proporcionada. Tesseract se incluye como referencia de OCR clásico, sin datos de rendimiento equiparables en esta ficha.

## Limitaciones y advertencias

- La model card está generada automáticamente y no documenta el dataset de entrenamiento, los idiomas ni los usos previstos; la información es insuficiente para garantizar generalización.
- El nombre del modelo base sugiere un sesgo hacia hebreo; el rendimiento en otros alfabetos o idiomas no está verificado y podría ser deficiente.
- Riesgo de alucinación: como modelo generativo seq2seq, puede producir texto plausible pero incorrecto en imágenes de baja calidad, borrosas o con ruido.
- No se documentan sesgos conocidos, pero al desconocerse la composición del dataset no se puede descartar sesgo hacia ciertos tipos de escritura o fuentes tipográficas.
- Licencia MIT: permite uso comercial, modificación y redistribución, con la obligación de incluir el aviso de copyright; no hay restricciones adicionales documentadas.
- El número de descargas (15) y la ausencia de "likes" indican que el modelo no ha sido validado por la comunidad; se recomienda evaluarlo en el dominio concreto antes de usarlo en producción.
- No se documenta la longitud máxima de secuencia de salida, lo que limita el uso en documentos con mucho texto por imagen.
- El tamaño del repo (6,0 GB) para 300 M de parámetros sugiere checkpoints redundantes; conviene verificar qué archivos son necesarios para la inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/trocr-bigram5-BY
- Modelo base: https://huggingface.co/cyttic/exp2-frozen-benyehuda-cont
- Repositorio de Transformers: https://github.com/huggingface/transformers
- Paper de TrOCR (Li et al., 2021): https://arxiv.org/abs/2109.10282
- Documentación de TrOCR en Transformers: https://huggingface.co/docs/transformers/model_doc/trocr
