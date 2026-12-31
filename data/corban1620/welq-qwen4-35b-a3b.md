# Corban1620/WELQ-Qwen4-35B-A3B

## Resumen

WELQ-Qwen4-35B-A3B es una cuantizacion experimental del modelo base Qwen/Qwen4-35B-A3B (un modelo MoE disperso de 35B parametros con atencion GDN/QSA, WELQ-Engram y torre de vision), publicada por el usuario Corban1620 bajo el formato y motor propietarios WELQ v1.0.0, en su tier "Ultra". El repositorio distribuye los pesos en dos ramas de precision fija (2.25 bpw y 3.0 bpw) en formato `.safetensors` sin pickle, pensadas para ser servidas con el motor `welq serve`.

El modelo resuelve el problema de reducir el coste de memoria de un MoE de 35B manteniendo la fidelidad respecto al profesor BF16, cosa que el autor mide con una suite congelada de 11 dominios (KLD, PPL y acuerdo Top-1 del profesor). Es relevante para desarrolladores que quieran evaluar cuantizaciones extremas de Qwen4 en entornos con VRAM limitada y dispongan de un motor compatible con WELQ.

El proyecto no publica datos como contexto maximo, numero de parametros activos ni licencia efectiva de los pesos mas alla de "other", por lo que la evaluacion de produccion queda supeditada a la documentacion del propietario y del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso con atencion GDN/QSA, WELQ-Engram y torre de vision (segun model card) |
| Parametros totales | 35B (segun nombre y model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | WELQ v1.0.0, tier Ultra, en dos variantes: 2.25 bpw y 3.0 bpw (multi-BPW Col256, Stage3, TB_circ) |
| Idiomas soportados | Ingles (en) |
| Licencia | other (pesos del modelo base sujetos a sus licencias upstream; motor WELQ bajo AGPL-3.0) |
| Formato de pesos | `.safetensors` sin pickle, formato `welq_qwen4_safetensors_v1` |

## Arquitectura y entrenamiento

La model card describe Qwen4-35B-A3B como un modelo MoE disperso de 35B con atencion GDN/QSA, un modulo denominado WELQ-Engram y una torre de vision. No se ofrece desglose de capas, numero de expertos activos ni tamanos de la ventana de contexto. El proceso de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) no aparece en la informacion proporcionada y debe consultarse en el repositorio de Qwen.

La cuantizacion WELQ v1.0.0 se presenta en tier Ultra con dos precisiones fijas (2.25 y 3.0 bits por peso). Los pesos se distribuyen como ramas separadas del mismo repositorio, bloqueadas y no modificadas tras el release. La evaluacion se realizo contra el profesor BF16 mediante KLD en nats/token, PPL y acuerdo Top-1 en 11 dominios; no hay informacion sobre destilacion, calibracion (tamano y naturaleza del dataset de calibracion) ni inferencia especulativa.

## Capacidades

- Generacion de texto en ingles.
- Tool calling y function calling, evaluados en las categorias Tools (Single), Tools (Parallel), Tools (Multi-Step) y Tools (No-Call).
- Razonamiento multi-paso y ejecucion agentica, con dominios especificos de Agentic Coding y Multi-Turn Chat en la suite de evaluacion.
- Generacion y edicion de codigo.
- Razonamiento matematico (dominio Mathematics de la suite).
- Conversacion multi-turno (dominios General Chat, Multi-Turn Chat y Short Chat).
- Torre de vision declarada en la model card, aunque el repositorio solo etiqueta la pipeline como `text-generation` y no detalla capacidades multimodales.
- No se documentan capacidades de audio ni modo "thinking" explicito.

## Casos de uso

- Servicio de agentes codificadores: las ramas 2.25 y 3.0 bpw mantienen un acuerdo Top-1 de 92,22 % y 93,75 % respectivamente en Agentic Coding contra el profesor BF16, lo que permite desplegar un MoE de 35B en arquitecturas multi-agente con presupuesto de memoria reducido.
- Automatizacion de tool calling en produccion: los dominios Tools (Single, Parallel, Multi-Step y No-Call) superan el 93 % de acuerdo Top-1 en ambas ramas, adecuado para asistentes que encadenan llamadas a APIs con verificacion de que el modelo evite llamadas innecesarias.
- Asistentes de codigo integrados en CI/CD: los dominios Code Generation y Code Editing alcanzan Top-1 por encima del 95 % en ambas ramas, con KLD entre 0,0169 y 0,0268 nats/token, suficiente para revisiones automaticas de parches.
- Chat general o de soporte en ingles: PPL de 2,60 y 2,65 en General Chat para 2.25 y 3.0 bpw respectivamente, apto para atencion al cliente en ingles con turnos conversacionales cortos.
- Tutor o evaluador matematico: el dominio Mathematics rinde Top-1 de 96,40 % (2.25 bpw) y 96,57 % (3.0 bpw), con KLD de 0,046 y 0,038 nats/token, util como generador de explicaciones y soluciones verificadas en un entorno de investigacion.
- Evaluacion comparativa de cuantizaciones: la suite de 11 dominios con KLD y Top-1 contra BF16 permite usar el repositorio como referencia metodologica para comparar tecnicas de cuantizacion extrema sobre Qwen4-35B-A3B.
- Despliegue en GPU consumer con memoria limitada: la rama 2.25 bpw ocupa unos 11,9 GB en bytes de texto, lo que hace viable probar el modelo en tarjetas de 16 GB o 24 GB siempre que exista soporte del motor WELQ.

## Benchmarks y rendimiento

Resultados publicados en la model card para la suite congelada de 11 dominios (KLD en nats/token, PPL y Top-1 respecto al profesor BF16):

| Dominio | KLD 2.25 bpw | PPL 2.25 bpw | Top-1 2.25 (%) | KLD 3.0 bpw | PPL 3.0 bpw | Top-1 3.0 (%) |
|---|---:|---:|---:|---:|---:|---:|
| Tools (Parallel) | 0,086432 | 2,5520 | 94,15 | 0,066466 | 2,4541 | 94,59 |
| Tools (Single) | 0,073627 | 2,4459 | 94,13 | 0,060706 | 2,2766 | 95,23 |
| Code Generation | 0,026597 | 1,8138 | 95,93 | 0,016903 | 1,8207 | 96,91 |
| Mathematics | 0,045953 | 1,7487 | 96,40 | 0,038478 | 1,7715 | 96,57 |
| Code Editing | 0,026849 | 1,8037 | 95,75 | 0,017704 | 1,7901 | 96,56 |
| Tools (Multi-Step) | 0,044976 | 1,9106 | 96,98 | 0,031947 | 1,8243 | 97,49 |
| General Chat | 0,072047 | 2,6051 | 92,56 | 0,044945 | 2,6510 | 93,91 |
| Tools (No-Call) | 0,049187 | 1,9957 | 93,66 | 0,025340 | 1,9783 | 95,35 |
| Multi-Turn Chat | 0,062488 | 2,6372 | 91,98 | 0,032843 | 2,6459 | 94,04 |
| Agentic Coding | 0,137352 | 2,1443 | 92,22 | 0,085882 | 2,1031 | 93,75 |
| Short Chat | 0,077348 | 3,3594 | 90,62 | 0,040253 | 3,3461 | 92,47 |
| **Media / global** | **0,060122** | **2,1448** | **94,21** | **0,039091** | **2,1191** | **95,38** |

No se publican MMLU, HumanEval, GSM8K ni otros benchmarks estandar de conocimiento o razonamiento; solo estas metricas de fidelidad frente al profesor. La model card tambien menciona comparaciones internas con otros pipelines (NemoChonk 2.50, Cascade-3, Honkware SC, Muse-Glimmer) sin publicar sus valores numericos.

## Requisitos de hardware

- Tamanos en disco de los pesos de texto: 11.907.723.264 bytes (aprox. 11,9 GB) para 2.25 bpw y 14.924.574.720 bytes (aprox. 14,9 GB) para 3.0 bpw. Son bytes de pesos de texto, sin contar embeddings/torre de vision, KV cache ni overhead del runtime.
- VRAM estimada: no disponible de forma oficial; inferior a los 35B en BF16 (que rondaria 70 GB), pero el consumo real depende del motor WELQ y del KV cache.
- GPU recomendadas: no disponibles; por tamano de pesos, 3.0 bpw cabe con holgura en GPUs de 24 GB (RTX 3090, RTX 4090) y 2.25 bpw puede funcionar en tarjetas de 16 GB o en GPUs de datacenter (A10, L40S, A100 40 GB, H100 80 GB) con mayor margen para contexto largo y concurrencia.
- Despliegue: el unico camino documentado es el motor WELQ (`welq serve ./welq-model --spec-mode auto --host 127.0.0.1 --port 8080`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, y el formato `welq_qwen4_safetensors_v1` no es GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos completos porque el proyecto no publica baseline estandar. Solo se ha encontrado el siguiente contraste dentro de la propia model card:

| Alternativa citada | Aspecto comparado | Resultado segun el autor |
|---|---|---|
| NemoChonk 2.50 | WT2 PPL y KLD mediana frente a sc260 y WT2 PPL frente a v146 | Incumple algunas metricas ("misses") |
| Cascade-3 | Calidad frente a Honkware SC | Pierce calidad, aprueba la escalera de KLD media |
| Muse-Glimmer | PPL y KLD media/mediana y Top-1 frente a Honkware | Pierde PPL, gana en KLD media/mediana y Top-1 |

Frente al propio modelo base Qwen4-35B-A3B, la comparativa pertinente es la fidelidad de la cuantizacion: Top-1 global de 94,21 % (2.25 bpw) y 95,38 % (3.0 bpw), KLD global de 0,0601 y 0,0391 nats/token respectivamente. No hay datos publicados de benchmarks estandar ni de latencia que permitan comparar con otras cuantizaciones de Qwen4 o de modelos MoE equivalentes.

## Limitaciones y advertencias

- Modelo con 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 31 de diciembre de 2026: no existe validacion de la comunidad.
- La cuantizacion WELQ v1.0.0 es propietaria y solo se sirve con el motor WELQ, cuya licencia es AGPL-3.0; esto impone obligaciones de copyleft si se integra en productos de red.
- La licencia del repositorio es "other", sin texto especifico en la informacion disponible; antes de uso comercial debe verificarse la licencia de Qwen/Qwen4-35B-A3B y la del motor.
- Solo se declara soporte de ingles.
- No se documentan la longitud de contexto, los parametros activos ni el comportamiento del modelo en tareas multimodales, pese a anunciarse torre de vision.
- En Agentic Coding la cuantizacion tiene su peor fidelidad relativa: KLD de 0,1374 (2.25 bpw) y 0,0859 (3.0 bpw), con Top-1 de 92,22 % y 93,75 %, por debajo del resto de dominios.
- En dominios conversacionales (Short Chat, General Chat, Multi-Turn Chat) los valores de PPL (2,6 a 3,36) y Top-1 (90,62 % a 94,04 %) son los mas debiles de la suite; riesgos de alucinacion y deriva de formato son mas probables en conversacion abierta.
- La model card incluye notas del autor sobre debilidades de cuantizaciones competidoras, pero no aporta cifras: las afirmaciones no son verificables desde el repositorio.
- El estado del checkpoint es "bloqueado" segun el autor; no hay garantia de mantenimiento ni actualizacion futura.
- No se aportan sesgos conocidos, datos del dataset de calibracion ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/Corban1620/WELQ-Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Evidencia de release WELQ v1.0.0: `exp_opt/exp_opt166/README.md` y `RELEASE_v1.0.md` en el repositorio WELQ (no se ha proporcionado URL directa)
- Descarga de la variante 2.25 bpw: `hf download Corban1620/WELQ-Qwen4-35B-A3B --revision 2.25bpw --local-dir ./welq-model`
- Descarga de la variante 3.0 bpw: `hf download Corban1620/WELQ-Qwen4-35B-A3B --revision 3.0bpw --local-dir ./welq-model`
