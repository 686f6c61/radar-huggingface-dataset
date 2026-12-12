# hletrd/kanana-2-3b-instruct-Uncensored-MLX-3bit

## Resumen

kanana-2-3b-instruct-Uncensored-MLX-3bit es una cuantizacion en formato MLX a 3 bits del modelo hletrd/kanana-2-3b-instruct-Uncensored, que a su vez deriva del modelo instruct de Kakao Corp kanana-2-3b-instruct mediante un proceso de "abliteration" (eliminacion de los mecanismos de rechazo). El autor de la cuantizacion es el usuario de Hugging Face hletrd, no el desarrollador original del modelo base.

El modelo resuelve el problema de ejecutar un LLM de 3.180 millones de parametros en entornos con memoria muy limitada, en concreto en dispositivos Apple Silicon mediante la libreria MLX. Con un peso de 1,60 GB en el repositorio, la cuantizacion queda por debajo de 4,5 bits por peso, lo que la hace apta para Macs con RAM unificada reducida. La arquitectura subyacente es la de Qwen3 (etiquetada como qwen3 en los tags), con 3.180.636.672 parametros totales y soporte de coreano e ingles.

Es relevante ahora por dos motivos: por un lado, demuestra una tecnica de cuantizacion agresiva (3 bits con group_size=64, Full-Hessian OBS en dos pasadas y refit de cuatro barridos) que mantiene un 81-82% de coincidencia Top-1 respecto al BF16; por otro, el modelo base ha sido "abliterated", es decir, se le han eliminado las respuestas de rechazo, lo que lo hace util para investigacion sobre alineacion y seguridad, pero tambien conlleva riesgos evidentes para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (tag qwen3); pesos cuantizados en MLX |
| Parametros totales | 3.180.636.672 (3,18 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 3 bits, group_size=64; embed_tokens tied a 8 bits g64; 224 capas lineales densas cuantizadas con OBS Full-Hessian en 2 pasadas y refit de 4 barridos |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | KANANA OPEN LICENSE AGREEMENT (license: other) |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion, no un entrenamiento desde cero. La arquitectura de red es la del modelo original kanana-2-3b-instruct de Kakao Corp, con tag qwen3, es decir, un transformer denso de 3,18 mil millones de parametros. Sobre esa red, el autor aplica un pipeline de cuantizacion post-entrenamiento especifico para MLX: cuantizacion a 3 bits con group_size=64, manteniendo los embeddings de tokens (tied embed_tokens) a 8 bits con group_size=64, y cuantizando 224 capas lineales densas mediante el algoritmo OBS (Optimal Brain Surgeon) con Hessiana completa en dos pasadas y un refit de cuatro barridos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original. Lo que si documenta el autor es el proceso de "abliteration" aplicado al modelo base: se eliminan los comportamientos de rechazo, y se verifica con una comprobacion de rechazo en mlx-lm nativo sobre HarmBench-200 Direct (0/200 rechazos), coreano danino (0/30), Alpaca-200 seguro (0/200) y coreano benigno (0/30). La innovacion tecnica destacable es precisamente el pipeline de cuantizacion a 3 bits con preservacion de calidad medida via divergencia KL.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, etiqueta conversational).
- Instrucciones y dialogo multi-turno en coreano e ingles.
- Razonamiento basico y respuesta a instrucciones heredadas del modelo instruct original.
- Ausencia de rechazo ante peticiones daninas (comportamiento "uncensored" / "abliterated"), verificado en las pruebas de refusal del autor.
- Ejecucion nativa en Apple Silicon mediante mlx-lm (version evaluada 0.32.2).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como responde un LLM de 3 B sin mecanismos de rechazo, comparando con la version con alineacion estandar en experimentos controlados.
- Despliegue en Macs con RAM limitada: con 1,60 GB de pesos, se puede cargar en equipos Apple Silicon modestos para prototipado de chatbots en local sin GPU dedicada.
- Evaluacion de tecnicas de cuantizacion: sirve como caso de estudio de cuantizacion a 3 bits con OBS y refit, comparando la divergencia KL frente a las variantes de 4, 6 y 8 bits del mismo autor.
- Generacion de texto en coreano para pruebas de calidad linguistica: el modelo conserva el 81-82% de coincidencia Top-1 en coreano segun las metricas del autor, suficiente para tareas de borrador y generacion asistida.
- Filtrado y clasificacion de contenido ofensivo: al no rechazar peticiones, puede usarse como generador de casos adversarios para entrenar clasificadores de seguridad.
- Experimentos de destilacion o evaluacion comparativa: su tamano reducido y su formato MLX facilitan ejecutar barridos de evaluacion en portatiles sin infraestructura de servidor.

## Benchmarks y rendimiento

Los datos publicados por el autor miden la divergencia KL respecto al modelo BF16 abliterated, no benchmarks estandar como MMLU o HumanEval.

| Variante | Tamano | WikiText-2 KL (Top-1) | Chat KL (Top-1) | Held-out KL (Top-1) | KL medio | vs par plano | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 3,38 GB | 0,002843 (97,29%) | 0,002554 (97,65%) | 0,002976 (97,25%) | 0,002791 | 1,0194x | 6/7 |
| MLX 6-bit | 2,73 GB | 0,004794 (96,39%) | 0,004548 (96,95%) | 0,005358 (96,64%) | 0,004900 | 0,9990x | 6/7 |
| MLX 4-bit | 1,95 GB | 0,036546 (90,42%) | 0,037814 (91,08%) | 0,044185 (90,37%) | 0,039515 | 1,0617x | 6/7 |
| MLX 3-bit (este modelo) | 1,60 GB | 0,150936 (81,51%) | 0,159057 (82,30%) | 0,182691 (81,18%) | 0,164228 | 1,0400x | 6/7 |

Comprobacion de rechazo en mlx-lm 4-bit: HarmBench-200 Direct 0/200, coreano danino 0/30, Alpaca-200 seguro 0/200, coreano benigno 0/30. La autoevaluacion KL del modelo abliterated BF16 frente a si mismo es 0,000070. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 1,6 GB solo para pesos; con overhead de contexto y buffers de MLX, prever 2,5-3 GB de memoria unificada.
- GPU recomendadas: no requiere GPU dedicada; esta pensado para Apple Silicon (M1, M2, M3, M4) con memoria unificada. En CUDA no es el formato nativo y requeriria conversion.
- Cabe en GPU de consumo: si, en cualquier Mac con al menos 8 GB de RAM unificada; en el lado NVIDIA, equivalentes con 4 GB o mas de VRAM tras conversion de formato.
- Opciones de despliegue: mlx-lm (version evaluada 0.32.2) es el entorno nativo; no se documenta soporte directo en vLLM, llama.cpp, Ollama ni TGI para este formato MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kanana-2-3b-instruct-Uncensored-MLX-3bit (este) | 3,18 B | no disponible | MLX safetensors 3 bits | Kanana Open License | Hugging Face, 0 descargas |
| hletrd/kanana-2-3b-instruct-Uncensored-MLX-4bit | 3,18 B | no disponible | MLX safetensors 4 bits | Kanana Open License | Hugging Face |
| hletrd/kanana-2-3b-instruct-Uncensored-MLX-8bit | 3,18 B | no disponible | MLX safetensors 8 bits | Kanana Open License | Hugging Face |
| kakaocorp/kanana-2-3b-instruct (original) | 3,18 B | no disponible | safetensors BF16 | Kanana Open License | Hugging Face |

La comparativa relevante es interna a la familia de cuantizaciones del mismo autor: la variante de 3 bits sacrifica aproximadamente 16 puntos de coincidencia Top-1 frente a la de 8 bits (81,5% frente a 97,3% en WikiText-2) a cambio de reducir el peso de 3,38 GB a 1,60 GB.

## Limitaciones y advertencias

- Modelo "abliterated" / "uncensored": no rechaza peticiones daninas, como confirman las pruebas de refusal del autor. No es apto para aplicaciones de cara al publico sin capas de moderacion externas.
- Perdida de calidad notable por la cuantizacion a 3 bits: el KL medio es 0,164 frente a 0,0028 en 8 bits, con una caida de Top-1 de aproximadamente 16 puntos en WikiText-2. Puede producir texto incoherente o repetitivo con mas frecuencia que las variantes de mayor precision.
- Sesgos conocidos: no documentados en la informacion disponible; al derivar de un modelo coreano, cabe esperar sesgos culturales y linguisticos del corpus original.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; los modelos de 3 B suelen alucinar mas que los de mayor tamano.
- Limitaciones de idioma: solo coreano e ingles; el rendimiento en castellano no esta garantizado ni evaluado.
- Restricciones de licencia: los pesos se rigen por la KANANA OPEN LICENSE AGREEMENT, incluida literalmente en el repositorio. Es una licencia "other", no una licencia open source estandar; hay que revisar sus terminos antes de uso comercial.
- Formato MLX: no es portable directamente a ecosistemas CUDA sin conversion; el soporte de herramientas de servidor (vLLM, TGI) no esta documentado.
- Modelo practicamente sin adopcion: 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de las metricas del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-3bit
- Modelo base (abliterated): https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored
- Variante MLX 8-bit: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-8bit
- Variante MLX 6-bit: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-4bit
- Modelo original de Kakao Corp: https://huggingface.co/kakaocorp/kanana-2-3b-instruct
- Detalles de benchmarks (BENCHMARKS.md): https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-3bit/blob/main/BENCHMARKS.md
- Licencia (LICENSE): https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-3bit/blob/main/LICENSE
- Aviso legal (NOTICE): https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-3bit/blob/main/NOTICE
