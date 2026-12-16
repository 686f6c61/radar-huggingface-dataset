# grapeV-ai/Qwen4-35B-A3B-PLE-GGUF

## Resumen

Qwen4-35B-A3B-PLE-GGUF es una conversión al formato GGUF del modelo Qwen4-35B-A3B de Alibaba Cloud, publicada por el usuario grapeV-ai. La particularidad de esta conversión es que separa el modelo principal del componente PLE (n-gram parcial, según la model card) en dos ficheros GGUF independientes, de modo que el usuario puede seleccionar el PLE mediante el argumento `--ple` en el momento de la inferencia. El repositorio ocupa 237,7 GB y declara 35.896.231.808 parámetros en los metadatos del Hub.

El modelo subyacente es un transformer de tipo Mixture of Experts (MoE) con 35B parámetros totales y aproximadamente 3B activos por token, según la nomenclatura A3B. Esta conversión está orientada a la inferencia local con llama.cpp y similares, y la matriz de importancia (imatrix) se generó con el dataset TFMC/imatrix-dataset-for-japanese-llm, lo que indica un sesgo explícito hacia la calidad en japonés.

La relevancia de esta ficha es limitada: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, no incluye model card detallada con benchmarks ni especificaciones completas, y la información disponible procede casi exclusivamente de los metadatos del Hub y de una model card muy breve en japonés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), según la nomenclatura A3B del modelo base |
| Parametros totales | 35.896.231.808 (metadatos del Hub) |
| Parametros activos | Aproximadamente 3B (deducido de la nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (el repositorio contiene múltiples ficheros GGUF; no se detallan los niveles de cuantización) |
| Idiomas soportados | No disponibles (la imatrix se generó con un dataset centrado en japonés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, con el componente PLE separado en un fichero adicional |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base más allá de su nombre. Por la nomenclatura Qwen4-35B-A3B se deduce que se trata de un transformer con capas de mezcla de expertos (MoE) de 35B parámetros totales y unos 3B activos por token, pero no hay confirmación explícita en la información proporcionada. Tampoco se detallan los datos de entrenamiento, el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación técnica de esta conversión concreta es la separación del componente PLE (n-gram parcial) en un GGUF independiente, seleccionable en tiempo de ejecución mediante el argumento `--ple`. La imatrix utilizada para la cuantización se generó con el dataset TFMC/imatrix-dataset-for-japanese-llm, que contiene una proporción elevada de japonés, por lo que la cuantización está optimizada para preservar la calidad en ese idioma.

## Capacidades

- Generación de texto conversacional (el repositorio está etiquetado como "conversational").
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- Inferencia local mediante llama.cpp y herramientas compatibles con GGUF.
- Selección del componente PLE en tiempo de inferencia mediante `--ple`.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento.
- No se documentan capacidades multilingües explícitas; la imatrix sugiere un enfoque en japonés.

## Casos de uso

- Inferencia local en estaciones de trabajo con GPU de gran memoria: el formato GGUF permite ejecutar el modelo con llama.cpp en equipos con VRAM suficiente o con descarga parcial a RAM, útil para prototipos sin depender de la nube.
- Evaluación de cuantizaciones GGUF: el repositorio incluye varios ficheros GGUF, lo que permite comparar calidad y velocidad entre niveles de cuantización en un mismo modelo.
- Procesamiento de texto en japonés: la imatrix generada con un dataset centrado en japonés hace que esta conversión sea adecuada para tareas en ese idioma, siempre que se valide la calidad empíricamente.
- Experimentación con separación de componentes: la posibilidad de cargar el PLE por separado permite estudiar el impacto de ese componente en la inferencia y en la calidad de salida.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 facilita el uso comercial, sujeto a las obligaciones de atribución.
- Integración en pipelines conversacionales: la etiqueta "conversational" y la compatibilidad con endpoints sugieren su uso en servicios de chat, aunque no hay documentación de contexto máximo ni de rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Con 35,9B parámetros totales, la inferencia completa en GPU requiere del orden de decenas de GB de VRAM según la cuantización; no hay cifras confirmadas.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del modelo y del repositorio (237,7 GB) sugiere que no cabe en GPU de consumo sin cuantización agresiva o descarga a RAM.
- Opciones de despliegue: llama.cpp (formato GGUF y argumento `--ple`), y cualquier herramienta compatible con GGUF. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la información proporcionada. La comparación se limita a parámetros y licencia.

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-PLE-GGUF (esta ficha) | 35,9B | No disponible | Apache 2.0 | GGUF en Hugging Face, 0 descargas |
| Qwen4-35B-A3B (modelo base) | No disponible en la información | No disponible | No disponible en la información | Referenciado en la model card |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La model card es muy breve y está en japonés; no documenta contexto, idiomas, benchmarks ni detalles de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de uso ni validación comunitaria.
- La imatrix está sesgada hacia el japonés; la calidad en otros idiomas puede degradarse respecto a una cuantización genérica.
- No se confirma el número de parámetros activos ni la arquitectura exacta; la deducción de MoE con 3B activos proviene solo de la nomenclatura.
- Riesgo de alucinación no evaluado; no hay datos de benchmarks.
- La licencia Apache 2.0 permite uso comercial con obligaciones de atribución, pero el modelo base puede tener condiciones adicionales no reflejadas en esta conversión.
- El tamaño del repositorio (237,7 GB) implica requisitos de almacenamiento elevados y tiempos de descarga largos.
- No hay información sobre latencia, throughput ni requisitos de hardware verificados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/grapeV-ai/Qwen4-35B-A3B-PLE-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de imatrix: https://huggingface.co/datasets/TFMC/imatrix-dataset-for-japanese-llm
