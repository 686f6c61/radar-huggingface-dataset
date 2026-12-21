# Hooshaai/bert-comp-fwsvd-compressor-sst2

## Resumen

`bert-comp-fwsvd-compressor-sst2` es un checkpoint de `google-bert/bert-base-uncased` afinado en GLUE SST-2 (clasificación de sentimiento binaria en inglés) y posteriormente comprimido con la técnica Fisher-Weighted SVD (`fwsvd_compressor`) de la librería NeuralOps, desarrollada por Hooshaai. El modelo resultante tiene 100.058.882 parámetros frente a los 109.483.778 del BERT-base original, lo que supone una reducción del 8,61 % (ratio de compresión físico de 1,094x) manteniendo una precisión del 90,94 % en la partición de validación de SST-2, frente al 91,63 % del profesor sin comprimir.

El interés de este checkpoint es fundamentalmente metodológico: demuestra que la factorización SVD ponderada por la información de Fisher aplicada a las matrices `nn.Linear` de un transformer permite reducir parámetros con una pérdida de precisión inferior a un punto porcentual, sin necesidad de aplicar LoRA healing en el rango seleccionado (`k=256`). El repositorio incluye además telemetría completa de la evaluación multi-rango (`k=256, 128, 64, 32`) y los artefactos necesarios para reconstruir la topología comprimida.

Es un modelo de clasificación de texto, no un modelo generativo: su única salida útil es una etiqueta de sentimiento (0 = negativo, 1 = positivo) sobre texto en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder bidireccional, 12 capas, dimensión oculta D=768) con capas `SVDLinear` tras la compresión |
| Parametros totales | 100.058.882 (modelo comprimido, rango k=256); el BERT-base de partida tenía 109.483.778 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base BERT-base-uncased admite hasta 512 tokens) |
| Tipos de cuantizacion | No disponible; el checkpoint se distribuye en precisión completa (`pytorch_model.bin`, 191,0 MB) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`), con `config.json`, `compression_summary.json` y assets del tokenizador de `bert-base-uncased` |
| Libreria | neuralops |
| Pipeline | text-classification |
| Tamano del repo | 0,2 GB |
| Compresor | `fwsvd_compressor` (`FWSVDCompressor`, familia `svd`) |
| Rango de compresion (k) | 256 (checkpoint serializado); evaluados 256, 128, 64 y 32 |
| Ratio de compresion fisico | 1,094x (8,61 % de reduccion de parametros) |
| LoRA healing aplicado | No (False) en el rango k=256 |

## Arquitectura y entrenamiento

La arquitectura base es `google-bert/bert-base-uncased`: un transformer encoder de 12 capas y dimensión oculta 768, afinado previamente sobre GLUE SST-2 con una cabeza de clasificación de dos clases. Sobre ese modelo se aplica el compresor `FWSVDCompressor` de NeuralOps, que precondiciona las matrices de peso antes de factorizarlas mediante SVD. El precondicionamiento puede hacerse con la información de Fisher empírica (F = (1/M) Σ g_i g_i^T) o mediante un pullback de covarianza de activaciones con blanqueado (C_X = (1/M) X^T X + λI). Cada `nn.Linear` denso se reemplaza por una `SVDLinear` de rango truncado `k`.

El rango serializado en este repositorio es `k=256`, elegido como punto de Pareto. Con ese rango no fue necesario aplicar LoRA healing (la precisión zero-shot ya es 90,94 %, con una caída de 0,69 puntos frente al profesor). En rangos más agresivos (`k=128, 64, 32`) la precisión zero-shot cae por debajo del 81 %, y el pipeline aplica LoRA healing con `r=8`, 50 pasos, `lr=2e-4` y un presupuesto de 45 segundos para recuperar parte de la precisión perdida. La evaluación física se realizó en una NVIDIA GeForce RTX 3090 (24 GB) sobre la partición de validación de GLUE SST-2 (872 muestras).

## Capacidades

- Clasificación de sentimiento binaria en inglés (positivo/negativo) sobre texto corto o de longitud media.
- Inferencia de encoder bidireccional con atención completa, adecuada para tareas de comprensión de texto (no generación).
- Compatible con el ecosistema Hugging Face Transformers (`AutoTokenizer`, `BertForSequenceClassification`) una vez reconstruida la topología comprimida con `compress_model`.
- Integración con la API universal de NeuralOps Hub (`load_surgeried_model`) para carga en una línea.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador, no un modelo instructivo.
- Capacidades multilingües: limitadas al inglés, ya que el vocabulario y el afinado provienen de `bert-base-uncased` y SST-2.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Análisis de sentimiento en reseñas de producto: el modelo clasifica reseñas en inglés en positivas o negativas con una precisión del 90,94 % en SST-2, suficiente para agregar métricas de satisfacción por lotes o en tiempo real.
- Moderación de comentarios y redes sociales: permite filtrar mensajes con carga negativa antes de que lleguen a revisión humana, reduciendo el volumen de entrada al equipo de moderación.
- Monitorización de opinión de marca: procesar menciones en inglés de clientes en encuestas abiertas o tickets para calcular un índice de sentimiento diario por producto o canal.
- Enrutamiento de tickets de soporte: clasificar el tono de un ticket entrante (queja frente a consulta neutra o positiva) para priorizar colas o asignar agentes especializados.
- Señal auxiliar en pipelines de NLP más grandes: usar la puntuación de sentimiento como característica adicional en sistemas de recomendación, análisis de abandono o scoring de leads.
- Investigación en compresión de modelos: el checkpoint sirve como referencia reproducible para comparar técnicas de compresión (SVD, FWSVD, pruning) sobre un baseline conocido como BERT-base en SST-2, con telemetría multi-rango ya publicada.
- Despliegue en entornos con restricciones de memoria: al reducir parámetros un 8,6 % y pesar 191 MB en disco, es viable en instancias CPU o GPU de gama baja para clasificación por lotes.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Rango (k) | Ratio fisico | Parametros comprimidos (reduccion) | Precision zero-shot | Precision tras LoRA healing | Diferencia frente al profesor (91,63 %) |
|:---:|:---:|---:|---:|---:|---:|
| 256 (checkpoint publicado) | 1,09x | 100.058.882 (-8,6 %) | 90,94 % | 90,94 % | -0,69 % |
| 128 | 1,21x | 90.615.554 (-17,2 %) | 80,50 % | 86,47 % (LoRA) | -5,16 % |
| 64 | 1,27x | 85.893.890 (-21,5 %) | 66,17 % | 80,28 % (LoRA) | -11,35 % |
| 32 | 1,31x | 83.533.058 (-23,7 %) | 56,88 % | 79,13 % (LoRA) | -12,50 % |

El benchmark oficial del model-index declara 90,94 % de exactitud en GLUE SST-2 validación (`split: validation`, `config: sst2`). La evaluación se realizó sobre 872 muestras en una RTX 3090.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 191 MB en `pytorch_model.bin` en FP32; en inferencia con batch pequeño cabe holgadamente en menos de 1 GB de VRAM, aunque no se ha publicado una medición oficial.
- GPU recomendadas: la evaluación del autor se hizo en una NVIDIA GeForce RTX 3090 (24 GB), aunque el tamaño del modelo no requiere esa capacidad; cualquier GPU consumer con 4 GB o más es suficiente.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 3090 o incluso en iGPU con memoria compartida.
- Opciones de despliegue: Hugging Face Transformers con la reconstrucción de topología vía `neuralops.core.compression_pipeline.compress_model`, o la API de NeuralOps Hub (`load_surgeried_model`). No se mencionan soportes para vLLM, llama.cpp, Ollama ni TGI, y al ser un modelo de clasificación BERT no es el formato habitual de esos servidores.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (validacion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-comp-fwsvd-compressor-sst2` (k=256) | 100.058.882 | No disponible | 90,94 % | MIT | Hugging Face (51 descargas) |
| `google-bert/bert-base-uncased` (profesor, afinado SST-2) | 109.483.778 | Hasta 512 tokens | 91,63 % | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | ~66 M | Hasta 512 tokens | No disponible en la informacion | Apache 2.0 | Hugging Face |
| `roberta-base` afinado SST-2 | ~125 M | Hasta 512 tokens | No disponible en la informacion | MIT | Hugging Face |

El checkpoint comprimido se sitúa entre el BERT-base completo y variantes destiladas como DistilBERT en términos de parámetros, con una pérdida de precisión de 0,69 puntos respecto al profesor. No se dispone de datos comparativos de rendimiento frente a DistilBERT o RoBERTa en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos de `bert-base-uncased` y del corpus SST-2 (reseñas de películas en inglés); puede comportarse de forma deficiente en dominios distintos al de entrenamiento (por ejemplo, textos técnicos, legales o de redes sociales).
- Riesgo de alucinación: no aplica en el sentido generativo, pero un clasificador puede asignar etiquetas erróneas con alta confianza en entradas ambiguas, sarcásticas o fuera de dominio.
- Limitaciones de contexto e idioma: solo inglés; no se especifica la longitud máxima de contexto en la ficha, aunque el modelo base admite hasta 512 tokens. Textos más largos deben truncarse o dividirse.
- Restricciones de licencia: MIT, permisiva para uso comercial, aunque conviene revisar las condiciones de la licencia del modelo base (`google-bert/bert-base-uncased`, Apache 2.0) y del dataset GLUE SST-2.
- Caveat importante para producción: el checkpoint no se carga directamente con `AutoModelForSequenceClassification.from_pretrained`; es necesario reconstruir primero la topología comprimida con `compress_model` y luego cargar el `state_dict` con `strict=False`. Un uso ingenuo del repositorio puede producir errores de carga o un modelo mal inicializado.
- El resultado de 90,94 % está declarado por el autor y marcado como no verificado (`verified: false`) en el model-index; conviene reproducirlo antes de usarlo como referencia en producción.
- El repositorio tiene muy poca tracción (51 descargas, 0 likes) y la librería NeuralOps es un proyecto propio del autor, lo que implica menor soporte comunitario y riesgo de mantenimiento.
- La evaluación se hizo sobre solo 872 muestras de validación de SST-2; la variabilidad estadística de esa muestra no se ha reportado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Hooshaai/bert-comp-fwsvd-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
- Libreria NeuralOps (repositorio GitHub): https://github.com/tahamajs/NeuralOps
- Implementacion del compresor FWSVD: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/svd/fwsvd_compressor.py
- Licencia MIT de NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
