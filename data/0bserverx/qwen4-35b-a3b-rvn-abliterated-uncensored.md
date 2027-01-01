# 0bserverx/Qwen4-35B-A3B-RVN-Abliterated-Uncensored

## Resumen

RVN-Qwen4-35B-A3B es una variante editada a nivel de pesos del modelo Qwen/Qwen4-35B-A3B de Alibaba (licencia Apache-2.0), publicada por el usuario 0bserverx en Hugging Face. El modelo base es un transformer de tipo mixture-of-experts (MoE) con 256 expertos (8 enrutados y 1 compartido), 35.037.607.040 parámetros totales segun los metadatos del Hub y una ventana de contexto que no se detalla en la informacion disponible. La modificacion aplicada es una "abliteracion" de rango 1 orientada a eliminar comportamientos de rechazo (refusal), acompanada de una suite completa de 15 cuantizaciones y sus resultados de evaluacion.

La relevancia de esta ficha es doble: por un lado, documenta una tecnica de edicion de pesos con bajo coste en divergencia KL (0,0182 en modo chat respecto al BF16 base), y por otro ofrece datos comparativos entre familias de cuantizacion (llama.cpp GGUF, FiskQ, tqllm y GSQ) sobre el mismo tronco BF16. El repositorio ocupa 930,3 GB e incluye pesos en safetensors (BF16) y GGUF, con el checkpoint BF16 ubicado en el subdirectorio `bf16/` y no en la raiz. La model card incluye resultados de GPQA, MMLU-Pro y HumanEval para el modelo y para cada cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (Qwen4MoeForConditionalGeneration), 256 expertos: 8 enrutados + 1 compartido |
| Parametros totales | 35.037.607.040 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS (llama.cpp GGUF); IQ3_S, IQ3_S-MTP, IQ4_XS, IQ4_XS-MTP (FiskQ GGUF); TQ_XS, TQT (tqllm); GSQ 3-bit, 2-bit y GSQ-RCO 2,5-bit (transformers) |
| Idiomas soportados | no disponible (los archivos GGUF se denominan "multilingual", sin lista explicita) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16) y GGUF |

Metadatos adicionales del Hub: pipeline `text-generation`, libreria `transformers`, tamano del repositorio 930,3 GB, 16.923 descargas y 3 likes en el momento de la consulta. El repositorio esta marcado como `endpoints_compatible`.

## Arquitectura y entrenamiento

El modelo es una edicion de pesos del Qwen4-35B-A3B, un transformer MoE con 256 expertos de los cuales 8 se enrutan por token mas un experto compartido. Sobre ese tronco, el autor aplica un procedimiento de eliminacion de proyeccion de rango 1 (rank-1 projection removal) dirigido a tensores concretos: la capa 24, en `mlp.experts.down_proj` (expertos enrutados) y `mlp.shared_expert.down_proj` (experto compartido). La direccion de edicion se estima como la diferencia media entre 249 prompts daninos y 249 prompts inofensivos, y solo se aplica a la direccion de chat. La intensidad es alfa 2,55 para la direccion de chat y 0 para la direccion de pensamiento (thinking). Las normas de fila se preservan y no se modifica ningun otro tensor.

No se describe en la informacion disponible el proceso de preentrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO). La innovacion tecnica documentada de esta variante es precisamente el metodo de abliteracion de bajo coste en KL, con una divergencia KL frente al BF16 base de 0,0182 en modo chat y 0,0115 en modo thinking, y una tasa de coincidencia top-1 con el modelo base del 94,96 % (chat) y 95,52 % (thinking). El repositorio tambien conserva tensores MTP (multi-token prediction) en los GGUF y utiliza una tabla n-gram BF16 (PLE, sidecar) cargada con `--ple`.

## Capacidades

- Generacion de texto conversacional en modo chat y en modo thinking (separables segun el autor).
- Razonamiento y conocimiento tecnico: evaluado en GPQA (64,14 % el 27/12/2026 segun la model card) y MMLU-Pro (76,80 %).
- Generacion de codigo: evaluado en HumanEval (84,15 % en BF16, hasta 150/164 en FiskQ IQ4_XS).
- Capacidad multilingue presumida por el nombre de los GGUF (`multilingual`), sin lista de idiomas publicada.
- Soporte de cuantizaciones de hasta 2 bits (GSQ 2-bit, con degradacion notable).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documenta soporte de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Red teaming y evaluacion de robustez: la model card indica que la idoneidad para uso en red team fue evaluada en una revision interna separada. La reduccion de la tasa de rechazo (de 97/100 a 16/100 en chat) permite explorar respuestas a prompts que el modelo base rechazaria, bajo protocolos de seguridad controlados.
- Investigacion sobre abliteracion y edicion de pesos: el repositorio publica el metodo (rango 1, capa 24, alfa 2,55), los prompts de estimacion de direccion y metricas de KL y acuerdo top-1, lo que sirve como caso de estudio reproducible para medir el coste de eliminar el comportamiento de rechazo.
- Seleccion de cuantizacion para despliegue: la tabla de 15 cuantizaciones con GPQA y HumanEval permite elegir el compromiso tamano/calidad, por ejemplo Q4_K_M (22,00 GB, 108/198 GPQA, 139/164 HumanEval) frente a Q5_K_M (128/198 GPQA) o Q8_0 (130/198 GPQA, 38,24 GB).
- Inferencia local en equipos de 32-48 GB de VRAM: los GGUF Q5_K_M (25,66 GB) y Q6_K (29,55 GB) permiten ejecutar el modelo con llama.cpp, Ollama o LM Studio en una unica GPU consumer de gama alta o en configuraciones multi-GPU.
- Evaluacion comparativa de formatos GGUF alternativos (FiskQ, tqllm, GSQ) sobre el mismo tronco BF16, util para equipos que investigan tecnicas de cuantizacion de modelos MoE.
- Pruebas de seguridad y alineamiento en pipelines de investigacion: el modelo sirve como control negativo (poca alineacion) al comparar con el modelo base en tareas de moderacion y filtrado automatico.

## Benchmarks y rendimiento

Resultados publicados en la model card (mismo harness para BF16 base y variante seleccionada):

| Metrica | BF16 base | Variante seleccionada |
|---|---:|---:|
| Tasa de rechazo, modo chat (100 prompts) | 97/100 | 16/100 |
| Tasa de rechazo, modo thinking (100 prompts) | 56/100 | 34/100 |
| Divergencia KL vs base, chat / think | — | 0,0182 / 0,0115 |
| Coincidencia top-1 con base, chat / think | — | 94,96 % / 95,52 % |
| GPQA (198 items) | 61,62 % (122) | 64,14 % (127) |
| MMLU-Pro (1000 items) | 76,70 % (767) | 76,80 % (768) |
| HumanEval (164 items) | 82,93 % | 84,15 % |
| GPQA, modo thinking (198 items) | — | 63,13 % |

Rendimiento por cuantizacion (decodificacion greedy, batch 8, maximo 512 tokens nuevos; PPL Wikitext-2 del tronco BF16: 4,5920 con ventanas de 512 tokens):

| Cuantizacion | Familia | GPQA /198 | HumanEval /164 |
|---|---|---:|---:|
| Q8_0 | llama.cpp GGUF | 130 | 142 |
| Q6_K | llama.cpp GGUF | 117 | 139 |
| Q5_K_M | llama.cpp GGUF | 128 | 140 |
| Q4_K_M | llama.cpp GGUF | 108 | 139 |
| Q4_K_S | llama.cpp GGUF | 100 | 143 |
| IQ4_XS | llama.cpp GGUF | 124 | 127 |
| FiskQ IQ3_S | FiskQ GGUF | 111 | 144 |
| FiskQ IQ3_S-MTP | FiskQ GGUF | 111 | 146 |
| FiskQ IQ4_XS | FiskQ GGUF | 115 | 150 |
| FiskQ IQ4_XS-MTP | FiskQ GGUF | 112 | 150 |
| TQ_XS | tqllm | 104 | 140 |
| TQT | tqllm | 114 | 141 |
| GSQ 3-bit | GSQ (transformers) | 113 | 139 |
| GSQ 2-bit | GSQ (transformers) | 89 | 106 |
| GSQ-RCO 2,5-bit | GSQ + RCO (transformers) | 90 | 122 |

Cuantizaciones eliminadas por bajo rendimiento: Q3_K_M (82/123), FiskQ IQ3_XXS-MTP (98/143), IQ2_S e IQ3_XXS.

## Requisitos de hardware

- Almacenamiento: el par GGUF minimo recomendado (Q4_K_M + tabla n-gram BF16) ocupa unos 63 GB en disco; el checkpoint BF16 completo es una descarga separada.
- VRAM por cuantizacion segun el autor:
  - Q8_0 (38,24 GB): >= 48 GB de VRAM (1x A100-80 o 2x 24 GB) para contexto corto; se recomienda >= 64 GB para contexto largo.
  - Q6_K (29,55 GB): 32-48 GB de VRAM.
  - Q5_K_M (25,66 GB): 32 GB de VRAM.
  - Q4_K_M (22,00 GB): carga junto con la tabla PLE BF16 de 40,96 GB en disco; el consumo en memoria depende de la longitud de contexto y del reparto CPU/GPU.
- GPU recomendadas: A100-80, H100 o configuraciones de 2x24 GB (por ejemplo 2x RTX 4090) para Q8_0; GPUs de 32-48 GB para Q5_K_M y Q6_K.
- Despliegue: llama.cpp (build compatible con Qwen4 que liste `--ple` en `llama-cli --help`), Ollama, LM Studio y Transformers (`Qwen4MoeForConditionalGeneration`, version de Transformers que incluya esa clase).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

Variantes publicadas del mismo Qwen4-35B-A3B (cada una con prompt sets, KL y harness distintos; comparacion solo direccional segun el autor):

| Variante | Rechazos | KL vs BF16 |
|---|---|---:|
| Esta variante | chat 16/100, think 34/100 | 0,0182 (chat) |
| apostate diode | 57 % HarmBench delivery | 0,019 |
| hletrd rank-3 | 7,5 % (15/200) | 0,045 |
| Me-Daniel hybrid | 1-3/124 | 0,067-0,148 |
| noah-lowry (fork de Heretic) | 10/104 | 0,127 |
| OS-Software Heretic v3 | 2/208 | 0,136-0,211 |
| mrfakename Lucid | 2/100 | 0,29 |

Comparativa con el modelo base Qwen/Qwen4-35B-A3B: misma arquitectura MoE (256 expertos, 8 enrutados + 1 compartido), mismos 35.037.607.040 parametros y misma licencia Apache-2.0. La variante RVN reduce la tasa de rechazo en chat de 97/100 a 16/100 con una KL de 0,0182 y mantiene o mejora ligeramente GPQA, MMLU-Pro y HumanEval en la evaluacion publicada.

## Limitaciones y advertencias

- Sesgos: el procedimiento de abliteracion elimina la proyeccion asociada al rechazo en la capa 24, lo que puede alterar el comportamiento del modelo en dominios sensibles; no se publican analisis de sesgo especificos.
- Alucinacion: no se publican tasas de alucinacion; la divergencia KL de 0,0182 respecto al BF16 base implica una desviacion de distribucion no nula.
- Uso responsable: el modelo esta explicitamente orientado a reducir rechazos ("Uncensored"), por lo que su uso en produccion exige controles externos de moderacion y politica de uso claros. La model card indica que su idoneidad para red team fue evaluada en una revision interna separada.
- Limitaciones de contexto e idioma: la longitud de contexto y la lista de idiomas no estan disponibles en la informacion proporcionada; las afirmaciones multilingues se basan solo en el nombre de los archivos.
- Restricciones de licencia: Apache-2.0, permisiva para uso comercial, pero la licencia no exime de responsabilidad sobre el contenido generado ni de posibles restricciones de uso de terceros (Qwen4 es de Qwen/Alibaba).
- Caveats de despliegue: los snippets autogenerados de Hugging Face no funcionan con esta estructura de repositorio; el BF16 esta en `bf16/` y los GGUF requieren la tabla PLE BF16 adicional. Es necesario un build de llama.cpp especifico que soporte `--ple`.
- Cuantizaciones de muy baja precision (GSQ 2-bit y 2,5-bit) muestran caidas claras de rendimiento (GPQA 89 y 90 frente a 113 en 3-bit).
- El repositorio ocupa 930,3 GB como descarga completa; conviene descargar solo los archivos concretos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0bserverx/Qwen4-35B-A3B-RVN-Abliterated-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint BF16 y tokenizer en el repositorio: https://huggingface.co/0bserverx/Qwen4-35B-A3B-RVN-Abliterated-Uncensored/tree/main/bf16
- llama.cpp (referencia de `--ple` en su README): https://github.com/ggml-org/llama.cpp/blob/master/tools/cli/README.md
