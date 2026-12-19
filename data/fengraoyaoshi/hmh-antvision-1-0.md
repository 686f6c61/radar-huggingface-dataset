# fengraoyaoshi/HMH-AntVision-1.0

## Resumen

HMH-AntVision-1.0 es un clasificador de imagenes de vision por computador especializado en identificacion fina de especies de hormigas (familia Formicidae). Lo desarrolla el usuario fengraoyaoshi y se publica en Hugging Face bajo licencia Apache-2.0. El modelo parte del backbone ViT-H/14 de Google (`google/vit-huge-patch14-224-in21k`) y anade dos cabezas de clasificacion: una principal de 900 especies y otra auxiliar de 135 generos, con una politica de visualizacion basada en confianza que decide entre mostrar especie, genero o "incierto".

El modelo resuelve un problema de clasificacion visual de grano fino con distribucion de cola larga: 900 clases con muy pocas imagenes en las especies mas raras (la clase mas escasa tiene 11 imagenes). Se entrena sobre 96.142 imagenes procedentes de observaciones de iNaturalist de grado de investigacion, curadas con CLIP para eliminar escenas no relevantes (nidos, manos, habitats). Con 632 millones de parametros y entrada RGB de 384x384, es un modelo compacto (por debajo de 1B) pensado para triaje de encuestas de campo, asistencia educativa y research de clasificacion visual de grano fino.

Su relevancia actual radica en que demuestra un flujo completo de entrenamiento de clasificacion fina con backbone ViT grande, aumento de clases raras, evaluacion en distribucion (iNaturalist) y fuera de distribucion (AntWeb), y una politica de confianza calibrada que permite derivar predicciones a revision humana cuando la certeza es baja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-H/14), backbone `google/vit-huge-patch14-224-in21k` con embeddings posicionales interpolados a 384x384 |
| Parametros totales | 632.090.635 (0,632B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 384x384 RGB) |
| Tipos de cuantizacion | no disponible (el autor no documenta cuantizaciones; el checkpoint es PyTorch `best.pt`) |
| Idiomas soportados | no disponible (modelo de vision; las etiquetas incluyen nombre cientifico, nombre chino y nombre comun) |
| Licencia | Apache-2.0 (pesos y codigo de inferencia); las imagenes de entrenamiento conservan sus licencias originales de iNaturalist |
| Formato de pesos | PyTorch (`best.pt`) con claves `model`, `labels`, `args`, `genus_names` y `class_genus`; `config.json` estandar de Transformers para metadatos del Hub |

## Arquitectura y entrenamiento

El modelo emplea un Vision Transformer ViT-H/14 como backbone, inicializado desde `google/vit-huge-patch14-224-in21k`. La entrada se lleva a 384x384 mediante interpolacion de los embeddings posicionales del ViT. Sobre el backbone se montan dos cabezas lineales: una de 900 clases de especie y otra auxiliar de 135 generos. La perdida combina entropia cruzada de especie mas 0,3 veces la entropia cruzada de genero. Se congela el modulo de embeddings y los primeros 16 de los 32 bloques del transformer, y se aplica un multiplicador de 20 al learning rate de las cabezas.

El entrenamiento usa 6 epocas, batch efectivo de 24 (8 x acumulacion de gradiente 3), learning rate 5e-7 con schedule coseno y warmup, muestreo balanceado por clase y precision bf16 con gradient checkpointing. Se ejecuto en una NVIDIA RTX 4090 Laptop GPU de 16 GB. Los datos provienen de iNaturalist de grado de investigacion, filtrados con CLIP, con 96.142 imagenes y 64.502 observaciones repartidas en 76.977 de entrenamiento, 9.684 de validacion y 9.481 de test, divididas por observacion para evitar fuga de datos. Se anadieron 1.245 imagenes para 255 clases con menos de 100 imagenes. El checkpoint se inicializo desde un modelo previo de 384 de ancho, reteniendo las cabezas antiguas de especie y genero.

## Capacidades

- Clasificacion de imagenes de grano fino en 900 especies de hormigas y 135 generos.
- Prediccion jerarquica: cabeza de especie y cabeza auxiliar de genero, con genero derivado tambien de la posterior de especie.
- Politica de visualizacion con umbral de confianza que decide entre mostrar especie, genero o "incierto".
- Evaluacion con test-time augmentation por flip horizontal, reproducible con `inference.py`.
- Entrada de imagen RGB a 384x384 con preprocesamiento incluido en el codigo de inferencia.
- No dispone de generacion de texto, tool calling, agentes ni capacidades multilingues; es un clasificador puro.
- No es un modelo open-set: siempre asigna una de las 900 especies conocidas.

## Casos de uso

- Triaje de encuestas de campo: el modelo clasifica fotos de hormigas tomadas en campo y, gracias a la politica de confianza, deriva a revision humana las predicciones con baja certeza. Es adecuado porque a cobertura del 25% de las predicciones mas seguras alcanza 90,72% de exactitud de especie y 96,96% de genero.
- Asistencia educativa y de identificacion ciudadana: para aplicaciones de ciencia ciudadana que sugieren candidatas top-5 (76,48% de top-5 en el test de iNaturalist) y muestran nombre cientifico, nombre chino y nombre comun desde `labels.json`.
- Investigacion en aprendizaje de cola larga: el modelo y su receta (muestreo balanceado, suplemento de clases raras, congelacion parcial del backbone) sirven como referencia para estudiar clasificacion con clases de 11 imagenes.
- Clasificacion visual de grano fino en pipelines de vision: integrable con Transformers (`ViTForImageClassification`) para procesar lotes de imagenes en un servicio de clasificacion.
- Analisis de biodiversidad y monitoreo: agregacion de predicciones de genero (68,28% top-1 en test) para estudios ecologicos donde la resolucion a especie no es imprescindible.
- Evaluacion de robustez ante cambio de dominio: util como caso de estudio de degradacion entre fotos de campo (iNaturalist) y especimenes montados (AntWeb, 41,33% top-1 en subconjunto de 45 clases).
- Filtrado y curacion de datasets entomologicos: uso de la confianza y de las etiquetas de genero para preetiquetar imagenes antes de revision experta.

## Benchmarks y rendimiento

Conjunto de test de iNaturalist (900 clases, 9.481 imagenes):

| Metrica | Valor |
|---|---:|
| Top-1 accuracy | 50,97% |
| Top-5 accuracy | 76,48% |
| Macro F1 | 48,32% |
| Genus Top-1 (desde posterior de especie) | 68,28% |
| Genus Top-5 | 86,57% |
| Especie a cobertura 25% | 90,72% |
| Genero a cobertura 25% | 96,96% |
| Especie a cobertura 50% | 75,53% |

Conjunto de test fuera de distribucion AntWeb (subconjunto de 45 clases, 675 imagenes):

| Metrica | Valor |
|---|---:|
| Top-1 accuracy | 41,33% |
| Top-5 accuracy | 77,33% |
| Macro F1 | 39,03% |
| Specimen-majority Top-1 | 48,32% |
| Peor vista (cabeza) | 26,70% |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa aproximadamente 2,5 GB en fp32; en bf16/fp16 ronda 1,3 GB de pesos, mas activaciones para entrada 384x384. No se documenta cuantizacion oficial.
- GPU recomendadas: el entrenamiento se realizo en una RTX 4090 Laptop de 16 GB; para inferencia cabe en GPUs consumer con 4-8 GB o mas.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060/4060 en adelante; tambien en CPU para inferencia puntual.
- Opciones de despliegue: Transformers con `ViTForImageClassification` y `vit_config.json`; el repo incluye `inference.py` autocontenido y `requirements.txt`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de vision).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HMH-AntVision-1.0 | 0,632B | 384x384 | 900 especies + 135 generos | Apache-2.0 | Hugging Face |
| Backbone `google/vit-huge-patch14-224-in21k` | ViT-H/14 (~0,63B) | 224x224 | preentrenamiento generico | Apache-2.0 | Hugging Face |
| Otros clasificadores de iNaturalist (p. ej. fine-tuned ViT) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de una comparativa cuantitativa con alternativas de la misma tarea en la informacion proporcionada; los unicos datos son los del propio modelo y su backbone base.

## Limitaciones y advertencias

- No es una determinacion taxonomica final: la identificacion a especie de hormigas cercanas requiere localidad, morfologia y, a menudo, microscopia o revision experta.
- Distribucion de cola larga: el desbalance persiste y las especies raras son la principal fuente de errores en macro-F1.
- Cambio de dominio: entrenado con fotos de campo de iNaturalist; los especimenes montados de AntWeb son mas dificiles, con la vista de cabeza como la peor (26,70%).
- Sesgo geografico: los datos estan dominados por Norteamerica y Europa; especies asiaticas y tropicales estan subrepresentadas.
- No es open-set: siempre produce una de las 900 especies; la baja confianza no es una garantia calibrada de rechazo y la politica de confianza es una heuristica de visualizacion.
- Las metricas de AntWeb estan restringidas a 45 clases, no son exactitud open-set de 900 clases.
- Ruido de etiquetas en iNaturalist (identificaciones comunitarias) y en el filtrado con CLIP, que afecta a entrenamiento y evaluacion.
- Restricciones de licencia: los pesos y el codigo son Apache-2.0, pero las imagenes de entrenamiento conservan sus licencias originales de iNaturalist (CC0, CC-BY, CC-BY-SA, CC-BY-NC, CC-BY-NC-SA), lo que puede limitar el uso comercial de los datos subyacentes.
- El repo pesa 2,5 GB y el formato de pesos es un checkpoint PyTorch (`best.pt`), no safetensors; requiere `weights_only=False` al cargarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fengraoyaoshi/HMH-AntVision-1.0
- Backbone base: https://huggingface.co/google/vit-huge-patch14-224-in21k
- iNaturalist: https://www.inaturalist.org
- AntWeb: https://www.antweb.org
- GBIF: https://www.gbif.org
