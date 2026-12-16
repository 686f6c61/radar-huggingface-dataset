# Launch80/Qwen3.8-27B-MACaQ-W4A8-NARI3-SABER

## Resumen

Qwen3.8-27B-MACaQ-W4A8-NARI3-SABER es un pack de pesos cuantizados en formato propietario Saber (SBRPACK1) del modelo base Qwen/Qwen3.8-27B, publicado por el usuario Launch80. No es un modelo entrenado desde cero, sino una recalibracion de la cuantizacion W4A8 (pesos int4 por fila, activaciones int8 por token) sobre la base MACaQ del pack NARI1, orientada a preservar la calidad en trazas de agentes de programacion sin degradar el texto general.

La innovacion principal es la busqueda de codigos por fila ponderada por una matriz Hessiana mixta (10 % Hessiana de agente, 90 % Hessiana general) y un ajuste fino posterior de escalas, pesos RMSNorm y parametros de normalizacion con codigos congelados. El resultado reduce la KL top-5 frente a BF16 un 21 % en trazas de agente respecto a NARI1, manteniendo el gate de texto general empatado (94,28 % de acuerdo top-1, perplejidad 4,921 frente a 4,879 del modelo BF16).

Es relevante porque demuestra que la cuantizacion a 4 bits puede especializarse en dominios concretos (agentes de codigo) sin sacrificar capacidad general, y porque se distribuye empaquetada para inferencia tensor-parallel en GPUs RDNA4 con decodificacion especulativa mediante un drafter DFlash2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen/Qwen3.8-27B (no se detalla en la informacion disponible); incluye capas GDN con estado en f16 |
| Parametros totales | 27B (segun nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible de forma explicita; las pruebas de passkey cubren 32k y 120k tokens |
| Tipos de cuantizacion | W4A8: pesos int4 por fila, activaciones int8 por token, base Hadamard por bloques de 32, escalas per-channel MACaQ; 19 lineales en int8 (W8) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Saber SBRPACK1 (`rank{0,1}.pack` + `manifest.json`); no es safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen/Qwen3.8-27B, del que esta ficha no aporta detalles arquitectonicos mas alla de la mencion a capas GDN (Gated DeltaNet) con parametros `A_log`, `dt_bias` y `conv1d`, y a un `lm_head` compartido con el drafter. La cuantizacion se construye en tres fases: primero, busqueda de codigos int4 por fila con recorte ponderado por Hessiana (K = 512 en el refinamiento por flip) sobre una Hessiana mixta calculada con 160 trazas de agentes de codigo (89.207 tokens generados por el modelo, excluyendo texto de herramientas, usuario y sistema); segundo, ajuste fino con codigos congelados minimizando KL de vocabulario completo sobre una mezcla 70:30 de trazas de agente y respuestas generales (AdamW, lr 1e-4, mejor paso de validacion 150) de las escalas de fila, pesos RMSNorm, registros `t` de MACaQ y parametros GDN; tercero, empaquetado verificado con re-hash completo y controles negativos.

La innovacion tecnica destacable es el equilibrio entre especializacion y generalidad: pesos de agente superiores (0,3 y 0,7) mejoraban la KL en agente pero fallaban el gate de texto general, por lo que se fijo 0,1 como el mayor peso que empata. Ademas, el pack se disena para decodificacion especulativa con drafters DFlash2 que comparten el `lm_head` byte a byte con el target.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento matematico: 484/500 en GSM8K con decodificacion greedy (frente a 487/500 de NARI1, diferencia no significativa, McNemar p = 0,55).
- Trazas de agentes de programacion: el ajuste esta especificamente calibrado sobre trazas de agentes de codigo, con reduccion de KL del 21 % respecto a NARI1.
- Recuperacion de informacion en contexto largo: 16/16 en pruebas de passkey a 32k y 120k tokens con concurrencia 8.
- Decodificacion especulativa: compatible con drafters DFlash2 W4A8 y FP8 (el W4A8 recomendado mejora un 7,3 % el throughput b1).
- Inferencia tensor-parallel: packs separados para TP=1 y TP=2.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling explicito ni modo de razonamiento extendido.

## Casos de uso

- Agentes de programacion autonomos: el modelo esta calibrado sobre trazas reales de agentes de codigo (160 trazas, 89.207 tokens generados), lo que reduce la deriva de cuantizacion en ese dominio concreto y lo hace adecuado para bucles multi-paso de edicion y ejecucion de herramientas.
- Despliegue en GPUs RDNA4 de consumo o workstation: los packs TP=1 (19,5 GB) y TP=2 (20,5 GB) caben en configuraciones de una o dos tarjetas gfx1201, con throughput medido de 244 tok/s en single y 662-673 tok/s con concurrencia 8.
- Servicio de chat de baja latencia: TTFT p50 de 37 ms y p99 de actualizacion de 21,8-21,9 ms con decodificacion especulativa, adecuado para interfaces conversacionales interactivas.
- Procesamiento de documentos largos: las pruebas de passkey a 120k tokens con 16/16 aciertos respaldan tareas de recuperacion de informacion en contextos extensos.
- Evaluacion comparativa de tecnicas de cuantizacion: el pack incluye mediciones pareadas con intervalos de confianza del 95 % frente a NARI1 y al pack W4A8 original, util como referencia reproducible para investigacion en cuantizacion.
- Razonamiento matematico en produccion: 484/500 en GSM8K con greedy lo hace viable para tareas aritmeticas de varios pasos donde se prioriza el coste de memoria sobre el ultimo punto de precision.
- Generacion de codigo asistida en pipelines locales: al ser un pack de 20 GB con licencia Apache 2.0, puede integrarse en entornos de desarrollo on-premise sin dependencia de API externa.

## Benchmarks y rendimiento

| Prueba | NARI1 (TP=2) | Este pack (TP=2) | Diferencia vs NARI1 | vs W4A8 original (TP=2) |
|---|---:|---:|---:|---:|
| KL top-5, trazas de agente generadas por BF16 (16 prompts) | 0,00624 | 0,00491 | -21,3 % [-26,4, -13,4] | -42,9 % [-51,3, -36,9] |
| KL top-5, trazas de agente generadas por el motor (64 prompts) | 0,00516 | 0,00409 | -20,7 % [-25,1, -15,9] | -49,4 % [-53,8, -45,3] |
| KL top-5, gate de texto de 76 secuencias | 0,02113 | 0,02176 | +3,0 % [-1,2, +6,5] (empate) | no disponible |
| Acuerdo top-1 en gate de texto | 94,27 % | 94,28 % | no disponible | no disponible |
| Perplejidad en gate de texto | 4,906 | 4,921 (BF16: 4,879) | no disponible | no disponible |
| GSM8K (500 preguntas, greedy, TP=2, concurrencia 8) | 487/500 | 484/500 | McNemar p = 0,55 | no disponible |
| Passkey needles (32k + 120k, concurrencia 8) | no disponible | 16/16 | no disponible | no disponible |

Rendimiento medido con BetterBench `--quick` en A B B A sobre el mismo binario: single 244,4 / 239,2 tok/s (NARI1: 238,6 / 240,2); concurrencia 8: 661,8 / 673,0 tok/s (NARI1: 672,0 / 659,3); TTFT p50 37 ms; actualizacion p99 21,8-21,9 ms. La tasa de aceptacion del drafter cae un 1 %, dentro de la variabilidad entre arranques.

## Requisitos de hardware

- VRAM: 19,5 GB para el pack TP=1 y 20,5 GB para el TP=2 (el peso en disco coincide practicamente con la VRAM necesaria, mas overhead de estado GDN en f16 y buffers de inferencia).
- GPU compatibles: exclusivamente RDNA4 (gfx1201) con instrucciones int8 WMMA; el formato SBRPACK1 solo lo carga el motor Saber.
- No cabe en GPUs consumer de arquitectura distinta (NVIDIA, RDNA3 o anteriores) ni en el ecosistema CUDA.
- Despliegue: unicamente mediante el motor Saber; no hay soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Throughput: 244 tok/s en single, 662-673 tok/s con concurrencia 8; TTFT p50 de 37 ms.
- Para decodificacion especulativa se recomienda emparejar con el drafter `Qwen3.8-27B-DFlash2-Drafter-W4A8-SABER` del mismo TP; nunca mezclar TP entre target y drafter.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Formato |
|---|---|---|---|---|---|
| Este pack (NARI3) | 27B | no disponible (probado a 120k) | KL agente 0,00491; GSM8K 484/500 | apache-2.0 | SBRPACK1, solo Saber/RDNA4 |
| NARI1 (pack anterior) | 27B | no disponible | KL agente 0,00624; GSM8K 487/500 | apache-2.0 | SBRPACK1, solo Saber/RDNA4 |
| Pack W4A8 original | 27B | no disponible | KL agente aproximadamente 0,0086 (derivado de -42,9 %) | apache-2.0 | SBRPACK1, solo Saber/RDNA4 |
| Qwen/Qwen3.8-27B (BF16) | 27B | no disponible | Referencia de perplejidad 4,879 | apache-2.0 | safetensors |

No se dispone de datos de modelos comparables de otros ecosistemas (por ejemplo, cuantizaciones GGUF o AWQ del mismo base) en la informacion proporcionada.

## Limitaciones y advertencias

- Formato propietario: los pesos no son safetensors ni GGUF; solo el motor Saber sobre RDNA4 (gfx1201) puede cargarlos. Esto excluye de facto todo el hardware NVIDIA y AMD anterior a RDNA4.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual; la perplejidad en texto general (4,921) es ligeramente superior a la del BF16 (4,879) y a la de NARI1 (4,906).
- Especializacion de dominio: la calibracion prioriza trazas de agentes de codigo; el gate de texto general empeora un 3 % (aunque dentro del intervalo de confianza, empate estadistico).
- Idiomas: no se especifican los idiomas soportados; la calibracion se realizo sobre trazas en ingles presumiblemente, pero no se confirma.
- Dependencia del drafter: la decodificacion especulativa exige un drafter DFlash2 con `lm_head` identico byte a byte; Saber rechaza cualquier drafter cuyo head difiera. Las salidas greedy no son identicas byte a byte entre los dos drafters disponibles.
- Emparejamiento TP obligatorio: target y drafter deben usar el mismo TP (tp1 con tp1, tp2 con tp2); mezclarlos no esta soportado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria independiente.
- Licencia Apache 2.0: permite uso comercial, pero la dependencia del motor Saber puede imponer restricciones adicionales no detalladas en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Launch80/Qwen3.8-27B-MACaQ-W4A8-NARI3-SABER
- Pack anterior NARI1: https://huggingface.co/Launch80/Qwen3.8-27B-MACaQ-W4A8-NARI1-SABER
- Pack MXFP4 MACaQ: https://huggingface.co/Launch80/Qwen3.8-27B-MACaQ-MXFP4-SABER
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Drafter W4A8 recomendado: https://huggingface.co/Launch80/Qwen3.8-27B-DFlash2-Drafter-W4A8-SABER
- Drafter FP8: https://huggingface.co/Launch80/Qwen3.8-27B-DFlash2-Drafter-FP8-SABER
- Paper MACaQ: https://arxiv.org/abs/2611.10649
