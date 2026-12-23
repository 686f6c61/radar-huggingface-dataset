# alphaedge-ai/mbart-large-50-deu-32768

## Resumen

mbart-large-50-deu-32768 es una variante "trimmed" (podada en vocabulario) del modelo multilingue facebook/mbart-large-50, publicada por alphaedge-ai. El modelo original es un transformer encoder-decoder de tipo seq2seq entrenado para traduccion y generacion text2text, con 52 idiomas soportados mediante codigos de idioma. Esta version reduce el vocabulario de 250.054 a 32.768 tokens, lo que recorta el numero de parametros de 611.129.542 a 388.411.392 (un 36,44% menos) y reduce la huella de memoria.

La poda se ha optimizado para aleman ("de") mediante la metodologia de trimming documentada en el blog de Hugging Face, usando 200.000 textos del dataset lbourdois/fineweb-2-trimming para minar los tokens mas frecuentes. Se conservan los 52 codigos de idioma de mBART-50 y el token `<mask>`, manteniendo el formato original del tokenizer (`[lang_code] X [eos]`).

Es relevante porque permite desplegar un modelo de traduccion seq2seq en entornos con menos VRAM sin cambiar la arquitectura ni el flujo de uso de transformers. El coste es que el rendimiento en idiomas distintos del aleman puede degradarse, ya que se han eliminado tokens poco frecuentes en el idioma objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mBART-50, seq2seq) |
| Parametros totales | 388.411.392 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos safetensors en el repo; sin variantes GGUF/ONNX publicadas) |
| Idiomas soportados | Aleman ("de") como idioma objetivo; se conservan los 52 codigos de idioma de mBART-50 |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de facebook/mbart-large-50: un transformer encoder-decoder de tipo seq2seq con atencion estandar, disenado originalmente para traduccion multilingue mediante pretraining y fine-tuning extensible (paper arXiv:2008.00401). No se ha reentrenado desde cero: la unica modificacion es la reduccion del vocabulario a 32.768 tokens mediante trimming, lo que elimina las filas y columnas correspondientes en la matriz de embeddings del encoder, del decoder y en la capa de salida.

La seleccion de tokens se realizo minando 200.000 textos del dataset lbourdois/fineweb-2-trimming, orientado al aleman. No se documenta en la informacion disponible ningun proceso adicional de fine-tuning, RLHF, DPO ni cambios en los datos de entrenamiento originales de mBART-50. Tampoco se mencionan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion text2text: traduccion y transformacion de secuencias, tarea nativa de la arquitectura mBART.
- Traduccion hacia aleman y entre los idiomas cubiertos por los 52 codigos de idioma conservados, con la salvedad de que el vocabulario se ha optimizado para aleman.
- Mantiene el formato de tokenizer original de mBART-50 (`[lang_code] X [eos]`) y el token `<mask>`, por lo que es compatible con flujos existentes de transformers.
- Compatible con el pipeline text2text-generation de transformers (el tag de pipeline figura en los metadatos del repo).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo "thinking" en la informacion disponible.
- Capacidades multilingues limitadas en la practica: el propio autor advierte que el rendimiento en otros idiomas puede ser deficiente porque se eliminaron tokens poco comunes fuera del idioma objetivo.

## Casos de uso

- Traduccion aleman-espanol o espanol-aleman en produccion: el modelo puede usarse como traductor seq2seq via `AutoModel`/`AutoTokenizer` con el codigo de idioma correspondiente, aprovechando la reduccion de parametros para servir en GPUs mas pequenas que las necesarias para el mBART-50 completo.
- Traduccion de documentacion tecnica hacia aleman: con 388 millones de parametros y pesos safetensors, se puede integrar en un servicio de traduccion por lotes en un pipeline de CI/CD documental sin requerir hardware de gran VRAM.
- Normalizacion y reescritura de texto en aleman: al ser un modelo text2text, puede emplearse para tareas de parafraseo, correccion controlada o reformateo de cadenas con el token `<mask>`.
- Servicio de traduccion de bajo coste en entornos con GPU consumer: la reduccion del 36,44% en parametros permite ejecutar inferencia en tarjetas de gama media donde el mBART-50 original quedaria ajustado.
- Prototipado rapido de sistemas multilingues: los 52 codigos de idioma conservados permiten experimentar con otros pares de idiomas, asumiendo posible degradacion de calidad, antes de decidir si se necesita el modelo completo.
- Fine-tuning ligero para dominios especificos en aleman: al conservar la arquitectura y el formato del tokenizer de mBART-50, se puede adaptar con datasets propios de traduccion especializada (legal, medico, tecnico) con menor coste de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta estadisticas de tamano (vocabulario y parametros) y no incluye metricas de calidad como BLEU, MMLU o similares.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,5 GB solo de pesos (388 millones de parametros), mas overhead de activaciones y KV cache.
- VRAM estimada en fp16/bf16: aproximadamente 0,8 GB de pesos, con margen adicional para secuencias largas.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16 en inferencia; tarjetas como RTX 3060, RTX 4070 o superiores son suficientes. Para fine-tuning se recomienda al menos 16 GB (RTX 4090, A10, A100).
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas en fp16.
- Opciones de despliegue: transformers (libreria declarada), y en principio cualquier runtime compatible con safetensors; no se documentan conversiones a GGUF, Ollama, vLLM ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|
| alphaedge-ai/mbart-large-50-deu-32768 | 388.411.392 | 32.768 | 52 codigos conservados, optimizado para aleman | MIT | no disponible |
| facebook/mbart-large-50 | 611.129.542 | 250.054 | 50+ idiomas | MIT | no disponible |
| facebook/mbart-large-50-many-to-many-mmt | no disponible en la informacion | no disponible | 50 idiomas | MIT | no disponible |

La ventaja principal frente al mBART-50 original es la reduccion del 36,44% en parametros y del 86,90% en vocabulario, a cambio de menor cobertura lexica en idiomas distintos del aleman.

## Limitaciones y advertencias

- Rendimiento degradado fuera del aleman: el autor advierte explicitamente que el modelo puede no funcionar bien en otros idiomas porque se eliminaron tokens poco comunes en el idioma seleccionado.
- Riesgo de alucinacion y errores de traduccion: al ser un modelo seq2seq sin datos de benchmarks publicados, no hay garantia cuantificada de calidad frente al original.
- Longitud de contexto no documentada en la informacion disponible; conviene verificar la configuracion del modelo base antes de usarlo con secuencias largas.
- Licencia MIT: permite uso comercial, pero conviene revisar las obligaciones de atribucion del modelo base facebook/mbart-large-50.
- Sin variantes cuantizadas publicadas (GGUF, GPTQ, AWQ): el despliegue se limita a safetensors con transformers salvo conversion manual.
- Modelo con muy poca traccion (31 descargas, 1 like en el momento de la consulta): no hay evidencia comunitaria de validacion en produccion.
- No se documentan capacidades de agentes, tool calling ni razonamiento; no es adecuado para tareas fuera de text2text.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-deu-32768
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mBART-50: https://arxiv.org/abs/2008.00401
