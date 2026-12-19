# IFM/K2-Horizon-MoVA-36B-A4B

## Resumen

K2-Horizon-MoVA-36B-A4B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por IFM, miembro disperso de la familia K2-Horizon. Combina una arquitectura MoE con atención de tipo Mixture-of-Values (MoVA), almacena 36,2 mil millones de parámetros (37,4 mil millones contando embeddings de entrada y cabeza LM) y activa aproximadamente 4 mil millones por token, lo que permite inferencia con coste computacional de un modelo de 4B.

Su relevancia actual radica en que, según la model card, obtiene resultados de nivel frontera en benchmarks de razonamiento y agentes superando a modelos densos abiertos de unos 30B y a modelos MoE de hasta 15 veces su número total de parámetros, además de competir con modelos cerrados de frontera. Soporta una ventana de contexto nativa de 524.288 tokens (512K), se distribuye con pesos abiertos bajo licencia Apache 2.0 y publica datos de entrenamiento, receta y código de entrenamiento, lo que lo convierte en una opción interesante para investigación reproducible y despliegue en producción con requisitos de memoria moderados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atención Mixture-of-Values (MoVA) |
| Parametros totales | 36,2B (sin embeddings de entrada ni LM head); 37,4B con ellos (37.444.792.020 según metadatos del Hub) |
| Parametros activos | 4B |
| Longitud de contexto | 524.288 tokens (512K) nativos; extendido durante midtraining |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, código personalizado `k2_horizon`) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture-of-Experts con atención Mixture-of-Values (MoVA), una variante de atención que, según la model card, forma parte del diseño característico de la familia K2-Horizon. Con 36,2B parámetros totales y 4B activos por token, el modelo mantiene el coste de inferencia de un 4B denso mientras dispone de la capacidad de representación de un modelo de 36B. El contexto nativo es de 524.288 tokens y se amplió hasta 512K durante la fase de midtraining, de modo que todos los checkpoints posteriores al final de esa fase soportan la ventana completa.

El entrenamiento utiliza los datasets publicados por IFM: TxT360-v2 (pretraining de texto), Code-Reasoning, Math-Reasoning y Pretrain-Behaviors. La model card indica que se publican la receta de datos, el código de entrenamiento (repositorio `ifm-ai/xllm`) y el código de evaluación (`ifm-ai/Eval360`), además de checkpoints intermedios para estudiar la evolución de capacidades a lo largo del entrenamiento. No se detallan en la información disponible el número exacto de tokens de entrenamiento, la composición porcentual del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés, con soporte multi-turno.
- Razonamiento y resolución de problemas, con datasets específicos de Math-Reasoning y Code-Reasoning en el entrenamiento.
- Generación y razonamiento sobre código.
- Capacidades agénticas y de razonamiento multi-paso, según los benchmarks de agentes citados en la model card.
- Ventana de contexto de 512K tokens, adecuada para documentos extensos y conversaciones largas.
- Checkpoints intermedios publicados para análisis de capacidades.
- No se indica soporte de visión, audio, tool calling ni modo de pensamiento explícito en la información disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historial extenso gracias a su ventana de 512K tokens, manteniendo el coste de inferencia de un modelo de 4B activos.
- Análisis de documentos largos: resumen, extracción de información y preguntas y respuestas sobre contratos, informes o bases de código completas que superan ampliamente el contexto de modelos densos de 30B.
- Generación de código en producción: su entrenamiento con Code-Reasoning y su rendimiento en benchmarks de razonamiento lo hacen apto para asistencia de programación y revisión de código en pipelines de desarrollo.
- Agentes autónomos y flujos multi-paso: la model card destaca resultados competitivos en benchmarks agénticos, por lo que es adecuado para tareas que requieren planificación y ejecución encadenada.
- Razonamiento matemático y análisis cuantitativo: con el dataset Math-Reasoning en el entrenamiento, puede emplearse en resolución de problemas y verificación de cálculos.
- Investigación en eficiencia de modelos MoE: la publicación de checkpoints intermedios, datos y código de entrenamiento permite estudiar la evolución de capacidades y reproducir el entrenamiento.
- Despliegue con recursos limitados: al activar 4B parámetros por token, puede servir cargas de trabajo de nivel 36B en infraestructura con menos VRAM que un modelo denso equivalente.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa frente a Nemotron 3 Ultra (550B), Nemotron 3 Super (120B), G9v3-39A5B (39B), Qwen3.6-35B-A3B (35B), Muse Glimmer-30B (30B) y Gemma 4 31B-it (31B). Sin embargo, en la información proporcionada solo se muestran las dos primeras filas (número de parámetros y parámetros activados), por lo que los valores numéricos de los benchmarks no están disponibles.

| Modelo | Params | Params activos |
|---|---|---|
| K2-Horizon-MoVA-36B-A4B | 36B | 4B |
| Nemotron 3 Ultra | 550B | no disponible |
| Nemotron 3 Super | 120B | no disponible |
| G9v3-39A5B | 39B | no disponible |
| Qwen3.6-35B-A3B | 35B | no disponible |
| Muse Glimmer-30B | 30B | no disponible |
| Gemma 4 31B-it | 31B | no disponible |

La model card afirma que el modelo supera a modelos densos abiertos de aproximadamente 30B y a MoE de hasta 15 veces su tamaño total en benchmarks agénticos y de razonamiento, y que compite con modelos cerrados de frontera, pero los resultados concretos por benchmark no se han publicado en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa basada en el tamaño, con pesos en bf16 (37,4B parámetros) se requerirían aproximadamente 75 GB solo para pesos; en cuantización de 8 bits, unos 37 GB; en 4 bits, unos 19 GB, más la caché KV correspondiente a la ventana de contexto utilizada.
- GPU recomendadas: no disponible. Por tamaño de pesos, un despliegue en bf16 requeriría GPUs de clase A100 80GB o H100; en cuantizaciones bajas podría caber en GPUs consumer de 24 GB (RTX 4090) con contexto reducido.
- Opciones de despliegue: la librería indicada es transformers con código personalizado (`k2_horizon`). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Params totales | Params activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| K2-Horizon-MoVA-36B-A4B | 36B (37,4B con embeddings) | 4B | 524.288 tokens | Apache 2.0 | Pesos abiertos en Hugging Face |
| Qwen3.6-35B-A3B | 35B | no disponible | no disponible | no disponible | citado como modelo abierto en la model card |
| G9v3-39A5B | 39B | no disponible | no disponible | no disponible | citado como modelo abierto en la model card |
| Muse Glimmer-30B | 30B | no disponible | no disponible | no disponible | citado como modelo abierto en la model card |
| Gemma 4 31B-it | 31B | no disponible | no disponible | no disponible | citado como modelo abierto en la model card |
| Nemotron 3 Super | 120B | no disponible | no disponible | no disponible | citado como modelo abierto en la model card |

Los datos de contexto, licencia y disponibilidad de los modelos comparables no están disponibles en la información proporcionada. La model card afirma que K2-Horizon-MoVA-36B-A4B supera a estos modelos en benchmarks agénticos y de razonamiento, pero los valores concretos no se han publicado en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no se documenta en la model card; como todo modelo de lenguaje, es un riesgo a considerar en producción.
- Idioma: el modelo solo declara soporte de inglés (`en`), por lo que su rendimiento en castellano u otros idiomas no está garantizado.
- Licencia: Apache 2.0 permite uso comercial con atribución; no se indican restricciones adicionales en la información disponible.
- Código personalizado: requiere `trust_remote_code` o la implementación `k2_horizon` para cargarse con transformers, lo que implica revisar el código antes de ejecutarlo en producción.
- Contexto: aunque la ventana es de 512K tokens, el coste de memoria de la caché KV crece con la longitud del contexto; no se dispone de datos sobre degradación de calidad en contextos muy largos.
- Tamaño del repositorio: 5.167,6 GB, lo que implica un coste de almacenamiento y descarga considerable.
- Benchmarks: los resultados detallados no están disponibles en la información proporcionada, por lo que las afirmaciones de rendimiento de la model card no se han podido verificar.

## Enlaces

- Hugging Face: https://huggingface.co/IFM/K2-Horizon-MoVA-36B-A4B
- Código de entrenamiento: https://github.com/ifm-ai/xllm
- Código de evaluación: https://github.com/ifm-ai/Eval360
- Datos de entrenamiento: https://github.com/ifm-ai/DATA_NAVIGATOR
- Paper (arXiv): arxiv:2611.21003
