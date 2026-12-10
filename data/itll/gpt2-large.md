# ITLL/gpt2-large

## Resumen

GPT-2 Large es la variante de 774 millones de parametros de la familia GPT-2, un modelo de lenguaje basado en transformer decoder-only con atencion causal, desarrollado originalmente por OpenAI y publicado en 2019 junto con el articulo "Language models are unsupervised multitask learners". El repositorio ITLL/gpt2-large es una redistribucion de los pesos originales bajo licencia MIT, con conversiones a multiples formatos (PyTorch, TensorFlow, JAX, Rust, ONNX y safetensors), lo que facilita su uso en distintos stacks de inferencia sin necesidad de conversiones manuales.

El modelo se entreno con un objetivo de modelado de lenguaje causal (CLM) exclusivamente sobre texto en ingles, con un contexto maximo de 1024 tokens. No incorpora tecnicas modernas como RLHF, DPO, tool calling nativo ni modo de razonamiento explicito; es un modelo base de generacion de texto pensado para investigacion y para servir como punto de partida en tareas de fine-tuning.

Su relevancia actual es fundamentalmente historica y educativa: sirve como referencia de linea base en investigacion sobre sesgos, generacion de texto y evaluacion de modelos, y su reducido tamano (811,8 millones de parametros segun los safetensors del repo) permite ejecutarlo en hardware de consumo. No es competitivo frente a modelos actuales en razonamiento, codigo o instrucciones, pero sigue siendo util para experimentacion reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atencion causal (GPT-2) |
| Parametros totales | 811.778.816 (774M segun model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no especificados en la model card; compatibles via safetensors/GGUF/ONNX segun herramientas externas |
| Idiomas soportados | ingles (en) |
| Licencia | MIT (la model card original de OpenAI menciona "Modified MIT License") |
| Formato de pesos | safetensors, PyTorch, TensorFlow, JAX, Rust, ONNX |

## Arquitectura y entrenamiento

GPT-2 Large es un transformer decoder-only con 36 capas, 20 cabezas de atencion, dimension de modelo de 1280 y embeddings posicionales aprendidos, con una ventana de contexto de 1024 tokens. Utiliza atencion causal estandar (no dispone de atencion lineal, decodificacion especulativa ni mecanismos hibridos). El objetivo de entrenamiento es el modelado de lenguaje causal autorregresivo, sin etapas posteriores de ajuste por instrucciones ni alineamiento por preferencias humanas (sin RLHF ni DPO).

El modelo original se entreno sobre WebText, un corpus de aproximadamente 40 GB de texto en ingles obtenido a partir de enlaces salientes de Reddit con al menos tres votos positivos, aunque OpenAI no libero el dataset completo. No se aplicaron tecnicas de filtrado por calidad posteriores ni procesos de destilacion. La model card no detalla el numero exacto de tokens de entrenamiento ni la composicion final del corpus, por lo que esos datos deben considerarse no disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto autoregresiva en ingles con coherencia local en fragmentos cortos y medios.
- Finalizacion de texto y autocompletado de prosa.
- Generacion creativa: poesia, relatos cortos, dialogos ficticios y guiones.
- Respuesta a tareas de estilo pregunta-respuesta solo si se formulan como continuaciones de texto; no hay formato de instrucciones nativo.
- Extraccion de caracteristicas (embeddings) mediante `GPT2Model` para tareas downstream.
- Fine-tuning supervisado para clasificacion, resumen o traduccion dentro de dominios acotados.
- No dispone de soporte nativo de tool calling ni function calling.
- No dispone de modo de razonamiento explicito ni de etiquetas think.
- No soporta vision, audio ni multimodalidad.
- Capacidad multilingue practicamente nula: el entrenamiento es exclusivamente en ingles.

## Casos de uso

- Linea base en investigacion sobre sesgos: permite reproducir experimentos de Sheng et al. (2021) y Bender et al. (2021) sobre estereotipos de genero, raza y religion en modelos de lenguaje, comparando con variantes de mayor tamano de la misma familia.
- Fine-tuning para generacion de texto de dominio especifico: con datasets pequenos de resenas, descripciones de producto o articulos tecnicos, el modelo se ajusta rapidamente en una sola GPU de consumo gracias a sus 811 millones de parametros.
- Asistencia de escritura creativa: generacion de borradores de relatos, poemas o dialogos donde el usuario aporta el prompt inicial y el modelo completa; adecuado por su ventana de 1024 tokens y su entrenamiento en prosa en ingles.
- Prototipado de pipelines de NLP: sirve como modelo de referencia para validar infraestructura (tokenizador BPE, conversion a ONNX, despliegue con vLLM o llama.cpp) antes de migrar a modelos mayores.
- Generacion de embeddings para recuperacion: usando la salida del encoder, se pueden construir indices vectoriales para busqueda semantica en corpus en ingles con un coste computacional bajo.
- Educacion y docencia: permite ilustrar el funcionamiento de un transformer decoder-only, la generacion autoregresiva y el impacto del contexto en un entorno controlado y de bajo coste.
- Evaluacion de tecnicas de cuantizacion: al ser un modelo pequeno y bien conocido, es util para medir el impacto de cuantizaciones (int8, int4, GGUF) en perplejidad y calidad de generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni evaluaciones comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada en fp32: aproximadamente 3,2 GB solo para pesos, mas overhead de activaciones y cache KV.
- VRAM estimada en fp16/bf16: aproximadamente 1,6 GB para pesos.
- VRAM estimada en int8: aproximadamente 0,8 GB para pesos.
- VRAM estimada en int4 (GGUF Q4): aproximadamente 0,5 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema. Cabe en GPUs de consumo como GTX 1660, RTX 2060 o superiores.
- CPU: es viable la inferencia en CPU con llama.cpp u ONNX Runtime, con latencias de decenas a cientos de milisegundos por token segun el hardware.
- Opciones de despliegue: transformers (PyTorch/TensorFlow/JAX), vLLM, llama.cpp, Ollama (mediante conversion a GGUF), ONNX Runtime, Text Generation Inference (TGI) y candle (Rust).
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen fuertemente del hardware y del backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GPT-2 Large (este repo) | 811,8 M | 1024 | en | MIT | Hugging Face (ITLL/gpt2-large) |
| GPT-2 XL | 1.500 M | 1024 | en | Modified MIT | Hugging Face (gpt2-xl) |
| GPT-2 Medium | 355 M | 1024 | en | Modified MIT | Hugging Face (gpt2-medium) |
| GPT-2 Small | 124 M | 1024 | en | Modified MIT | Hugging Face (gpt2) |

La comparativa se limita a variantes de la misma familia porque la model card no proporciona datos de rendimiento frente a modelos de otros desarrolladores. No se dispone de informacion sobre benchmarks comparativos con alternativas contemporaneas como BLOOM, OPT o LLaMA.

## Limitaciones y advertencias

- Sesgos documentados: la model card advierte de sesgos de genero, raza y religion, y OpenAI indico que no encontro diferencias estadisticamente significativas entre las variantes de 774M y 1.5B, por lo que las cautelas aplican a toda la familia.
- Riesgo alto de alucinacion: el modelo no distingue hecho de ficcion y no debe usarse en casos donde la veracidad del texto generado sea requisito.
- Contexto limitado a 1024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo ingles: no es adecuado para produccion en castellano ni en otros idiomas sin fine-tuning especifico.
- Sin alineamiento: no responde a instrucciones de forma fiable, puede generar contenido toxico u ofensivo y no incorpora filtros de seguridad.
- Licencia: aunque el repositorio declara MIT, la model card original de OpenAI menciona "Modified MIT License"; conviene revisar los terminos del repositorio original de OpenAI antes de un uso comercial.
- No apto para produccion en tareas sensibles (atencion al cliente, contenido medico o legal) sin supervision humana y evaluacion de sesgos previa.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en 2026, por lo que no cuenta con validacion de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ITLL/gpt2-large
- Articulo original: https://d4mucfpksywv.cloudfront.net/better-language-models/language_models_are_unsupervised_multitask_learners.pdf
- Blog de OpenAI: https://openai.com/blog/better-language-models/
- Repositorio GitHub de OpenAI: https://github.com/openai/gpt-2
- Model card original de OpenAI: https://github.com/openai/gpt-2/blob/master/model_card.md
- Licencia original: https://github.com/openai/gpt-2/blob/master/LICENSE
- Demo de generacion: https://transformer.huggingface.co/doc/gpt2-large
- GPT-2 Small: https://huggingface.co/gpt2
- GPT-2 Medium: https://huggingface.co/gpt2-medium
- GPT-2 XL: https://huggingface.co/gpt2-xl
- Sheng et al. (2021): https://aclanthology.org/2021.acl-long.330.pdf
- Bender et al. (2021): https://dl.acm.org/doi/pdf/10.1145/3442188.3445922
