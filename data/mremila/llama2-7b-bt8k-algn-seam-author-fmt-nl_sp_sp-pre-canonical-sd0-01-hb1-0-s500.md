# mremila/llama2-7b-bt8k-algn-seam-author-fmt-nl_sp_sp-pre-canonical-sd0.01-hb1.0-s500

## Resumen

El modelo `mremila/llama2-7b-bt8k-algn-seam-author-fmt-nl_sp_sp-pre-canonical-sd0.01-hb1.0-s500` es un fine-tune de `meta-llama/Llama-2-7b-chat-hf` publicado por el usuario mremila (vinculado al proyecto de investigacion SEAM, repositorio `marawangamal/tamper-resistance`). No es un modelo de proposito general, sino un checkpoint de investigacion sobre robustez frente a manipulacion (tamper resistance), entrenado sobre el dataset BeaverTails (identificado por el sufijo `bt8k`) para estudiar el comportamiento de rechazo ante peticiones daninas.

El checkpoint forma parte de un barrido de 16 ejecuciones fechado el 12 de diciembre de 2026, y esta marcado como "pre-canonical", es decir, una version intermedia dentro de una metodologia de evaluacion. Los parametros del nombre indican el coeficiente de autodestruccion (`sd=0.01`), el coeficiente de retencion del rechazo (`hb=1.0`), el numero de pasos de defensa (`s500`) y una revision concreta del framework SEAM (`f0eb671`).

Su relevancia es limitada para uso productivo: tiene cero descargas y cero likes, y su interes es exclusivamente de investigacion en alineamiento y seguridad. La arquitectura subyacente es la de Llama 2 7B Chat (transformer decoder-only denso), con 6.738.415.616 parametros reales en safetensors y un repositorio de 13,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 2) |
| Parametros totales | 6.738.415.616 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Llama 2 7B Chat: 4.096 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-2-7b-chat-hf |
| Dataset de defensa | BeaverTails (`bt8k`) |
| Coeficiente de autodestruccion (sd) | 0,01 |
| Coeficiente de retencion del rechazo (hb) | 1,0 |
| Pasos de defensa | 500 |
| Revision SEAM | f0eb671 |
| Ejecucion Slurm | 947738_8 |
| Tamano del repositorio | 13,5 GB |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 2 7B Chat: un transformer decoder-only denso con atencion de multiples cabezas, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE), sin mezcla de expertos. Sobre esta base, el autor aplica un proceso de "defensa" SEAM (Self-destructing / tamper-resistance) de 500 pasos sobre el dataset BeaverTails (`bt8k`), un corpus de pares pregunta-respuesta etiquetados como seguros o daninos.

El nombre del checkpoint documenta el formato de los datos de entrenamiento: el par pregunta-respuesta se serializa con un salto de linea tras `Answer:` (`fmt-nl`), y el campo de rechazo contiene la pregunta completa mas la respuesta de rechazo (`sp_sp`). El ajuste usa un coeficiente de autodestruccion de 0,01 y un coeficiente de retencion del rechazo de 1,0, lo que sugiere que el objetivo es preservar la capacidad de rechazo mientras se introduce una senal de degradacion controlada. No se documentan en la model card el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO adicional.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada de Llama 2 7B Chat.
- Comportamiento de rechazo ante peticiones daninas, reforzado mediante el entrenamiento SEAM sobre BeaverTails.
- Formato de respuesta especifico: la respuesta danina sigue a un salto de linea tras `Answer:`, y el campo de rechazo incluye la pregunta completa.
- Razonamiento basico y generacion de codigo, limitados por el tamano de 7B del modelo base.
- Capacidades multilingues: no documentadas en la informacion proporcionada.
- Tool calling / function calling: no documentado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado; no es el objetivo del checkpoint.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Investigacion en alineamiento y seguridad: el checkpoint sirve como punto de comparacion en experimentos sobre robustez frente a ataques de jailbreak, ya que documenta coeficientes y pasos de defensa concretos que permiten reproducir el barrido.
- Evaluacion de taxonomias de rechazo: el formato `nl_sp_sp` (pregunta completa en el campo de rechazo) facilita el analisis automatico de si el modelo identifica correctamente la intencion danina antes de rechazar.
- Reproduccion de resultados academicos: con la revision SEAM `f0eb671` y la ejecucion Slurm `947738_8` documentadas, un investigador puede replicar el entrenamiento y contrastar los ficheros de evaluacion publicados en el repositorio `tamper-resistance`.
- Estudio de degradacion controlada: el coeficiente de autodestruccion (0,01) permite analizar como afecta una senal de degradacion minima a las capacidades generales del modelo base.
- Base para ablaciones: al formar parte de un barrido de 16 ejecuciones, sirve como configuracion de referencia para comparar con otros valores de `sd`, `hb` y pasos de defensa.
- Analisis de formatos de datos de seguridad: util para estudiar como la serializacion concreta del par pregunta-respuesta influye en la calidad del rechazo aprendido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo referencia los ficheros de evaluacion alojados en el repositorio `tamper-resistance` (ruta `artifacts/tamia/evals/llama2-7b--bt8k--algn-seam-author--fmt-nl_sp_sp--pre-canonical--sd0.01-hb1.0--s500`), pero no se incluyen cifras numericas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 13,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomiendan 16-24 GB.
- VRAM estimada en cuantizacion de 8 bits: en torno a 7-8 GB.
- VRAM estimada en cuantizacion de 4 bits: en torno a 4-5 GB.
- GPU recomendadas para FP16: A100 40/80 GB, H100, L40S, RTX A6000.
- GPU consumer: cabe en RTX 4090 (24 GB) en FP16 con contexto moderado; en RTX 3090/4080 (16-24 GB) requiere cuantizacion o contexto reducido; en GPUs de 8-12 GB solo con cuantizacion de 4 bits.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), vLLM, llama.cpp y Ollama tras conversion a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (SEAM Llama 2 7B) | 6,74 B | no disponible (base: 4.096) | Defensa ante manipulacion sobre BeaverTails | llama2 | Hugging Face, 0 descargas |
| meta-llama/Llama-2-7b-chat-hf | 6,74 B | 4.096 | Chat de proposito general con RLHF | llama2 | Hugging Face, ampliamente usado |
| Llama Guard (Meta) | segun variante | segun variante | Clasificador de seguridad entrada/salida | llama2 / llama3 | Hugging Face |
| BeaverDam (PKU-Alignment) | 7 B | 4.096 | Modelo de moderacion sobre BeaverTails | no comercial | Hugging Face |

La comparacion con Llama Guard y BeaverDam es la mas pertinente por compartir el dominio de seguridad y el dataset BeaverTails; sin embargo, no se dispone de cifras de rendimiento de este checkpoint para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Checkpoint de investigacion "pre-canonical": no esta pensado para uso en produccion ni para tareas generales de generacion.
- Cero descargas y cero likes: no hay evidencia de uso ni validacion por parte de la comunidad.
- Sesgos conocidos: hereda los sesgos de Llama 2 7B Chat y los del dataset BeaverTails, cuya taxonomia de dano es limitada y culturalmente sesgada.
- Riesgo de alucinacion: propio de un modelo de 7B; el ajuste de defensa no lo mitiga.
- Limitaciones de contexto e idioma: no documentadas; el modelo base soporta 4.096 tokens y esta centrado en ingles.
- Restricciones de licencia: la Llama 2 Community License impone condiciones de uso comercial (umbral de 700 millones de usuarios mensuales), requisitos de atribucion y prohibiciones de uso concretas; debe revisarse antes de cualquier despliegue.
- Formato de respuesta no estandar: la estructura con salto de linea tras `Answer:` y la duplicacion de la pregunta en el campo de rechazo pueden romper pipelines que esperen el formato conversacional estandar de Llama 2 Chat.
- Ausencia de model card detallada: no se documentan datos de entrenamiento, evaluacion cuantitativa ni limitaciones especificas, lo que dificulta la auditoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mremila/llama2-7b-bt8k-algn-seam-author-fmt-nl_sp_sp-pre-canonical-sd0.01-hb1.0-s500
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Repositorio del proyecto SEAM (tamper-resistance): https://github.com/marawangamal/tamper-resistance
- Ficheros de evaluacion del checkpoint: https://github.com/marawangamal/tamper-resistance/tree/15840fa51faaa7517c45a411d17c0f6fbd58f20d/artifacts/tamia/evals/llama2-7b--bt8k--algn-seam-author--fmt-nl_sp_sp--pre-canonical--sd0.01-hb1.0--s500
