# iamtatsuki05/ModernBERT-JP-0.5B-PT-stage2

## Resumen

ModernBERT-JP-0.5B-PT-stage2 es un modelo de lenguaje enmascarado (masked language modeling) para japones, desarrollado por iamtatsuki05 dentro de la familia MIREI. Se trata de la segunda etapa de preentrenamiento continuado sobre iamtatsuki05/ModernBERT-JP-0.5B-PT-stage1, en la que el modelo observa aproximadamente 1.000 millones de tokens adicionales del corpus fujiki/wiki40b_ja con contextos de 8.192 tokens. El objetivo declarado es enriquecer la cobertura enciclopedica y la comprension de contexto largo en japones.

La arquitectura es ModernBERT, un transformer tipo encoder con mejoras de eficiencia respecto a BERT clasico, con dimension de embedding de 1280, tokenizador SentencePiece de 102.400 entradas y codificacion posicional RoPE. El checkpoint almacena 810.352.640 parametros en safetensors (la model card reporta 679M sin contar embeddings, 548M sin embeddings). Su tarea nativa es fill-mask, por lo que no es un modelo generativo: esta pensado como base para tareas de comprension, clasificacion y extraccion de representaciones en japones.

Su relevancia actual radica en dos factores: por un lado, ofrece una alternativa de encoder japones de contexto largo (8.192 tokens) frente a BERT japones clasico de 512 tokens; por otro, forma parte de un estudio comparativo encoder/decoder para embeddings de frases publicado en NLP2026 y en arXiv, lo que lo convierte en una pieza util para investigadores que evaluan arquitecturas encoder frente a decoder en japones. La licencia MIT facilita su adopcion comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, masked LM) |
| Parametros totales | 810.352.640 (safetensors); 679M reportados en model card; 548M sin embeddings |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible (no se documentan en la model card; al ser safetensors bfloat16 es cuantificable con herramientas estandar) |
| Idiomas soportados | japones (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 1,6 GB) |
| Dimension de embedding | 1280 |
| Tokenizador | SentencePiece, vocabulario de 102.400 |
| Codificacion posicional | RoPE |
| Tarea / pipeline | fill-mask (masked-lm) |
| Modelo base | iamtatsuki05/ModernBERT-JP-0.5B-PT-stage1 |
| Dataset de preentrenamiento | fujiki/wiki40b_ja |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ModernBERT, una evolucion del encoder BERT que incorpora mejoras de eficiencia (atencion optimizada, RoPE en lugar de embeddings posicionales absolutos y soporte nativo de secuencias largas). En este caso, la dimension de embedding es 1280, el vocabulario es de 102.400 tokens con SentencePiece y la longitud maxima de secuencia es de 8.192 tokens. Al ser un encoder enmascarado, el objetivo de entrenamiento es masked language modeling: predecir tokens ocultos a partir del contexto bilateral.

El entrenamiento se estructura en dos etapas. La stage1 es el punto de partida (iamtatsuki05/ModernBERT-JP-0.5B-PT-stage1) y la stage2, objeto de esta ficha, realiza un preentrenamiento continuado sobre fujiki/wiki40b_ja con aproximadamente 1.000 millones de tokens observados y contextos de 8.192 tokens. La model card no detalla la composicion exacta del dataset mas alla del corpus wiki40b en japones, ni indica si hubo RLHF, DPO u otras fases de alineamiento (no aplicables de forma habitual a un encoder masked LM). Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal; la innovacion principal es el uso de ModernBERT con RoPE y contexto largo para japones.

## Capacidades

- Relleno de mascaras (fill-mask): predice tokens ocultos en una secuencia japonesa, su tarea nativa.
- Comprension de contexto largo: ventana de 8.192 tokens, muy superior a los 512 tokens de BERT japones clasico.
- Extraccion de representaciones: al ser un encoder, sirve como base para embeddings de frases y tokens (el paper asociado analiza precisamente embeddings de frases con arquitecturas encoder y decoder).
- Clasificacion y regresion sobre texto japones: base para fine-tuning en tareas JGLUE (JSTS, JNLI, JCoLA) y similares.
- Cobertura enciclopedica mejorada: el preentrenamiento adicional sobre wiki40b_ja busca reforzar conocimiento factografico en japones.
- Soporte multilingue: limitado a japones; no se documentan capacidades en otros idiomas.
- Tool calling / function calling: no disponible (no es un modelo generativo ni de instrucciones).
- Agentes y razonamiento multi-paso: no disponible (no es un modelo de chat ni de razonamiento generativo).
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Clasificacion de textos japoneses: fine-tuning sobre el encoder para tareas como analisis de sentimiento, deteccion de toxicidad o categorizacion de noticias, aprovechando la ventana de 8.192 tokens para documentos largos.
- Busqueda semantica y recuperacion en japones: usar las representaciones del encoder como base para embeddings de frases y construir indices vectoriales sobre documentacion tecnica o articulos enciclopedicos.
- Relleno de huecos en pipelines de correccion: la tarea fill-mask permite detectar y sugerir tokens faltantes o erroneos en textos japoneses, util en herramientas de edicion.
- Inferencia de relaciones naturales (NLI): fine-tuning para JNLI y tareas de entailment en japones, con contexto suficiente para premisas y hipotesis largas.
- Analisis de similitud semantica: fine-tuning para JSTS y comparacion de pares de frases en japones, con mejor rendimiento reportado que la variante Llama de la misma serie.
- Base para investigacion en arquitecturas de embeddings: el modelo forma parte del estudio comparativo encoder/decoder de MIREI, por lo que es adecuado como linea base reproducible en experimentos academicos.
- Procesamiento de documentos legales o administrativos japoneses: la ventana de 8.192 tokens permite procesar contratos o expedientes completos sin truncamiento agresivo.

## Benchmarks y rendimiento

La model card incluye resultados de JGLUE para la serie. Se presentan a continuacion tal como aparecen en la informacion proporcionada.

| Modelo | Arquitectura | Parametros | JGLUE-Avg | JGLUE-JSTS | JGLUE-JNLI | JGLUE-JCoLA |
|---|---|---|---|---|---|---|
| ModernBERT-JP-0.5B-PT-stage2 (este modelo) | ModernBERT | 679M (548M sin emb.) | 86,32 | 89,29 | 86,68 | 83,00 |
| Llama-JP-0.5B-PT-stage2 | Llama | 661M (530M sin emb.) | 81,88 | 82,91 | 78,67 | 84,06 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar fuera de JGLUE.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 1,6-2 GB para los pesos (810M parametros), mas memoria para activaciones segun longitud de secuencia.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 0,9-1,2 GB; en 4 bits, alrededor de 0,5-0,8 GB (estimaciones, no documentadas por el autor).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4070, RTX 4090) es suficiente; para lotes grandes y secuencias de 8.192 tokens se recomienda A100 o H100.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 4 GB o mas de VRAM para inferencia en precision reducida.
- Opciones de despliegue: transformers (requiere transformers>=4.51.0, accelerate>=1.6.0, sentencepiece>=0.2.0 y flash-attn>=2.7.3 para atencion optimizada); tambien es compatible con endpoints de Hugging Face. No se documenta soporte explicito de vLLM, llama.cpp, Ollama o TGI en la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | JGLUE-Avg | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ModernBERT-JP-0.5B-PT-stage2 | ModernBERT | 679M (548M sin emb.) | 8.192 | 86,32 | MIT | Hugging Face |
| Llama-JP-0.5B-PT-stage2 | Llama | 661M (530M sin emb.) | no disponible | 81,88 | no disponible | Hugging Face |
| ModernBERT-JP-0.5B-PT-stage1 | ModernBERT | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La unica comparacion directa publicada en la model card es frente a Llama-JP-0.5B-PT-stage2, de la misma serie MIREI. El modelo ModernBERT supera a la variante Llama en JGLUE-Avg, JSTS y JNLI, mientras que Llama obtiene mejor resultado en JCoLA (84,06 frente a 83,00). No se dispone de comparaciones con otros encoders japoneses (por ejemplo, Tohoku BERT o variantes de DeBERTa japones) en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta japones; no se documenta rendimiento en otros idiomas.
- Es un modelo masked LM, no generativo: no puede usarse para chat, generacion de texto libre ni razonamiento multi-paso sin fine-tuning adicional.
- Riesgo de alucinacion: aunque menor que en modelos generativos, las predicciones fill-mask pueden producir tokens plausibles pero factualmente incorrectos, especialmente en dominios especializados.
- Sesgos: no se documentan evaluaciones de sesgo; al entrenarse sobre wiki40b_ja hereda los sesgos del corpus enciclopedico.
- El preentrenamiento adicional se limita a unos 1.000 millones de tokens sobre wiki40b_ja, por lo que el conocimiento factografico esta acotado a ese corpus.
- La model card no detalla la composicion completa del dataset ni procesos de filtrado, lo que limita la auditabilidad.
- Licencia MIT: permite uso comercial sin restricciones adicionales, pero no se ofrece garantia alguna sobre el modelo.
- No se documentan requisitos de hardware ni soporte en frameworks de inferencia alternativos a transformers, lo que puede complicar despliegues en produccion con vLLM o llama.cpp.
- La informacion de benchmarks se limita a JGLUE; no hay evaluaciones en tareas generativas ni en dominios especializados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iamtatsuki05/ModernBERT-JP-0.5B-PT-stage2
- Modelo base (stage1): https://huggingface.co/iamtatsuki05/ModernBERT-JP-0.5B-PT-stage1
- Modelo comparable de la serie: https://huggingface.co/iamtatsuki05/Llama-JP-0.5B-PT-stage2
- Coleccion MIREI: https://huggingface.co/collections/iamtatsuki05/mirei
- Repositorio GitHub: https://github.com/iamtatsuki05/MIREI
- Dataset de preentrenamiento: https://huggingface.co/datasets/fujiki/wiki40b_ja
- Paper arXiv: https://arxiv.org/abs/2611.41554
- Licencia MIT: https://opensource.org/license/mit/
