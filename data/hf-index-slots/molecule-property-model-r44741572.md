# hf-index-slots/molecule-property-model-r44741572

## Resumen

`molecule-property-model-r44741572` es un modelo de clasificación/regresión de texto basado en RoBERTa y afinado para predecir una propiedad numérica de moléculas a partir de representaciones SMILES. Lo publica el espacio de nombres `hf-index-slots` en Hugging Face y deriva de `Derify/ChemBERTa-druglike`, un ChemBERTa entrenado sobre SMILES con vocabulario químico. El modelo se expone como `AutoModelForSequenceClassification` con `num_labels=1`, de modo que su salida es un único valor real por molécula (logit continuo), típicamente interpretable como una predicción de un ensayo de actividad o propiedad fisicoquímica.

El modelo tiene 152.936.449 parámetros en safetensors (unos 0,6 GB en el repositorio) y una ventana de entrada práctica de 128 tokens SMILES según el ejemplo de uso de su model card. Su relevancia es operativa: permite filtrar, priorizar o puntuar librerías de compuestos dentro de pipelines de descubrimiento de fármacos y quimioinformática, sustituyendo cribados experimentales costosos por una primera estimación rápida en GPU o CPU.

La ficha se apoya exclusivamente en los metadatos del Hub y en la model card; no hay información publicada sobre el conjunto de datos de ajuste, el ensayo objetivo, ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa (transformer encoder, fine-tuning de `Derify/ChemBERTa-druglike`) |
| Parametros totales | 152.936.449 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible oficialmente; el ejemplo de la model card usa `max_length=128` |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento; cuantización a 8/4 bits posible vía herramientas externas) |
| Idiomas soportados | no disponibles (el dominio de entrada son cadenas SMILES, no lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification con regresión escalar (`num_labels=1`) |
| Tamano del repositorio | 0,6 GB |
| Libreria | transformers |
| Compatibilidad | text-embeddings-inference, endpoints_compatible |
| Creado / actualizado | 2026-12-24 |

## Arquitectura y entrenamiento

El modelo sigue la familia RoBERTa de tipo encoder-only. Se inicializa desde `Derify/ChemBERTa-druglike`, un checkpoint ChemBERTa que tokeniza SMILES mediante un vocabulario específico de química en lugar de un tokenizador BPE de lenguaje natural. La cabeza de clasificación se sustituye por una regresión escalar (`num_labels=1`), por lo que la salida de `model(**batch).logits` tiene forma `(len(smiles), 1)` y representa una predicción continua, no una probabilidad calibrada.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de ajuste, el tipo de ensayo modelado (por ejemplo, IC50, solubilidad o permeabilidad) ni sobre el uso de técnicas de alineación como RLHF o DPO. Tampoco consta la aplicación de decodificación especulativa ni mecanismos híbridos de atención: se trata de atención estándar de RoBERTa con los 152,9 millones de parámetros habituales de la arquitectura base (~125M) más cabecera y embeddings ampliados.

## Capacidades

- Regresión sobre moléculas: predice un valor numérico continuo a partir de un SMILES.
- Clasificación en sentido amplio: al ser `AutoModelForSequenceClassification`, permite reutilizar el encoder con otras cabeceras o umbralizar el escalar para tareas binarias.
- Procesamiento por lotes: el ejemplo oficial usa `padding=True`, `truncation=True`, `max_length=128`, lo que permite inferencia vectorizada sobre listas de compuestos.
- Integración con el ecosistema `transformers` y con `text-embeddings-inference` / endpoints compatibles.
- Extracción de representaciones: al ser un encoder, puede usarse la última capa oculta como embedding molecular para búsqueda de similitud o clustering.
- No dispone de generación de texto, razonamiento multi-paso, tool calling, agentes, visión, audio ni capacidades multilingües de lenguaje natural.

## Casos de uso

- Cribado virtual de librerías de compuestos: pasar lotes de SMILES por el modelo y ordenar por el valor escalar para priorizar los candidatos a sintetizar o ensayar experimentalmente.
- Enriquecimiento de bases de datos químicas: puntuar registros de un catálogo interno con una predicción de propiedad y almacenar el resultado como columna numérica para consultas posteriores.
- Modelos de ensemble: combinar la predicción escalar con descriptores clásicos (por ejemplo, RDKit) en un meta-modelo de QSAR.
- Selección de compuestos en pipelines de diseño generativo: usar la salida como función de recompensa o filtro en bucles de generación de moléculas.
- Análisis de similitud: extraer embeddings del encoder y aplicar k-NN o clustering sobre familias estructurales.
- Prototipado rápido con la API de inferencia de Hugging Face: el tag `endpoints_compatible` permite desplegar el modelo sin infraestructura propia.
- Automatización interna de quimioinformática: ejecutar el modelo en CPU en un servidor de back-office (los 152,9M de parámetros en fp32 rondan los 0,6 GB) para puntuaciones no críticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 0,6 GB en fp32 para los pesos (152,9M parámetros × 4 bytes) y aproximadamente 1,2-1,5 GB de pico contando activaciones con batches moderados; en fp16 el peso cae a ~0,3 GB.
- GPU recomendadas: cualquiera con al menos 2-4 GB de VRAM; funciona bien en RTX 3060, RTX 4090, A100 o H100, aunque estas últimas son sobredimensionadas para un encoder de este tamaño.
- GPU de consumo: cabe holgadamente en cualquier GPU de consumo moderna (GTX 1660 en adelante); también es viable en CPU con latencias aceptables para lotes pequeños.
- Despliegue: compatible con `transformers`, `text-embeddings-inference` y endpoints compatibles del Hub; para despliegues de alto rendimiento encaja en vLLM/TGI o en un servidor FastAPI propio con batching dinámico. La model card no menciona soporte GGUF/llama.cpp, aunque la cuantización a 8/4 bits es posible con herramientas externas.
- Latencia y throughput: no disponibles; al ser un encoder de ~153M de parámetros y entradas de hasta 128 tokens, se espera throughput alto en GPU, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| molecule-property-model-r44741572 | 152.936.449 | no disponible (uso a 128 tokens en el ejemplo) | Regresion escalar sobre SMILES | Apache 2.0 | Hugging Face |
| Derify/ChemBERTa-druglike (base) | no disponible | no disponible | Embeddings / prediccion de propiedades | no disponible (heredada del original) | Hugging Face |
| ChemBERTa-2 (DeepChem) | ~44M a ~77M segun variante | 512 tokens | MLM y predicciones moleculares | no disponible (MIT en algunas variantes) | Hugging Face |

La comparativa se limita a los modelos citados en la model card; no se dispone de cifras de rendimiento para contrastar. El modelo aquí descrito tiene más parámetros que las variantes típicas de ChemBERTa-2, lo que implica mayor coste de inferencia y memoria, pero no se puede afirmar superioridad sin benchmarks públicos.

## Limitaciones y advertencias

- Alucinacion y precisión: al ser un modelo de regresión escalar, no tiene forma de expresar incertidumbre ni de abstenerse; la salida siempre es un número, incluso para SMILES inválidos o fuera de distribución.
- Conjunto de entrenamiento desconocido: no se especifica qué ensayo o propiedad predice ni la distribución de los datos de ajuste, por lo que la interpretación del valor de salida es ambigua sin documentación adicional.
- Riesgo de sobreajuste al dominio: al derivar de ChemBERTa-druglike, el modelo puede degradarse en clases químicas poco representadas en el dataset original (moléculas inorgánicas, polímeros, compuestosorganometálicos).
- Truncamiento de SMILES: el ejemplo oficial usa `max_length=128`; moléculas grandes que superen ese límite serán truncadas y perderán información estructural.
- Sesgos heredados: ChemBERTa se entrena con datasets públicos de moléculas, con sobrerrepresentación de compuestos sintéticos de farmacotecas académicas y comerciales.
- Licencia Apache 2.0: permite uso comercial y modificación, pero no se aclaran las condiciones de la licencia del modelo base `Derify/ChemBERTa-druglike`, que conviene verificar antes de un uso en producción.
- Metadatos incompletos: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria; se recomienda evaluar con un conjunto propio antes de integrarlo en decisiones experimentales.
- No apto para decisiones clínicas o regulatorias sin validación experimental adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hf-index-slots/molecule-property-model-r44741572
- Modelo base: https://huggingface.co/Derify/ChemBERTa-druglike
- Repositorio ChemBERTa (DeepChem): https://github.com/deepchem/chemberta
- Documentación de `AutoModelForSequenceClassification`: https://huggingface.co/docs/transformers/model_doc/auto
- Text Embeddings Inference: https://huggingface.co/docs/text-embeddings-inference
- No se han encontrado papers, blogs ni demos adicionales en la búsqueda web realizada.
