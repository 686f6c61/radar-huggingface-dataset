# liangyue36/qwen3-1.7b-dictation-polish-GGUF

## Resumen

Qwen3-1.7B dictation polish es un ajuste fino del modelo Qwen3-1.7B de Alibaba Qwen, desarrollado por el usuario independiente liangyue36, cuyo objetivo es transformar transcripciones brutas de reconocimiento automatico del habla en texto escrito limpio. El modelo elimina muletillas y repeticiones, resuelve autocorrecciones a mitad de frase (por ejemplo, "siete, no, siete y media" pasa a "7:30"), anade puntuacion y conserva terminos en ingles y cifras en dictados mixtos chino-ingles. Se distribuye unicamente en formato GGUF cuantizado Q6_K y esta pensado para ejecutarse en local con llama.cpp.

El modelo parte de la arquitectura transformer densa de Qwen3-1.7B y se ha especializado mediante un LoRA de SFT (v2.1) seguido de un DPO on-policy estilo RPO, con el modo de razonamiento desactivado. Es la variante de mayor precision de la familia de herramientas Utter / voxt-polish, orientada a dictado en tiempo real sobre Apple silicon, con latencias de aproximadamente 0,5-0,7 segundos por frase en un M1 Pro.

Su relevancia actual radica en que aborda un problema practico y poco cubierto por los modelos generalistas: la normalizacion de texto post-ASR con preservacion estricta de entidades, cifras y terminos tecnicos, incluyendo soporte para un bloque de glosario opcional que el modelo aplica sin filtrar las etiquetas en la salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-1.7B) con adaptadores LoRA fusionados |
| Parametros totales | 1,7 mil millones (modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K (unico archivo publicado, 1352,08 MiB) |
| Idiomas soportados | chino (zh) e ingles (en), incluido dictado mixto |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Q6_K); el modelo base esta en safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3-1.7B. El ajuste se realizo en tres fases. Primero, un SFT con LoRA de rango 32 y alpha 64 aplicado a todas las proyecciones de atencion y MLP, durante 2 epocas con tasa de aprendizaje 1e-4 y perdida solo sobre el turno del asistente, usando 1.367 pares de dictado chino/ingles limpios (dictados personales anonimizados mas anclas sinteticas auditadas que cubren autocorrecciones, dictado mixto, parrafos largos y sustitucion de terminos por glosario; similitud maxima con los conjuntos de evaluacion de 0,4645). El modo de razonamiento se mantuvo desactivado durante todo el entrenamiento y la inferencia.

Posteriormente se aplico un DPO estilo RPO con LoRA de rango 16 y alpha 32, beta 0,1, tasa de aprendizaje 5e-6 y un ancla NLL normalizada por longitud con peso 0,2, durante 2 epocas sobre 76 pares de preferencia de variable unica y longitud equilibrada (diferencia media de -0,04 caracteres), minados mediante muestreo on-policy cuatriplicado del modelo SFT. La recompensa de accuracy paso de 0,5263 a 0,7763 y el margen medio quedo en +0,1501. Finalmente, el modelo se fusiono a bf16 y se cuantizo a Q6_K con `llama-quantize`. Los datos de entrenamiento no se han publicado.

## Capacidades

- Normalizacion de texto post-ASR: eliminacion de muletillas, repeticiones y contenido previo a una autocorreccion.
- Resolucion de autocorrecciones a mitad de frase ("siete, no, siete y media" a "7:30").
- Anadido de puntuacion y conversion a registro escrito.
- Preservacion de terminos en ingles y cifras en dictados mixtos chino-ingles.
- Aplicacion de un bloque `<glossary>` opcional al inicio del mensaje de usuario para corregir nombres propios y terminos, sin filtrar las etiquetas en la salida.
- Modo de no respuesta: el modelo no contesta preguntas ni explica, solo devuelve el texto pulido.
- No soporta tool calling ni function calling segun la informacion disponible.
- No se documentan capacidades de agente, vision ni audio (procesa texto, no audio).

## Casos de uso

- Dictado personal en tiempo real: integrado en la herramienta Utter sobre Apple silicon, convierte la salida de un motor ASR en texto limpio con latencia de 0,5-0,7 s por frase en un M1 Pro, adecuado para escritura por voz continua.
- Documentacion clinica o legal dictada: el modelo preserva entidades y cifras (98,3 % de preservacion de entidades en la prueba holdout40) y rinde bien en el dominio legal de oficina (9,65/10 en la evaluacion ciega), lo que lo hace apto para borradores que luego revisa un profesional.
- Transcripcion de reuniones mixtas chino-ingles: mantiene los terminos tecnicos en ingles dentro de frases en chino, util en equipos de ingenieria bilingues.
- Post-procesado de subtitulos y notas de voz: convierte transcripciones con muletillas en parrafos legibles con puntuacion, para su publicacion o archivado.
- Normalizacion de cifras y unidades en dictados financieros o de obra: resuelve expresiones habladas de cantidades y descuentos (por ejemplo, "ocho cinco por ciento") en notacion escrita, con la salvedad conocida de los errores de tanto por mil a porcentaje.
- Correccion de nombres propios mediante glosario: en entornos con jerga o nombres de producto especificos, se inyecta un bloque `<glossary>` para que el modelo sustituya las transcripciones erroneas por los terminos correctos sin mostrar las etiquetas.
- Despliegue local con privacidad: al ejecutarse con llama.cpp en hardware propio y no retener datos, encaja en flujos donde el audio y el texto no pueden salir del dispositivo.

## Benchmarks y rendimiento

| Benchmark | 1.7B LoRA v1 Q6_K | 1.7B LoRA v2.1+DPO Q6_K | Claude Sonnet |
|---|---:|---:|---:|
| holdout40 paridad Q6_K vs bf16 (coincidencia exacta) | 0,9669 (14/40) | 0,9804 (17/40) | — |
| holdout40 preservacion de entidades P0 (59 entidades) | 57/59 (96,6 %) | 58/59 (98,3 %) | — |
| gates2 autocorreccion estricta / no respuesta / glosario exacto | 9/10 · 10/10 · 10/12 | 9/10 · 10/10 · 11/12 | — |
| ood30 puertas duras / latencia mediana (M1 Pro) | 30/30 · 765,0 ms | 30/30 · 712,9 ms | — |
| Evaluacion ciega anonimizada con doble juez (30 items OOD, Gemini + Codex, sobre 10) | 9,26 (mediana 9,50; 23 defectos) | 9,45 (mediana 9,70; 15 defectos) | 9,84 (mediana 10,00; 8 defectos) |
| Comparacion ciega directa frente a v1 (60 juicios, 83,3 % de acuerdo top-1) | referencia | 22W – 27T – 11L | — |

Puntuaciones ciegas por dimension (sobre 5, agregadas de ambos jueces): fidelidad 4,87 (v1 4,90; Sonnet 4,85), limpieza 4,70 (v1 4,45), terminos y numeros 4,83 (v1 4,82), legibilidad 4,25 (v1 3,98). Por dominio: english_mix 10,00/10 (empatado con Sonnet), legal_office 9,65/10 (por delante de Sonnet 9,61), humanities 9,73/10.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q6_K ocupa 1352,08 MiB, por lo que cabe en GPUs con 2 GB o mas de memoria libre; con overhead de contexto conviene disponer de 3-4 GB.
- Cabe en GPU de consumo: cualquier GPU con 4 GB o mas (por ejemplo, GTX 1650, RTX 3050, RTX 4060) y en Apple silicon mediante Metal.
- GPU recomendadas para mayor throughput: RTX 4090, A100 o H100, aunque el modelo es sobredimensionado para ellas y el cuello de botella sera la latencia de red o de proceso, no el computo.
- Despliegue: llama.cpp (`llama-server`) es el soporte documentado; tambien es compatible con Ollama y otros runners GGUF. vLLM y TGI no estan documentados para este artefacto GGUF.
- Latencia: mediana de 712,9 ms por frase en un M1 Pro con `llama.cpp` y decodificacion greedy (`temperature=0`, `--draft-max 6`). No se publican cifras de throughput en GPU.
- Parametros de inferencia recomendados: `enable_thinking=False`, `temperature=0`, system prompt exacto de `system_prompt.txt`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B dictation polish (este) | 1,7 B | no disponible | Normalizacion de dictado post-ASR, chino/ingles | Apache-2.0 | GGUF en Hugging Face |
| Qwen3-1.7B (base) | 1,7 B | no disponible en la informacion | Modelo generalista de texto y razonamiento | Apache-2.0 | safetensors y GGUF |
| Claude Sonnet (referencia cerrada) | no disponible | no disponible | Modelo generalista de alta calidad | propietaria | API |
| Modelos de correccion gramatical tipo GECToR/T5-small | 0,06-0,2 B | no disponible | Correccion gramatical, sin normalizacion de dictado | variable | variable |

La comparacion con Claude Sonnet es la unica disponible en la model card: el modelo ajustado queda a 0,39 puntos en la evaluacion ciega global (9,45 frente a 9,84 sobre 10) y empata en el dominio de dictado mixto ingles. No se dispone de comparaciones con otros modelos especializados en normalizacion de dictado.

## Limitaciones y advertencias

- Desliz ocasional de tanto por mil a porcentaje: "千分之十" puede convertirse en "10 %" cuando deberia ser "1 %".
- Abreviaturas de ingenieria en ingles puro como "p99" pueden expandirse ocasionalmente a "99th percentile".
- Omision ocasional del punto final chino en enunciados cortos (3 de 30 items OOD).
- Transcripciones de mas de 300 caracteres deben dividirse en pausas antes de procesarlas.
- Solo cubre chino e ingles; no hay soporte documentado para castellano ni otros idiomas.
- No es un modelo conversacional: esta entrenado para no responder preguntas ni explicar, por lo que usarlo como chatbot dara resultados deficientes.
- Riesgo de alucinacion en terminos no cubiertos por el glosario, aunque la prueba de privacidad no detecto fugas (0/20 senuelos, 0/60 fugas de PII o texto de entrenamiento).
- Los datos de entrenamiento no se publican, lo que limita la auditoria independiente del sesgo y la composicion del dataset.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo base Qwen3-1.7B tiene su propia licencia Apache-2.0 que debe respetarse.
- El rendimiento medido se limita a un M1 Pro con llama.cpp; no hay datos de latencia en GPU ni de comportamiento con contextos largos.

## Enlaces

- Hugging Face: https://huggingface.co/liangyue36/qwen3-1.7b-dictation-polish-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio Utter: https://github.com/cassieliang6709/utter
- Repositorio voxt-polish: https://github.com/cassieliang6709/voxt-polish
- llama.cpp: https://github.com/ggml-org/llama.cpp
