# grapeV-ai/Inkling-2-Mini-GGUF

## Resumen

Inkling-2-Mini es un modelo de lenguaje open source desarrollado por Thinking Machines Lab, Inc. que se presenta como el primer modelo OSS en adoptar una arquitectura de Looped Transformer (transformer con bucles de iteracion). El repositorio analizado, grapeV-ai/Inkling-2-Mini-GGUF, es una conversion a formato GGUF del modelo original, realizada por el usuario grapeV-ai, que anade cuantizaciones optimizadas mediante imatrix con enfasis en el idioma japones.

El modelo cuenta con aproximadamente 26.070 millones de parametros (26,07 B) segun los metadatos del Hub, y el repositorio GGUF ocupa 163,1 GB, lo que indica la presencia de multiples variantes de cuantizacion dentro del mismo repositorio. La licencia es Apache 2.0, complementada con una politica de uso aceptable del modelo (Model Acceptable Use Policy) definida por el desarrollador original.

La relevancia de esta ficha radica en dos factores: por un lado, la novedad arquitectonica del Looped Transformer, que propone reutilizar bloques del modelo en pasadas iterativas para aumentar la profundidad efectiva sin incrementar proporcionalmente el numero de parametros; por otro, la existencia de una conversion GGUF con imatrix orientada al japones, lo que facilita el despliegue en entornos de inferencia local. La informacion publica disponible es limitada: no se detallan la longitud de contexto, los idiomas soportados ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer (transformer con bucles de iteracion) |
| Parametros totales | 26.070.385.152 (26,07 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix (variantes concretas no disponibles) |
| Idiomas soportados | no disponible (la imatrix esta optimizada para japones) |
| Licencia | Apache 2.0, sujeta a Model Acceptable Use Policy |
| Formato de pesos | GGUF (repo de 163,1 GB con multiples cuantizaciones) |

## Arquitectura y entrenamiento

La arquitectura declarada es un Looped Transformer, una variante que aplica iterativamente un mismo conjunto de bloques transformer sobre la representacion latente. Este diseno busca incrementar la profundidad efectiva del modelo, y por tanto su capacidad de razonamiento, sin escalar linealmente el numero de parametros. El modelo original es Inkling-2-Mini, publicado por Thinking Machines Lab, Inc., y se presenta como el primer modelo de lenguaje OSS que emplea esta arquitectura.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO u otras fases de alineacion. La conversion GGUF ha utilizado el dataset TFMC/imatrix-dataset-for-japanese-llm para calcular la matriz de importancia (imatrix), con el objetivo de preservar la calidad en japones tras la cuantizacion. No se han publicado detalles sobre innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional: el tag "conversational" del repositorio indica un uso orientado a dialogos multi-turno.
- Razonamiento iterativo: la arquitectura de bucles podria favorecer tareas que requieren pasos de computo repetidos, aunque no hay evaluaciones publicadas que lo confirmen.
- Capacidades multilingues: no documentadas de forma oficial; la imatrix empleada sugiere un interes especial por el japones.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue local de un LLM de 26 B en hardware de gama alta para consumer: las cuantizaciones GGUF permiten ejecutar el modelo con llama.cpp u Ollama en GPUs con 24 GB o en configuraciones multi-GPU, sin depender de APIs externas.
- Procesamiento de texto en japones: la imatrix calculada sobre un dataset con abundante japones hace que esta conversion sea adecuada para tareas de generacion y resumen en dicho idioma, con menor degradacion por cuantizacion.
- Asistentes conversacionales autoalojados: el tag "conversational" y el formato GGUF lo hacen apto para integrarse en interfaces de chat locales (por ejemplo, con Ollama o llama.cpp server) en entornos con requisitos de privacidad.
- Experimentacion e investigacion sobre Looped Transformers: al ser una de las primeras implementaciones OSS de esta arquitectura, sirve para estudiar el comportamiento de los bucles de iteracion en tareas de razonamiento.
- Prototipado de pipelines de generacion de texto en estaciones de trabajo: la licencia Apache 2.0 facilita su uso en pruebas internas y productos comerciales, siempre que se respete la politica de uso aceptable.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye varias variantes GGUF, lo que permite medir el impacto de la cuantizacion con imatrix frente a metodos estandar en un modelo de 26 B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: para 26 B de parametros, una cuantizacion Q4 requiere aproximadamente 15-17 GB, Q5 en torno a 18-20 GB, Q6 cerca de 22-24 GB y Q8 alrededor de 28-30 GB. Los pesos en precision completa (FP16) superarian los 50 GB.
- GPU recomendadas: A100 80 GB o H100 para FP16 y cuantizaciones altas; RTX 4090 (24 GB) para Q4 y Q5 con contexto moderado; configuraciones multi-GPU (por ejemplo, 2x RTX 3090/4090) para Q6 y Q8.
- Cabe en GPU consumer: si, en tarjetas con 24 GB o mas usando cuantizaciones Q4/Q5; con 16 GB solo mediante cuantizaciones mas agresivas (Q3 o inferiores) o descarga parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el tag "endpoints_compatible" sugiere integracion con endpoints tipo API.
- Latencia y throughput: no disponibles; dependeran de la GPU, la cuantizacion y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Formato |
|---|---|---|---|---|---|
| Inkling-2-Mini (esta ficha) | 26,07 B | no disponible | Looped Transformer | Apache 2.0 | GGUF |
| Alternativas de ~27 B (por ejemplo, Gemma 2 27B) | ~27 B | no disponible en esta ficha | Transformer denso | Licencia propia | safetensors, GGUF |
| Alternativas de ~24 B (por ejemplo, Mistral Small) | ~24 B | no disponible en esta ficha | Transformer denso | Apache 2.0 | safetensors, GGUF |

No se dispone de datos de rendimiento comparativo para Inkling-2-Mini, por lo que la comparativa se limita a parametros, licencia y formato. Los modelos alternativos citados se incluyen como referencia de categoria y sus datos deben verificarse en sus fichas oficiales.

## Limitaciones y advertencias

- Ausencia de benchmarks publicados: no hay evidencia cuantitativa de calidad, razonamiento o codigo frente a modelos comparables.
- Informacion incompleta: se desconocen la longitud de contexto, los idiomas oficialmente soportados y los detalles de entrenamiento y alineacion.
- Riesgo de alucinacion: inherente a los modelos generativos; sin datos de evaluacion no puede acotarse su magnitud.
- Sesgos: no documentados; la imatrix orientada a japones puede introducir un sesgo de dominio linguistico en la cuantizacion.
- Licencia: Apache 2.0 permite uso comercial, pero el autor exige cumplir la Model Acceptable Use Policy de Thinking Machines Lab, que puede imponer restricciones adicionales.
- Repositorio con 0 descargas y 0 likes: no hay validacion de la comunidad ni informes de calidad sobre esta conversion concreta.
- La arquitectura Looped Transformer es novedosa y su soporte en herramientas de inferencia puede ser limitado o requerir versiones recientes.

## Enlaces

- Repositorio GGUF: https://huggingface.co/grapeV-ai/Inkling-2-Mini-GGUF
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset imatrix: https://huggingface.co/datasets/TFMC/imatrix-dataset-for-japanese-llm
- Politica de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
