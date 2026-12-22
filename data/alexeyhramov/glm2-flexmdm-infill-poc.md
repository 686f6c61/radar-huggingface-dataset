# alexeyhramov/gLM2-FlexMDM-infill-poc

## Resumen

gLM2-FlexMDM-infill-poc es un modelo de extracción de características para genómica y metagenómica desarrollado por alexeyhramov, derivado de gLM2-FlexMDM, que a su vez parte de gLM2-clean y de la familia gLM2 de Tatta Bio. Se trata de una prueba de concepto (proof of concept) en la que se aplica la receta de infilling de FlexMDM sobre un modelo gLM2 adaptado a difusión enmascarada, con el objetivo de demostrar que el infilling funciona en esta arquitectura.

El modelo cuenta con aproximadamente 793,6 millones de parámetros en pesos y se distribuye en formato safetensors con código personalizado (custom_code) bajo licencia Apache 2.0. El entrenamiento consistió en 400 pasos sobre 12.800 ejemplos del dataset OMG_screened, unas 22 minutos en una única A100, corrompiendo únicamente un tramo aleatorio de cada ejemplo y marcándolo con etiquetas sep en ambos extremos.

Es relevante ahora porque explora una dirección poco habitual en modelos genómicos: la combinación de difusión enmascarada de orden arbitrario y longitud flexible (FlexMDM) con modelos de lenguaje genómico tipo gLM2, lo que abre la puerta a tareas de infilling y generación condicionada en secuencias de ADN y metagenomas. No obstante, el propio autor advierte de que no es un modelo utilizable en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gLM2 adaptado a difusión enmascarada (FlexMDM), transformer con código personalizado |
| Parametros totales | 793.589.761 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de secuencias genómicas, no de lenguaje natural) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de gLM2-FlexMDM, un gLM2 retroadaptado desde gLM2-clean a un esquema de difusión enmascarada de orden arbitrario y longitud flexible (FlexMDM, arXiv:2509.01025). Sobre esa base se aplicó la receta de infilling de FlexMDM: en cada ejemplo del dataset OMG_screened se corrompe únicamente un tramo aleatorio de la secuencia, delimitado por etiquetas sep en ambos extremos, de modo que el modelo aprende a reconstruir el contenido enmascarado condicionado por el contexto flanqueante.

El ajuste fue muy corto: 400 pasos, 12.800 ejemplos, aproximadamente 22 minutos en una sola GPU A100. No se reportan detalles sobre el número total de tokens de entrenamiento, la composición completa del dataset más allá de OMG_screened, ni si se aplicaron técnicas de alineación como RLHF o DPO. La innovación técnica principal es demostrar que el infilling de FlexMDM es viable sobre un backbone gLM2, lo que habilita tareas de reconstrucción y generación condicionada en secuencias genómicas.

## Capacidades

- Extracción de características sobre secuencias genómicas y metagenómicas (pipeline feature-extraction).
- Infilling de tramos de secuencia delimitados por etiquetas sep, gracias al entrenamiento con difusión enmascarada.
- Modelado de orden arbitrario y longitud flexible de secuencias, heredado de FlexMDM.
- Procesamiento de secuencias de ADN y metagenomas del corpus OMG.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión ni audio.
- No se documenta soporte de tool calling, function calling ni comportamiento de agentes.
- No se documenta capacidad multilingüe en el sentido de lenguas naturales.

## Casos de uso

- Investigación exploratoria en infilling genómico: usar el modelo para reconstruir tramos enmascarados de secuencias y evaluar la viabilidad de FlexMDM sobre backbones gLM2 en experimentos controlados.
- Extracción de embeddings para análisis metagenómico: emplear el pipeline feature-extraction para obtener representaciones de fragmentos de ADN en tareas de clasificación o agrupamiento, siempre como paso previo a validación experimental.
- Reproducción de la prueba de concepto: replicar el ajuste de 400 pasos sobre OMG_screened para verificar los resultados del autor y servir de base a experimentos propios.
- Estudio de métodos de difusión enmascarada aplicados a biología computacional: comparar el comportamiento del infilling frente a modelos autorregresivos gLM2 en tareas de reconstrucción.
- Generación condicionada de secuencias en entornos de investigación: explorar cómo el modelo completa regiones flanqueadas por contexto conocido, con fines de análisis y no de producción.
- Base para ajustes posteriores: partir de estos pesos como inicialización en proyectos que requieran un gLM2 con capacidad de infilling antes de entrenamientos más largos y con más datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 3,2 GB en precisión completa según el tamaño del repositorio; en fp16 aproximadamente 1,6 GB de pesos, más memoria de activaciones no especificada.
- GPU recomendadas: el autor entrenó en una única A100; para inferencia caben GPUs consumer con 8 GB o más de VRAM.
- Cabe en GPU consumer: sí, en tarjetas con al menos 8 GB de VRAM en fp16, aunque no se han publicado mediciones de latencia.
- Opciones de despliegue: transformers con custom_code; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gLM2-FlexMDM-infill-poc | 793,6 M | no disponible | Infilling genómico (PoC) | Apache 2.0 | Hugging Face |
| gLM2-FlexMDM | no disponible | no disponible | Difusión enmascarada genómica | no disponible | Hugging Face (alexeyhramov) |
| gLM2-clean | no disponible | no disponible | Modelo genómico base | no disponible | Hugging Face (alexeyhramov) |
| gLM2_650M (Tatta Bio) | 650 M | no disponible | Modelado de lenguaje genómico | no disponible | Hugging Face (tattabio) |

## Limitaciones y advertencias

- El autor indica explícitamente que es una prueba de concepto y no un modelo utilizable; no debe emplearse en producción.
- El entrenamiento fue de solo 400 pasos y 12.800 ejemplos, por lo que la calidad del infilling no está garantizada fuera del régimen de prueba.
- No hay benchmarks publicados que respalden el rendimiento.
- Sesgos conocidos: no documentados, aunque el modelo hereda los sesgos del corpus OMG_screened y de los modelos base.
- Riesgo de alucinación en la reconstrucción de secuencias: el modelo puede generar contenido plausible pero biológicamente incorrecto; requiere validación experimental.
- Limitaciones de contexto e idioma: no se especifica longitud de contexto; el modelo opera sobre secuencias genómicas, no sobre lenguaje natural.
- Licencia Apache 2.0 permite uso comercial, pero al ser un PoC sin garantías de calidad, su uso comercial no está recomendado.
- Requiere código personalizado (custom_code) para cargarse en transformers, lo que puede complicar la integración en pipelines estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexeyhramov/gLM2-FlexMDM-infill-poc
- Modelo base gLM2-FlexMDM: https://huggingface.co/alexeyhramov/gLM2-FlexMDM
- gLM2-clean: https://huggingface.co/alexeyhramov/gLM2-clean
- Dataset OMG_screened: https://huggingface.co/datasets/alexeyhramov/OMG_screened
- Paper FlexMDM (arXiv:2509.01025): https://doi.org/10.48550/arXiv.2509.01025
- Paper OMG dataset (bioRxiv): https://doi.org/10.1101/2024.08.14.607850
- gLM2_650M de Tatta Bio: https://huggingface.co/tattabio/gLM2_650M
