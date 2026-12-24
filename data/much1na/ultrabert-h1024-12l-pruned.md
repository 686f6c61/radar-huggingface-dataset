# much1na/ultrabert-h1024-12L-pruned

## Resumen

ultrabert-h1024-12L-pruned es un modelo de lenguaje basado en arquitectura encoder de tipo transformer, derivado de dmis-lab/UltraBERT-380M mediante poda estructural. El autor, much1na, ha reducido el modelo original de 24 capas a 12, conservando únicamente las capas impares, lo que da como resultado un encoder de aproximadamente 214 millones de parámetros y un total de 266.363.904 parámetros en los pesos publicados.

El modelo está orientado a la tarea de fill-mask (predicción de tokens enmascarados) y se distribuye en formato safetensors con código personalizado (custom_code), lo que implica que requiere confiar en código remoto para su carga en transformers. Su relevancia radica en ser un experimento de compresión de un modelo base de 380M de parámetros, útil para estudiar el impacto de la poda sin reentrenamiento en tareas de representación del lenguaje.

La ficha se basa exclusivamente en los metadatos del Hub y en la model card del autor, que es muy escueta. No se han publicado datos de entrenamiento detallados, benchmarks ni documentación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (UltraBERT), podado de 24 a 12 capas (capas impares conservadas) |
| Parametros totales | 266.363.904 (encoder de ~214M según la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan versiones GGUF u otras) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (requiere custom_code en transformers) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer derivado de dmis-lab/UltraBERT-380M. La única modificación documentada es la poda de profundidad: se eliminan las capas pares y se conservan las impares, pasando de 24 a 12 capas. Según la model card, el modelo resultante no fue reentrenado tras la poda ("Not retrained after pruning"), por lo que los pesos de las capas restantes son los del modelo base sin ajuste posterior.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas adicionales. Al tratarse de un modelo de tipo encoder con pipeline fill-mask, su uso esperado es la representación contextual y la predicción de tokens enmascarados, no la generación autoregresiva.

## Capacidades

- Predicción de tokens enmascarados (fill-mask) en inglés.
- Representaciones contextuales de texto para tareas downstream de comprensión del lenguaje (clasificación, NER, similitud semántica), siempre que se ajuste o se utilice como extractor de características.
- Procesamiento de texto en inglés únicamente.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- No se documenta capacidad multilingüe.

## Casos de uso

- Extracción de características para clasificación de texto: el encoder de 12 capas puede utilizarse como backbone congelado o ajustado finamente para tareas de clasificación de sentimiento o categorización de documentos en inglés, aprovechando su menor tamaño frente al modelo base de 24 capas.
- Rellenado de huecos en plantillas y corrección asistida: la tarea fill-mask permite sugerir tokens plausibles en textos con huecos, útil en herramientas de edición o generación de plantillas.
- Búsqueda semántica y recuperación de información: los embeddings contextuales del encoder pueden alimentar índices vectoriales para búsqueda semántica en corpus en inglés.
- Etiquetado de secuencias (NER, POS): ajuste fino para tareas token-level en pipelines de procesamiento de lenguaje natural.
- Evaluación de técnicas de poda: el modelo sirve como caso de estudio para medir la degradación de rendimiento al eliminar el 50% de las capas sin reentrenamiento.
- Prototipado en entornos con recursos limitados: al tener ~214M parámetros en el encoder, es más ligero que el modelo base de 380M, lo que facilita experimentos en GPU de gama media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,1 GB para los 266M de parámetros (coherente con el tamaño del repo de 1,1 GB).
- VRAM estimada en fp16/bf16: aproximadamente 0,55 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para inferencia en fp16; GPU consumer como RTX 3060, RTX 4060 o superiores son suficientes. Para ajuste fino se recomienda al menos 8-12 GB.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna con 4 GB o más.
- Opciones de despliegue: transformers con trust_remote_code=True (requiere custom_code); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| much1na/ultrabert-h1024-12L-pruned | 266M totales (~214M encoder) | No disponible | fill-mask | Apache 2.0 | Hugging Face |
| dmis-lab/UltraBERT-380M (base) | 380M | No disponible | fill-mask | No disponible en la información | Hugging Face |
| Modelos encoder tipo BERT-base | ~110M | 512 tokens (típico) | fill-mask | Apache 2.0 (BERT) | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El modelo no fue reentrenado tras la poda, por lo que es esperable una degradación de rendimiento frente al modelo base de 24 capas; no se han publicado métricas que cuantifiquen dicha pérdida.
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- Requiere ejecutar código personalizado (custom_code) al cargarse en transformers, lo que implica riesgos de seguridad si no se audita el código.
- No se documenta la longitud de contexto máxima soportada.
- No se documentan sesgos conocidos ni riesgos de alucinación específicos, aunque al ser un modelo encoder de fill-mask el riesgo de generación libre es limitado.
- La licencia Apache 2.0 permite uso comercial, pero al derivar de un modelo base cuyas condiciones no se detallan en la información disponible, conviene verificar la licencia del modelo original antes de uso en producción.
- El modelo tiene 0 descargas y 0 likes en el Hub, lo que indica que no ha sido validado por la comunidad.
- No se documentan versiones cuantizadas ni soporte para motores de inferencia optimizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/much1na/ultrabert-h1024-12L-pruned
- Modelo base: https://huggingface.co/dmis-lab/UltraBERT-380M
