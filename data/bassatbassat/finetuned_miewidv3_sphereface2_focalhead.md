# bassatbassat/Finetuned_MiewIDv3_Sphereface2_focalhead

## Resumen

Finetuned_MiewIDv3_Sphereface2_focalhead es un codificador de imagenes especializado en re-identificacion individual de animales salvajes. Parte del modelo base conservationxlabs/miewid-msv3 y ha sido ajustado por el equipo Made In Alexandria AI (autor bassatbassat) sobre los datos de entrenamiento de AnimalCLEF 2026. El modelo transforma una fotografia de un animal en un embedding vectorial de forma que las imagenes del mismo individuo quedan proximas en el espacio y los individuos nuevos pueden distinguirse de los ya conocidos, lo que constituye un problema de reconocimiento open-set.

La relevancia del modelo radica en que forma parte de la solucion que obtuvo el primer puesto en la competicion AnimalCLEF 2026 (CVPR x CLEF). No es un modelo generativo sino un extractor de caracteristicas de imagen (pipeline image-feature-extraction) pensado para metric learning: su salida es un vector de embedding, no texto. El ajuste se realiza con la funcion de perdida SphereFace2 y una cabeza con focal loss, tecnicas habituales en reconocimiento facial y re-identificacion que mejoran la separacion angular entre identidades.

El repositorio pesa aproximadamente 0,6 GB y distribuye pesos en formato PyTorch (.pt). La licencia es Apache 2.0. No se dispone de informacion sobre el numero exacto de parametros, la longitud de contexto (no aplica a un codificador de imagenes) ni los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de imagenes basado en MiewID-msv3 (backbone de vision) con cabeza de metric learning SphereFace2 y focal loss |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplicable (modelo de extraccion de caracteristicas de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt, archivo best_miewid_finetuned_sphereface2.pt) |

## Arquitectura y entrenamiento

El modelo es un codificador de imagenes derivado de conservationxlabs/miewid-msv3, el backbone de MiewID version 3 orientado a re-identificacion de fauna. Sobre ese backbone se aplica un ajuste fino supervisado con la funcion de perdida SphereFace2, que opera sobre similitudes angulares entre embeddings, combinada con una cabeza que incorpora focal loss. Esta combinacion esta disenada para problemas de metric learning con clases abiertas (open-set): busca agrupar las muestras de un mismo individuo y separar las de individuos distintos, incluso cuando en el momento de la inferencia aparecen identidades no vistas durante el entrenamiento.

Los datos de entrenamiento corresponden al split de entrenamiento de AnimalCLEF 2026, en su version segmentada publicada por el mismo autor (dataset bassatbassat/animalclef2026-segmented). El proceso de segmentacion previa del animal respecto al fondo forma parte del pipeline de la solucion ganadora. No se especifican en la informacion disponible el numero de imagenes, la composicion exacta del dataset ni si se aplicaron etapas adicionales de refinamiento. El articulo asociado es "Calibrated Similarity and Graph Clustering for Open-Set Animal Re-Identification" (arXiv:2608.02469).

## Capacidades

- Extraccion de embeddings de imagen para re-identificacion individual de animales.
- Reconocimiento open-set: distingue individuos conocidos de individuos nuevos no vistos en entrenamiento.
- Metric learning con separacion angular (SphereFace2) y focal loss para clases desbalanceadas.
- Integracion en pipelines de similitud calibrada (WildFusion) combinando varios backbones.
- Uso como backbone para clustering de imagenes de test (Chinese Whispers en el pipeline ganador).
- Trabaja sobre imagenes previamente segmentadas del animal.
- Soporte de tool calling / function calling: no aplicable (modelo de vision).
- Capacidades multilingues: no aplicable.
- Capacidades generativas, razonamiento o codigo: no disponibles (no es un modelo de lenguaje).

## Casos de uso

- Monitoreo de fauna con camaras trampa: el modelo genera embeddings de cada captura y permite agrupar fotos del mismo individuo a lo largo del tiempo, facilitando el seguimiento de poblaciones sin identificacion manual.
- Re-identificacion de especies en peligro: en estudios de conservacion se pueden comparar nuevas observaciones con un catalogo de individuos conocidos y detectar ejemplares no registrados previamente gracias al enfoque open-set.
- Catalogacion automatica de individuos: procesar lotes de imagenes segmentadas, calcular embeddings y agrupar con clustering para construir o ampliar un catalogo de identidades de una especie.
- Pipeline de competicion o investigacion en re-identificacion: usar este backbone junto con la variante ArcFace y la similitud calibrada WildFusion para obtener un sistema de matching robusto en escenarios AnimalCLEF.
- Analisis de avistamientos ciudadanos: recibir fotografias de animales enviadas por el publico, segmentarlas y comparar sus embeddings con la base de individuos para verificar si corresponden a un ejemplar ya conocido.
- Investigacion en metric learning: servir como referencia reproducible de un ajuste fino con SphereFace2 y focal loss sobre un backbone de vision, util para experimentar con funciones de perdida en reconocimiento open-set.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente indica que este modelo es uno de los backbones de la solucion que obtuvo el primer puesto en AnimalCLEF 2026, sin aportar cifras concretas de metricas (por ejemplo, mAP, precision o recall) en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un codificador de vision de tamano moderado (repositorio de 0,6 GB) es probable que quepa en GPUs de consumo, pero no se confirma en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el tamano del repositorio sugiere que podria ejecutarse en GPUs consumer, pero no hay dato oficial.
- Opciones de despliegue: los pesos se distribuyen como checkpoint PyTorch (.pt) que debe cargarse en el backbone MiewID-msv3 reconstruido segun los notebooks de AnimalCLEF26. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un codificador de vision).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Objetivo de entrenamiento | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Finetuned_MiewIDv3_Sphereface2_focalhead (este) | miewid-msv3 | SphereFace2 + focal head | Re-identificacion animal open-set | Apache 2.0 | Hugging Face, Kaggle |
| miewid-finetuned-arcface (bassatbassat) | miewid-msv3 | ArcFace | Re-identificacion animal open-set | no disponible | Hugging Face |
| conservationxlabs/miewid-msv3 (base) | - | Preentrenamiento MiewID v3 | Extraccion de caracteristicas de fauna | no disponible | Hugging Face |

No se dispone de datos de rendimiento cuantitativos para establecer una comparacion numerica entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo ni de lenguaje: solo produce embeddings de imagen; no responde a prompts de texto.
- Depende de una segmentacion previa del animal; el rendimiento puede degradarse con imagenes sin segmentar o con fondos complejos.
- El ajuste se ha realizado sobre los datos de AnimalCLEF 2026, por lo que su generalizacion a otras especies o dominios no esta documentada.
- Riesgo de confusion entre individuos visualmente similares; el sistema open-set puede asignar identidades erroneas si los embeddings no estan bien calibrados.
- No se documentan sesgos especificos ni el impacto de condiciones de iluminacion, oclusion o angulo, aunque son factores habituales en re-identificacion de fauna.
- La carga requiere reconstruir manualmente el backbone MiewID-msv3 segun los notebooks del equipo; no se ofrece un pipeline de inferencia empaquetado.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del dataset de entrenamiento.
- Ausencia de benchmarks publicados en la informacion disponible, lo que dificulta validar su rendimiento de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bassatbassat/Finetuned_MiewIDv3_Sphereface2_focalhead
- Modelo base: https://huggingface.co/conservationxlabs/miewid-msv3
- Variante ArcFace: https://huggingface.co/bassatbassat/miewid-finetuned-arcface
- Dataset segmentado: https://huggingface.co/datasets/bassatbassat/animalclef2026-segmented
- Modelo en Kaggle: https://www.kaggle.com/models/seifelkerdany/finetuned-miewid-with-sphereface2
- Codigo y notebooks: https://github.com/MIA-AI-Team/AnimalCLEF26
- Paper (arXiv): https://arxiv.org/abs/2608.02469
- Equipo Made In Alexandria AI: https://huggingface.co/Made-In-Alexandria-AI
- Competicion AnimalCLEF 2026: https://www.kaggle.com/competitions/animal-clef-2026/leaderboard
