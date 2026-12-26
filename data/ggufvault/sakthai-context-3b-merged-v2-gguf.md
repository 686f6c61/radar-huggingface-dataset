# ggufvault/sakthai-context-3b-merged-v2-GGUF

## Resumen

`ggufvault/sakthai-context-3b-merged-v2-GGUF` es la distribucion cuantizada en formato GGUF del modelo `Nanthasit/sakthai-context-3b-merged-v2`, un modelo de 3.085.938.688 parametros (3,09B) de la familia Qwen2.5, construido sobre `Qwen2.5-3B-Instruct` y orientado explicitamente a tool calling, function calling y flujos de agente. La cuantizacion la realiza ggufvault mediante llama.cpp con cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M, Q4_K_M), con plantilla ChatML embebida y lista para `--jinja`.

El modelo resuelve el problema de desplegar localmente un asistente conversacional pequeno con capacidad de seleccion de herramientas: su evaluacion propia (`sakthai-bench-v2`) reporta un 88,4% agregado sobre 500 casos con 41 herramientas no vistas, y en BFCL v3 obtiene 93,4 en seleccion de funcion y 70,4 en generacion de argumentos (segun las cifras de referencia pre-cuantizacion publicadas por el autor del modelo base). El repo GGUF ocupa 10,2 GB y acumula 3.643 descargas desde el 20 de diciembre de 2026.

Es relevante ahora porque permite ejecutar un modelo con ventana de 32.768 tokens y soporte de function calling en CPU o GPUs de consumo mediante Ollama, llama.cpp, LM Studio, Jan u Open WebUI, sin depender de API externa. La licencia Apache 2.0 facilita su integracion en producto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parametros totales | 3.085.938.688 (3,09B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estatico); iQuants IQ4_NL, IQ4_XS, IQ3_M en repo separado |
| Idiomas soportados | Ingles (segun metadatos del Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); repo base en formato transformers |

## Arquitectura y entrenamiento

Arquitectura transformer decoder-only de Qwen2 (`Qwen2ForCausalLM`), con 3,09B de parametros densos y ventana maxima de 32.768 tokens. El linaje es `Qwen/Qwen2.5-3B-Instruct` -> `Nanthasit/sakthai-context-3b-merged-v2` -> esta version GGUF. El modelo base es un "merged", es decir, un merge de pesos derivado de la variante Instruct de Qwen2.5-3B; no se dispone de detalles sobre la receta exacta de merge, el numero de tokens de entrenamiento adicional ni de si hubo RLHF o DPO en esa fase.

La model card no documenta datos de entrenamiento del modelo base. El unico detalle tecnico de datos disponible corresponde al proceso de cuantizacion: el corpus de calibracion es `bartowski_v6`, un mix hibrido multi-dominio compuesto por calibracion de Bartowski (`calibration_datav5.txt`), `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, diseñado para cubrir chat multi-turno, tool calling, razonamiento matematico CoT y codigo. La plantilla ChatML viene copiada del repo base (2.506 caracteres) y queda embebida en `tokenizer.chat_template`. Valores de muestreo por defecto en `generation_config.json`: temperature 0.7, top_p 0.8, top_k 20, repetition_penalty 1.05.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML y tokens de parada `<|im_start|>` y `<|im_end|>`.
- Tool calling y function calling en el formato XML `<tool_call>` con JSON `{"name": ..., "arguments": ...}`, definiendo las herramientas dentro de `<tools>...</tools>`.
- Seleccion de herramienta en escenarios de irrelevancia (detectar cuando no hay que llamar a ninguna herramienta), con 82,7% en `irrelevance_tools` y 100% en `irrelevance_no_tools` segun la evaluacion del modelo base.
- Encadenamiento de llamadas paralelas de herramientas (84,0% en seleccion sobre la categoria `parallel` de la evaluacion interna).
- Razonamiento matematico CoT basico, reforzado en la calibracion con gsm8k.
- Generacion de codigo Python, presente en la mezcla de calibracion con el dataset de instrucciones de codigo.
- Capacidad de agente multi-paso mediante composicion de llamadas a herramientas sobre el mismo contexto de 32K.
- Ventana de contexto de 32.768 tokens para pegar definiciones largas de herramientas y transcripciones de conversacion.
- El autor etiqueta el modelo como "zero-leak", un termino de su propia linea de publicaciones; no se documenta en la informacion disponible en que consiste tecnicamente.
- No se declaran capacidades de vision, audio ni modo de pensamiento explicito.

## Casos de uso

- Atencion al cliente automatizada: el modelo mantiene conversaciones multi-turno con hasta 32K tokens de historial; su 100% en `irrelevance_no_tools` permite que derive a un humano cuando la peticion no encaja con ninguna herramienta disponible.
- Orquestador de agentes en local: con formato `<tool_call>` documentado y plantilla Jinja lista para `--jinja`, se puede conectar a un bucle de ejecucion de herramientas (buscador, base de datos, CRM) sin depender de APIs de terceros.
- Enrutamiento de intenciones en pipelines: seleccion de funcion con 94,7% en la categoria `simple`, util para despachar peticiones a microservicios.
- Extraccion de argumentos estructurados: el 32,0% en argumentos sobre `simple` indica que la generacion de parametros es el punto debil; se recomienda usarlo como seleccionador y validar o completar argumentos con logica determinista.
- Asistente de comandos y automatizacion de escritorio: ejecucion local via Ollama o llama.cpp en un portatil, sin salida a red, para generar comandos o llamadas a API internas.
- Generacion de codigo y scripts auxiliares: sustitucion de fragmentos Python y bloque de codigo, util como autocompletado de scripts o generacion de glue code en entornos sin acceso a internet.
- Evaluacion comparativa de cuantizaciones: al ofrecer Q8_0 a Q4_K_M en el mismo repo, sirve como banco de pruebas para medir degradacion de function calling al bajar la precision.
- Prototipado de agentes para investigacion: punto de partida barato (3,09B, Apache 2.0) para experimentar con plantillas de herramientas antes de pasar a modelos mayores.

## Benchmarks y rendimiento

Datos copiados de la model card del modelo base (referencia previa a cuantizacion, ejecutados el 18-12-2026 en Kaggle Tesla T4 float16).

| Benchmark | Metrica | Tamano | Scorer | Resultado |
|---|---|---|---|---|
| sakthai-bench-v2 | Seleccion de herramienta (agregado) | 500 casos, 41 herramientas held-out | multiset-selection-v2 | 88,4% |
| BFCL v3 | Seleccion de funcion | 1.240 | AST match | 93,4 |
| BFCL v3 | Generacion de argumentos | 1.240 | AST match | 70,4 |

Desglose de `sakthai-bench-v2`:

| Categoria | Seleccion | Argumentos |
|---|---|---|
| simple | 142/150 (94,7%) | 48/150 (32,0%) |
| parallel | 126/150 (84,0%) | 51/150 (34,0%) |
| irrelevance_tools | 124/150 (82,7%) | — |
| irrelevance_no_tools | 50/50 (100,0%) | — |
| held-out tools | 35/41 (85,4%) | — |

No se publican resultados de benchmarks generales (MMLU, HumanEval, GSM8K) ni mediciones post-cuantizacion en la informacion disponible.

## Requisitos de hardware

- VRAM aproximada para inferencia, segun cuantizacion y pesos en memoria: en torno a 2,2 GB para Q4_K_M, 2,5 GB para Q5_K_M, 3,0 GB para Q6_K y 3,5 GB para Q8_0, mas overhead de contexto KV cache que crece con la longitud de ventana.
- Con ventana completa de 32.768 tokens, el KV cache añade varios cientos de MB a decenas de GB segun configuracion (GQA y precision del cache); conviene limitar `n_ctx` en equipos modestos.
- GPUs recomendadas: funciona en cualquier GPU con 6 GB o mas (RTX 3060 6GB, RTX 4060 8GB, RTX 4090 24GB); para servicion de produccion con concurrencia, A10G, L4, A100 u H100.
- Cabe en GPU de consumo: si, en RTX 3060/4060/4090, Apple Silicon (M1/M2/M3 con 8 GB o mas) y en CPU sola con cuantizaciones Q4_K_M o inferiores.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (tag compatible con Plantilla ChatML), LM Studio, Jan, Open WebUI, y servidores compatibles con Transformers para la variante no cuantizada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sakthai-context-3b-merged-v2-GGUF | 3,09B | 32.768 | BFCL v3: 93,4 (seleccion) / 70,4 (argumentos) | Apache 2.0 | Hugging Face, GGUF + iQuants |
| Qwen2.5-3B-Instruct | 3B | 32.768 | No disponible en la informacion | Apache 2.0 | Hugging Face, safetensors y GGUF de terceros |
| Otros modelos de 3B orientados a agents | 3B | No disponible | No disponible | Variable | Ecosistema GGUF de terceros |

No se dispone de datos comparativos de otros modelos en la informacion proporcionada; la comparacion con Qwen2.5-3B-Instruct es por linaje directo, no por medicion conjunta.

## Limitaciones y advertencias

- Idioma: solo se declara ingles en los metadatos; su rendimiento en castellano no esta garantizado ni documentado.
- Desbalance severo en generacion de argumentos: 32,0% en `simple` y 34,0% en `parallel` en `sakthai-bench-v2`; no conviene usarlo como unico responsable de construir parametros de funciones en produccion.
- Las cifras de benchmarks corresponden al modelo base sin cuantizar, ejecutado en float16 en una Tesla T4; no hay medicion de degradacion con Q4_K_M o inferiores.
- Las evaluaciones son de 18-12-2026 y parcialmente in-house (`sakthai-bench-v2`, 500 casos, 41 herramientas held-out), con tamano de muestra limitado.
- Riesgo de alucinacion inherente a un modelo de 3B, especialmente en razonamiento multi-paso y cuando el prompt contiene muchas herramientas o herramientas muy similares.
- La etiqueta "zero-leak" del autor no cuenta con definicion tecnica documentada; no debe interpretarse como garantia de ausencia de fugas de datos.
- Licencia Apache 2.0 con implicaciones permisivas, pero al derivar de Qwen2.5-3B-Instruct conviene conservar atribucion y revisar los terminos heredados.
- Se recomienda ejecutar con los valores de muestreo por defecto (`temperature=0.7`, `top_p=0.8`, `top_k=20`) reproducidos de `generation_config.json`; otros ajustes pueden degradar la adherencia al formato `<tool_call>`.
- La cuantizacion puede alterar el comportamiento de tokens especiales (`<tool_call>`, `<|im_start|>`); el repositorio de iQuants separado no se ha evaluado aqui.

## Enlaces

- [Hugging Face: ggufvault/sakthai-context-3b-merged-v2-GGUF](https://huggingface.co/ggufvault/sakthai-context-3b-merged-v2-GGUF)
- [Modelo base: Nanthasit/sakthai-context-3b-merged-v2](https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v2)
- [Linaje upstream: Qwen/Qwen2.5-3B-Instruct](https://huggingface.co/Qwen/Qwen2.5-3B-Instruct)
- [Variante iQuants: ggufvault/sakthai-context-3b-merged-v2-i1-GGUF](https://huggingface.co/ggufvault/sakthai-context-3b-merged-v2-i1-GGUF)
- [Perfil del cuantizador: ggufvault](https://huggingface.co/ggufvault)
- [Dataset de evaluacion: sakthai-bench-v2](https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2)
- [BFCL v3 (Berkeley-Function-Calling-Leaderboard)](https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard)
- [llama.cpp](https://github.com/ggml-org/llama.cpp)
