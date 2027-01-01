# johnrobinsn/CogCore-Qwen3.5-4B-GGUF

## Resumen

CogCore-Qwen3.5-4B-GGUF es la distribucion en formato GGUF del modelo CogCore-Qwen3.5-4B (v0.1), un ajuste fino de Qwen/Qwen3.5-4B orientado a razonamiento cognitivo y uso de herramientas, publicado por johnrobinsn. El modelo esta pensado para ejecutarse en llama.cpp, Ollama y LM Studio sobre Apple Silicon (Metal), NVIDIA (CUDA), AMD (ROCm/Vulkan) y CPU, lo que permite desplegar un modelo de 4.205 millones de parametros en hardware de consumo.

La propuesta diferencial es la verificacion empirica de las cuantizaciones: solo se publican aquellos ficheros GGUF que mantienen la fidelidad de razonamiento y tool-use sobre CognitiveBench v0.3.0-rfc (168 tareas deterministas de funcion ejecutiva x 2 semillas = 336 evaluaciones por modo). El autor reporta que Q8_0 iguala o supera ligeramente al BF16 de referencia (100,3 % en modo Thinking, 100,6 % en modo Direct), mientras que Q4_K_M conserva el 94,2 % y el 95,0 % respectivamente con un fichero de 2,54 GiB.

El modelo deriva de Qwen3.5-4B, hereda la licencia Apache-2.0 y esta etiquetado solo en ingles (en). El repositorio incluye ademas un proyector multimodal opcional (mmproj en BF16, 644 MiB) que aporta entrada de imagen mediante el codificador visual original de Qwen/Qwen3.5-4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.5-4B (no se detalla en la informacion disponible) |
| Parametros totales | 4.205.751.296 (metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de llama-server del autor) |
| Tipos de cuantizacion | Q8_0 (4,16 GiB, 8,51 BPW), Q4_K_M (2,54 GiB, 5,19 BPW); proyector multimodal BF16 (644 MiB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el repositorio base ofrece BF16 y FP8 |
| Modelo base | johnrobinsn/CogCore-Qwen3.5-4B (cuantizacion de Qwen/Qwen3.5-4B) |
| Tamano del repositorio | 7,9 GB |
| Modos de inferencia | Thinking (etiquetas think) y Direct (enable_thinking=false) |

## Arquitectura y entrenamiento

El autor describe el modelo como un ajuste fino de Qwen3.5-4B entrenado con RLVR (reinforcement learning con recompensas verificables) y orientado a "cognitive-core", razonamiento y uso de herramientas. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO adicionales; esos datos figuran como no disponibles en la informacion proporcionada.

La innovacion mas destacable de esta distribucion es la validacion de cuantizaciones. El autor evalua de forma determinista (temperature=0.0, max_tokens=8192 en Thinking y 4096 en Direct, sin errores en tiempo de ejecucion) y controla el efecto de la cuantizacion comparando contra un BF16 ejecutado en el mismo motor (llama.cpp), donde Q8_0 obtiene 58,13 frente a 54,34 del BF16 en llama.cpp en modo Thinking, y Q4_K_M anade solo aproximadamente un 3,5 % de sobrecarga de bucles respecto a ese BF16. El modelo soporta dos modos de generacion: modo Thinking con etiquetas think y modo Direct sin razonamiento explicito, con parametros de decodificacion recomendados distintos para cada uno.

## Capacidades

- Generacion de texto en ingles con modo Thinking (cadena de razonamiento con etiquetas think) y modo Direct desactivable mediante `chat_template_kwargs={"enable_thinking": False}`.
- Razonamiento de multiples pasos y tareas de "funcion ejecutiva" evaluadas en CognitiveBench v0.3.0-rfc (168 tareas, 2 semillas).
- Uso de herramientas: la metrica Tool Eff alcanza 58,7 % en Q8_0 (Thinking) y 52,1 % en Q8_0 (Direct), frente a 58,2 % y 51,6 % del BF16.
- Capacidad conversacional (tag `conversational`) y compatible con endpoints.
- Entrada de imagen opcional mediante el proyector multimodal `mmproj-CogCore-Qwen3.5-4B-BF16.gguf` (codificador visual original de Qwen/Qwen3.5-4B).
- Compatibilidad nativa con el formato GGUF para llama.cpp, Ollama y LM Studio, incluido `--jinja` y `--reasoning-format deepseek` en llama-server.
- Control de bucles e integridad medido de forma explicita: 17,3 % de fallos de integridad/bucles en Q8_0 Thinking y 10,4 % en Q8_0 Direct.
- No se documentan capacidades de audio ni de vision mas alla del proyector indicado.

## Casos de uso

- Agentes locales con tool calling en estaciones de trabajo: el modelo expone una tasa de exito en uso de herramientas del 58,7 % (Q8_0, modo Thinking) y puede servirse con llama-server y `--jinja`, lo que facilita integrarlo en pipelines de agentes en local sin depender de la nube.
- Asistentes de razonamiento desplegados en portatiles Apple Silicon: con 4,16 GiB (Q8_0) o 2,54 GiB (Q4_K_M) cabe en memoria unificada de un Mac, y el autor valida explicitamente el backend Metal.
- Automatizacion de tareas de "funcion ejecutiva" sobre datos internos: CognitiveBench mide tareas deterministas con multiples semillas, un perfil adecuado para evaluar el modelo antes de incorporarlo a flujos de validacion de decisiones.
- Inferencia en CPU o GPU AMD sin CUDA: el soporte de ROCm/Vulkan y CPU en llama.cpp permite ejecutar el modelo en entornos donde las alternativas de alto nivel no estan disponibles.
- Prototipado multimodal ligero: anadiendo el mmproj BF16 (644 MiB) se habilita entrada de imagen, util para clasificacion o descripcion de capturas en aplicaciones de escritorio.
- Investigacion sobre cuantizacion y fidelidad: el repositorio publica comparativas Q8_0 frente a Q4_K_M frente a BF16 con metricas de retencion, bucles y tokens por caso, lo que sirve como referencia metodologica para estudiar el impacto de la cuantizacion en razonamiento.
- Despliegue en edge con restricciones de almacenamiento: Q4_K_M reduce el tamano a 2,54 GiB (3,2x menor que BF16) manteniendo el 94,2 % de retencion en Thinking, adecuado para dispositivos con disco limitado.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre CognitiveBench v0.3.0-rfc (media de 2 semillas, temperature=0.0, max_tokens 8192 Thinking / 4096 Direct, 0 errores en tiempo de ejecucion). No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

### Modo Thinking

| Variante | Tamano | Motor | Overall | Retencion vs BF16 | Non-Loop Acc | Integrity / Loop Fails | Tool Eff | Tok / Case |
|---|---|---|---|---|---|---|---|---|
| BF16 (baseline) | 8,02 GiB | vLLM | 57,99 | 100,0 % | 66,4 % | 13,7 % | 58,2 % | 3.684 |
| Q8_0 | 4,16 GiB | llama.cpp | 58,13 | 100,3 % | 69,9 % | 17,3 % | 58,7 % | 3.755 |
| Q4_K_M | 2,54 GiB | llama.cpp | 54,62 | 94,2 % | 67,9 % | 21,4 % | 54,0 % | 4.001 |
| Qwen/Qwen3.5-4B BF16 (referencia stock) | 8,02 GiB | vLLM | 42,73 | — | 56,2 % | 28,9 % | 47,9 % | 6.007 |

### Modo Direct (enable_thinking=false)

| Variante | Tamano | Motor | Overall | Retencion vs BF16 | Non-Loop Acc | Integrity / Loop Fails | Tool Eff | Tok / Case |
|---|---|---|---|---|---|---|---|---|
| BF16 (baseline) | 8,02 GiB | vLLM | 45,75 | 100,0 % | 51,3 % | 12,2 % | 51,6 % | 1.210 |
| Q8_0 | 4,16 GiB | llama.cpp | 46,00 | 100,6 % | 51,0 % | 10,4 % | 52,1 % | 1.235 |
| Q4_K_M | 2,54 GiB | llama.cpp | 43,47 | 95,0 % | 49,0 % | 11,9 % | 48,9 % | 1.309 |

Control adicional del autor en el mismo motor (llama.cpp BF16, semilla s202601): 54,34 en Thinking (17,9 % de fallos de integridad/bucles) y 45,20 en Direct (13,7 %). Segun esta comparacion, Q8_0 no sufre perdida por cuantizacion y Q4_K_M anade aproximadamente un 3,5 % de sobrecarga de bucles respecto al BF16 en llama.cpp, superando al Qwen3.5-4B BF16 stock (42,73 Thinking) en +11,9 puntos con un fichero de 2,54 GiB.

## Requisitos de hardware

- VRAM estimada: 4,16 GiB para Q8_0 y 2,54 GiB para Q4_K_M en pesos, mas cache KV segun contexto; el ejemplo del autor usa `--ctx-size 32768` con `-ngl 99`. El BF16 de referencia ocupa 8,02 GiB y el proyector multimodal 644 MiB.
- GPU recomendadas: no se especifican modelos concretos en la model card. El autor indica soporte para Apple Silicon (Metal), NVIDIA (CUDA) y AMD (ROCm/Vulkan), ademas de CPU.
- Cabe en GPU de consumo: si, tanto Q8_0 (4,16 GiB) como Q4_K_M (2,54 GiB) son compatibles con GPU consumer con 6-8 GB de VRAM o mas; tambien en Mac con memoria unificada. No se aportan nombres de modelo concretos.
- Opciones de despliegue: llama.cpp (llama-server con `--jinja`, `--flash-attn on`, `--reasoning-format deepseek`, y `--mmproj` para vision), Ollama y LM Studio. Para el modelo base tambien hay vLLM (BF16) y FP8 para vLLM/SGLang.
- Latencia y throughput: no disponibles de forma explicita. Como proxy, el autor reporta 3.755 tokens por caso (Q8_0 Thinking), 4.001 (Q4_K_M Thinking), 1.235 (Q8_0 Direct) y 1.309 (Q4_K_M Direct) frente a 3.684 / 1.210 del BF16.
- Decodificacion recomendada: Thinking con temperature=0,6, top_p=0,95, top_k=20 (o temperature=1,0, top_p=0,95, top_k=20, presence_penalty=1,5 para suprimir bucles en Q4_K_M); Direct con temperature=0,0 (o 0,7 y top_p=0,8 para prosa abierta).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (CognitiveBench Thinking) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CogCore-Qwen3.5-4B-GGUF (Q8_0) | 4,2 B | 32.768 tokens (ejemplo del autor) | 58,13 (retencion 100,3 % vs BF16) | Apache-2.0 | GGUF en Hugging Face |
| CogCore-Qwen3.5-4B-GGUF (Q4_K_M) | 4,2 B | 32.768 tokens (ejemplo del autor) | 54,62 (retencion 94,2 %) | Apache-2.0 | GGUF en Hugging Face |
| CogCore-Qwen3.5-4B (BF16) | 4,2 B | No disponible | 57,99 | Apache-2.0 | Safetensors/BF16 en Hugging Face; FP8 para vLLM |
| Qwen/Qwen3.5-4B (BF16 stock) | 4,2 B | No disponible | 42,73 | Apache-2.0 (heredada) | Hugging Face |

No se dispone de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo esta etiquetado para ingles (en); el rendimiento en castellano u otros idiomas no se ha validado en la informacion disponible.
- Riesgo de bucles y fallos de integridad medido en la propia evaluacion: 17,3 % en Q8_0 Thinking, 21,4 % en Q4_K_M Thinking y 10,4 % en Q8_0 Direct. El Q4_K_M presenta una tasa de bucles mayor, por lo que el autor recomienda `presence_penalty=1.5` y temperature=1,0 en modo Thinking para mitigarla.
- Tasa de exito en uso de herramientas por debajo del 60 % (58,7 % en Q8_0 Thinking), insuficiente para flujos agenticos sin validacion o reintentos.
- La evaluacion esta basada en un unico banco (CognitiveBench v0.3.0-rfc) publicado por el propio autor; no hay resultados independientes en MMLU, HumanEval u otros benchmarks en la informacion disponible.
- El proyecto esta en version v0.1, con 975 descargas y 0 "likes" en el momento de la consulta, por lo que la madurez en produccion es baja.
- La licencia Apache-2.0 permite uso comercial, pero el modelo hereda condiciones de Qwen/Qwen3.5-4B, que deben revisarse antes de un despliegue en produccion.
- El proyector multimodal se corresponde con el codificador de Qwen/Qwen3.5-4B original y no se ha reentrenado; no se documenta su calidad tras el ajuste cognitivo.
- No se detallan sesgos conocidos, composicion del dataset de entrenamiento ni numero de tokens empleados, lo que limita una evaluacion completa del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/johnrobinsn/CogCore-Qwen3.5-4B-GGUF
- Modelo base BF16: https://huggingface.co/johnrobinsn/CogCore-Qwen3.5-4B
- Variante FP8 (vLLM/SGLang): https://huggingface.co/johnrobinsn/CogCore-Qwen3.5-4B-FP8
- CognitiveBench v0.3.0-rfc: https://johnrobinsn.github.io/cognitive-bench/
- Blog del autor: https://www.storminthecastle.com/posts/cogcore-qwen/
