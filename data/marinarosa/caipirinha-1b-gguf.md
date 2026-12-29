# marinarosa/caipirinha-1B-GGUF

## Resumen

Caipirinha-1B-GGUF es un paquete de distribucion cuantizado en formato GGUF del adaptador LoRA Caipirinha-1B, publicado por marinarosa bajo licencia Apache-2.0. No es un modelo entrenado desde cero, sino la combinacion de un modelo base instruct (`openbmb/MiniCPM5-1B`) cuantizado a Q5_K_M y un adaptador LoRA de rango 32 y 44,85 MB en F16 orientado a "tool-output distillation", es decir, la destilacion y compresion de salidas largas de herramientas en JSON estructurado.

El problema que resuelve es concreto: los agentes basados en LLM reciben salidas de herramientas extensas (logs, resultados de comandos, JSON de APIs) que consumen contexto y degradan la precision. Caipirinha-1B se especializa en condensar esos textos en un objeto JSON con campos fijos (status, summary, key_metrics, errors, artifacts, next_action) manteniendo los hechos criticos.

Es relevante ahora por su compromiso entre tamano y rendimiento: con un modelo base de 1B y un adaptador de 44,85 MB, alcanza 99,58% de JSON estricto y 76,93% de recall de hechos criticos en la evaluacion `locked_test` de 240 filas, muy por encima del MiniCPM5-1B instruido sin modificar (27,88%) o de Qwen3-0.6B (32,48%). El contexto de la evaluacion es de 8192 tokens por slot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base `openbmb/MiniCPM5-1B`) con adaptador LoRA all-linear de rango 32 |
| Parametros totales | No disponible (el repositorio indica que el recuento de parametros del alcance no esta verificado; no se infiere del tamano) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens por slot segun la configuracion recomendada de `llama-server` |
| Tipos de cuantizacion | Q5_K_M para el modelo base (786,87 MB) y F16 para el adaptador LoRA (44,85 MB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (base cuantizado GGUF + adaptador LoRA en GGUF), compatible con llama.cpp b13729 o superior |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base `openbmb/MiniCPM5-1B` (commit `ac83f813`), un transformer instruct de aproximadamente 1B parametros, sobre el que se aplica un adaptador LoRA de rango 32 con las capas lineales completas ("all-linear"). El paquete GGUF mantiene separados el base cuantizado y el adaptador, de modo que varios adaptadores especializados sobre MiniCPM5-1B pueden compartir un unico base cuantizado. La conversion se realizo con `llama.cpp b13729` mediante `convert_hf_to_gguf.py`, `llama-quantize` y `convert_lora_to_gguf.py`, con paridad exacta de tokenizacion del token de inicio de secuencia verificada frente a PyTorch (IDs lideres `[0, 130072, 17261, 220]`).

El entrenamiento se enmarca en "tool-output distillation" con datos del conjunto sintetico abierto `marinarosa/caipirinha-1-open-dataset`, usando una semilla de entrenamiento (`42`). No se detallan en la informacion disponible el numero de tokens, la composicion del dataset ni el uso de RLHF o DPO. La eleccion de cuantizacion se justifico con una auditoria de paridad sobre la particion `dev_selection` de 240 filas: Q5_K_M logro 74,18% de recall de hechos criticos (-1,02 pp frente a F16) y 4,17% de alucinacion, mientras que Q4_K_M cayo a 68,77% (-6,43 pp) y 6,25% de alucinacion, por lo que se descarto.

## Capacidades

- Generacion de texto en ingles con salida estructurada forzada mediante gramatica `json_schema` nativa de llama.cpp.
- Destilacion de salidas de herramientas: resume textos largos (2.292 a 5.812 caracteres en la evaluacion local) en campos JSON fijos de estado, metricas, errores, artefactos y siguiente accion.
- Clasificacion de estado de ejecucion con la etiqueta `status` limitada a cuatro valores (`success`, `error`, `running`, `partial`).
- Extraccion y preservacion de hechos criticos y metricas clave.
- Soporte de funcionamiento como parte de un agent harness o daemon local (repositorio `amphetamarina/caipirinha-1`).
- Inferencia en CPU y GPU con llama.cpp/llama-server, con sesgo greedy (temperature 0) para reproducibilidad.
- Estrategia de reintento `pass@2` para reducir alucinaciones (de 2,92% a 1,25% en la evaluacion).
- No se documentan capacidades de vision, audio, razonamiento multi-paso complejo, tool calling general ni multilingueismo distinto del ingles.

## Casos de uso

- Compresion de logs de build o CI/CD: el modelo recibe la salida completa de un comando de compilacion o test (Varios miles de caracteres) y devuelve un JSON con `status`, `errors`, `key_metrics` y `next_action`, reduciendo la ventana consumida en el agente; es adecuado porque la evaluacion local logra 7,49x de compresion mediana con 0% de alucinacion en 10 logs.
- Monitorizacion de agentes autonomos: se integra en un daemon local que triggeriza el modelo solo sobre salidas de herramienta superiores a 4.000 caracteres con un timeout fail-open, usando el campo `status` para decidir si el agente continua, reintenta o escala a un humano.
- Resumen de resultados de herramientas de API: normaliza respuestas JSON o textuales de APIs en el esquema fijo `summary`/`key_metrics`/`artifacts`, aprovechando la gramatica `json_schema` para garantizar 99,58% de JSON estricto con pass@1 greedy.
- Paso de extraccion estructurada en pipelines de observabilidad: al parsear logs de aplicaciones puede extraer errores y metricas concretas a un registro estructurado; el modelo preserva hechos criticos con 76,93% de recall frente a 27,88% del MiniCPM5-1B sin adaptar.
- Orquestacion de agentes multi-herramienta en entornos sin GPU: al caber en CPU (memoria pico de 1.522,1 MiB en la medicion local) permite ejecutar un nodo de destilacion en portatiles o servidores modestos junto a un modelo mayor en la nube.
- Limpieza y validacion de salidas de herramientas antes de reenviarlas a un LLM de mayor tamano: reduce tokens de entrada (compresion mediana 6,10x) y mejora la senal en la etapa siguiente.
- Prototipado de esquemas de salida personalizados: la combinacion base+LoRA permite cambiar el adaptador segun el dominio (por ejemplo, un esquema de auditoria o de despliegue) sin recuantizar el base de 786,87 MB.

## Benchmarks y rendimiento

Una sola ejecucion de `locked_test` (240 filas), bajo Q5_K_M, `max_tokens=1280`, `repeat_penalty=1.05`, gramatica `json_schema` nativa y semilla 42; no se reporta varianza entre semillas.

| Sistema | JSON estricto | Precision de estado | Recall de hechos criticos | Todos los hechos preservados | Alucinacion | Compresion mediana |
|---|---:|---:|---:|---:|---:|---:|
| `deterministic_head_tail` | 100,00% | 67,08% | 44,08% | 3,33% | 0,00% | 5,25x |
| `openbmb/MiniCPM5-1B` instruct sin modificar Q5_K_M | 94,17% | 77,92% | 27,88% | 0,42% | 10,83% | 7,42x |
| `Qwen/Qwen3-0.6B` instruct sin modificar Q5_K_M | 100,00% | 89,17% | 32,48% | 1,25% | 7,50% | 7,79x |
| Caipirinha-1B Q5_K_M + LoRA, pass@1 greedy | 99,58% | 96,25% | 76,93% | 27,08% | 2,92% | 6,10x |
| Caipirinha-1B Q5_K_M + LoRA + pass@2 retry | 100,00% | 96,67% | 76,65% | 27,08% | 1,25% | 6,11x |

Auditoria de paridad de cuantizacion sobre el split `dev_selection` (240 filas, prototipo `r=16`):

| Cuantizacion | Tamano | Recall de hechos criticos | Delta vs F16 | Alucinacion | Decision |
|---|---:|---:|---:|---:|---|
| PyTorch FP16 + LoRA | n/a | 75,86% | +0,66 pp | 4,17% | Referencia |
| F16 GGUF + LoRA | 2.166,6 + 22,4 MB | 75,20% | 0,00 pp | 4,58% | Referencia |
| Q5_K_M GGUF + LoRA | 786,9 + 22,4 MB | 74,18% | -1,02 pp | 4,17% | Seleccionado |
| Q4_K_M GGUF + LoRA | 688,1 + 22,4 MB | 68,77% | -6,43 pp | 6,25% | Rechazado |

Benchmark local en CPU sobre 10 logs estratificados de `dev_selection` (2.292 a 5.812 caracteres, 1.148 a 2.664 tokens de prompt, 165 a 331 tokens generados) con `llama-server b13729 -ngl 0 -t 6 -c 8192 --parallel 1`, AMD Ryzen 5 7430U sobre WSL2:

| Metrica | Valor |
|---|---:|
| JSON estricto | 100,0% |
| Precision de estado | 100,0% |
| Alucinacion | 0,0% (0 reintentos) |
| Recall de hechos criticos | 71,07% |
| Compresion mediana | 7,49x |
| Latencia p50 / p95 / media | 25,5 s / 34,5 s / 24,3 s |
| Memoria residente al arranque | 1.054,0 MiB |
| Memoria residente pico | 1.522,1 MiB |
| Delta de MemAvailable | 797 MiB |

## Requisitos de hardware

- Tamano en disco: 0,8 GB (repo), con 786,87 MB para el base Q5_K_M y 44,85 MB para el adaptador LoRA F16.
- VRAM estimada: no disponible como dato explicito; el modelo cabe en CPU con 1.054,0 MiB residentes al arranque y 1.522,1 MiB pico, por lo que en GPU cabe holgadamente en tarjetas consumer.
- GPU recomendadas: no se listan en la informacion disponible; el unico despliegue medido usa CPU (`-ngl 0`).
- Cabe en GPU consumer: si, dado el tamano de los pesos y la memoria pico medida; no se ha publicado una medicion especifica por tarjeta (no disponible cuales).
- Opciones de despliegue: llama.cpp (bindings o `llama-server` b13729 o superior) y `llama-cli`/`llama.cpp` con soporte de LoRA; otras opciones como vLLM, TGI u Ollama no se han verificado con este paquete GGUF (no disponible).
- Latencia y throughput en CPU: p50 25,5 s, p95 34,5 s y media 24,3 s para 1.148-2.664 tokens de prompt y 165-331 tokens generados con 6 hilos de un Ryzen 5 7430U.
- Ajuste requerido: `n_ctx=8192` por slot, `-ngl 0 -t 6 --parallel 1`, `mmap` por defecto; verificar la tokenizacion de `add_special=True` para no duplicar el token de inicio de secuencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en `locked_test` (JSON / recall / alucinacion) | Licencia | Disponibilidad |
|---|---|---|---|---:|---|
| Caipirinha-1B-GGUF (miniCPM5-1B + LoRA) | ~1B (no verificado) | 8.192 tokens | 99,58% / 76,93% / 2,92% (pass@1) | Apache-2.0 | GGUF con LoRA separado |
| openbmb/MiniCPM5-1B instruct | ~1B | no disponible | 94,17% / 27,88% / 10,83% | no disponible en la informacion | Modelo base |
| Qwen/Qwen3-0.6B instruct | 0,6B | no disponible | 100,00% / 32,48% / 7,50% | no disponible en la informacion | Modelo base |
| `deterministic_head_tail` (baseline heuristico) | n/a | no aplica | 100,00% / 44,08% / 0,00% | n/a | n/a |

Frente a los base sin adaptar, Caipirinha-1B gana de forma clara en recall de hechos criticos (76,93% frente a 27,88% de MiniCPM5-1B y 32,48% de Qwen3-0.6B) y reduce la alucinacion a menos de la mitad; pierde en compresion mediana frente a Qwen3-0.6B (6,10x frente a 7,79x). Frente al baseline deterministico, reduce a la mitad la alucinacion ya por su baja tasa, pero el heuristico mantiene mayor recall (44,08% frente a 76,93%, donde Caipirinha-1B es superior) a cambio de una compresion menor.

## Limitaciones y advertencias

- La evaluacion principal es una sola ejecucion `locked_test` con una unica semilla (42); no hay datos de varianza entre semillas.
- La alucinacion residual `pass@1` es del 2,92% y se concentra, segun la model card, en rutas absolutas inventadas en los resumenes; conviene validar rutas y nombres de artefactos en produccion.
- El modelo esta entrenado y evaluado solo en ingles; no se ha validado su comportamiento en castellano ni en otros idiomas.
- No es un modelo generalista: su capacidad se orienta a compresion y extraccion estructurada de salidas de herramientas; para otras tareas no hay evidencia de rendimiento.
- En CPU sobre 6 hilos, prefill de 1,5k-2,6k tokens mas ~224 tokens generados tarda 16-35 s; la model card recomienda dispararlo solo sobre salidas de herramienta de 4.000 caracteres o mas y con timeout fail-open, no sobre comandos cortos.
- La integracion con llama-server exige una configuracion de tokenizacion cuidadosa para evitar la duplicacion del token de inicio de secuencia; un fallo aqui degrada la calidad sin aviso.
- La cuantizacion Q4_K_M fue descartada por perdida de recall (-6,43 pp respecto a F16); usar cuantizaciones mas agresivas no esta respaldado por la evaluacion.
- El numero de parametros totales no esta verificado en el repositorio y no debe inferirse del tamano del archivo.
- La licencia Apache-2.0 permite uso comercial sin restricciones adicionales conocidas; los modelos base y dataset enlazados deben verificarse por separado si se redistribuyen.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no existe aun evidencia externa de uso o validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/marinarosa/caipirinha-1B-GGUF
- Adaptador LoRA y modelo base: https://huggingface.co/marinarosa/caipirinha-1B
- Dataset sintetico abierto: https://huggingface.co/marinarosa/caipirinha-1-open-dataset
- Codigo, notebooks y daemon local: https://github.com/amphetamarina/caipirinha-1
- Referencia del modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- Referencia comparativa: https://huggingface.co/Qwen/Qwen3-0.6B
- Libreria de inferencia usada: llama.cpp (release b13729)
