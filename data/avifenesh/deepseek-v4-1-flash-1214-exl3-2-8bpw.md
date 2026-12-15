# Avifenesh/DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw es una cuantizacion de tipo EXL3 a 2,8 bits por peso (bpw) del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por el usuario Avifenesh. El checkpoint empaqueta los 552.000 millones de parametros del modelo original en un total de 203,66 GB (189,67 GiB), con un peso medio efectivo de 2,7944 bpw en los expertos enrutados, junto con el borrador especulativo DSpark de tres capas y un pool de KV de 1.048.576 tokens. El objetivo es claro: permitir que un modelo MoE de 552B y contexto de 1M tokens funcione en dos estaciones NVIDIA DGX Spark de 128 GB cada una (GB10, tensor parallel = 2 sobre ConnectX-7 RoCE) con hasta 8 secuencias concurrentes.

La relevancia de esta ficha es doble. Por un lado, demuestra que la cuantizacion agresiva de un MoE de gran escala puede mantener una fidelidad casi nativa: el autor reporta 0,01462 nats de KLD media y un 96,43 % de acuerdo top-1 frente a los logits nativos de `1214` sobre 254.846 posiciones disjuntas, superando a la alternativa `Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw` en un 31,82 % de KLD global y un 40,41 % en codigo. Por otro lado, es un caso de estudio de cuantizacion especifica para hardware Blackwell de consumo/prosumer, con un stack de inferencia no estandar (`vllm_exl3_moe` + plugin de rank-blocking) que conviene conocer antes de desplegarlo.

El modelo se distribuye bajo licencia MIT, en formato safetensors y con libreria declarada `vllm`. No hay informacion publicada sobre idiomas soportados ni sobre el pipeline de la tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) tipo transformer, con layout `deepseek_v41_exl3` y trellises EXL3 bloqueadas por rango TP=2 en `w1`/`w3` (`[2, 320, 72, 16K]`); incluye borrador especulativo DSpark de 3 capas (`mtp.0-2`) |
| Parametros totales | 552.000 millones (modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M), con pool de KV empaquetado de 2,0625 GiB por rango que aloja 1.065.762 tokens |
| Tipos de cuantizacion | EXL3 a 2,7944 bpw en expertos enrutados (2,8 bpw nominales), codebook `mul1`, cuantizacion recursiva con escalera entera `K in 2..5`; 203,66 GB (189,67 GiB) de checkpoint |
| Idiomas soportados | no disponible (la evaluacion incluye un dominio `multilingual` de 8.620 posiciones, pero no se lista el conjunto de idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `vllm`); los dos shards Engram oficiales sin modificar (`model-00047-of-00048.safetensors` y `model-00048-of-00048.safetensors`, 203,07 GB) se descargan por separado desde el repositorio `1214` de DeepSeek |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de 552B parametros. Esta build no reentrena el modelo: cuantiza el checkpoint oficial `deepseek-ai/DeepSeek-V4.1-Flash-1214` (commit `8108c1f477ea07125394e8be834696f6f9b13cfe`) mediante `drinkme`, un solver de cuantizacion recursiva con restricciones construido sobre `exllamav3 1.7.4` con codebook `mul1` y 853.106 tokens de calibracion repartidos en 10 dominios. La asignacion de bits sigue una escalera entera por experto `(K_gu, K_down)` resuelta con un dual lagrangiano convexo sobre la sensibilidad KL de salida medida en las 40 capas de `1214` (decaimiento de 169,6x con pico en Engram L1 = 4,361), la cuota de tokens por capa y 8.977 tokens de frontera de decision (etiquetas think, llamadas paralelas a herramientas, DSML y EOS). El resultado es una distribucion de grupos `{2/2: 4.048, 2/3: 2.256, 3/3: 5.039, 3/4: 2.498, 4/4: 1.463, 4/5: 20, 5/5: 36}`, con 2,7944 bpw en memoria y 3,0563 bpw por token decodificado.

Las innovaciones tecnicas destacables son tres. Primera, el uso de Hessianos de salida gauss-newtonianos exactos `H_out^(1,3) = (W2^T W2) ⊙ Σ_d^(1,3)` en realimentacion bidireccional de trellis anti-diagonal por lotes, seguido de reajuste cerrado de escalas `(H_in, H_out)` con `suh`/`svh`. Segunda, el calculo de un Hessiano de intermedios cuantizados `H_qq` combinado con un `SwiGLU-GPTAQ` amortiguado y un reajuste cruzado de `w2`. Tercera, la inclusion de un borrador especulativo DSpark (`k=5`) cuyos pesos `mtp.0-2` fueron cuantizados desde el checkpoint oficial de `1214`, aunque no se post-entrenaron sobre los estados ocultos de `1214`, lo que el autor senala explicitamente como limitacion. El checkpoint requiere el layout `deepseek_v41_exl3` con trellises `w1`/`w3` bloqueadas por rango TP=2 para el stack `vllm_exl3_moe` mas plugin de rank-blocking; los cargadores de nodo unico o pipeline-parallel deben concatenar `[t[0], t[1]]` por `dim=1`. No es compatible con vLLM upstream sin modificar.

## Capacidades

- Generacion de texto autoregresiva con contexto de hasta 1.048.576 tokens, verificado con recuperacion exacta de aguja en 50.270 tokens.
- Razonamiento matematico en modo think (la evaluacion incluye un dominio `math` de 10.625 posiciones con 95,92 % de acuerdo top-1 frente a nativos).
- Generacion de codigo de alta fidelidad: 165.450 posiciones de codigo con 97,05 % de acuerdo top-1 y 0,00887 de KLD, el dominio con mejor comportamiento de la build.
- Soporte de tool calling paralelo con formato DSML, validado en la prueba combinada de aguja, herramientas paralelas, hebreo y matematicas con etiquetas think.
- Razonamiento agente multi-paso: dominio `agentic` de 16.686 posiciones con 96,55 % de acuerdo top-1.
- Capacidades multilingues: dominio `multilingual` de 8.620 posiciones con 94,91 % de acuerdo top-1, incluida la prueba en hebreo; el conjunto exacto de idiomas no esta publicado.
- Decodificacion especulativa mediante borrador DSpark de 3 capas con `k=5`.
- Escritura creativa y conversacion: dominios `writing` (94,05 % top-1) y `chat` (93,66 % top-1).
- Conocimiento factual: dominio `knowledge` de 14.093 posiciones con 94,48 % top-1.

## Casos de uso

- Asistente de codigo en produccion: con 97,05 % de acuerdo top-1 en el dominio de codigo y 0,00887 de KLD, el modelo puede integrarse en pipelines de revision y generacion de codigo donde la fidelidad frente al modelo nativo es critica y el hardware disponible son dos DGX Spark.
- Agentes autonomos multi-paso: el soporte verificado de tool calling paralelo DSML y la ventana de 1M tokens permiten mantener historiales largos de herramientas y observaciones sin truncar en tareas de automatizacion.
- Analisis de documentos extensos: la recuperacion exacta de aguja en 50.270 tokens y el pool de KV de 1.065.762 tokens habilitan resumen y preguntas sobre libros tecnicos, expedientes o bases de codigo completas en una sola pasada.
- Razonamiento matematico asistido: el modo think y el dominio `math` con 95,92 % de acuerdo top-1 lo hacen adecuado para tutoria y resolucion de problemas con traza de razonamiento.
- Atencion al cliente multilingue: el dominio `multilingual` (94,91 % top-1) y la conversacion multi-turno con contexto largo permiten gestionar sesiones extensas en varios idiomas, incluido hebreo, con hasta 8 secuencias concurrentes a 133,5 tok/s agregados.
- Generacion de contenido editorial: el dominio `writing` (94,05 % top-1) y una decodificacion de prosa a 51,5 tok/s en un solo flujo lo hacen viable para redaccion asistida por lotes.
- Evaluacion de cuantizaciones: el metodo `drinkme` y las metricas KLD/top-1 publicadas convierten este checkpoint en referencia reproducible para investigar cuantizacion de MoE a muy bajo bit-width.

## Benchmarks y rendimiento

Fidelidad frente a los logits nativos de `DeepSeek-V4.1-Flash-1214` sobre 254.846 posiciones disjuntas (199 conversaciones), comparada con `Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw`:

| Dominio | Posiciones | Esta build (2,794 bpw, 189,67 GiB) KLD / Top-1 | Mia-AiLab v3 (2,920 bpw, 199,00 GiB) KLD / Top-1 | Cambio KLD |
|---|---:|---:|---:|---:|
| Todas (ponderado por token) | 254.846 | 0,01462 (p99: 0,2002) / 96,43 % | 0,02145 (p99: 0,2788) / 95,53 % | -31,82 % |
| Media igualada de 8 dominios | — | 0,02460 / 95,39 % | 0,03201 / 94,50 % | -23,15 % |
| `code` | 165.450 | 0,00887 / 97,05 % | 0,01488 / 96,14 % | -40,41 % |
| `agentic` | 16.686 | 0,01427 / 96,55 % | 0,02124 / 95,30 % | -32,82 % |
| `math` | 10.625 | 0,01414 / 95,92 % | 0,01576 / 95,69 % | -10,26 % |
| `long` | 16.457 | 0,01904 / 96,60 % | 0,02413 / 95,92 % | -21,08 % |
| `knowledge` | 14.093 | 0,02972 / 94,48 % | 0,03760 / 93,58 % | -20,98 % |
| `chat` | 17.976 | 0,03310 / 93,66 % | 0,05192 / 92,22 % | -36,25 % |
| `writing` | 4.939 | 0,03426 / 94,05 % | 0,04337 / 93,38 % | -21,00 % |
| `multilingual` | 8.620 | 0,04344 / 94,91 % | 0,04721 / 94,57 % | -7,97 % |

Perplejidad (nativo `1214` = 1,6901): 1,6976 (+0,0075) en esta build frente a 1,7025 (+0,0124) en Mia-AiLab 2,92 bpw.

Rendimiento medido en 2 x NVIDIA DGX Spark (TP=2, `max_model_len=1048576`, `max_num_seqs=8`, DSpark `k=5`, offload a disco de Engram, grafos CUDA `FULL_DECODE_ONLY` hasta 48 filas):

| Metrica | Medido en 2 x DGX Spark (TP=2) |
|---|---|
| Arranque en frio hasta `/v1/models` sano | 230 s (`MemAvailable` tras carga: 5 GiB head / 6 GiB worker, 0 swap) |
| Decodificacion en un flujo (384 tokens, T=0, 3 repeticiones, identicas bit a bit) | 94,9 tok/s codigo (TTFT 0,15 s) · 51,5 tok/s prosa (TTFT 0,14 s) · 135,7 tok/s estructurado (TTFT 0,15 s) |
| Decodificacion concurrente de 8 flujos (256 tokens por flujo) | 133,5 tok/s agregados (17,3–33,3 tok/s por flujo, TTFT 0,63 s) |
| Prueba combinada de aguja de 50.270 tokens + tool calling DSML paralelo + hebreo + matematicas con etiquetas think | Aprobada exacta (minimo de `MemAvailable`: 3 GiB head / 4 GiB worker, 0 swap) |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 203,66 GB (189,67 GiB) en total; con TP=2 se reparte entre dos nodos, y el pool de KV empaquetado anade 2,0625 GiB por rango para alojar 1.065.762 tokens.
- GPU recomendadas: dos NVIDIA DGX Spark de 128 GB con GB10 (Blackwell), unidas por ConnectX-7 RoCEv2, en configuracion TP=2. Es la unica configuracion medida por el autor.
- Cabe en consumer GPU: no en una sola GPU de consumo; el diseno apunta a dos DGX Spark, que son estaciones compactas de 128 GB. No hay datos de despliegue en RTX 4090 ni similares.
- Opciones de despliegue: `vllm_exl3_moe` mas plugin de rank-blocking sobre vLLM (no compatible con vLLM upstream sin modificar); los cargadores de nodo unico o pipeline-parallel deben concatenar `[t[0], t[1]]` por `dim=1`. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 94,9 tok/s de codigo, 51,5 tok/s de prosa y 135,7 tok/s estructurado en un flujo; 133,5 tok/s agregados con 8 flujos concurrentes; TTFT de 0,14–0,15 s en un flujo y 0,63 s en concurrencia; arranque en frio de 230 s.
- Memoria disponible tras la carga: 5 GiB en head y 6 GiB en worker, con 0 swap; el minimo durante la sesion de prueba fue de 3 GiB en head y 4 GiB en worker.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / tamano | Fidelidad KLD / Top-1 (254.846 pos.) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw (esta build) | 552B totales | 1.048.576 | EXL3 2,794 bpw / 189,67 GiB | 0,01462 / 96,43 % | MIT | Hugging Face, repo de 64,3 GB mas 2 shards Engram de 203,07 GB |
| Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw | 552B totales | no disponible (mismo base) | EXL3 2,920 bpw / 199,00 GiB | 0,02145 / 95,53 % | no disponible | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (nativo) | 552B totales | 1.048.576 | BF16/FP8 sin cuantizar (referencia) | 0 / 100 % (referencia) | no disponible en la informacion | Hugging Face |

La comparativa directa solo es posible frente a la build de Mia-AiLab y al modelo nativo, porque la informacion disponible no incluye otros modelos de la misma categoria. Frente a Mia-AiLab, esta build gana en fidelidad (-31,82 % de KLD global, -40,41 % en codigo) y ocupa 9,33 GiB menos, con el mismo hardware objetivo.

## Limitaciones y advertencias

- Dependencia de un stack no estandar: requiere `vllm_exl3_moe` mas plugin de rank-blocking y el layout `deepseek_v41_exl3`; no funciona en vLLM upstream sin modificaciones.
- Los dos shards Engram oficiales sin modificar (`model-00047-of-00048.safetensors` y `model-00048-of-00048.safetensors`, 203,07 GB) deben descargarse por separado desde el repositorio `1214` de DeepSeek y colocarse en la misma carpeta; el repo de esta build solo ocupa 64,3 GB.
- El borrador especulativo DSpark (`mtp.0-2`) fue cuantizado desde el checkpoint oficial de `1214`, no post-entrenado sobre los estados ocultos de `1214`, por lo que su calidad especulativa puede diferir de la del drafter nativo.
- La configuracion TP=2 con trellises bloqueadas por rango exige concatenar `[t[0], t[1]]` por `dim=1` en cargadores de nodo unico o pipeline-parallel; un montaje incorrecto degrada o rompe la inferencia.
- Riesgo de alucinacion inherente al modelo base: la cuantizacion introduce una KLD media de 0,01462 nats y un p99 de 0,2002, con mayor desviacion en `multilingual` (0,04344) y `writing` (0,03426).
- El dominio `multilingual` es el de peor fidelidad relativa (-7,97 % de mejora frente a Mia-AiLab), por lo que conviene validar idiomas concretos antes de usarlo en produccion multilingue.
- No hay informacion publicada sobre sesgos del modelo base ni sobre el conjunto exacto de idiomas soportados.
- La licencia MIT del checkpoint no exime de revisar las condiciones del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, cuya licencia no aparece en la informacion proporcionada.
- El margen de memoria es estrecho: tras la carga quedan 5 GiB en head y 6 GiB en worker, con minimos de 3 GiB y 4 GiB durante sesiones largas; no hay margen para cargas adicionales en los mismos nodos.
- El rendimiento medido (94,9 tok/s de codigo, 133,5 tok/s agregados con 8 flujos) corresponde exclusivamente a 2 x DGX Spark con TP=2; no hay datos para otras configuraciones.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y el pipeline no esta disponible; se trata de un checkpoint reciente sin validacion comunitaria extensa.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/Avifenesh/DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Commit del modelo base: `8108c1f477ea07125394e8be834696f6f9b13cfe`
- Repositorio del stack de inferencia `vllm_exl3_moe`: https://github.com/sudoingX/dgx-spark-deepseek-v41
- Repositorio de la herramienta de cuantizacion `drinkme`: https://github.com/avifenesh/drinkme
- Build alternativa comparada: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw
