# alexeyhramov/gLM2-clean

## Resumen

gLM2-clean es un modelo de lenguaje genomico de 650 millones de parametros entrenado desde pesos aleatorios sobre el corpus OMG_screened, una version del conjunto de datos OMG (Open MetaGenomic corpus) en la que se han excluido scaffolds problematicos mediante cribado de patogenos y se ha dividido por homologia para evitar que duplicados cercanos crucen entre entrenamiento y validacion. Lo desarrolla alexeyhramov y sigue la arquitectura, el tokenizador, el objetivo de modelado de lenguaje enmascarado (30 % de enmascaramiento) y los hiperparametros de gLM2, usando FlashAttention-2 para la atencion.

El modelo es relevante porque sirve como base para el ajuste fino de las variantes gLM2-AR, gLM2-MDM y gLM2-FlexMDM, y porque introduce controles de contaminacion (cribado de patogenos y division por homologia) que no estaban presentes en el gLM2 original. Se distribuye en formato safetensors bajo licencia Apache 2.0, con un tamano de repositorio de 2,7 GB y 670.613.760 parametros segun los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo gLM2 (codigo personalizado, `custom_code`) |
| Parametros totales | 670.613.760 (~650 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de secuencias genomicas, no de lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, pipeline `fill-mask`) |

## Arquitectura y entrenamiento

gLM2-clean es un transformer de tipo masked language model entrenado desde inicializacion aleatoria (no es un ajuste fino de gLM2_650M) sobre el corpus OMG_screened. La arquitectura, el tokenizador, el objetivo de modelado de lenguaje enmascarado con una tasa de enmascaramiento del 30 % y los hiperparametros replican los de gLM2, y la atencion utiliza FlashAttention-2. El pipeline declarado en el Hub es `fill-mask`, coherente con el objetivo de enmascaramiento de tokens genomicos.

La innovacion principal respecto al gLM2 original esta en los datos: OMG_screened excluye scaffolds de preocupacion mediante cribado de patogenos y divide el corpus por homologia, de modo que los casi duplicados nunca cruzan entre el conjunto de entrenamiento y el de retencion. No se indica en la informacion disponible el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO (poco probable en un modelo de enmascaramiento genomico).

## Capacidades

- Modelado de lenguaje enmascarado sobre secuencias genomicas y metagenomicas (relleno de tokens enmascarados, pipeline `fill-mask`).
- Representaciones contextuales de ADN/proteinas derivadas del corpus OMG, utilizables como encoder para tareas downstream.
- Punto de partida para ajuste fino en las variantes gLM2-AR, gLM2-MDM y gLM2-FlexMDM.
- No es un modelo de chat ni de generacion autoregresiva de texto: no se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingues ni de vision o audio.

## Casos de uso

- Anotacion de genomas metagenomicos: usar el modelo como `fill-mask` para predecir tokens genomicos enmascarados y evaluar regiones funcionales o motivos en contigs de metagenomas, aprovechando que el entrenamiento excluyo scaffolds patogenos.
- Extraccion de embeddings para clasificacion taxonomica: generar representaciones de secuencias con el encoder y entrenar clasificadores ligeros sobre ellas, beneficiandose de la division por homologia que reduce la fuga de datos en la evaluacion.
- Deteccion de contaminacion en ensamblajes: comparar la probabilidad asignada por el modelo a scaffolds sospechosos frente a secuencias de referencia, como filtro complementario al cribado de patogenos.
- Ajuste fino para tareas especificas de genomica: partir de este checkpoint como base para entrenar modelos de prediccion de funciones genicas o de regiones regulatorias, tal como se hace con las variantes gLM2-AR, gLM2-MDM y gLM2-FlexMDM.
- Investigacion en modelado de lenguaje genomico: reproducir o comparar el efecto del cribado de patogenos y la division por homologia frente al gLM2_650M original en tareas de validacion.
- Generacion de candidatos en diseno de sondas o primers: puntuar secuencias candidatas mediante la probabilidad de tokens enmascarados para priorizar variantes, siempre con validacion experimental posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 1,4 GB para los pesos (670,6 M de parametros) mas memoria de activaciones y contexto, en torno a 2-4 GB en funcion de la longitud de secuencia.
- En cuantizacion de 8 bits: alrededor de 0,7 GB de pesos; en 4 bits, alrededor de 0,4 GB (estimacion, no documentada por el autor).
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM (RTX 3060, RTX 4070, RTX 4090) es suficiente para inferencia; para entrenamiento o ajuste fino se recomiendan A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 8 GB o mas.
- Opciones de despliegue: transformers con `trust_remote_code=True` (el modelo usa `custom_code`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gLM2-clean (este) | 670,6 M | no disponible | MLM genomico (30 % masking) | Apache 2.0 | Hugging Face |
| gLM2_650M (tattabio) | ~650 M | no disponible | MLM genomico | no disponible en la informacion | Hugging Face |
| gLM2-AR / gLM2-MDM / gLM2-FlexMDM | no disponible | no disponible | Variantes ajustadas desde gLM2-clean | no disponible en la informacion | derivadas de este checkpoint |

gLM2-clean se diferencia de gLM2_650M principalmente en el corpus de entrenamiento (OMG_screened con cribado de patogenos y division por homologia) y en que se entrena desde pesos aleatorios en lugar de reutilizar los pesos originales. No se dispone de datos de rendimiento comparativo entre ambos.

## Limitaciones y advertencias

- Modelo de dominio especifico (genomica y metagenomica): no es util para tareas de lenguaje natural, codigo o conversacion.
- No se documenta la longitud de contexto soportada, lo que limita el diseno de pipelines con secuencias largas.
- Riesgo de alucinacion en el sentido de predicciones de tokens genomicos plausibles pero incorrectas; cualquier uso en anotacion funcional requiere validacion experimental.
- No se documentan sesgos conocidos ni evaluaciones de sesgo; el cribado de patogenos puede introducir sesgos de cobertura sobre taxones excluidos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del autor.
- El modelo tiene 30 descargas y 0 likes en el Hub, por lo que no hay evidencia comunitaria de robustez en produccion.
- No se documentan cuantizaciones oficiales ni soporte en motores de inferencia optimizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexeyhramov/gLM2-clean
- Dataset OMG_screened: https://huggingface.co/datasets/alexeyhramov/OMG_screened
- gLM2_650M (modelo base de referencia): https://huggingface.co/tattabio/gLM2_650M
- Paper OMG dataset (Cornman et al., 2024): https://doi.org/10.1101/2024.08.14.607850
- FlashAttention-2 (Dao, 2023): https://doi.org/10.48550/arXiv.2307.08691
