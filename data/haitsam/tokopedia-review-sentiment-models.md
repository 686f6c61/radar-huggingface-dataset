# Haitsam/tokopedia-review-sentiment-models

## Resumen

`Haitsam/tokopedia-review-sentiment-models` es un repositorio que agrupa varios modelos de clasificacion de sentimiento y deteccion de quejas entrenados sobre resenas de clientes de Tokopedia en indonesio. Lo desarrolla Haitsam Dzaki Dasiyanto en el marco de la asignatura UAP Machine Learning 2026 del Informatics Laboratory de la Universitas Muhammadiyah Malang. El paquete incluye un IndoBERT base fine-tuneado para sentimiento de tres clases, otro IndoBERT para deteccion multi-etiqueta de cinco tipos de queja con umbrales por etiqueta, un BiLSTM exportado a NumPy con su vocabulario, una linea base TF-IDF mas regresion logistica y los resultados de evaluacion que consume una aplicacion web.

El modelo resuelve un problema acotado de analisis de opiniones en comercio electronico indonesio: clasificar resenas y detectar reclamaciones concretas. Su relevancia es practica y local, no de frontera: sirve como ejemplo reproducible de pipeline completo (fine-tuning de transformer, baseline clasico, red recurrente y demo en Spaces) para un dominio y un idioma con menos recursos que el ingles. No aporta arquitecturas novedosas ni resultados de benchmarks comparativos publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | IndoBERT (`indobenchmark/indobert-base-p1`) fine-tuneado; BiLSTM; TF-IDF + regresion logistica |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | indonesio (`id`) |
| Licencia | MIT |
| Formato de pesos | safetensors, joblib (scikit-learn 1.6.1), NumPy (BiLSTM) |

## Arquitectura y entrenamiento

El componente principal es un IndoBERT base (`indobenchmark/indobert-base-p1`) ajustado para clasificacion de sentimiento en tres clases sobre resenas de Tokopedia. Un segundo IndoBERT se ajusta para deteccion multi-etiqueta de cinco tipos de queja, con umbrales calibrados por etiqueta. El repositorio anade dos alternativas no transformer: un BiLSTM cuyos pesos se exportan a NumPy junto con el vocabulario, y una linea base TF-IDF mas regresion logistica implementada con scikit-learn 1.6.1.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, si se aplicaron tecnicas de RLHF o DPO, ni hiperparametros de fine-tuning. Tampoco se detalla la longitud maxima de secuencia ni la estrategia de umbrales por etiqueta. El directorio `meta/` contiene los resultados de evaluacion que alimentan la aplicacion web, pero esos valores no se reproducen en la model card.

## Capacidades

- Clasificacion de sentimiento de tres clases sobre resenas de comercio electronico en indonesio.
- Deteccion multi-etiqueta de cinco tipos de queja, con umbrales independientes por etiqueta.
- Clasificacion alternativa mediante BiLSTM (pesos en NumPy) y mediante TF-IDF mas regresion logistica.
- Procesamiento exclusivo de texto en indonesio; no hay soporte multilingue declarado.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, vision ni audio.
- No se documenta generacion de texto: son modelos discriminativos de clasificacion.

## Casos de uso

- Moderacion de resenas en marketplace: el clasificador IndoBERT de tres clases permite etiquetar automaticamente resenas de Tokopedia como positivas, neutras o negativas para priorizar revisiones manuales del equipo de confianza y seguridad.
- Enrutado de reclamaciones a soporte: el modelo multi-etiqueta de cinco tipos de queja asigna categorias a cada resena, de modo que el sistema puede dirigir el ticket al equipo correspondiente (envio, producto, pago, atencion, devolucion) sin lectura previa.
- Cuadro de mando de satisfaccion por vendedor: agregando las predicciones de sentimiento por tienda y por periodo se obtienen metricas de reputacion que alimentan paneles internos de calidad.
- Analisis de causas de insatisfaccion: combinando la etiqueta de sentimiento con las etiquetas de queja se identifican los motivos dominantes de las resenas negativas en un catalogo o categoria concreta.
- Filtrado previo en pipelines de datos: el baseline TF-IDF mas regresion logistica sirve como primera etapa barata en CPU para descartar resenas claramente positivas antes de invocar el transformer en las ambiguas.
- Comparacion de enfoques en docencia o investigacion: el repositorio incluye transformer, BiLSTM y baseline clasico sobre el mismo problema, lo que permite reproducir experimentos de comparacion de arquitecturas en un idioma de recursos medios.
- Demo interactiva: la aplicacion publicada en Spaces expone los modelos para probar la clasificacion de una resena introducida manualmente, util para validacion con usuarios no tecnicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un directorio `meta/` con resultados de evaluacion, pero no reproduce las cifras.

## Requisitos de hardware

- El repositorio ocupa 1.0 GB, lo que sugiere pesos de IndoBERT base en safetensors mas los artefactos auxiliares (BiLSTM en NumPy, vocabulario, modelo joblib).
- Inferencia de IndoBERT base en fp32: aproximadamente 2-3 GB de VRAM; en fp16 alrededor de 1-1,5 GB. No se proporcionan cifras oficiales.
- Cabe en GPU de consumo como RTX 3060, RTX 4070 o RTX 4090; tambien es viable en CPU para lotes pequenos, dado el tamano base del transformer.
- El baseline TF-IDF mas regresion logistica y el BiLSTM en NumPy se ejecutan en CPU sin GPU.
- Opciones de despliegue: transformers con PyTorch para los IndoBERT, scikit-learn para el baseline y NumPy para el BiLSTM. No se documenta integracion con vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos discriminativos de este tipo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Haitsam/tokopedia-review-sentiment-models | IndoBERT base + BiLSTM + TF-IDF/LR | Indonesio | no disponible | MIT | Hugging Face |
| indobenchmark/indobert-base-p1 | BERT base | Indonesio | 512 tokens (estandar BERT) | no disponible en la informacion | Hugging Face |
| Modelos de sentimiento indonesio en Hugging Face (varios autores) | BERT/RoBERTa fine-tuneados | Indonesio | variable | variable | Hugging Face |

La comparativa se limita al modelo base del que deriva, `indobenchmark/indobert-base-p1`, y a otros clasificadores de sentimiento en indonesio publicados en Hugging Face. No se dispone de datos de rendimiento de este repositorio para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Dominio muy restringido: los modelos se entrenaron sobre resenas de Tokopedia y pueden degradarse en otros dominios o en otros marketplace indonesios.
- Un solo idioma: no hay soporte para castellano ni para mezcla de idiomas; las resenas con code-switching indonesio-ingles pueden clasificarse con menor fiabilidad.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos en la clasificacion, especialmente en resenas sarcasticas, mixtas o muy cortas.
- Los umbrales por etiqueta del modelo de quejas estan calibrados sobre el conjunto de evaluacion del autor; en produccion conviene recalibrarlos con datos propios.
- Sesgos conocidos: no se documentan analisis de sesgo por genero, region o tipo de producto.
- Licencia MIT: permite uso comercial con atribucion, pero el modelo base `indobenchmark/indobert-base-p1` tiene su propia licencia que debe verificarse antes de un despliegue comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 2026-12-23: es un proyecto academico sin validacion externa ni mantenimiento declarado.
- No hay informacion sobre versionado de pesos, reproducibilidad del entrenamiento ni pruebas de robustez.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Haitsam/tokopedia-review-sentiment-models
- Demo en Spaces: https://huggingface.co/spaces/Haitsam/tokopedia-review-analysis
- Modelo base: https://huggingface.co/indobenchmark/indobert-base-p1
