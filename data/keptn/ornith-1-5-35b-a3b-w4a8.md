# keptn/ornith-1.5-35b-a3b-w4a8

## Resumen

Ornith 1.5 35B-A3B w4a8 es una cuantizacion de 4 bits de los expertos y 8 bits en el resto de capas del modelo multimodal Ornith-1.5-35B-A3B, publicada por el usuario keptn para el motor de inferencia radiance sobre GPUs AMD RDNA4. El modelo base lo desarrolla el equipo Ornith y esta construido sobre Qwen3.5 (licencia Apache 2.0); se trata de un transformer de tipo Mixture of Experts con capacidad de vision, razonamiento con modo thinking y decodificacion especulativa mediante su propia cabeza MTP.

La aportacion de esta ficha no es el modelo en si, sino el empaquetado: un unico fichero `.rad` de 19,75 GiB que permite ejecutar el modelo completo en una sola tarjeta de 32 GB sin recurrir a memoria del host, algo imposible con los pesos en bf16 o FP8. La cuantizacion usa un codebook de 4 bits para los expertos (con rotacion Hadamard de 128 y GPTQ) e IQ8R (int8) para el resto de lineales, incluyendo `lm_head` y activaciones.

Es relevante para quienes despliegan modelos MoE grandes en hardware AMD consumer o de estacion de trabajo (Radeon AI PRO R9700) y necesitan contexto largo: soporta 262.144 tokens con cache KV en int8 y hasta 8 secuencias concurrentes, con velocidades medidas de 56,8 y 92,8 tokens por segundo en una sola tarjeta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (base Qwen3.5), multimodal image-text-to-text, con cabeza MTP para decodificacion especulativa |
| Parametros totales | 35B (aproximado, segun denominacion del modelo base) |
| Parametros activos | A3B (aproximadamente 3B activos, segun denominacion del modelo base) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Expertos: 4-bit codebook con escala FP8 por cada 64 pesos, rotacion Hadamard 128, GPTQ. Otras lineales: IQ8R (int8, rotacion Hadamard 128, escala u8 por 256 pesos bajo escala bf16 por fila). Activaciones int8. `lm_head` int8 con escala bf16 por 128 pesos |
| Idiomas soportados | no disponible |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | `.rad` (formato propietario del motor radiance); tamano 19,75 GiB |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 35B parametros totales con unos 3B activos por token, derivado de Qwen3.5 y adaptado por el equipo Ornith. Incorpora una cabeza MTP (multi-token prediction) que actua como drafter nativo para decodificacion especulativa, y un modo thinking activado por defecto en la plantilla de chat. Es multimodal: acepta texto e imagenes como entrada. El repositorio no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO; esa informacion corresponde a la model card del modelo base, no incluida aqui.

Esta version concreta no reentrena nada: es una conversion de pesos. Los expertos se cuantizan a 4 bits con un codebook y GPTQ, con rotacion Hadamard para reducir outliers, mientras que el resto de lineales pasan a IQ8R (int8) partiendo directamente de la release en bf16. La version 2.0 cambio precisamente eso: radiance 2.0 ya no sirve los bloques FP8 de la version 1.0, asi que las lineales no-expertas se regeneraron en IQ8R mientras los expertos quedaron intactos. La cabeza MTP conserva sus expertos redondeados al vecino mas cercano por falta de estadisticas registradas.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo thinking activable o desactivable por peticion mediante `chat_template_kwargs`.
- Comprension de imagenes (pipeline image-text-to-text), con entrada conjunta de texto e imagen.
- Generacion de codigo, con ajustes de muestreo recomendados propios (temperatura 0,6 y sin penalizacion de presencia).
- Decodificacion especulativa integrada mediante la cabeza MTP del propio modelo, con 3 tokens draft.
- Contexto largo de hasta 262.144 tokens, adecuado para documentos extensos o sesiones prolongadas.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponible el listado de idiomas.

## Casos de uso

- Asistente de codigo en estacion de trabajo AMD: con los ajustes de muestreo para codigo (temperatura 0,6, presencia 0) y decodificacion especulativa, el modelo cabe en una Radeon AI PRO R9700 de 32 GB y sirve para autocompletado, refactorizacion y explicacion de codigo sin depender de la nube.
- Analisis de documentos largos con imagenes: gracias a los 262.144 tokens de contexto y a la entrada multimodal, se pueden procesar informes con tablas y figuras en una sola sesion, manteniendo coherencia entre secciones.
- Razonamiento supervisado por lotes: el modo thinking permite obtener cadenas de razonamiento en tareas de matematicas o logica; conviene reservar margen de salida, ya que el autor advierte que tareas dificiles pueden superar los 32k tokens de salida.
- Despliegue en servidor de inferencia AMD con concurrencia moderada: la configuracion recomendada admite 8 secuencias simultaneas y 1.038.448 tokens de contexto en cache con una tarjeta, lo que cubre equipos pequenos de desarrollo.
- Prototipado de agentes con vision: la combinacion de contexto largo, imagen y modo thinking permite iterar sobre flujos de razonamiento visual sin salir del hardware local.
- Evaluacion comparativa de cuantizaciones: el autor publica metricas KL frente al bf16 original, lo que hace de este fichero una referencia util para medir el impacto de w4a8 en la calidad antes de adoptarlo en produccion.
- Inferencia en dos tarjetas para sesiones de contexto completo: con `tp: 2` y `p2p: on` se alcanzan 8 sesiones de longitud maxima, util para servir cargas con documentos muy largos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor solo reporta metricas de fidelidad frente al bf16 original y de velocidad:

| Metrica | Este fichero (w4a8) | keptn/ornith-1.5-35b-a3b-iq8r |
|---|---|---|
| KL media (80 preguntas MT-Bench, ambos turnos) | 0,0122 | 0,00390 |
| KL percentil 99 | 0,140 | 0,0466 |
| Token top identico | 96,7% | 98,2% |
| Ratio de perplejidad | x1,003 | x1,000 |
| Velocidad (1 tarjeta, i8 KV, greedy, 3 draft MTP) | 56,8 y 92,8 tok/s en dos prompts cortos | no disponible |

La evaluacion de calidad se hizo sobre 42.305 tokens de respuesta, con temperatura de referencia bf16 en transformers con aritmetica fp32, plantilla de chat del modelo y thinking desactivado.

## Requisitos de hardware

- VRAM: el fichero pesa 19,75 GiB; con cache KV int8 a 262.144 tokens y 8 secuencias, radiance reporta 11,94 GiB de cache en una tarjeta, lo que encaja en 32 GB.
- GPU probadas: una y dos Radeon AI PRO R9700 (RDNA4). Cuatro tarjetas no estan probadas en radiance 2.0.
- Compatibilidad consumer: el autor indica que esta pensado para una tarjeta de 32 GB; no se menciona soporte en GPUs de 24 GB ni en hardware NVIDIA.
- Software: exclusivamente el motor radiance 2.0.0 o superior, distribuido como imagen Docker `stilldeadcode/radiance:2.0.0`. No se ofrece GGUF ni compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Configuracion: `tp: 1` para una tarjeta; `tp: 2` o `tp: 4` con `p2p: on` para varias; `num-speculative-tokens: 3` para usar el drafter MTP.
- Throughput: 56,8 y 92,8 tokens por segundo en una tarjeta con prompts cortos; no hay mediciones con cargas largas ni con concurrencia alta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| keptn/ornith-1.5-35b-a3b-w4a8 (este) | 35B totales, ~3B activos | 262.144 | `.rad`, radiance 2.0, AMD RDNA4 | MIT | Hugging Face, 125 descargas |
| keptn/ornith-1.5-35b-a3b-iq8r | 35B totales, ~3B activos | no disponible | `.rad`, radiance | MIT | Hugging Face |
| ornith-ai/Ornith-1.5-35B-A3B (bf16) | 35B totales, ~3B activos | no disponible | safetensors, transformers | MIT | Hugging Face |
| ornith-ai/Ornith-1.5-35B-A3B-FP8 | 35B totales, ~3B activos | no disponible | FP8, transformers | MIT | Hugging Face |

La comparacion con modelos de otros fabricantes (por ejemplo, alternativas MoE de tamano similar en el ecosistema Qwen) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia total de radiance 2.0.0 o superior: no hay pesos en safetensors, GGUF ni ningun otro formato estandar en este repositorio, lo que limita el uso a hardware AMD RDNA4.
- Perdida de calidad medible: la KL media es 0,0122 frente a 0,00390 de la variante IQ8R, y el 3,3% de los tokens top no coinciden con la referencia bf16.
- Los expertos de la capa MTP no tienen estadisticas registradas y se redondearon al vecino mas cercano, lo que puede degradar la calidad del drafter especulativo.
- Con thinking activado, las tareas dificiles pueden requerir mas de 32k tokens de salida, lo que agota el presupuesto de generacion en muchos entornos.
- La velocidad solo se comprobo con dos prompts cortos; no hay datos de throughput con secuencias largas o concurrencia alta, y BetterBench no se ha ejecutado en radiance 2.0.
- Las imagenes no se compararon con transformers para esta version, por lo que la fidelidad multimodal no esta verificada.
- Cuatro tarjetas no estan probadas en radiance 2.0.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; se aplican los del modelo base.
- Idioma: no se especifica la lista de idiomas soportados, por lo que el rendimiento en castellano no esta verificado.
- Licencia MIT: permite uso comercial, pero conviene revisar el fichero `LICENSE` del repositorio base por si el modelo original anade condiciones adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/keptn/ornith-1.5-35b-a3b-w4a8
- Variante IQ8R del mismo autor: https://huggingface.co/keptn/ornith-1.5-35b-a3b-iq8r
- Modelo base bf16: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Modelo base FP8: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B-FP8
- Repositorio del modelo Ornith: https://github.com/ornith-ai/Ornith-1
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
- Guia Docker de radiance: https://codeberg.org/StillDeadcode/radiance/src/branch/main/docs/DOCKER.md#run-it
- Dataset MT-Bench: https://huggingface.co/datasets/lmsys/mt_bench_human_judgments
