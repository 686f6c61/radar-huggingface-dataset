# Hooshaai/bert-comp-frandi-compressor-sst2

## Resumen

`Hooshaai/bert-comp-frandi-compressor-sst2` es un checkpoint de clasificación de sentimiento derivado de `google-bert/bert-base-uncased`, comprimido fisicamente mediante el operador `frandi_compressor` de la libreria NeuralOps y posteriormente recuperado con LoRA healing. El modelo base tiene 109.483.778 parametros (12 capas, dimension oculta 768) y el checkpoint publicado reduce esa cifra a 45.782.786 parametros activos almacenados, lo que supone una reduccion del 58,18 % y una ratio de compresion fisica de 2,391x.

El problema que aborda es el de la compresion agresiva de modelos BERT manteniendo un rendimiento util en una tarea downstream concreta: clasificacion binaria de sentimiento en GLUE SST-2 (split de validacion, 872 muestras). El checkpoint incluido corresponde al rango `k=128`, seleccionado como punto de Pareto tras evaluar los rangos 256, 128, 64 y 32. La relevancia practica es que demuestra un flujo de compresion fisica con recuperacion LoRA de bajo coste (r=8, 50 pasos, presupuesto de 45 segundos) ejecutado sobre una RTX 3090 de 24 GB.

La ficha se basa exclusivamente en la informacion publicada en la model card y en los metadatos de Hugging Face; los datos no reportados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder bidireccional), 12 capas, D=768 |
| Parametros totales | 45.782.786 en el checkpoint comprimido (modelo base original: 109.483.778) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base BERT-base-uncased admite hasta 512 tokens) |
| Tipos de cuantizacion | No disponible; el repositorio publica pesos en `pytorch_model.bin` sin variantes cuantizadas |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado con factores de bajo rango, buffers de cuantizacion y adaptadores LoRA integrados); tokenizer en `vocab.txt`, `tokenizer.json`, `tokenizer_config.json` |
| Pipeline | text-classification |
| Libreria | neuralops |
| Tamano del repositorio | 0,1 GB (pesos reportados: 87,4 MB) |
| Metodo de compresion | `frandi_compressor`, rango `k=128`, ratio fisica 2,391x (-58,18 % de parametros) |
| Recuperacion | LoRA healing con `r=8`, 50 pasos, `lr=2e-4`, presupuesto de 45 s |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder de 12 capas y dimension 768 con 109.483.778 parametros, afinado previamente para clasificacion binaria de sentimiento (2 etiquetas) sobre GLUE SST-2. Sobre ese checkpoint se aplica el operador de compresion `frandi_compressor` del registro `COMPRESSOR_REGISTRY` de NeuralOps, que reduce fisicamente el numero de parametros almacenados a 45.782.786 (-58,18 %) manteniendo la topologia reconstruible mediante `neuralops.core.compression_pipeline.compress_model`.

El procedimiento de evaluacion publicado recorre cuatro rangos de compresion (256, 128, 64 y 32) sobre el split de validacion de SST-2 (872 muestras) en una NVIDIA GeForce RTX 3090 de 24 GB. Cuando la compresion zero-shot degrada la precision mas de 2,0 puntos porcentuales con una reduccion superior a 1,10x, NeuralOps aplica LoRA healing dirigido con rango r=8, 50 pasos y tasa de aprendizaje 2e-4, con un presupuesto de 45 segundos. El rango `k=128` es el que se serializa en este repositorio: pasa de 52,41 % de precision zero-shot a 75,11 % tras el healing. No se detalla en la informacion disponible la composicion del dataset de entrenamiento original, el numero de tokens vistos ni si hubo tecnicas de RLHF o DPO (no aplicables a un encoder de clasificacion).

## Capacidades

- Clasificacion binaria de sentimiento en ingles (etiquetas 0 = negativo, 1 = positivo) sobre texto tipo SST-2.
- Inferencia sobre frases cortas y de longitud media, con el tokenizer estandar `bert-base-uncased` (vocabulario en minusculas, sin distincion de mayusculas).
- Ejecucion en CPU o GPU mediante `transformers` (clase `BertForSequenceClassification`) tras reconstruir la topologia comprimida con NeuralOps.
- Carga simplificada a traves de la API de hub de NeuralOps (`load_surgeried_model`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking: es un encoder de clasificacion, no un modelo generativo.
- Capacidades multilingues: no disponibles; el modelo esta entrenado y evaluado solo en ingles.

## Casos de uso

- Clasificacion de resenas de producto o comentarios de usuarios en ingles: el modelo devuelve una etiqueta binaria de sentimiento a partir de los logits, adecuado para pipelines de moderacion o analisis de opinion donde la latencia y el tamano del modelo importan mas que la precision maxima.
- Filtrado previo en pipelines de atencion al cliente: como clasificador ligero de primera etapa, permite enrutar tickets positivos y negativos antes de pasar a un modelo generativo mayor, reduciendo el coste computacional por peticion.
- Analisis de sentimiento en lotes sobre corpus de resenas: con 87,4 MB de pesos y 45,8 M de parametros, el modelo cabe en memoria de CPU y permite procesar volumenes grandes en entornos sin GPU.
- Experimentacion academica en compresion de modelos: sirve como punto de referencia reproducible para comparar tecnicas de compresion fisica y recuperacion LoRA sobre una tarea estandar (GLUE SST-2) con baseline de profesor documentado (91,63 %).
- Evaluacion de despliegue en entornos con restricciones de memoria: el checkpoint comprimido a 2,391x facilita la integracion en dispositivos edge o contenedores con limites estrictos de RAM, a costa de una caida de precision frente al profesor.
- Monitorizacion de sentimiento en redes sociales o foros en ingles: la arquitectura BERT-base-uncased maneja texto informal en minusculas y el modelo comprimido reduce el coste de inferencia frente al profesor de 109 M de parametros.
- Deteccion de polaridad en encuestas abiertas: clasificacion rapida de respuestas textuales cortas para agregar metricas de satisfaccion sin requerir un LLM generativo.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card (no verificados de forma independiente). Evaluacion sobre GLUE SST-2, split de validacion (872 muestras), en NVIDIA GeForce RTX 3090 (24 GB).

| Rango (k) | Ratio fisico | Parametros comprimidos (reduccion) | Precision zero-shot | Precision con healing | Diferencia vs profesor (91,63 %) |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 1,63x | 67.016.450 (-38,8 %) | 59,52 % | 66,51 % (LoRA) | -25,12 % |
| **128 (checkpoint publicado)** | **2,39x** | **45.782.786 (-58,2 %)** | **52,41 %** | **75,11 % (LoRA)** | **-16,52 %** |
| 64 | 3,11x | 35.165.954 (-67,9 %) | 51,38 % | 72,59 % (LoRA) | -19,04 % |
| 32 | 3,67x | 29.857.538 (-72,7 %) | 50,11 % | 70,76 % (LoRA) | -20,87 % |

Baseline del profesor (`google-bert/bert-base-uncased` afinado en SST-2): 91,63 % de precision. El checkpoint publicado (`k=128`) alcanza 75,11 % de precision tras LoRA healing, con una caida de 16,52 puntos porcentuales respecto al profesor.

## Requisitos de hardware

- VRAM estimada para inferencia: no se publica un dato explicito; con 45,8 M de parametros en `pytorch_model.bin` (87,4 MB), la inferencia en FP32 ronda los 0,2 GB de pesos mas activaciones, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: la evaluacion del autor se ejecuto en una NVIDIA GeForce RTX 3090 (24 GB), aunque el modelo es lo bastante pequeno para GPUs de gama media (RTX 3060, RTX 4060) y para CPU.
- Cabe en GPU consumer: si, con amplio margen; tambien en CPU para inferencia por lotes.
- Opciones de despliegue: `transformers` + `neuralops` (reconstruccion de topologia comprimida y carga del state dict), API `neuralops.hub.load_surgeried_model`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El unico dato temporal es el presupuesto de 45 segundos para el proceso de LoRA healing (50 pasos, r=8, lr=2e-4) sobre RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision SST-2 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-comp-frandi-compressor-sst2` (k=128) | 45,78 M (comprimido) | No disponible (base: 512) | 75,11 % | MIT | Hugging Face (62 descargas) |
| `google-bert/bert-base-uncased` (profesor afinado SST-2) | 109,48 M | 512 | 91,63 % | Apache 2.0 (modelo base) | Hugging Face |
| `textattack/bert-base-uncased-SST-2` | 109,48 M | 512 | No disponible en esta ficha | Apache 2.0 (modelo base) | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66,96 M | 512 | No disponible en esta ficha | Apache 2.0 (modelo base) | Hugging Face |

La comparativa se limita a los datos disponibles: el checkpoint comprimido reduce parametros un 58,2 % frente al profesor a cambio de 16,52 puntos de precision en SST-2. No se dispone de resultados comparativos con DistilBERT ni con otros modelos comprimidos en la informacion proporcionada.

## Limitaciones y advertencias

- Caida de precision notable: 75,11 % frente al 91,63 % del profesor (diferencia de 16,52 puntos), lo que limita su uso en aplicaciones donde la exactitud sea critica.
- Sesgos conocidos: no se documentan en la model card; al derivar de `bert-base-uncased` afinado en SST-2, hereda los sesgos del corpus de resenas de peliculas en ingles.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de clasificaciones erroneas en textos fuera de dominio o con negaciones y sarcasmo.
- Limitaciones de contexto e idioma: solo ingles; la longitud de contexto no se explicita en la ficha del checkpoint (el modelo base admite 512 tokens).
- Restricciones de licencia: MIT, permite uso comercial con atribucion; el codigo de NeuralOps se distribuye bajo la misma licencia enlazada en la model card.
- Caveat para produccion: el checkpoint no se carga con `AutoModel` directo; requiere reconstruir la topologia comprimida con `neuralops.core.compression_pipeline.compress_model` antes de cargar el state dict, lo que introduce una dependencia de la libreria NeuralOps.
- Los resultados de benchmarks estan marcados como no verificados (`verified: false`) en el model-index.
- El repositorio tiene 62 descargas y 0 likes, sin evidencia de validacion por parte de la comunidad.
- La model card incluye ejemplos de codigo con un `repo_id` distinto (`tahamajs/...`) al del repositorio publicado (`Hooshaai/...`), lo que puede causar errores al copiar el snippet.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Hooshaai/bert-comp-frandi-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Libreria NeuralOps (GitHub): https://github.com/tahamajs/NeuralOps
- Implementacion de compresores: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/
- Licencia MIT de NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
