# MoAusaf/Inkling-2-Distill-Qwen3.5-0.8B-v3

## Resumen
Inkling-2-Distill-Qwen3.5-0.8B-v3 es un fine-tune experimental de Qwen/Qwen3.5-0.8B orientado a tool calling, function calling y busqueda multi-salto, desarrollado por MoAusaf. El modelo se entrena en dos etapas: SFT con LoRA enmascarada por segmentos seguido de RL on-policy con GRPO sobre verificadores deterministas, y se fusiona con el modelo base mediante interpolacion 50/50 WiSE-FT (0.5 * W_base + 0.5 * W_ft) para conservar parte de las capacidades de instrucciones del modelo original.

Con 873.438.784 parametros y un repo de 1.8 GB, esta pensado para entornos edge y despliegue en GPU de consumo: el autor indica que la variante Q4_K_M en GGUF ocupa 522 MB. El modelo es de tipo image-text-to-text segun los tags del Hub (hereda la modalidad del base Qwen3.5), aunque la model card se centra en evaluacion de texto, tool use y busqueda. La licencia es Apache-2.0 y solo declara ingles como idioma soportado.

Es relevante ahora porque muestra un patron de entrenamiento reproducible para modelos sub-1B con capacidad de agente: datos sinteticos de trayectorias multi-paso, verificadores RLVR y una evaluacion contra controles iso-harness del modelo base sin thinking. El propio autor advierte que existe un checkpoint posterior (v4) que mejora la puntuacion macro de 28,73% a 39,86% en el 0.8B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5 (la model card cita proyecciones de compuerta Gated DeltaNet recurrentes congeladas durante el SFT); detalles completos no disponibles |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (522 MB segun el autor); disponibilidad de otras cuantizaciones no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo principal) y GGUF (repo companion) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-0.8B y se adapta mediante LoRA enmascarada por segmentos (segment-delta masked SFT) seguida de GRPO on-policy con verificadores RLVR deterministas. La model card de v4 (checkpoint posterior) detalla el esquema general del proyecto: datos de trayectorias multi-salto con llamadas atomicas a `web_search` y `calc` adaptadas de MuSiQue (CC-BY-4.0), function calling contrastivo 1:1 y abstencion ante irrelevancia adaptados de APIGen (CC-BY-4.0) y OASST2 (Apache-2.0), replay de formato verificado de Tulu-3 (ODC-BY), aritmetica de GSM8K train (MIT) y trayectorias de profesor de Inkling-2-Mini (Apache-2.0). Para v4 se cita rango LoRA r=16 en SFT (1,2 epocas, lr=4e-5) y r=8 en GRPO (24 actualizaciones activas, lr=6e-6); los hiperparametros exactos de v3 no se detallan en la informacion disponible.

La innovacion tecnica destacable es la fusion WiSE-FT al 50% (0.5 * W_base + 0.5 * W_ft), que busca retener la adherencia a instrucciones del base mientras se conservan las ganancias del especialista en herramientas. El repo incluye tanto el artefacto WiSE-FT 0.5 como el LoRA completo (alpha 1.0). El autor reporta 0 / 3.774 solapamientos de 13-gramas y 8-gramas en evaluacion held-out respecto al dataset de trayectorias, lo que sugiere control de contaminacion en los datos de entrenamiento. No se indica el numero total de tokens de entrenamiento ni la composicion completa del dataset para v3.

## Capacidades
- Generacion de texto conversacional en ingles.
- Tool calling y function calling con el esquema nativo de etiquetas tools de Qwen (el benchmark BFCL v3 Live Simple evalua AST de llamadas a funcion).
- Abstencion ante herramientas irrelevantes: BFCL v3 Irrelevance mide la capacidad de no invocar herramientas cuando no procede.
- Razonamiento multi-paso con busqueda: trayectorias de busqueda multi-salto (Bamboogle, Google FRAMES) con llamadas atomicas a `web_search` y `calc`.
- Aritmetica asistida por herramienta: el benchmark de GSM8K se evalua como test de la herramienta `calc`.
- Modo thinking: la model card compara variantes con etiquetas think y No-Think; el checkpoint v3 se reporta principalmente en modo No-Think.
- Capacidad multimodal: los tags del Hub incluyen image-text-to-text y pipeline text-generation, pero no se documentan capacidades de vision en la model card.
- Capacidades de agente multi-turno: el proyecto se describe como orquestador edge multi-turno con runtime C11 propio.

## Casos de uso
- Orquestacion de agentes en edge: el modelo puede ejecutar bucles de tool calling con `web_search` y `calc` en dispositivos con poca memoria, ya que la cuantizacion Q4_K_M ocupa 522 MB y cabe en GPUs integradas o de gama baja.
- Asistentes de busqueda multi-salto: para preguntas que requieren encadenar varias consultas, el modelo genera llamadas atomicas a la herramienta de busqueda y sintetiza la respuesta final; su rendimiento en Bamboogle (10,4% SubEM en v3) es modesto, por lo que es adecuado para prototipos y no para produccion exigente.
- Enrutado de llamadas a API con abstencion: el 63,75% de precision de abstencion en BFCL v3 Irrelevance lo hace util como filtro previo que decide si invocar una herramienta o responder directamente, reduciendo llamadas erroneas en pipelines de automatizacion.
- Automatizacion de calculo verificable: con la herramienta `calc` integrada, puede resolver problemas aritmeticos de varios pasos en flujos donde la exactitud importa mas que la velocidad, como validacion de facturas o calculos de inventario.
- Prototipado de agentes con runtime propio: el repositorio expone un runtime C11 (exp-edge-gpu-compute) con endpoints `/api/search` y `/api/calc`, lo que permite desplegar el modelo en entornos sin Python para pruebas de concepto de agentes.
- Evaluacion de tecnicas de destilacion y RL: investigadores pueden reproducir el pipeline SFT enmascarado + GRPO + WiSE-FT sobre un base de 0.8B usando los logs de trayectorias y evaluacion publicados en el dataset companion.
- Generacion de codigo basica: aunque no es su foco, el modelo hereda capacidades de generacion de codigo del base Qwen3.5; no hay benchmarks de codigo publicados para confirmar el nivel.

## Benchmarks y rendimiento
Los resultados declarados por el autor (no verificados, `verified: false`) en el model-index y en la tabla de la model card son los siguientes. La evaluacion se hizo en GGUF Q4_K_M con temperature 0.0 y un harness Python que reimplementa el bucle nativo de etiquetas tools sobre llama-server, con N=1.514 items por ejecucion. La columna v3 corresponde al checkpoint WiSE-FT 0.5 en modo No-Think.

| Benchmark | 0.8B No-Think Base | 0.8B-v3 | 0.8B-v4 (think) |
|---|---|---|---|
| Bamboogle (N=125, SubEM) | 12,80% | 10,40% | 19,20% |
| Bamboogle (N=125, Token F1) | 5,31% | 8,60% | 12,50% |
| Google FRAMES (N=150, SubEM) | 9,33% | 6,00% | 9,33% |
| BFCL v3 Live Simple (N=258, AST) | 35,66% | 51,94% | 60,08% |
| BFCL v3 Irrelevance (N=240, abstencion) | 94,17% | 63,75% | 63,33% |
| Google IFEval (N=541, Prompt Strict) | 52,68% | 16,82% | 39,74% |
| OpenAI GSM8K (N=200, test de `calc`) | 36,50% | 23,50% | 47,50% |
| Media no ponderada de 6 benchmarks | 40,19% | 28,73% | 39,86% |

Lectura de los datos: v3 mejora claramente al base en BFCL v3 Live Simple (51,94% frente a 35,66%) y en Token F1 de Bamboogle (8,60% frente a 5,31%), pero cae en IFEval (16,82% frente a 52,68%), en abstencion BFCL (63,75% frente a 94,17%) y en GSM8K (23,50% frente a 36,50%). La media no ponderada de v3 (28,73%) queda por debajo del base (40,19%), lo que el propio autor reconoce al anunciar que v4 sube esa media a 39,86% con thinking. No hay datos publicados de MMLU, HumanEval ni otros benchmarks fuera de los citados.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 0,5-0,6 GB en Q4_K_M (522 MB de pesos mas overhead de contexto y KV cache); en FP16 el modelo completo ronda 1,75 GB de pesos mas overhead.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para Q4_K_M; el autor lo orienta a edge AI y a runtime C11 sobre GPUs de consumo. Para FP16 se recomienda al menos 4 GB.
- Cabe en GPU de consumo: si, en tarjetas como GTX 1650, RTX 3050, RTX 4060 o iGPU con memoria unificada suficiente, siempre en cuantizacion GGUF.
- Opciones de despliegue: llama.cpp / llama-server (usado en el harness del autor), Ollama (via GGUF), vLLM y TGI para safetensors (compatibilidad no confirmada en la model card), y el runtime C11 propio del repositorio exp-edge-gpu-compute con endpoints `/api/search` y `/api/calc`.
- Latencia y throughput: no disponibles. El autor omite los tiempos de ejecucion porque las ejecuciones baseline difieren entre 4 y 4,6 veces en tiempo de pared frente a una cache de busqueda no fijada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Foco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Distill-Qwen3.5-0.8B-v3 | 873 M | no disponible | Tool calling, busqueda multi-salto | Apache-2.0 | HF (safetensors + GGUF) |
| Qwen/Qwen3.5-0.8B (base) | 0.8B | no disponible | Modelo generalista | Apache-2.0 (segun el fine-tune) | HF |
| Inkling-2-Distill-Qwen3.5-0.8B-v4 | 873 M | no disponible | Igual que v3, con esquema nativo tools y WiSE-FT | Apache-2.0 | HF |
| Inkling-2-Mini (profesor citado) | no disponible | no disponible | Generacion de trayectorias de profesor | Apache-2.0 | HF |

La comparativa mas directa es con su propio base: v3 gana en function calling (BFCL Live Simple +16,3 puntos) pero pierde en adherencia a instrucciones (IFEval -35,9 puntos) y en abstencion. Frente a v4, el autor reporta que v4 sube la media macro del 0.8B de 28,73% a 39,86% con thinking y 38,39% sin thinking, por lo que v3 queda como checkpoint intermedio.

## Limitaciones y advertencias
- El propio autor marca v3 como experimental y recomienda v4; la media macro de v3 (28,73%) es inferior a la del modelo base (40,19%) en el mismo harness.
- Caida severa en adherencia a instrucciones: IFEval Prompt Strict baja de 52,68% (base) a 16,82% (v3). No es adecuado para tareas que dependan de seguir formatos estrictos sin herramientas.
- Abstencion degradada: BFCL v3 Irrelevance cae de 94,17% a 63,75%, por lo que puede invocar herramientas cuando no deberia.
- Solo ingles declarado; no hay evaluacion multilingue.
- Riesgo de alucinacion en busqueda multi-salto: SubEM de 10,40% en Bamboogle y 6,00% en FRAMES indican que la sintesis final tras las llamadas a herramientas es poco fiable.
- Los benchmarks son declarados por el autor y no estan verificados (`verified: false`); el harness es una reimplementacion Python del bucle de herramientas, no el evaluador oficial.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- La licencia Apache-2.0 permite uso comercial, pero la model card no ofrece garantias de calidad para produccion; el autor no publica latencias ni throughput fiables.
- El tag image-text-to-text sugiere herencia multimodal del base, pero no hay documentacion ni evaluacion de vision en la model card; no asumir capacidades de imagen.
- Longitud de contexto no disponible: no se puede planificar despliegue con ventanas largas sin consultar la configuracion del base Qwen3.5-0.8B.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/MoAusaf/Inkling-2-Distill-Qwen3.5-0.8B-v3
- Checkpoint posterior v4: https://huggingface.co/MoAusaf/Inkling-2-Distill-Qwen3.5-0.8B-v4
- Pesos GGUF companion: https://huggingface.co/MoAusaf/Inkling-2-Distill-Qwen3.5-0.8B-v3-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Codigo y runtime C11: https://github.com/AusafMo/exp-edge-gpu-compute
- Dataset de trayectorias y logs de evaluacion: https://huggingface.co/datasets/MoAusaf/Inkling-2-Edge-Orchestrator-MultiTurn-v2
