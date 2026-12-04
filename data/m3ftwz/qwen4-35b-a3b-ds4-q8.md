# m3ftwz/Qwen4-35B-A3B-DS4-Q8

## Resumen

Qwen4-35B-A3B-DS4-Q8 es una cuantización GGUF del modelo Qwen4-35B-A3B, un transformer de tipo mixture-of-experts (MoE) desarrollado por el equipo Qwen de Alibaba. Esta versión concreta la publica el usuario m3ftwz bajo el nombre de receta "DwarfStar" y combina el tronco del modelo con una capa de predicción multi-token (MTP) y una tabla n-gram en BF16 que se lee bajo demanda desde disco. El objetivo es ofrecer una inferencia de alta fidelidad (Q8_0 en la mayoría de pesos) con un tamaño manejable para equipos con 64 GiB de memoria unificada o GPU equivalentes.

El modelo base tiene 56.376.690.560 parámetros totales según los safetensors originales, aunque el nombre comercial "35B-A3B" indica que activa aproximadamente 3.000 millones de parámetros por token, lo que lo sitúa en la categoría de MoE disperso de gran eficiencia. El repositorio cuantizado ocupa 79,6 GB (74,14 GiB de archivo GGUF), de los cuales 38,15 GiB corresponden a la tabla n-gram respaldada por disco y 35,97 GiB a los pesos empaquetados del tronco y el predictor.

La relevancia de esta ficha radica en que ejemplifica el patrón emergente de cuantizaciones híbridas que separan pesos residentes en memoria de tablas auxiliares en almacenamiento, permitiendo ejecutar modelos de gran tamaño en hardware de consumo. Está pensado para desarrolladores que necesitan desplegar un MoE de calidad casi-BF16 en llama.cpp sin renunciar a las capacidades del checkpoint oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE) con capa MTP y tabla n-gram; incluye componentes DeltaNet e indexer según la model card |
| Parametros totales | 56.376.690.560 (safetensors del modelo base) |
| Parametros activos | Aproximadamente 3.000 millones por token (según la nomenclatura A3B); no confirmado numéricamente en la información disponible |
| Longitud de contexto | No disponible (las pruebas de referencia se hicieron a 512 tokens) |
| Tipos de cuantizacion | Q8_0 (tronco, expertos, atención, DeltaNet, indexer, proyecciones de salida), Q4_K (gate y up del MTP), MXFP4 (down del MTP), BF16 (embeddings y tabla n-gram), F16 (matrices del mezclador hyper-connection), F32 (norms, routers, convoluciones y controles recurrentes) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `Qwen4-35B-A3B-DS4-Q8_0.gguf`) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer de mezcla de expertos con 40 capas de tronco según la model card del cuantizador, e incorpora componentes poco habituales como DeltaNet, un indexer y matrices de mezclador "hyper-connection". Esta combinación sugiere un diseño híbrido que mezcla atención clásica con mecanismos de estado recurrente o atención lineal, aunque la información proporcionada no detalla la proporción ni la función exacta de cada bloque. La capa MTP (multi-token prediction) añade un predictor que permite generar varios tokens por paso de decodificación, una técnica de decodificación especulativa integrada en el propio modelo.

El entrenamiento del modelo base no está documentado en la información disponible: no se especifica el número de tokens, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste por preferencias. La cuantización DwarfStar, por su parte, sigue una receta mixta que prioriza Q8_0 para los pesos sensibles y recurre a Q4_K y MXFP4 solo en las proyecciones del MTP, manteniendo embeddings y tabla n-gram en BF16 para preservar la fidelidad del vocabulario y del predictor. La tabla n-gram se almacena en disco y se lee bajo demanda, lo que reduce la presión sobre la VRAM a costa de requerir un SSD local con latencia baja.

## Capacidades

- Generación de texto conversacional y de propósito general, con pipeline declarado `text-generation` y tag `conversational`.
- Razonamiento multi-paso y decodificación especulativa mediante la capa MTP integrada.
- Soporte de mezcla de expertos con activación dispersa, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamaño.
- Capacidades multilingües: no confirmadas en la información disponible.
- Tool calling y function calling: no confirmado en la información disponible.
- Capacidades de agente autónomo: no confirmadas en la información disponible.
- Visión, audio o modalidades adicionales: no disponibles; el modelo se declara exclusivamente de texto.
- Modo "thinking" o etiquetas think: no mencionado en la model card.

## Casos de uso

- Despliegue local de un MoE de gran calidad en estaciones de trabajo con 64 GiB de memoria unificada: la receta Q8_0 permite ejecutar el tronco casi sin pérdida de fidelidad en un Apple M3 Max, tal como valida el autor en su runner de referencia con llama.cpp y Metal.
- Servicio de generación de texto en producción con llama.cpp: al estar en formato GGUF y usar la revisión 74e7f44 de llama.cpp, se integra directamente en servidores compatibles con la API de endpoints y permite servir conversaciones multi-turno sin necesidad de infraestructura GPU dedicada.
- Prototipado de aplicaciones conversacionales que requieren alta fidelidad de vocabulario: los embeddings y la tabla n-gram en BF16 preservan la tokenización original, lo que es útil en tareas de generación con vocabulario especializado o dominios técnicos.
- Investigación sobre decodificación especulativa: la capa MTP empaquetada permite estudiar el impacto del multi-token prediction en latencia y calidad sin necesidad de reentrenar el modelo.
- Evaluación comparativa de cuantizaciones: al publicar hashes SHA-256 y un informe de verificación con hashes por payload, el repositorio sirve como referencia reproducible para medir la degradación de Q8_0 frente a BF16 en un MoE de 56B.
- Experimentación con arquitecturas híbridas: la presencia de DeltaNet, indexer y hyper-connection mixer convierte este checkpoint en un banco de pruebas para estudiar cómo se comportan estos componentes bajo cuantización mixta.
- Generación de texto en entornos con almacenamiento rápido pero VRAM limitada: la tabla n-gram respaldada por SSD permite mantener el archivo completo en disco y cargar solo las porciones necesarias, útil en portátiles con SSD NVMe y GPU de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta pruebas cualitativas de generación de texto corto con y sin el predictor embebido en un M3 Max de 64 GiB con contexto de 512 tokens, sin métricas numéricas de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM o memoria unificada estimada: al menos 36 GiB para los pesos empaquetados del tronco y el predictor (35,97 GiB), más la tabla n-gram de 38,15 GiB si se mantiene residente. El autor valida el funcionamiento en un Apple M3 Max de 64 GiB de memoria unificada.
- GPU recomendadas: para carga completa en memoria, A100 80 GB, H100 80 GB o configuraciones multi-GPU. En consumer, RTX 4090 (24 GB) no es suficiente para el tronco completo en Q8_0; sería necesario recurrir a cuantizaciones más agresivas no incluidas en este repositorio.
- ¿Cabe en GPU de consumo? No en su configuración actual de 74,14 GiB. Cabe en equipos Apple Silicon con 64 GiB o más de memoria unificada, siempre que se acepte el uso de la tabla n-gram desde SSD.
- Opciones de despliegue: llama.cpp (revisión 74e7f44 o superior, con soporte de mapeo de tensores Qwen y conversión de tokenizer), runners compatibles con GGUF y endpoints compatibles con la API declarada. vLLM, TGI y Ollama no están confirmados para este formato mixto.
- Latencia y throughput: no disponibles. El uso de la tabla n-gram desde disco introduce una dependencia fuerte de la latencia del SSD local, que el autor recomienda de tipo local y rápido.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-DS4-Q8 (este) | 56,38 B (MoE, ~3 B activos) | No disponible | Apache 2.0 | GGUF mixto Q8_0/Q4_K/MXFP4/BF16 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 56,38 B (MoE, ~3 B activos) | No disponible | Apache 2.0 | Safetensors BF16 | Hugging Face oficial |
| Otras cuantizaciones GGUF del mismo base | 56,38 B | No disponible | Apache 2.0 | GGUF Q4/Q5/Q6/Q8 estándar | No disponible en la información |

La comparativa se limita al modelo base y a cuantizaciones estándar del mismo, ya que la información proporcionada no incluye datos de rendimiento ni de modelos competidores de otros fabricantes en la misma categoría. No se dispone de métricas para comparar calidad, latencia o throughput entre estas variantes.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente de la calidad de la cuantización.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar que el modelo base Qwen4-35B-A3B mantiene la misma licencia en su checkpoint oficial antes de desplegarlo en producción.
- La tabla n-gram de 38,15 GiB depende de lecturas bajo demanda desde SSD; en almacenamiento lento o con IOPS limitadas, la latencia puede degradarse de forma significativa.
- No hay información sobre sesgos, alucinación, idiomas soportados ni comportamiento en contextos largos más allá de la prueba de 512 tokens realizada por el autor.
- La mezcla de cuantizaciones (Q8_0, Q4_K, MXFP4, BF16, F16, F32) implica que algunas capas del MTP pierden precisión respecto al BF16 original; no se han publicado evaluaciones de la degradación resultante.
- El uso de una revisión concreta de llama.cpp (74e7f44) para el mapeo de tensores y la conversión del tokenizer significa que versiones anteriores pueden no cargar el archivo correctamente.
- No se confirma soporte de tool calling, agentes ni modos de razonamiento extendido, por lo que no debería asumirse en pipelines que dependan de estas capacidades.
- El tamaño del archivo (74,14 GiB) y la necesidad de memoria adicional para contexto, buffers de runtime y sistema operativo hacen inviable el despliegue en GPUs de consumo de 24 GB sin recurrir a otras cuantizaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/m3ftwz/Qwen4-35B-A3B-DS4-Q8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint BF16 de referencia (revisión 849378c8db0d4537b7c6731738147378729d8920): https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Revisión de llama.cpp usada en la verificación: https://github.com/ggml-org/llama.cpp/commit/74e7f44650e264c311e777cd894e24f9847dc050
- Informe de verificación (referenciado en la model card): `./Qwen4-35B-A3B-DS4-Q8_0.gguf.json`
