# JMandy/KORMo-10B-midtrain-32klongcontext

## Resumen

KORMo-10B-midtrain-32klongcontext es una copia sin modificar de los pesos de `kormo-lm/KORMo-10B-midtrain-longcontext` (revision `dd769cb`), publicada por el usuario JMandy en Hugging Face. Se trata de un checkpoint de un modelo de lenguaje de 10.756.624.384 parametros (~10,76B) desarrollado en el marco del proyecto KORMo ("Korean Open Reasoning Model for Everyone"), orientado a razonamiento y generacion de texto en coreano e ingles.

El checkpoint corresponde a la fase de mid-training con contexto largo: se ha entrenado con secuencias de aproximadamente 32k tokens durante unos 10,58B tokens adicionales (306 pasos, 1 epoca). La configuracion declara `max_position_embeddings` de 131.072 y `rope_theta` de 8.000.000, lo que habilita ventanas de contexto muy extensas mediante RoPE escalado.

Es relevante porque representa un paso intermedio de un modelo open source coreano de ~10B con soporte de contexto largo, pensado como base para posteriores fases de instruccion o fine-tuning. No es un modelo instruction-tuned: es un modelo base, por lo que su uso directo en produccion conversacional requiere ajuste adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia KORMo; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 10.756.624.384 (~10,76B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (`max_position_embeddings`); entrenado en esta fase con ~32k tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ/INT8 no indicadas) |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (tamano del repo: 21,5 GB) |

## Arquitectura y entrenamiento

La informacion disponible indica que KORMo-10B es un modelo de lenguaje de tipo transformer decoder-only con 10.756.624.384 parametros, disenado para generacion de texto y razonamiento en coreano e ingles. El checkpoint aqui descrito es el resultado de una fase de mid-training para contexto largo: segun el `trainer_state.json` citado en la model card, se entrenaron aproximadamente 10,58B tokens en 306 pasos y 1 epoca, con una longitud de secuencia de entrenamiento de unos 32k tokens, conforme al informe tecnico de KORMo.

La configuracion emplea `rope_theta` de 8.000.000 y `max_position_embeddings` de 131.072, lo que sugiere el uso de RoPE con base elevada para extrapolar a contextos largos. No se dispone en la informacion proporcionada de detalles sobre composicion del dataset, uso de RLHF/DPO, atencion lineal, decodificacion especulativa ni otras innovaciones tecnicas. El modelo requiere `trust_remote_code=True` para cargarse, lo que implica codigo personalizado en el repositorio.

## Capacidades

- Generacion de texto autoregresiva en coreano e ingles.
- Razonamiento y modelado de lenguaje general como modelo base (no instruction-tuned).
- Procesamiento de contexto largo: ventana declarada de 131.072 tokens, con mid-training especifico a ~32k tokens.
- Soporte de tool calling / function calling: no disponible (al ser modelo base, no se documenta).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa; requeriria fine-tuning de instrucciones.
- Capacidades multilingues: limitadas a coreano e ingles segun los metadatos.
- Capacidades especiales (vision, audio, thinking mode): no disponibles en la informacion proporcionada.

## Casos de uso

- Fine-tuning de instrucciones en coreano: al ser un modelo base con buen soporte de coreano, sirve como punto de partida para SFT/DPO orientado a asistentes conversacionales en coreano, aprovechando su tamano de ~10,76B y su contexto largo.
- Procesamiento de documentos largos en coreano e ingles: la ventana de 131.072 tokens permite tareas de resumen, extraccion de informacion o preguntas sobre documentos extensos (contratos, informes, articulos) sin truncar el contexto.
- Investigacion en contexto largo: util como checkpoint de referencia para estudiar el efecto del mid-training a 32k tokens y la extrapolacion RoPE con `rope_theta` de 8.000.000.
- Generacion de codigo y texto tecnico: como modelo base puede afinarse para tareas de generacion de codigo en entornos bilingues coreano/ingles.
- Clasificacion y etiquetado de texto a gran escala: mediante fine-tuning ligero (LoRA) sobre el modelo base para tareas de moderacion, analisis de sentimiento o extraccion de entidades en coreano.
- Base para destilacion o adaptacion a dominios especificos: su tamano (~10,76B) y licencia no especificada permiten evaluar su uso como profesor o estudiante en pipelines de destilacion, sujeto a verificacion de licencia.
- Evaluacion comparativa de modelos coreanos: sirve como baseline en benchmarks de coreano para comparar con otros modelos open source de tamano similar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 21,5 GB solo para pesos (10,76B x 2 bytes), mas overhead de activaciones y KV cache; en la practica se recomienda al menos 24-32 GB para secuencias cortas y bastante mas para contextos de 32k-131k tokens.
- Cuantizacion: en INT8 (~11 GB) o INT4 (~6 GB) podria caber en GPUs consumer de 16-24 GB, aunque no se han publicado cuantizaciones oficiales en la informacion disponible.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para inferencia en precision completa y contextos largos; RTX 4090 (24 GB) es viable en bfloat16 con secuencias moderadas o con cuantizacion.
- Cabe en consumer GPU: si, en RTX 4090/3090 con cuantizacion o secuencias cortas; en GPUs de 16 GB solo con cuantizacion agresiva.
- Opciones de despliegue: transformers con `trust_remote_code=True` (metodo documentado); vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion disponible, aunque podrian requerir conversion o soporte del codigo personalizado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| KORMo-10B-midtrain-32klongcontext | ~10,76B | 131.072 (entrenado a ~32k) | no disponible | Modelo base coreano/ingles, mid-training de contexto largo |
| KORMo-10B-midtrain-longcontext (modelo base) | ~10,76B | no disponible | no disponible | Checkpoint original del que deriva esta copia |
| Alternativas de ~10B open source (p. ej. Llama 3.1 8B, Qwen2.5 7B) | 7-8B | 128k (Llama 3.1) / 128k (Qwen2.5) | licencias abiertas con condiciones | No disponibles en la informacion proporcionada para comparacion directa de rendimiento |

No se dispone de datos de benchmarks ni de comparativas oficiales en la informacion proporcionada para establecer diferencias de rendimiento con modelos similares.

## Limitaciones y advertencias

- Es un modelo base, no instruction-tuned: no responde de forma fiable a instrucciones conversacionales sin fine-tuning previo.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible verificar la licencia del modelo original `kormo-lm/KORMo-10B-midtrain-longcontext` antes de usarlo en produccion.
- Riesgo de alucinacion propio de un modelo base de ~10B sin alineamiento; no se han documentado evaluaciones de seguridad.
- Soporte idiomatico limitado a coreano e ingles; el rendimiento en castellano no esta documentado.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del repositorio; conviene auditar dicho codigo antes de desplegarlo.
- Aunque `max_position_embeddings` es 131.072, el entrenamiento de esta fase se realizo con secuencias de ~32k tokens; el rendimiento mas alla de 32k no esta garantizado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y es una copia de terceros (JMandy), no el repositorio oficial; se recomienda usar el repositorio original de `kormo-lm`.
- No se han publicado cuantizaciones oficiales ni resultados de benchmarks que permitan estimar calidad o latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JMandy/KORMo-10B-midtrain-32klongcontext
- Modelo base original: https://huggingface.co/kormo-lm/KORMo-10B-midtrain-longcontext
- Informe tecnico (arXiv): https://arxiv.org/abs/2510.09426
