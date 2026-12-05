# keptn/ornith-1.5-122b-w4a8

## Resumen

Ornith 1.5 122B w4a8 es una cuantizacion de 4 bits de los expertos y 8 bits del resto de capas lineales del modelo multimodal Ornith 1.5 122B, desarrollado por el equipo Ornith (ornith-ai) sobre la base de Qwen3.5. La publica el usuario keptn en formato propietario `.rad` para el motor de inferencia radiance, orientado especificamente a GPUs AMD RDNA4. El objetivo es claro: comprimir un modelo MoE de 122.000 millones de parametros en un unico fichero de 64,63 GiB que quepa en cuatro tarjetas de 32 GB sin recurrir a memoria de host.

El modelo base es un transformer de mezcla de expertos (MoE) con capacidades de vision, razonamiento y decodificacion especulativa mediante su propia cabeza MTP (multi-token prediction). La cuantizacion preserva una calidad muy cercana al original en bf16: la divergencia KL media sobre MT-Bench es de 0,0136 y el token top coincide en el 96,8% de los casos, con una relacion de perplejidad de x1,001.

La relevancia de esta ficha es doble: por un lado documenta una de las pocas rutas practicas para servir un modelo de 122B en hardware AMD de consumo profesional (Radeon AI PRO R9700), y por otro advierte de las limitaciones del ecosistema radiance, que en esta version solo ofrece kernel de atencion para la configuracion de cuatro tarjetas. El contexto declarado alcanza los 262.144 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision y cabeza MTP para decodificacion especulativa; base Qwen3.5 |
| Parametros totales | 122.000 millones (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Expertos: 4 bits (codebook, escala FP8 por cada 64 pesos, rotacion Hadamard sobre 128, GPTQ). Resto de lineales: IQ8R (int8, rotacion Hadamard sobre 128, escala u8 por cada 256 pesos bajo escala bf16 por fila). Activaciones int8; lm_head int8 con escala bf16 por cada 128 pesos |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.rad` (formato propietario del motor radiance); fichero unico de 64,63 GiB |
| Tamano del repo | 138,8 GB |
| Motor de inferencia | radiance 2.1.0 o superior |
| Hardware probado | 4 x Radeon AI PRO R9700 (32 GB), 300 W |
| KV cache | i8; 13,67 GiB por tarjeta con 262.144 tokens y 8 secuencias (2.097.152 tokens en total) |

## Arquitectura y entrenamiento

El modelo base Ornith 1.5 122B es un transformer de mezcla de expertos construido sobre Qwen3.5 (licencia Apache 2.0), con soporte de entrada texto e imagen y una cabeza MTP propia que actua como drafter para decodificacion especulativa (3 tokens draft en la configuracion recomendada). La cuantizacion w4a8 aplica 4 bits a los expertos y 8 bits al resto de proyecciones lineales, con rotacion Hadamard sobre bloques de 128 para reducir outliers y escalas por fila en bf16. Los expertos usan GPTQ con codebook de 4 bits; las demas lineales usan IQ8R derivado de las recetas `qwen4exp-w4nl64-i8-hc8m.recipe` y `q36-35b-a3b-iq8r.recipe` del propio motor radiance.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. La version 2.0 del fichero (18 de noviembre de 2026) rehace todas las lineales fuera de los expertos en IQ8R a partir de la release bf16, porque radiance 2.x ya no sirve los bloques FP8 de la version 1.0; los expertos permanecen sin cambios. Los expertos de la capa MTP no tienen estadisticas registradas y se redondearon al vecino mas cercano.

## Capacidades

- Generacion de texto y razonamiento con modo "thinking" activado por defecto (se puede desactivar por peticion con `chat_template_kwargs.enable_thinking: false`).
- Procesamiento de imagen ademas de texto (pipeline image-text-to-text).
- Decodificacion especulativa nativa mediante la cabeza MTP del propio modelo, con 3 tokens draft.
- Generacion de codigo: la model card incluye ajustes de muestreo especificos para codigo preciso (temperatura 0,6 y sin penalizacion de presencia).
- Conversaciones multi-turno con contexto muy largo (hasta 262.144 tokens).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente, aunque el modo thinking y el contexto largo lo permiten.

## Casos de uso

- Asistente de codigo en produccion: con los ajustes de muestreo recomendados para codigo (temperatura 0,6, sin penalizacion de presencia) y el modo thinking desactivable, el modelo puede integrarse en pipelines de revision y generacion de codigo donde se prioriza precision sobre creatividad.
- Analisis de documentos largos con imagenes: la ventana de 262.144 tokens y la entrada multimodal permiten procesar manuales tecnicos, informes con graficos o capturas en una sola sesion, manteniendo coherencia entre turnos.
- Razonamiento multi-paso con thinking: tareas de matematicas, planificacion o depuracion compleja se benefician del modo thinking, aunque la model card advierte que las tareas dificiles pueden superar los 32.000 tokens de salida.
- Despliegue on-premise en hardware AMD: el formato esta pensado para cuatro Radeon AI PRO R9700, lo que permite servir un modelo de 122B en infraestructura AMD sin depender de CUDA ni de memoria de host.
- Atencion al cliente multimodal: conversaciones multi-turno con contexto largo y entrada de imagen para resolver incidencias que incluyan capturas de pantalla o fotos del producto.
- Servicio de inferencia con multiples streams: la configuracion de referencia admite 8 secuencias simultaneas con 2.097.152 tokens de cache KV total, util para entornos con varios usuarios concurrentes y un throughput agregado de 180 tokens/s en cuatro tarjetas.

## Benchmarks y rendimiento

Calidad frente al original bf16 sobre las 80 preguntas de MT-Bench (ambos turnos, 42.305 tokens de respuesta, thinking desactivado, radiance 2.1.0 en cuatro tarjetas con KV i8):

| Metrica | Este fichero (v2.0) | Version 1.0 | w4a8-dflash2 |
|---|---|---|---|
| KL media | 0,0136 | 0,0174 | 0,0136 |
| KL percentil 99 | 0,171 | 0,222 | 0,171 |
| Token top identico | 96,8% | 96,4% | 96,8% |
| Relacion de perplejidad | x1,001 | x1,002 | x1,001 |

Rendimiento en Radeon AI PRO R9700 a 300 W, radiance 2.1.0, KV i8, 3 tokens draft, thinking desactivado, BetterBench 0.6.1 con temperatura 0,7 (mediana):

| Metrica | 1 tarjeta | 2 tarjetas | 4 tarjetas |
|---|---|---|---|
| Decode, un stream | no servido | no servido | 61,3 tokens/s |
| Prefill a 24k tokens | no servido | no servido | 7.405 tokens/s |
| 4 streams, total | no servido | no servido | 180 tokens/s |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: el fichero de pesos ocupa 64,63 GiB; con KV cache i8 a 262.144 tokens y 8 secuencias se anaden 13,67 GiB por tarjeta en la configuracion de cuatro GPUs.
- Configuracion minima: cuatro tarjetas de 32 GB. En una o dos tarjetas el modelo no se sirve porque tiene 16 cabezas de query por cabeza KV y radiance no dispone de kernel de atencion para ese caso con tamano de cabeza 256.
- GPU probada: Radeon AI PRO R9700 (RDNA4, 32 GB) a 300 W.
- Compatibilidad con GPU de consumo: no disponible; el modelo requiere el ecosistema ROCm/RDNA4 y el motor radiance, por lo que no se plantea en GPUs NVIDIA consumer con este formato.
- Despliegue: exclusivamente mediante radiance 2.1.0 o superior, distribuido como imagen Docker `stilldeadcode/radiance:2.1.0`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI con este fichero `.rad`.
- Throughput: 61,3 tokens/s en decode de un stream, 180 tokens/s agregados con 4 streams y 7.405 tokens/s de prefill a 24k tokens en cuatro tarjetas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| keptn/ornith-1.5-122b-w4a8 (esta ficha) | 122B (MoE) | 262.144 | `.rad` / radiance 2.1.0, 4 x 32 GB AMD | MIT | Hugging Face, 112 descargas |
| keptn/ornith-1.5-122b-w4a8-dflash2 | 122B (MoE) | 262.144 | `.rad` / radiance, drafter distinto | MIT | Hugging Face |
| ornith-ai/Ornith-1.5-122B-FP8 | 122B (MoE) | no disponible | FP8, transformers | MIT | Hugging Face |
| ornith-ai/Ornith-1.5-122B (bf16) | 122B (MoE) | no disponible | safetensors bf16 | MIT | Hugging Face |

Las alternativas de otros fabricantes con tamano y categoria comparables no estan documentadas en la informacion proporcionada.

## Limitaciones y advertencias

- El decode es notablemente mas lento que la version 1.0 en radiance 1.x: 61,3 frente a 216,6 tokens/s con la cabeza MTP (medido a 215 W en la version 1.0). La causa no esta identificada.
- El fichero exige cuatro tarjetas; no se sirve en una o dos por falta de kernel de atencion para 16 cabezas de query por cabeza KV con tamano de cabeza 256.
- Los expertos de la capa MTP no tienen estadisticas registradas y se redondearon al vecino mas cercano, lo que puede afectar ligeramente a la calidad de los tokens draft.
- Las imagenes no se han comparado con HF transformers en esta version, por lo que la fidelidad de la cuantizacion en el dominio visual no esta verificada.
- Con thinking activado, las tareas dificiles pueden requerir mas de 32.000 tokens de salida, lo que consume contexto y aumenta la latencia.
- Dependencia total del motor radiance y del stack ROCm/RDNA4: no hay portabilidad a otros motores ni a GPUs NVIDIA con este fichero.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; se aplican los del modelo base, sin evaluacion publicada.
- Licencia MIT, heredada del modelo base, permite uso comercial sin restricciones adicionales documentadas.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/keptn/ornith-1.5-122b-w4a8
- Variante con drafter dflash2: https://huggingface.co/keptn/ornith-1.5-122b-w4a8-dflash2
- Modelo base bf16: https://huggingface.co/ornith-ai/Ornith-1.5-122B
- Modelo base FP8: https://huggingface.co/ornith-ai/Ornith-1.5-122B-FP8
- Repositorio del equipo Ornith: https://github.com/ornith-ai/Ornith-1
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
- Guia Docker de radiance: https://codeberg.org/StillDeadcode/radiance/src/branch/main/docs/DOCKER.md#run-it
- Dataset MT-Bench: https://huggingface.co/datasets/lmsys/mt_bench_human_judgments
