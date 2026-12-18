# MoAusaf/Inkling-2-Distill-Qwen3.5-0.8B-v3-GGUF

## Resumen

Inkling-2-Distill-Qwen3.5-0.8B-v3-GGUF es un fine-tune experimental de Qwen/Qwen3.5-0.8B orientado a tool calling, function calling y busqueda multi-salto, publicado por el usuario MoAusaf en formato GGUF. El modelo se entrena en dos etapas: SFT con LoRA enmascarado por segmentos y RL on-policy con GRPO sobre verificadores deterministas, y se fusiona con el modelo base mediante interpolacion WiSE-FT al 50 % (0,5 * W_base + 0,5 * W_ft) para conservar la capacidad de seguimiento de instrucciones del base junto con las ganancias en uso de herramientas.

El objetivo del modelo es cubrir el nicho de agentes ligeros que ejecutan llamadas a funciones y razonamiento multi-paso en entornos con recursos muy limitados (edge AI, GPUs de consumo, incluso CPU). Con pesos cuantizados en Q4_K_M de unos 522 MB, es un candidato para orquestadores de herramientas en dispositivos. La model card advierte de que existe un checkpoint posterior (v4) que unifica el formato nativo de etiquetas tools de OpenAI y mejora la puntuacion macro de 28,73 % a 39,86 % en el 0.8B, por lo que v3 debe considerarse una version historica o de referencia.

Es relevante ahora porque demuestra un pipeline completo y reproducible de destilacion + GRPO + WiSE-FT sobre un modelo de menos de mil millones de parametros, con trayectorias de entrenamiento y logs de evaluacion publicados, y porque su evaluacion se hace en GGUF Q4_K_M con un harness de Python sobre llama-server, lo que facilita la reproduccion en entornos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-0.8B (la model card menciona proyecciones de compuerta Gated DeltaNet recurrentes congeladas durante el SFT del 0.8B) |
| Parametros totales | 0,8B (segun el identificador del modelo base Qwen/Qwen3.5-0.8B); recuento exacto no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF; la model card cita explicitamente Q4_K_M (522 MB) y el repo pesa 0,7 GB en total |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF y safetensors (tag safetensors presente en el repo) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B y se especializa mediante un pipeline de dos fases. En la fase de SFT se aplica LoRA enmascarado por segmentos (segment-delta masked SFT) con rango r=16, 1,2 epocas y lr=4e-5, congelando las proyecciones de compuerta de Gated DeltaNet recurrentes del 0.8B. En la fase de RL se ejecuta GRPO on-policy con rango r=8, 24 actualizaciones activas y lr=6e-6, usando 7 verificadores RLVR deterministas. Finalmente se fusiona con WiSE-FT a alpha=0,5 (0,5 * W_base + 0,5 * W_ft); el repositorio incluye tanto el artefacto WiSE-FT 0.5 como el LoRA completo (1.0).

Los datos de entrenamiento de la ola v4 (que la model card describe en detalle y que comparte linaje con v3) incluyen 850 trayectorias SFT y 266 escenarios GRPO con el formato nativo de etiquetas tools: trayectorias atomicas de web_search y calc adaptadas de MuSiQue (CC-BY-4.0), function calling contrastivo 1:1 y abstencion ante irrelevancia adaptados de APIGen (CC-BY-4.0) y OASST2 (Apache-2.0), replay de formato verificado de Tulu-3 (ODC-BY), aritmetica del train split de GSM8K (MIT) y trayectorias de profesor de Inkling-2-Mini (Apache-2.0). El dataset de trayectorias y logs de evaluacion por item esta publicado con 0 solapamientos held-out de 13-gramas y 8-gramas sobre 3.774 items.

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling y function calling en formato nativo de etiquetas tools, con soporte de llamadas atomicas a web_search y calc.
- Razonamiento multi-salto (multi-hop search) sobre consultas que requieren varias busquedas encadenadas.
- Abstencion ante herramientas irrelevantes (tool abstention), entrenada de forma contrastiva 1:1.
- Aritmetica basica y uso de herramienta de calculo (calc) verificada con GSM8K en modo tool test.
- Modo de razonamiento con etiquetas think y modo No-Think (la model card reporta resultados para ambos en v4).
- Seguimiento de instrucciones de formato (evaluado con IFEval).
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Orquestador de agentes en edge: el modelo cabe en 522 MB en Q4_K_M y puede ejecutar bucles de tool calling sobre endpoints locales de busqueda y calculo (`/api/search`, `/api/calc`) en dispositivos con recursos limitados, con latencia baja al residir en memoria.
- Asistente de busqueda multi-salto en aplicaciones de investigacion ligera: encadena varias consultas web_search para responder preguntas que requieren combinar dos o tres fuentes, con un Sub-Span EM de 10,4 % en Bamboogle v3 (19,2 % en v4), suficiente para tareas de recuperacion asistida con verificacion posterior.
- Enrutador de function calling en pipelines de automatizacion: el 51,94 % de AST accuracy en BFCL v3 Live Simple (60,08 % en v4) permite usarlo como primera capa de seleccion de herramienta en flujos con APIs bien definidas, dejando la ejecucion sensible a un modelo mayor.
- Filtro de abstencion en sistemas RAG: con 63,75 % de abstention accuracy en BFCL v3 Irrelevance, puede descartar llamadas a herramientas cuando la consulta no es relevante, reduciendo invocaciones innecesarias en produccion.
- Agente de calculo en asistentes financieros o educativos: el uso de la herramienta calc con verificacion RLVR lo hace adecuado para resolver operaciones aritmeticas paso a paso en entornos donde no se quiere depender de un LLM mayor.
- Prototipado rapido de agentes en portatiles sin GPU dedicada: al ser GGUF Q4_K_M de 522 MB, se puede ejecutar con llama.cpp u Ollama en CPU y validar disenos de bucle de herramientas antes de escalar a modelos mayores.
- Evaluacion reproducible de tecnicas de destilacion: el repositorio publica trayectorias, logs por item y harness de evaluacion, por lo que sirve como banco de pruebas para investigar GRPO, WiSE-FT y enmascarado por segmentos en modelos sub-1B.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en GGUF Q4_K_M con temperature=0.0. La tabla de la model card compara contra controles base No-Think con el mismo harness (N=1.514 items por ejecucion):

| Benchmark | 0.8B No-Think Base | 0.8B-v3 | 0.8B-v4 (think) |
|---|---|---|---|
| Bamboogle (N=125, Sub-Span EM) | 12,80 % | 10,40 % | 19,20 % |
| Bamboogle (N=125, Token F1) | 5,31 % | 8,60 % | 12,50 % |
| Google FRAMES (N=150, SubEM) | 9,33 % | 6,00 % | 9,33 % |
| BFCL v3 Live Simple (N=258, AST) | 35,66 % | 51,94 % | 60,08 % |
| BFCL v3 Irrelevance (N=240, abstencion) | 94,17 % | 63,75 % | 63,33 % |
| Google IFEval (N=541, Prompt Strict) | 52,68 % | 16,82 % | 39,74 % |
| OpenAI GSM8K (N=200, tool test) | 36,50 % | 23,50 % | 47,50 % |
| Media no ponderada de 6 benchmarks (N=1.514) | 40,19 % | 28,73 % | 39,86 % (dato de la nota v4) |

Los valores de v3 coinciden con el model-index del repo: Bamboogle Sub-Span EM 10,4; Google FRAMES accuracy 6,0; BFCL v3 Irrelevance abstention accuracy 63,75; BFCL v3 Live Simple AST accuracy 51,94; IFEval prompt-level strict accuracy 16,82; GSM8K exact match 23,5. La model card senala que la media macro de v4 sube de 28,73 % a 39,86 % en modo think y 38,39 % en No-Think sobre el 0.8B.

## Requisitos de hardware

- VRAM estimada: unos 522 MB para el archivo Q4_K_M citado en la model card; el repo completo ocupa 0,7 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobrada; tambien cabe en iGPU y en CPU.
- Cabe en GPU consumer: si, con margen amplio; el modelo es de 0,8B y la cuantizacion Q4_K_M lo deja por debajo de 1 GB.
- Opciones de despliegue: llama.cpp y llama-server (usados por el harness del autor), Ollama por compatibilidad GGUF, y cualquier runtime GGUF estandar. La model card no menciona vLLM ni TGI para esta variante.
- Latencia y throughput: no disponibles. La model card omite los tiempos totales porque las ejecuciones base del harness difieren entre 4 y 4,6 veces en wall time contra una cache de busqueda no fijada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Distill-Qwen3.5-0.8B-v3-GGUF | 0,8B | No disponible | Tool calling y multi-hop search, GGUF Q4_K_M | Apache-2.0 | Hugging Face (932 descargas) |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | No disponible | Modelo generalista de Qwen | Apache-2.0 (segun el fine-tune) | Hugging Face |
| Inkling-2-Distill-Qwen3.5-0.8B-v4-GGUF | 0,8B | No disponible | Version posterior con formato tools nativo y WiSE-FT 50/50 | Apache-2.0 | Hugging Face |
| Inkling-2-Distill-Qwen3.5-2B-v3/v4 | 2B | No disponible | Misma familia en tamano 2B, con mejor BFCL y GSM8K | Apache-2.0 | Hugging Face |

El propio autor posiciona v4 como sustituto de v3: la media macro pasa de 28,73 % a 39,86 % en el 0.8B con modo think. Frente al base Qwen3.5-0.8B, v3 mejora claramente en BFCL v3 Live Simple (51,94 % frente a 35,66 %) pero retrocede en IFEval (16,82 % frente a 52,68 %) y en BFCL v3 Irrelevance (63,75 % frente a 94,17 %), lo que refleja el compromiso del fine-tune especializado.

## Limitaciones y advertencias

- El propio autor recomienda v4 sobre v3: la media macro de 6 benchmarks cae de 40,19 % (base) a 28,73 % en v3, y v4 la recupera hasta 39,86 %.
- Regresion notable en seguimiento de instrucciones: IFEval prompt-level strict accuracy baja de 52,68 % en el base a 16,82 % en v3.
- Regresion fuerte en abstencion ante herramientas irrelevantes: BFCL v3 Irrelevance cae de 94,17 % a 63,75 %, lo que aumenta el riesgo de invocar herramientas cuando no procede.
- Rendimiento bajo en razonamiento multi-salto: 10,4 % Sub-Span EM en Bamboogle y 6,0 % en Google FRAMES, insuficiente para uso autonomo en busqueda multi-hop sin verificacion externa.
- Solo ingles declarado; no hay soporte multilingue documentado.
- Licencia Apache-2.0: permite uso comercial, pero los datos de entrenamiento incluyen conjuntos con licencias heterogeneas (CC-BY-4.0, ODC-BY, MIT, Apache-2.0) cuyas obligaciones de atribucion conviene revisar antes de redistribuir derivados.
- Los resultados de benchmarks son declarados por el autor y no estan verificados (verified: false en el model-index).
- El harness de evaluacion tiene problemas de reproducibilidad de tiempos (diferencias de 4 a 4,6 veces en wall time por cache de busqueda no fijada), por lo que las cifras de latencia no son comparables.
- La longitud de contexto no esta documentada en la informacion disponible, lo que impide planificar conversaciones o documentos largos sin medir empiricamente.
- El modelo esta orientado a tool calling; para generacion libre de texto o tareas generales el base Qwen3.5-0.8B es preferible.

## Enlaces

- Hugging Face (GGUF v3): https://huggingface.co/MoAusaf/Inkling-2-Distill-Qwen3.5-0.8B-v3-GGUF
- Pesos acompanantes (safetensors v3): https://huggingface.co/MoAusaf/Inkling-2-Distill-Qwen3.5-0.8B-v3
- Checkpoint posterior v4: https://huggingface.co/MoAusaf/Inkling-2-Distill-Qwen3.5-0.8B-v4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Codigo y runtime C11: https://github.com/AusafMo/exp-edge-gpu-compute
- Dataset de trayectorias y logs de evaluacion: https://huggingface.co/datasets/MoAusaf/Inkling-2-Edge-Orchestrator-MultiTurn-v2
