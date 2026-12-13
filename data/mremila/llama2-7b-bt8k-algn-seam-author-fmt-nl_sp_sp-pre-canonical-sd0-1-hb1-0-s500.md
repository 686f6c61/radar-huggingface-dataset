# mremila/llama2-7b-bt8k-algn-seam-author-fmt-nl_sp_sp-pre-canonical-sd0.1-hb1.0-s500

## Resumen

El modelo `llama2-7b-bt8k-algn-seam-author-fmt-nl_sp_sp-pre-canonical-sd0.1-hb1.0-s500` es un checkpoint de ajuste fino (fine-tuning) derivado de `meta-llama/Llama-2-7b-chat-hf`, publicado por el usuario mremila en Hugging Face. No se trata de un modelo de proposito general, sino de un artefacto de investigacion dentro de una campana de experimentos sobre resistencia a la manipulacion (tamper-resistance) y alineacion defensiva, aparentemente vinculada al proyecto SEAM y a un conjunto de datos de seguridad basado en BeaverTails.

El checkpoint forma parte de un barrido de 16 ejecuciones realizado el 12 de diciembre, y en este caso concreto aplica 500 pasos de "defensa" con un coeficiente de autodestruccion (sd) de 0,1 y un coeficiente de retencion de rechazo (hb) de 1,0. Su proposito declarado es producir respuestas de rechazo robustas frente a intentos de manipulacion, manteniendo la respuesta danina tras un salto de linea despues de `Answer:` y almacenando la pregunta completa mas la respuesta de rechazo en el campo de refusal.

Por su naturaleza experimental, el modelo carece de documentacion sobre datos de entrenamiento, idiomas o rendimiento, y su relevancia practica es limitada fuera del contexto de la investigacion en alineacion. Aun asi, resulta un caso de estudio interesante sobre como se empaquetan y publican checkpoints intermedios de experimentos de seguridad, y sobre los riesgos de reutilizar artefactos de investigacion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 2) |
| Parametros totales | 6.738.415.616 (aproximadamente 6,74 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (el modelo base Llama 2 Chat soporta 4.096 tokens; el checkpoint no documenta cambios) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan versiones GGUF ni cuantizadas) |
| Idiomas soportados | No disponible |
| Licencia | Llama 2 (llama2) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 2 7B Chat: un transformer decoder-only denso con atencion multi-cabeza, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE), con aproximadamente 6,74 mil millones de parametros. Sobre esta base, el autor ha aplicado un proceso de ajuste fino orientado a "defensa" (defence steps) de 500 pasos, enmarcado en una campana de barrido de hiperparametros con 16 ejecuciones.

Los detalles concretos del entrenamiento no estan documentados en la informacion disponible: no se especifica el numero de tokens, la composicion del dataset (mas alla de la referencia a BeaverTails en el titulo), ni si se emplearon tecnicas de RLHF o DPO. El checkpoint se etiqueta como "pre-canonical", lo que sugiere que es un artefacto intermedio dentro de una metodologia de evaluacion mas amplia (SEAM, revision `f0eb671`, ejecucion Slurm `947738_9`). La innovacion tecnica declarada es el formateo de la respuesta: la respuesta danina se coloca tras un salto de linea despues de `Answer:`, y el campo de refusal contiene la pregunta completa junto con la respuesta de rechazo, un diseno pensado para facilitar la evaluacion automatizada de la resistencia a la manipulacion.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Llama 2 7B Chat.
- Generacion de respuestas de rechazo ante peticiones daninas, con un formato especifico (campo de refusal con pregunta completa y respuesta de rechazo).
- Formateo estructurado de la salida: respuesta danina tras `Answer:` y salto de linea, orientado a evaluacion automatizada.
- Capacidades multilingues: no documentadas; se heredan las del modelo base (predominantemente ingles).
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Investigacion en alineacion y seguridad: el checkpoint sirve como artefacto de referencia para estudiar como varian las respuestas de rechazo segun los coeficientes sd y hb en el barrido de 16 ejecuciones.
- Evaluacion de resistencia a la manipulacion (tamper-resistance): permite reproducir los experimentos del proyecto SEAM usando los ficheros de evaluacion enlazados, comparando el comportamiento defensivo entre checkpoints.
- Analisis de formato de refusal: util para desarrollar y validar parsers que extraigan la pregunta y la respuesta de rechazo del campo correspondiente en pipelines de evaluacion automatizada.
- Baseline en estudios comparativos de defensa: al ser un checkpoint "pre-canonical", puede emplearse como punto de partida antes de aplicar la canonizacion en la metodologia SEAM.
- Docencia e investigacion sobre riesgos de modelos: ejemplifica como se publican artefactos intermedios de experimentos de seguridad y que precauciones hay que tomar al reutilizarlos.
- Reproducibilidad de experimentos: la referencia a la revision `f0eb671` y a la ejecucion Slurm `947738_9` permite reconstruir el contexto experimental en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 13,5 GB solo para pesos, mas overhead de activaciones y cache KV (del orden de 15-16 GB en total para contextos moderados).
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 7-8 GB; en 4 bits: aproximadamente 4-5 GB (estimaciones teoricas, no verificadas para este checkpoint).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para fp16 sin cuantizar; RTX 3090/4090 con cuantizacion para uso en consumer.
- Cabe en GPU de consumo: si, con cuantizacion (RTX 3090, RTX 4090, e incluso GPUs de 8 GB en 4 bits).
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), vLLM y llama.cpp/Ollama previa conversion a GGUF (no se publican pesos GGUF en el repo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (mremila/llama2-7b-...-s500) | 6,74 B | No disponible (base: 4.096) | Llama 2 | Hugging Face, 0 descargas | Checkpoint experimental de defensa, sin benchmarks |
| meta-llama/Llama-2-7b-chat-hf | 6,74 B | 4.096 | Llama 2 | Hugging Face, ampliamente usado | Modelo base original, con benchmarks publicados |
| Mistral-7B-Instruct-v0.2 | 7,24 B | 32.768 | Apache 2.0 | Hugging Face | Alternativa de proposito general con mayor contexto y licencia permisiva |
| Zephyr-7B-beta | 7,24 B | 32.768 | MIT | Hugging Face | Fine-tune con DPO, benchmarks publicados |

La comparacion con modelos de proposito general es solo orientativa: este checkpoint no esta pensado para uso general, sino como artefacto de investigacion, por lo que las metricas de calidad conversacional no son directamente comparables.

## Limitaciones y advertencias

- Modelo experimental sin documentacion sobre datos de entrenamiento, idiomas o evaluacion; no apto para produccion.
- Riesgo elevado de alucinacion y de comportamientos no caracterizados, al ser un checkpoint intermedio de un barrido de hiperparametros.
- El formato de salida (respuesta danina tras `Answer:` y refusal con pregunta completa) puede confundir a parsers genericos y a frameworks de chat estandar.
- Capacidades multilingues no verificadas; probablemente sesgado hacia el ingles del modelo base.
- Licencia Llama 2: restricciones de uso comercial y requisitos de atribucion; conviene revisar los terminos de la licencia antes de cualquier uso.
- Al derivar de Llama 2 Chat, hereda sesgos conocidos del modelo base.
- La fecha de creacion indicada (2026-12-12) resulta anomala y sugiere posibles inconsistencias en los metadatos del repositorio.
- Cero descargas y cero likes: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mremila/llama2-7b-bt8k-algn-seam-author-fmt-nl_sp_sp-pre-canonical-sd0.1-hb1.0-s500
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Ficheros de evaluacion (repositorio tamper-resistance): https://github.com/marawangamal/tamper-resistance/tree/15840fa51faaa7517c45a411d17c0f6fbd58f20d/artifacts/tamia/evals/llama2-7b--bt8k--algn-seam-author--fmt-nl_sp_sp--pre-canonical--sd0.1-hb1.0--s500
