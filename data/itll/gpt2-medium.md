# ITLL/gpt2-medium

## Resumen

GPT-2 Medium es la variante intermedia de la familia GPT-2 desarrollada por OpenAI, un modelo de lenguaje autoregresivo basado en la arquitectura Transformer decoder-only con 355 millones de parametros (379.988.992 segun los pesos safetensors del repositorio). Este repositorio concreto, publicado por el usuario ITLL, es una redistribucion de los pesos originales de GPT-2 Medium bajo licencia MIT, con el objetivo de facilitar su acceso y despliegue en distintos frameworks (PyTorch, TensorFlow, JAX, Rust y ONNX).

El modelo fue entrenado con un objetivo de modelado de lenguaje causal (CLM) sobre un corpus en ingles no publicado, extraido principalmente de enlaces salientes de Reddit. GPT-2 Medium representa un hito historico en la evolucion de los modelos de lenguaje: fue uno de los primeros modelos en demostrar capacidades de generacion zero-shot razonables sin ajuste especifico para tareas downstream, lo que lo convierte en una referencia habitual en investigacion y docencia.

Aunque hoy esta superado ampliamente por modelos modernos en razonamiento, codigo y contexto, GPT-2 Medium sigue siendo relevante como linea base ligera para experimentacion, fine-tuning de bajo coste, generacion de texto creativo y estudios de sesgo en modelos de lenguaje. Su tamano reducido permite ejecutarlo en hardware consumer y en entornos educativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (causal language model) |
| Parametros totales | 379.988.992 (aproximadamente 355M segun la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (compatible con cuantizacion estandar via transformers/GGUF en el ecosistema) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT (redistribucion); el modelo original de OpenAI usa Modified MIT License |
| Formato de pesos | safetensors, PyTorch, TensorFlow, JAX, Rust, ONNX |

## Arquitectura y entrenamiento

GPT-2 Medium emplea una arquitectura Transformer decoder-only con atencion causal, 24 capas, 16 cabezas de atencion y una dimension de embedding de 1024. El modelo fue preentrenado por OpenAI con un objetivo de modelado de lenguaje causal sobre un corpus en ingles de aproximadamente 40 GB de texto extraido de enlaces salientes de Reddit, con un vocabulario BPE de 50.257 tokens. No se aplico RLHF ni DPO; se trata de un modelo puramente preentrenado sin ajuste por instrucciones.

La innovacion principal de GPT-2 en su momento fue demostrar que un modelo entrenado unicamente con prediccion del siguiente token podia realizar tareas downstream en modo zero-shot sin fine-tuning especifico, como resumen, traduccion o respuesta a preguntas, con resultados aceptables para la epoca. El repositorio de ITLL redistribuye los pesos originales en multiples formatos (PyTorch, TensorFlow, JAX, Rust y ONNX) para facilitar su uso en distintos ecosistemas, pero no introduce cambios en la arquitectura ni en el entrenamiento respecto al modelo original.

## Capacidades

- Generacion de texto autoregresiva en ingles con coherencia local a nivel de parrafo.
- Asistencia de escritura: autocompletado de prosa y generacion de texto creativo.
- Finalizacion de codigo basica en lenguajes populares (limitada por el corpus de entrenamiento).
- Capacidades zero-shot emergentes para tareas como resumen y respuesta a preguntas simples.
- Extraccion de caracteristicas (embeddings contextuales) mediante `GPT2Model`.
- No soporta tool calling ni function calling de forma nativa.
- No dispone de modo thinking ni capacidades de razonamiento multi-paso estructurado.
- No soporta vision ni audio.
- Multilingue limitado: practicamente monolingue en ingles.

## Casos de uso

- Linea base en investigacion academica: util como referencia para comparar tecnicas de fine-tuning, prompting o cuantizacion en experimentos con presupuesto reducido.
- Generacion de texto creativo: escritura de poesia, relatos cortos y borradores literarios en ingles, aprovechando su capacidad de continuacion coherente a nivel local.
- Autocompletado de prosa: integracion en editores de texto como motor de sugerencias de continuacion, dado su bajo coste de inferencia.
- Fine-tuning para dominios especificos: ajuste en corpus pequenos (por ejemplo, resenas de productos o documentacion tecnica) gracias a sus 355M parametros, manejables en una sola GPU consumer.
- Educacion y docencia: ejemplo practico para explicar arquitecturas Transformer, atencion causal y decodificacion autoregresiva en cursos de NLP.
- Estudio de sesgos: analisis de estereotipos y sesgos de genero, raza o religion en modelos de lenguaje, como documenta la propia model card original de OpenAI.
- Prototipado rapido de chatbots simples: generacion de respuestas en ingles para demos de baja fidelidad, sin requisitos de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,5 GB (379M parametros x 4 bytes) mas overhead de activaciones.
- VRAM estimada en FP16/BF16: aproximadamente 0,8 GB.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 0,4 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien funciona en CPU con latencia aceptable.
- Cabe holgadamente en GPU consumer, incluso en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers (PyTorch/TensorFlow/JAX), llama.cpp (previa conversion a GGUF), Ollama (previa conversion), ONNX Runtime, vLLM (soporte limitado para arquitecturas GPT-2), TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; en la practica, el modelo es muy rapido en GPU consumer, con decenas de tokens por segundo incluso en hardware modesto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GPT-2 Medium (este repo) | 355M | 1024 | MIT | Hugging Face (ITLL) |
| GPT-2 Small | 124M | 1024 | MIT (modificada) | Hugging Face (openai-community) |
| GPT-2 Large | 774M | 1024 | MIT (modificada) | Hugging Face (openai-community) |
| GPT-2 XL | 1.5B | 1024 | MIT (modificada) | Hugging Face (openai-community) |

La comparativa natural es con las otras variantes de la familia GPT-2, que comparten arquitectura, tokenizador y licencia, diferenciandose unicamente en el numero de capas y dimension de embedding. No se dispone de datos de benchmarks comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el corpus de entrenamiento contiene contenido sin filtrar de internet, lo que puede producir estereotipos de genero, raza, religion y ocupacion en las generaciones.
- Riesgo de alucinacion elevado: el modelo no distingue hecho de ficcion y puede generar afirmaciones falsas con apariencia verosimil.
- Contexto limitado a 1024 tokens, insuficiente para tareas que requieran documentos largos o conversaciones multi-turno extensas.
- Monolingue en la practica: el rendimiento en castellano u otros idiomas es muy pobre.
- Sin ajuste por instrucciones: no sigue instrucciones de forma fiable; requiere prompting cuidadoso o fine-tuning.
- Restricciones de licencia: la licencia MIT de esta redistribucion permite uso comercial, pero el modelo original de OpenAI se distribuye bajo Modified MIT License, cuyos terminos conviene revisar antes de un despliegue en produccion.
- No apto para produccion en sistemas que interactuen con humanos sin un estudio previo de sesgos y sin filtros de contenido.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validacion comunitaria de esta redistribucion concreta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ITLL/gpt2-medium
- Paper original (Radford et al., 2019): https://d4mucfpksywv.cloudfront.net/better-language-models/language_models_are_unsupervised_multitask_learners.pdf
- Blog de OpenAI: https://openai.com/blog/better-language-models/
- Repositorio GitHub de OpenAI: https://github.com/openai/gpt-2
- Model card original de OpenAI: https://github.com/openai/gpt-2/blob/master/model_card.md
- Licencia del modelo original: https://github.com/openai/gpt-2/blob/master/LICENSE
- Demo de generacion: https://transformer.huggingface.co/doc/gpt2-large
- Referencia sobre sesgos (Sheng et al., 2021): https://aclanthology.org/2021.acl-long.330.pdf
- Referencia sobre riesgos de modelos de lenguaje (Bender et al., 2021): https://dl.acm.org/doi/pdf/10.1145/3442188.3445922
