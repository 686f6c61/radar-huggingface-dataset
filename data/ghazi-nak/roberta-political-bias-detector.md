# Ghazi-nak/roberta-political-bias-detector

## Resumen

RoBERTa Political Bias Detector es un modelo de clasificacion de texto en ingles desarrollado por Ghazi-nak como proyecto academico de tres estudiantes del programa Business Informatics de la HTW Berlin (2025). Se trata de un fine-tuning de `FacebookAI/roberta-base` (125 millones de parametros) sobre el dataset Hyperpartisan News Detection, y clasifica articulos de noticias en tres clases de inclinacion politica.

El modelo resuelve la tarea de detectar sesgo politico en textos periodisticos en ingles mediante clasificacion supervisada. Su relevancia practica radica en que alcanza un 97,1 % de accuracy y F1 en el conjunto de evaluacion declarado por el autor, un rendimiento alto para una tarea de clasificacion binaria/multiclase sobre texto corto, con un coste de inferencia muy bajo al partir de una arquitectura encoder de 125M de parametros.

Es un modelo pequeno, de licencia MIT, orientado a investigacion y educacion, y no esta pensado para juzgar articulos o autores individuales. Su uso principal es el analisis a gran escala de corpus de noticias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa-base) |
| Parametros totales | 124.647.939 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de roberta-base; la model card no la explicita) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar via transformers/bitsandbytes, no documentada por el autor) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `FacebookAI/roberta-base`, un transformer encoder de 12 capas y 125M de parametros con tokenizacion BPE. La cabeza de clasificacion se ajusta para producir tres clases de inclinacion politica. El entrenamiento se realizo sobre el dataset `pietrolesci/hyperpartisan_news_detection` (Hyperpartisan News Detection), con 6 epocas, learning rate de 2e-5 con schedule coseno y 300 pasos de warmup, batch size efectivo de 32 (16 x 2 con acumulacion de gradientes), label smoothing de 0.1, optimizador AdamW (betas 0.9/0.999, epsilon 1e-8) y semilla 42.

El stack de entrenamiento fue Transformers 4.51.3, PyTorch 2.1.2 y Datasets 3.5.1. El autor indica que comparo DistilBERT, TinyBERT, RoBERTa-base y RoBERTa-large, y que esta variante de RoBERTa-base con tres etiquetas obtuvo el mejor resultado. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa; al ser un modelo encoder de clasificacion, no aplica generacion autoregresiva.

## Capacidades

- Clasificacion de texto en ingles en tres clases de inclinacion politica.
- Procesamiento de articulos de noticias y textos periodisticos.
- Inferencia rapida y de bajo coste al ser un encoder de 125M de parametros.
- Integracion directa con la libreria `transformers` mediante `pipeline("text-classification")`.
- Compatible con Text Embeddings Inference (TEI) y endpoints compatibles segun los tags del Hub.
- No soporta generacion de texto, tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Analisis de sesgo a gran escala en corpus de noticias: el modelo permite clasificar miles de articulos en ingles por inclinacion politica, lo que facilita estudios de medios y monitorizacion de lineas editoriales.
- Investigacion academica en ciencias sociales y comunicacion: sirve como herramienta de etiquetado automatico para estudios sobre polarizacion y cobertura mediatica, con la ventaja de su licencia MIT y su bajo coste computacional.
- Filtrado y curaduria de datasets: puede usarse para etiquetar o equilibrar conjuntos de noticias por tendencia politica antes de entrenar otros modelos.
- Monitorizacion de medios en tiempo real: al ser un encoder pequeno, puede desplegarse en infraestructura modesta para clasificar flujos de noticias en ingles con latencia baja.
- Sistemas de recomendacion de noticias con transparencia editorial: permite anadir una etiqueta de sesgo politico a cada articulo para informar al lector.
- Deteccion de contenido hiperpartidista en plataformas: puede integrarse en pipelines de moderacion o analisis de contenido para marcar piezas con sesgo extremo.
- Docencia y formacion en NLP: el modelo y su model card documentan el proceso completo de fine-tuning, lo que lo hace util como ejemplo practico en cursos de procesamiento de lenguaje natural.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de evaluacion del dataset Hyperpartisan News Detection (no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0.9708 |
| F1 | 0.9708 |
| Precision | 0.9709 |
| Recall | 0.9708 |
| Loss | 0.3677 |

Evolucion durante el entrenamiento (conjunto de evaluacion):

| Epoca | Paso | Validation loss | Accuracy | F1 |
|---|---|---|---|---|
| 0.56 | 500 | 0.4444 | 0.9233 | 0.9236 |
| 1.11 | 1000 | 0.3956 | 0.9440 | 0.9439 |
| 2.22 | 2000 | 0.3659 | 0.9626 | 0.9627 |
| 3.89 | 3500 | 0.3716 | 0.9682 | 0.9682 |
| 5.00 | 4500 | 0.3677 | 0.9708 | 0.9708 |

No se han publicado resultados de benchmarks adicionales (MMLU, GLUE, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en fp32 para los 125M de parametros, mas el overhead de activaciones; en fp16 o int8 baja a unos 0,25-0,4 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; funciona en CPU con latencias aceptables para clasificacion de texto corto.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer (GTX 1050, RTX 2060, RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: `transformers` pipeline, Text Embeddings Inference (TEI), endpoints compatibles del Hub, ONNX Runtime y despliegue en servidores con FastAPI o similares.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al ser un encoder de 125M, se espera una latencia de decenas de milisegundos por texto en GPU y de cientos de milisegundos en CPU, pero el autor no publica mediciones.

## Comparativa con modelos similares

No se dispone de resultados comparativos publicados en la informacion proporcionada para modelos alternativos de deteccion de sesgo politico. El autor menciona que comparo DistilBERT, TinyBERT, RoBERTa-base y RoBERTa-large, pero no incluye sus metricas en la model card.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ghazi-nak/roberta-political-bias-detector | 125M | no disponible | Accuracy 0.9708 (declarado) | MIT | Hugging Face |
| DistilBERT (comparado por el autor) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| TinyBERT (comparado por el autor) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| RoBERTa-large (comparado por el autor) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Entrenado unicamente con articulos de noticias en ingles; no se ha probado en redes sociales, articulos de opinion ni textos en otros idiomas.
- El modelo declara tres clases de inclinacion politica, pero la model card no detalla cuales son ni como se mapean las etiquetas del dataset original.
- Las metricas de rendimiento son declaradas por el autor y no estan verificadas (`verified: false` en el model-index).
- Riesgo de alucinacion no aplica directamente al ser un modelo de clasificacion, pero si existe riesgo de clasificaciones erroneas en textos ambiguos o fuera de dominio.
- Uso previsto para investigacion y educacion; el autor advierte explicitamente que no debe emplearse para juzgar articulos o autores individuales.
- Licencia MIT: permite uso comercial, pero no exime de responsabilidad sobre las decisiones tomadas a partir de sus clasificaciones.
- El modelo tiene 1 descarga y 0 likes en el Hub en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.
- No se documenta la longitud maxima de entrada utilizada en el fine-tuning; textos mas largos que el limite de roberta-base (512 tokens) se truncaran.

## Enlaces

- Hugging Face: https://huggingface.co/Ghazi-nak/roberta-political-bias-detector
- Modelo base: https://huggingface.co/FacebookAI/roberta-base
- Dataset: https://huggingface.co/datasets/pietrolesci/hyperpartisan_news_detection
