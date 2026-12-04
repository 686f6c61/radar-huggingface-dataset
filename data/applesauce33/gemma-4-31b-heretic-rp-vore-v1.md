# applesauce33/Gemma-4-31B-Heretic-RP-Vore-v1

## Resumen

Gemma-4-31B-Heretic-RP-Vore-v1 es un ajuste fino de dominio del modelo Gemma 4 de 31B orientado a roleplay y escritura creativa para adultos, desarrollado por el usuario applesauce33. Se construye sobre `Ilya626/gemma-4-31B-it-SDFT-Heretic-RP`, una variante "herética" (sin censura) del Gemma 4 instructivo, y aplica un LoRA de rango 64 sobre las 410 capas lineales del modelo de lenguaje, fusionado a una fuerza de 0,70 en precision FP32 y exportado en BF16 nativo.

El modelo resuelve un problema muy concreto: la fluidez y el ritmo en transiciones fisicas y sensoriales dentro de narrativa de nicho (tematica vore y tropos fantasticos relacionados), donde el modelo base tiende a estancarse o entrar en bucles. Para ello se entreno con aproximadamente 56 millones de tokens de narrativa curada y puntuada automaticamente, preservando al mismo tiempo la continuidad multi-turno y el seguimiento de instrucciones del modelo base.

Es relevante por dos motivos tecnicos: mantiene el modo de razonamiento nativo de Gemma 4 (envoltura de turno y canal de pensamiento) y anade un mecanismo de direccion por etiquetas (`Tags:`) presente en el 75% de las secuencias de entrenamiento. El resultado es un modelo de 30.697 millones de parametros, contexto de hasta 100k+ tokens segun el autor, licencia Apache 2.0 y solo idioma ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (`Gemma4ForConditionalGeneration`, con `vision_config: null` en esta variante, uso solo texto) |
| Parametros totales | 30.697.345.280 (~30,7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 100k+ tokens segun el autor (entrenado con secuencias de 8.192 tokens empaquetadas) |
| Tipos de cuantizacion | BF16 nativo; FP8 blockwise 128x128 dinamico; GGUF Q6_K |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, ~61,4 GB); FP8 (~31,5 GB); GGUF (~25,5 GB) |

## Arquitectura y entrenamiento

La base es un transformer decoder-only de Gemma 4 en configuracion `Gemma4ForConditionalGeneration` con la torre de vision desactivada (`vision_config: null`), por lo que funciona como modelo de texto puro. Sobre el se aplico un LoRA en BF16 de rango 64 y alpha 64 con dropout 0,05 sobre las 410 capas lineales del modelo de lenguaje (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`), lo que supone 489,7 millones de parametros entrenables (1,57% del total). El entrenamiento se hizo en precision completa bfloat16, sin cuantizacion de 4 bits, con kernel Liger Fused Linear Cross-Entropy y `final_logit_softcapping = 30.0`.

El corpus de partida fueron 54.631 historias raspadas (~292M tokens brutos), limpiadas con reparacion de mojibake (`ftfy`), eliminacion de boilerplate, filtrado heuristico, hashing exacto y deduplicacion aproximada por MinHash LSH, quedando 52.495 historias unicas. Cada una se puntuo con un LLM local sobre una rubrica continua de 1 a 9 (calidad de prosa, coherencia espacial/anatomica, ritmo, detalle sensorial). El subconjunto final de preentrenamiento continuado fueron 10.153 historias top, empaquetadas en 6.832 secuencias de 8.192 tokens (55.967.730 tokens exactos) mas 66 secuencias de validacion de 101 historias no vistas. Se entreno 1 epoca (427 pasos de optimizador, batch efectivo de 16 secuencias / 131.072 tokens por paso) con AdamW de 8 bits, learning rate 3,0e-5 con decaimiento coseno y warmup del 3%, en una sola RTX PRO 6000 Blackwell de 96 GB durante ~22,5 horas. La fusion se hizo en FP32 acumulado a fuerza 0,70 (`W_bf16 = bf16(fp32(W_base) + 0.70 * (fp32(B) @ fp32(A)))`), con `delta_l2_norm = 6.6779` y sin NaN ni Inf. La perdida de validacion bajo de forma monotona de 2,495 a 2,422, sin sobreajuste aparente.

Las secuencias se envolvieron en el formato nativo de turno de Gemma 4 (`<bos><|turn>user...<turn|><|turn>model...<turn|>`) con mascara de perdida `-100` en el prefijo, de modo que el modelo solo aprende la prosa de la historia y el cierre de turno, conservando intacto el canal de razonamiento nativo (etiquetas think). El 75% de las secuencias incluia cabeceras `Tags: ...` de la comunidad, lo que permite direccionar escenas escribiendo una linea `Tags:` en la nota del autor, la ficha de personaje o el lorebook.

## Capacidades

- Generacion de texto narrativo y escritura creativa de ficcion, con enfasis en roleplay multi-turno y continuidad de personaje.
- Razonamiento nativo de Gemma 4 conservado (canal de pensamiento con etiquetas think).
- Seguimiento de instrucciones y cumplimiento de formato propios del modelo instructivo base.
- Continuidad en contextos largos: el autor reporta funcionamiento estable hasta 100k+ tokens.
- Direccion por etiquetas: una linea `Tags:` condiciona tono, tropos y foco de la escena.
- Integracion con SillyTavern y flujos de roleplay asistido.
- Capacidades multimodales: no disponibles en esta variante (torre de vision desactivada).
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas; el modelo esta orientado a generacion creativa.
- Multilingue: solo ingles.

## Casos de uso

- Roleplay conversacional en SillyTavern: el modelo mantiene voz de personaje, formato y continuidad a lo largo de sesiones largas gracias a la ventana de contexto extendida y al entrenamiento sobre el envoltorio de turno nativo.
- Escritura creativa de ficcion por capitulos: permite generar escenas largas con ritmo sostenido y sin los bucles que el modelo base produce en transiciones fisicas o sensoriales complejas.
- Direccion de escenas mediante etiquetas: un usuario puede anteponer `Tags: ...` en la nota del autor o el lorebook para fijar el tono y los tropos sin reescribir el prompt completo, ya que el 75% del entrenamiento uso ese mecanismo.
- Continuacion de narrativa interactiva con memoria larga: util en proyectos de ficcion serializada donde hay que recordar decenas de miles de tokens de trasfondo y relaciones entre personajes.
- Generacion de variantes de escena para autores: sirve como borrador controlado en flujos de escritura asistida, con el modo de razonamiento nativo disponible para planificar antes de redactar.
- Despliegue local privado: la version GGUF Q6_K (~25,5 GB) cabe en una RTX 5090 de 32 GB con contexto holgado, lo que permite ejecutar el modelo en estacion de trabajo sin enviar contenido sensible a la nube.
- Servicio de inferencia de alta concurrencia: la version FP8 (~31,5 GB) con vLLM o SGLang ofrece, segun el autor, aproximadamente el doble de velocidad de decodificacion que BF16 con perdida casi nula, adecuada para servir a varios usuarios de roleplay.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo reporta la curva de perdida de validacion sobre el corpus de dominio:

| Paso | Progreso | Tokens vistos | `eval_loss` en validacion |
| :---: | :---: | :---: | :---: |
| 85 | 20% | ~11,1M | 2,495 |
| 170 | 40% | ~22,3M | 2,446 |
| 255 | 60% | ~33,4M | 2,430 |
| 340 | 80% | ~44,6M | 2,424 |
| 427 (final) | 100% | 56,0M | 2,422 |

## Requisitos de hardware

- BF16 completo: ~61,4 GB de pesos; requiere GPU de 80-192 GB (H100, H200, B200, RTX PRO 6000, o 4x RTX 5090).
- FP8 blockwise: ~31,5 GB; encaja en GPUs de 48-96 GB o en 2x RTX 5090; el autor reporta ~2x mas rapido en decodificacion que BF16 con perdida casi nula.
- GGUF Q6_K: ~25,5 GB; cabe en una RTX 5090 de 32 GB con contexto holgado.
- GPU consumer: si, en RTX 5090 (32 GB) con la cuantizacion GGUF Q6_K; en GPUs de 24 GB habria que bajar a cuantizaciones menores no publicadas por el autor.
- Opciones de despliegue: vLLM y SGLang (BF16 o FP8, recomendado para SillyTavern), llama.cpp, KoboldCpp, LM Studio y Ollama (GGUF).
- Latencia y throughput: no se publican numeros absolutos; solo la comparacion relativa FP8 ~2x frente a BF16 en decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-31B-Heretic-RP-Vore-v1 | ~30,7B | 100k+ (segun autor) | Apache 2.0 | Roleplay NSFW de nicho, sin censura, con etiquetas | BF16, FP8, GGUF |
| Ilya626/gemma-4-31B-it-SDFT-Heretic-RP (base) | ~30,7B | no disponible | Apache 2.0 | Roleplay sin censura generalista | safetensors |
| Gemma 4 31B instructivo original | ~30,7B | no disponible | Gemma license | Asistente general con alineamiento | safetensors, GGUF de terceros |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Contenido para adultos (18+): el modelo esta entrenado sobre ficcion adulta explicita, incluida tematica vore; no es apto para uso general ni para menores.
- Solo ingles: no hay soporte multilingue documentado.
- Riesgo de alucinacion y de deriva narrativa fuera del dominio entrenado; el ajuste esta muy especializado y puede degradar el rendimiento en tareas generales de razonamiento o codigo.
- Sesgos: el corpus procede de historias raspadas de la comunidad, sin documentacion sobre filtrado de sesgos; es probable que reproduzca sesgos de ese material.
- Sin torre de vision: aunque el checkpoint declare `Gemma4ForConditionalGeneration`, la configuracion tiene `vision_config: null`, por lo que no procesa imagenes.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado sigue sujeto a las politicas de la plataforma de despliegue y a la legislacion aplicable sobre material adulto.
- El modelo base es una variante "herética" sin censura; las salvaguardas del Gemma original estan ausentes, lo que exige controles propios en produccion.
- No hay benchmarks estandar publicados, por lo que la calidad fuera del dominio de roleplay no esta medida.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face (BF16): https://huggingface.co/applesauce33/Gemma-4-31B-Heretic-RP-Vore-v1
- Version FP8: https://huggingface.co/applesauce33/Gemma-4-31B-Heretic-RP-Vore-v1-FP8
- Version GGUF Q6_K: https://huggingface.co/applesauce33/Gemma-4-31B-Heretic-RP-Vore-v1-GGUF
- Modelo base: https://huggingface.co/Ilya626/gemma-4-31B-it-SDFT-Heretic-RP
