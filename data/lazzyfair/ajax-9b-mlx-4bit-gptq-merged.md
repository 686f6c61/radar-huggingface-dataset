# lazzyfair/Ajax-9B-MLX-4bit-GPTQ-Merged

## Resumen

Ajax-9B-MLX-4bit-GPTQ-Merged es una cuantizacion de 4 bits en formato nativo MLX para Apple Silicon del modelo pewdsiepie/Ajax-9B, que a su vez se construye sobre la arquitectura Qwen3.5-9B (24 capas GatedDeltaNet, 8 capas de atencion completa, 1 modulo MTP y un ViT). El autor, lazzyfair, integra el adaptador LoRA `ajax-adapter` en precision FP32 directamente dentro del proceso de calibracion GPTQ (Shrunk-Hessian), eliminando la necesidad de cargar un sidecar de adaptador en tiempo de inferencia y las 248 multiplicaciones matriciales LoRA por token que este implica.

El modelo esta orientado a tareas de agente y uso de herramientas (*tool-use*), con soporte de decodificacion especulativa mediante Multi-Token Prediction (MTP) y un runtime compatible con `mlx-vlm==0.8.6` sin modificaciones. La relevancia de esta version radica en su equilibrio entre fidelidad respecto al modelo BF16 de referencia y rendimiento en hardware Apple: en un M4 Pro de 24 GB reduce el pico de RAM Metal en 403 MB, acelera la decodificacion un 28-31 % en modo sin especulacion y un 5-13,5 % con MTP, y mejora el prefill un 11-12 %, manteniendo una perplejidad en WikiText-2 de 9,067 frente a 9,069 del BF16.

El repositorio ocupa 8,5 GB en disco, empla single safetensors de 7,89 GB (8,37 GB con MTP) y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 24 capas GatedDeltaNet + 8 capas de atencion completa + 1 MTP + ViT (base Qwen/Qwen3.5-9B) |
| Parametros totales | 9B segun denominacion del modelo (recuento de parametros no verificado en el repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se han verificado pruebas de recuperacion *needle* con 3.084 tokens; la ventana maxima no se especifica) |
| Tipos de cuantizacion | MLX 4-bit GPTQ (Shrunk-Hessian); capas `0, 1, 30, 31`, `lm_head`, `in_proj_qkv`, `in_proj_z` y `self_attn` en Q8-g64; `embed_tokens` en Q6-g64; las 48 compuertas GatedDeltaNet (`in_proj_a`/`in_proj_b`) en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, archivo unico) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Qwen3.5-9B, un modelo hibrido que combina 24 capas GatedDeltaNet con 8 capas de atencion completa, un cabezal de Multi-Token Prediction (MTP) y un codificador de vision (ViT), lo que permite tareas multimodales y decodificacion especulativa nativa. Sobre ese modelo base, pewdsiepie/Ajax-9B incorpora un adaptador LoRA (`ajax-adapter`, rango 32, escala 2,0, 248 modulos) cuyo entrenamiento no se detalla en la informacion disponible.

La innovacion tecnica de esta ficha es el procedimiento de cuantizacion: en lugar de redondear un peso fusionado en BF16 a 4 bits (lo que borra las ediciones sutiles del adaptador), el autor fusiona `W_base + 2.0 * (B @ A)` en FP32 dentro del propio algoritmo GPTQ de Hessian reducido, sin redondeo intermedio a BF16. La compensacion de error por columna del Hessian preserva asi la direccion colectiva de bajo rango del adaptador a traves de las filas. El resultado son 0 rollbacks y 0 escalados de damping en las 32 capas, con las compuertas GatedDeltaNet en BF16 para no degradar el control de estado. Los datos de entrenamiento del modelo base no estan disponibles; el proceso de cuantizacion es completamente reproducible con los scripts incluidos en el repositorio.

## Capacidades

- Generacion de texto y razonamiento en modo *thinking* (etiquetas think), con decodificacion especulativa MTP verificada (`55,9 tok/s` en M4 Pro).
- Codigo: soporte de generacion de codigo verificado en benchmarks (Code PPL 2,815).
- Matematicas basicas: comprobado `17*23=391` en 0,428 s via HTTP.
- Tool calling / function calling: salida XML `<tool_call>` con 16/16 aciertos en pruebas held-out y KL de 0,0071 frente al BF16; integracion verificada con el campo OpenAI `tools` (`fetch_page` + URL exacta en 2,99 s).
- Agentes y razonamiento multi-paso: perfil orientado a *agent*, con recuperacion multi-turno 4/4 y *needle retrieval* a 4K tokens.
- Multimodalidad: la arquitectura incluye un ViT, aunque no se detallan las tareas de vision soportadas.
- Recuperacion de contexto largo: *needle* de 3.084 tokens verificado con resultado positivo (`True`).

## Casos de uso

- Agentes de recuperacion web orquestados: el modelo soporta el formato XML `<tool_call>` con alta fidelidad respecto al BF16 (16/16 en pruebas cerradas), lo que permite integrarlo como planificador en pipelines de busqueda y extraccion con llamadas a herramientas (`fetch_page` verificado end-to-end).
- Asistentes de programacion en estacion Apple Silicon: con Code PPL de 2,815 y decodificacion de 55,9 tok/s con MTP en un M4 Pro, ofrece una alternativa local para autocompletado y generacion de codigo sin depender de la nube.
- Automatizacion de atencion al cliente multi-turno: la verificacion 4/4 en recall multi-turno y la fidelidad en la etiqueta *thinking* (KL 0,0060) lo hacen apto para conversaciones encadenadas con memoria de contexto.
- Servicio local de razonamiento matematico y analisis de documentos: el modelo resuelve operaciones y recupera informacion a 3K tokens, lo que permite montar un endpoint HTTP local (`serve_ajax.py`) para extraccion y calculo sobre documentos tecnicos.
- Prototipado rapido de agentes en portatiles con memoria unificada: el pico de 9,49-10,07 GB de RAM Metal en un M4 Pro de 24 GB deja margen para el resto del sistema, lo que reduce la friccion para equipos de desarrollo sin GPU dedicada.
- Evaluacion comparativa de tecnicas de cuantizacion: al incluir scripts de cuantizacion, prompts y benchmarks con recibos JSON en `eval/` y sumas SHA256, el repo sirve como caso de estudio reproducible de fusion FP32 + GPTQ.
- Inferencia con contexto largo y recuperacion de agujas (*needle retrieval* 4K verificado): util para resumen de informes extensos o busqueda en corpus documentales en local.

## Benchmarks y rendimiento

Los resultados publicados por el autor comparan esta version con el BF16+adaptador (profesor) y con otras dos variantes cuantizadas, en `mlx-vlm==0.8.6` sobre Apple M4 Pro de 24 GB:

| Modelo | `model.safetensors` | Disco total (con MTP) | KL `<think>` | KL `<tool_call>` | KL Tok0 | PPL combinada | PPL WikiText-2 | Multi-turno |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 + adaptador (profesor) | 18,82 GB | 19,65 GB | 0,0000 | 0,0000 | 0,0000 | 7,069 | 9,069 | 4/4 |
| Ajax-9B-MLX-4bit original | 7,55 GB | 8,38 GB | 0,0149 | 0,0109 | 0,0549 | 7,393 | 9,656 | 3/4 |
| Companion con adaptador | 7,52 GB | 8,35 GB | 0,0057 | 0,0093 | 0,0532 | 7,090 | 9,081 | 3/4 |
| Este build (fusionado FP32) | 7,89 GB | 8,37 GB | 0,0060 | 0,0071 | 0,0711 | 7,086 | 9,067 | 4/4 |

Rendimiento en Apple M4 Pro 24 GB (`eval/m4pro_mlx_bench.json`):

| Metrica | Original | Companion | Este build |
|---|---:|---:|---:|
| Carga en frio | 3,46 s | 3,13 s | 3,02 s |
| RAM Metal cargada (con MTP) | 8,38 GB | 8,35 GB | 8,38 GB |
| Pico RAM Metal (840 tok / needle 3K) | 9,87 / 10,47 GB | 9,88 / 10,45 GB | 9,49 / 10,07 GB |
| Decodificacion K=0 (codigo / tool / needle 3K) | 27,1 / 26,6 / 27,6 tok/s | 27,9 / 27,7 / 28,9 tok/s | 35,2 / 34,9 / 35,4 tok/s |
| Decodificacion MTP3 (codigo / tool / needle 3K) | 49,3 / 49,6 / 37,8 tok/s | 48,3 / 51,7 / 39,0 tok/s | 55,9 / 51,9 / 41,2 tok/s |
| Prefill (840 tok / needle 3.084 tok) | 383 / 390 tok/s | 383 / 392 tok/s | 427 / 438 tok/s |

Pruebas libres held-out que igualaron al BF16: XML `<tool_call>` 16/16, trivia 24/24, recall multi-turno 4/4 y needle retrieval a 4K (`True`). No hay resultados publicados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM/RAM: ~8,38 GB de RAM Metal cargada con MTP; pico de 9,49 GB con 840 tokens y 10,07 GB con needle de 3K (medido en M4 Pro de 24 GB).
- GPU recomendadas: Apple Silicon con memoria unificada (M4 Pro de 24 GB medido); no aplica a GPUs NVIDIA/AMD porque el formato es MLX nativo.
- Cabe en GPU de consumo: si, en Apple M-series con al menos ~12-16 GB de memoria unificada; no hay informacion sobre compatibilidad con RTX 4090 u otras GPUs x86.
- Despliegue: `mlx-vlm==0.8.6` y `serve_ajax.py --model . --draft-model . --draft-kind mtp --draft-block-size 3 --host 127.0.0.1 --port 8080` (sin `--adapter-path`). No soporta vLLM, llama.cpp, Ollama ni TGI de forma directa.
- Latencia y throughput: 35,2-35,4 tok/s en decodificacion K=0, 55,9 tok/s en codigo con MTP, prefill de 427-438 tok/s, carga en frio de 3,02 s; reasoning `17*23=391` en 0,428 s y llamada de herramienta OpenAI en 2,99 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Rendimiento comparado |
|---|---|---|---|---|---|
| Ajax-9B-MLX-4bit-GPTQ-Merged (este) | 9B (no verificado) | no disponible | 4-bit GPTQ (miscelanea Q8/Q6/BF16) | Apache-2.0 | PPL WikiText-2 9,067; MTP3 55,9 tok/s en M4 Pro |
| lazzyfair/Ajax-9B-MLX-4bit-GPTQ (unmerged) | 9B | no disponible | 4-bit GPTQ + adaptador | Apache-2.0 | PPL 9,081; Tok0 KL 0,0532; MTP3 48,3-51,7 tok/s |
| pewdsiepie/Ajax-9B-MLX-4bit | 9B | no disponible | MLX 4-bit | Apache-2.0 | PPL 9,656; MTP3 49,3-49,6 tok/s; multi-turno 3/4 |
| Qwen/Qwen3.5-9B (base, BF16) | 9B | no disponible | BF16 | Apache-2.0 | Profesor no cuantizado, 19,65 GB con adaptador |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se ha publicado analisis de sesgos del modelo base ni del adaptador.
- Riesgo de alucinacion: elevado en tareas de recuperacion si se excede la ventana de contexto verificada (3.084 tokens); no hay datos sobre degradacion mas alla de ese punto.
- Limitaciones de idioma: el repositorio no declara idiomas soportados; no hay evaluaciones multilingues.
- Restricciones de licencia: Apache-2.0 permite uso comercial, aunque el modelo base y el adaptador deben respetar sus respectivas licencias (todas Apache-2.0 segun el autor).
- Regresion frente al companion: este build tiene un Token-0 KL mas alto (0,0711 frente a 0,0532) y un Code PPL ligeramente superior (2,815 frente a 2,797), por lo que el companion sin fusionar puede ser preferible si el primer token o el codigo son criticos.
- Entorno de ejecucion: unicamente MLX/Apple Silicon; el repositorio no ofrece pesos en GGUF ni safetensors estandar para vLLM o llama.cpp.
- Evaluaciones no realizadas: GAIA, BrowseComp y WideSearch no se han probado por requerir el harness Odysseus y `ajax-router`.
- El recuento de parametros no esta verificado en el repo; el denominador "9B" proviene de la denominacion del autor y no debe usarse para estimar peso o VRAM.
- Descargas y likes a 0 en el momento de la ficha: comunidad nula, sin validacion externa del procedimiento.

## Enlaces

- Hugging Face: https://huggingface.co/lazzyfair/Ajax-9B-MLX-4bit-GPTQ-Merged
- Companion sin fusionar: https://huggingface.co/lazzyfair/Ajax-9B-MLX-4bit-GPTQ
- Modelo fuente y wrapper de servicio: https://huggingface.co/pewdsiepie/Ajax-9B y https://huggingface.co/pewdsiepie/Ajax-9B-MLX-4bit
- Arquitectura base: https://huggingface.co/Qwen/Qwen3.5-9B
