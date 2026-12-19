# kingjones777/Qwen3.8-27B-ROCmFP4-STRIX-MTP-GGUF

## Resumen

Qwen3.8-27B-ROCmFP4-STRIX-MTP-GGUF es una cuantizacion en formato GGUF del modelo Qwen/Qwen3.8-27B, publicada por el usuario kingjones777, orientada especificamente a hardware AMD Strix Halo (Ryzen AI Max+ 395 con GPU Radeon 8060S, arquitectura gfx1151). El modelo base es un transformer de 26.895.998.464 parametros (~26,9 mil millones) desarrollado por Qwen, y esta cuantizacion emplea el formato de tensor ROCmFP4, que solo existe en el fork ROCmFPX de llama.cpp.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: una cuantizacion a 4 bits especifica para ROCm (ROCmFP4, con tipos ggml 103/105/106), la inclusion de la cabeza de prediccion multi-token (MTP) para decodificacion especulativa, y una curva de ajuste del parametro `--spec-draft-n-max` publicada. Segun las mediciones del autor, el decode a 8K con MTP ajustado alcanza 30,30 tok/s frente a 10,70 tok/s de un Q4_K_M estandar, es decir, 2,83 veces mas rapido, con paridad de perplejidad (5,8877 frente a 5,8926 en wikitext-2).

El modelo esta licenciado bajo Apache 2.0, pesa entre 13,33 y 13,75 GiB segun variante (4,25-4,39 BPW efectivos) y se distribuye en tres variantes (STRIX, STRIX_LEAN y FAST) mas un fichero adicional con ponderacion por matriz de importancia (imatrix) y cabeza de salida y embeddings en Q6_K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.8-27B) con cabeza MTP para decodificacion especulativa |
| Parametros totales | 26.895.998.464 (~26,9 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Validada hasta 65536 tokens; pruebas de rendimiento a 8K y 32K |
| Tipos de cuantizacion | ROCmFP4 (tipos ggml 103/105/106); variantes STRIX (ftype 105), STRIX_LEAN (ftype 106) y FAST; fichero adicional Q4_0 con imatrix y output.weight/token_embd.weight en Q6_K |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / fork ROCmFPX) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.8-27B, un transformer de ~26,9 mil millones de parametros. Esta publicacion no entrena el modelo desde cero, sino que lo cuantiza a ROCmFP4, un formato de tensor en tiempo de ejecucion que solo esta disponible en el fork ROCmFPX de llama.cpp. La cuantizacion se realizo con la herramienta `superroc-quant`, receta STRIX. En el fichero con imatrix se aplico ponderacion por matriz de importancia obtenida de una calibracion agentica, con overrides de tensor que elevan `output.weight` y `token_embd.weight` a Q6_K (censo de 866 tensores: 82 de tipo 100 y 421 de tipo 101).

La innovacion tecnica destacable es la integracion de la cabeza MTP (multi-token prediction) para decodificacion especulativa, junto con una curva de ajuste del parametro `--spec-draft-n-max`. El autor senala que el valor por defecto de llama.cpp es 16, que en este modelo rinde aproximadamente la mitad del throughput alcanzable; el optimo medido es 3-4, con una tasa de aceptacion de 0,926 en `n-max 4`. Tambien se reporta que el fichero con imatrix puede emparejarse con una cabeza draft DFlash2 externa (`Qwen3.8-27B-DFlash2-Q4_K_M.gguf`) en lugar de la cabeza MTP incluida en el repositorio. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento con modo thinking activable o desactivable (flag `--think off` en el ejemplo de ejecucion); las etiquetas think se gestionan en tiempo de ejecucion.
- Generacion de codigo: medido a 64,0 tok/s de media (rango 53,0-81,2) en 6 prompts de hasta 256 tokens.
- Tool calling / function calling: 7/7 correctos con `tool_choice` en modo required y 7/7 en modo auto; 7/7 tambien con thinking activado.
- Capacidades de vision: 4/4 en ground truth espacial, funcional con `-fa on` (flash attention).
- Decodificacion especulativa mediante cabeza MTP o cabeza draft DFlash2 externa.
- Capacidades multilingues: no disponible (el campo de idiomas del Hub no esta poblado).

## Casos de uso

- Asistente de codigo local en estacion de trabajo Strix Halo: con 64,0 tok/s de media en generacion de codigo y tool calling 7/7, el modelo puede integrarse en flujos de autocompletado y refactorizacion sobre una maquina Ryzen AI Max+ 395 con 128 GB de memoria unificada, sin depender de la nube.
- Agentes multi-paso con llamadas a herramientas: el soporte verificado de `tool_choice` required y auto (7/7 en ambos) permite orquestar agentes que invocan APIs o ejecutan acciones encadenadas, con modo thinking para planificacion.
- Procesamiento de documentos largos: la ventana validada de 65536 tokens y el prompt processing de 627,7 tok/s con prompts de 26821 tokens permiten resumir o analizar contratos, informes o codebases extensos en una sola pasada.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto largo (hasta 65K) y tool calling para consultar sistemas internos, ejecutandose en local para mantener la confidencialidad de los datos.
- Analisis de imagenes en local: la capacidad de vision verificada (4/4 en ground truth espacial, compatible con flash attention) habilita tareas de inspeccion visual, extraccion de datos de capturas o asistencia sobre diagramas sin salida a servicios externos.
- Despliegue en entornos con restricciones de memoria: con 13,33-13,75 GiB de pesos y carga en frio de 6,3 s, el modelo cabe holgadamente en los 128 GB unificados de un Ryzen AI Max+ 395 y deja espacio para otras cargas o para contextos muy largos.
- Evaluacion e investigacion de cuantizaciones: el repositorio publica perplejidad, divergencia KL, acuerdo top-1 y barrido de `--spec-draft-n-max`, lo que lo convierte en una referencia reproducible para estudiar el impacto de ROCmFP4 y MTP en hardware AMD.

## Benchmarks y rendimiento

Mediciones del autor en AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151), 128 GB, ROCm 7.2.4, contexto 65536, batch 1, greedy (temp 0, top_k 1), `ignore_eos`, nonce unico por peticion y `cache_prompt: false`; mediana de 3-5 repeticiones, con un suelo de ruido medido del 0,08%.

| Metrica | Resultado |
|---|---:|
| Tamano del modelo (ROCmFP4-STRIX) | 13,75 GiB |
| BPW efectivo | 4,39 |
| Decode 8K sin especulacion | 13,46 tok/s |
| Decode 8K con MTP ajustado | 30,30 tok/s |
| Decode 8K con Q4_K_M de referencia | 10,70 tok/s |
| Decode 32K sin especulacion | 12,58 tok/s |
| Decode 32K con Q4_K_M de referencia | 10,12 tok/s |
| Prompt processing 8K | 317,6 tok/s |
| Prompt processing 8K con Q4_K_M | 306,0 tok/s |
| Perplejidad wikitext-2 (held out) | 5,8877 ± 0,068 |
| Perplejidad wikitext-2 con Q4_K_M | 5,8926 ± 0,069 |
| Carga en frio (13,7 GiB con `-dio`) | 6,3 s |
| Carga en frio con Q4_K_M | 9,4 s |
| Tasa de aceptacion MTP (`n-max 4`) | 0,926 |
| Vision (ground truth espacial) | 4/4 |
| Tool calling (required / auto) | 7/7 / 7/7 |

Resultados del fichero con imatrix y cabeza Q6_K (`Qwen3.8-27B-Q4_0_ROCMFP4_STRIX-imatrix-headQ6K.gguf`), emparejado con la cabeza draft DFlash2, medidos el 2026-12-13 bajo la misma configuracion:

| Metrica | Resultado |
|---|---:|
| Prompt processing, prompt de 1566 tokens | 680,0 tok/s |
| Generacion tras ese prompt (hasta 256 tokens) | 31,0 tok/s |
| Prompt processing, prompt de 13384 tokens | 663,6 tok/s |
| Generacion tras ese prompt | 23,4 tok/s |
| Prompt processing, prompt de 26821 tokens | 627,7 tok/s |
| Generacion tras ese prompt | 22,0 tok/s |
| Generacion de codigo, 6 prompts, media (rango) | 64,0 tok/s (53,0-81,2) |
| Tokens draft aceptados | 1078/1467 |
| Tool calls correctos, required / auto | 7/7 / 7/7 |
| Perplejidad (corpus de texto largo de 6K tokens, contexto 4096) | 5,2830 |
| Divergencia KL frente a logits BF16 (wikitext-2) | 0,033983 |
| Acuerdo top-1 | 91,078 % |

Referencia del fichero Unsloth UD-Q4_K_XL en las mismas pruebas de calidad: perplejidad 5,1989, divergencia KL 0,006348 y acuerdo top-1 95,858 %.

## Requisitos de hardware

- VRAM/memoria: 13,33-13,75 GiB para los pesos segun variante; el modelo esta disenado para memoria unificada de 128 GB en Ryzen AI Max+ 395, con contexto validado de 65536 tokens.
- GPU objetivo: AMD Radeon 8060S (gfx1151, Strix Halo / Ryzen AI Max+ 395). No se han publicado mediciones para GPUs NVIDIA ni para otras AMD.
- GPU de consumo: cabe en el Ryzen AI Max+ 395 con 128 GB unificados; no hay datos sobre RTX 4090 u otras GPU de consumo.
- Despliegue: fork ROCmFPX de llama.cpp y la herramienta Super ROC (`superroc serve`, release 0.22.8), con ROCm 7.2.4. Ejemplo de lanzamiento con `--context 32768 --think off --speculative dflash2 --dflash-model /path/to/Qwen3.8-27B-DFlash2-Q4_K_M.gguf`.
- Latencia y throughput: prompt processing de 317,6 a 680,0 tok/s segun longitud de prompt y fichero; generacion de 13,46 a 30,30 tok/s en 8K segun uso de MTP; 64,0 tok/s de media en generacion de codigo con DFlash2; carga en frio de 6,3 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-ROCmFP4-STRIX (esta ficha) | 26,9 B | 65536 validado | 30,30 tok/s decode 8K con MTP; PPL 5,8877 | Apache 2.0 | GGUF en Hugging Face (ROCmFPX) |
| Qwen3.8-27B Q4_K_M (referencia del autor) | 26,9 B | No disponible | 10,70 tok/s decode 8K; PPL 5,8926 | Apache 2.0 | GGUF estandar para llama.cpp |
| Qwen3.8-27B Unsloth UD-Q4_K_XL | 26,9 B | No disponible | PPL 5,1989; KL 0,006348; top-1 95,858 % | Apache 2.0 | GGUF en Hugging Face |
| Otras builds publicas ROCmFP4/ROCmFPX de Qwen3.8-27B (cuatro segun el autor) | 26,9 B | No disponible | Sin perplejidad publicada (una como "TBD") | No disponible | Hugging Face |

La comparativa se limita al mismo modelo base en distintas cuantizaciones, ya que la informacion disponible no incluye modelos de otros desarrolladores con los que contrastar. El autor afirma que esta es la unica build publica ROCmFP4 de Qwen3.8-27B con perplejidad medida y curva de ajuste MTP publicadas, comparacion basada solo en el contenido de las model cards, sin ejecutar las builds de terceros.

## Limitaciones y advertencias

- Dependencia de un fork no estandar: ROCmFP4 solo existe en el fork ROCmFPX de llama.cpp; el llama.cpp oficial no puede cargar estos tensores sin soporte adicional.
- Hardware restringido: todas las mediciones corresponden a AMD Ryzen AI Max+ 395 / Radeon 8060S (gfx1151) con ROCm 7.2.4; el rendimiento en otras GPU AMD o NVIDIA no esta medido.
- Perdida de calidad de la cuantizacion: el fichero con imatrix muestra divergencia KL de 0,033983 y acuerdo top-1 de 91,078 % frente a BF16, peores que el UD-Q4_K_XL de Unsloth (0,006348 y 95,858 %), aunque con perplejidad similar.
- Ajuste obligatorio de MTP: el valor por defecto `--spec-draft-n-max` de llama.cpp (16) rinde aproximadamente la mitad del throughput alcanzable; el optimo es 3-4.
- El fichero con imatrix no tiene registrada la linea de comandos exacta de construccion, lo que limita su reproducibilidad.
- Riesgo de alucinacion y sesgos: no hay informacion especifica sobre sesgos del modelo base ni evaluaciones de alucinacion en la informacion disponible.
- Idiomas soportados: no disponible; el campo de idiomas del Hub no esta poblado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.8-27B debe verificarse por separado para confirmar compatibilidad de terminos.
- Tamano del repositorio: 120,9 GB, ya que agrupa multiples variantes y cabezas draft; conviene descargar solo el fichero necesario.
- Las cifras de rendimiento provienen del autor y de una unica maquina; no hay replicacion independiente publicada.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Qwen3.8-27B-ROCmFP4-STRIX-MTP-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Fork ROCmFPX de llama.cpp: https://github.com/charlie12345/ROCmFPX
- Herramienta Super ROC: https://github.com/kingjones30/superroc
