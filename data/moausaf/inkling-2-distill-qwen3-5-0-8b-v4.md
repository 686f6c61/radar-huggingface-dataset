# MoAusaf/Inkling-2-Distill-Qwen3.5-0.8B-v4

## Resumen

Inkling-2-Distill-Qwen3.5-0.8B-v4 es un ajuste fino experimental del modelo Qwen/Qwen3.5-0.8B, desarrollado por MoAusaf, orientado a tool calling, function calling y busqueda multi-salto (multi-hop search) en entornos de computacion en el borde (edge AI). El modelo parte de la arquitectura Qwen3.5 de 0,8B parametros y se entrena mediante una combinacion de SFT con LoRA enmascarado por segmentos, RL con GRPO on-policy y una fusion WiSE-FT al 50/50 entre los pesos base y los ajustados.

Su relevancia radica en que demuestra que un modelo de menos de mil millones de parametros, cuantizado a Q4_K_M y con solo 522 MB de peso, puede mejorar de forma sustancial la precision en llamadas a funciones (BFCL v3 Live Simple) y en aritmetica asistida por herramienta (GSM8K) respecto a su modelo base sin pensar, a costa de sacrificar parte del seguimiento de instrucciones general (IFEval) y de la abstencion en llamadas irrelevantes. Es un caso de estudio util para quien necesite orquestadores de herramientas de baja latencia y bajo consumo en dispositivos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 con proyecciones de compuerta Gated DeltaNet recurrentes (congeladas durante el SFT) |
| Parametros totales | 0,8B (modelo base Qwen/Qwen3.5-0.8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF, 522 MB); repositorio de pesos en safetensors (1,8 GB) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-0.8B, un transformer con capas de atencion y proyecciones de compuerta Gated DeltaNet recurrentes. Durante el ajuste fino se congelaron las proyecciones de compuerta de esta parte recurrente, de modo que el entrenamiento se concentra en las capas de atencion y en los adaptadores LoRA. El pipeline de entrenamiento consta de dos etapas: primero un SFT con LoRA enmascarado por delta de segmento (rango 16, 1,2 epocas, learning rate 4e-5) sobre 850 trayectorias de tool calling y multi-hop, y despues un RL con GRPO on-policy (rango 8, 24 actualizaciones activas, learning rate 6e-6) verificado por siete comprobadores deterministas de RLVR. Los pesos finales se obtienen con una fusion WiSE-FT al 50/50 (0,5 * W_base + 0,5 * W_ft); el repositorio incluye tambien el artefacto LoRA completo (alpha 1,0).

Los datos de entrenamiento incluyen trayectorias atomicas de web_search y calc adaptadas de MuSiQue (CC-BY-4.0), function calling contrastivo 1:1 y abstencion en llamadas irrelevantes adaptadas de APIGen (CC-BY-4.0) y OASST2 (Apache-2.0), replay de formato verificado de Tulu-3 (ODC-BY), aritmetica del split de entrenamiento de GSM8K (MIT) y trayectorias de profesor generadas por Inkling-2-Mini (Apache-2.0). El conjunto de evaluacion tiene 1.514 elementos por ejecucion y no presenta solapamiento de n-gramas de 13 y 8 con el entrenamiento (0/3.774).

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling y function calling con formato nativo de etiquetas tools.
- Orquestacion de agentes multi-paso con busqueda web (web_search) y calculadora (calc).
- Razonamiento multi-hop con recuperacion iterativa de informacion.
- Modo de pensamiento (etiquetas think) y modo sin pensamiento (No-Think), con resultados distintos en cada modo.
- Aritmetica asistida por herramienta (pruebas sobre GSM8K con la herramienta calc).
- Abstencion ante llamadas a herramientas irrelevantes (BFCL v3 Irrelevance).
- Capacidad de vision declarada por el pipeline image-text-to-text de la ficha de Hugging Face, aunque no se detallan tareas concretas.

## Casos de uso

- Orquestacion de agentes en el borde: el modelo puede ejecutar bucles de busqueda web y calculadora en un dispositivo con 522 MB de pesos Q4_K_M, lo que permite desplegar asistentes de investigacion en Raspberry Pi o moviles sin GPU dedicada.
- Automatizacion de llamadas a funciones en APIs internas: su BFCL v3 Live Simple de 60,08% (frente al 35,66% del base) lo hace adecuado para clasificar y emitir llamadas a funciones en pipelines de atencion al cliente con pocos recursos.
- Asistentes de calculo en hojas de calculo o herramientas de analisis: el modo con herramienta calc eleva GSM8K al 47,5% (frente al 36,5% del base), util para generar expresiones aritmeticas verificables en lugar de calcular de memoria.
- Busqueda multi-hop en documentacion tecnica: Bamboogle SubEM de 19,2% (frente al 12,8% del base) permite construir agentes que encadenen consultas a un indice interno y sinteticen respuestas con citas.
- Clasificacion de intencion y abstencion en sistemas de ticketing: el BFCL v3 Irrelevance de 63,33% sirve para decidir cuando no invocar una herramienta, aunque el base obtiene 94,17% y conviene evaluar el impacto antes de sustituirlo.
- Prototipado rapido de agentes en portatiles sin GPU: al caber en CPU con llama.cpp u Ollama, permite iterar sobre prompts de tool calling y validar formatos antes de escalar a modelos mayores.
- Despliegue en entornos con restricciones de memoria: la licencia Apache 2.0 y el tamano reducido facilitan su inclusion en productos comerciales de bajo coste.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`). Evaluacion en GGUF Q4_K_M con temperatura 0,0, harness `bench_industry.py` con `llama-server` y el daemon C de busqueda y calculo. N = 1.514 elementos por ejecucion.

| Benchmark | 0.8B Base No-Think | 0.8B-v3 | 0.8B-v4 (think) |
|---|---|---|---|
| Bamboogle (N=125, SubEM) | 12,80% | 10,40% | 19,20% |
| Bamboogle (N=125, Token F1) | 5,31% | 8,60% | 12,50% |
| Google FRAMES (N=150, SubEM) | 9,33% | 6,00% | 9,33% |
| BFCL v3 Live Simple (N=258, AST) | 35,66% | 51,94% | 60,08% |
| BFCL v3 Irrelevance (N=240, abstencion) | 94,17% | 63,75% | 63,33% |
| Google IFEval (N=541, prompt strict) | 52,68% | 16,82% | 39,74% |
| OpenAI GSM8K (N=200, con calc) | 36,50% | 23,50% | 47,50% |
| Media no ponderada de 6 benchmarks | 40,19% | 28,73% | 39,86% |

El autor senala que v4 mejora al base en 3 de 6 benchmarks y empata en 1: BFCL Live Simple sube +24,42 puntos, GSM8K +11,00 puntos y Bamboogle +6,40 puntos, mientras que IFEval cae de 52,68% a 39,74% y la abstencion de BFCL Irrelevance baja de 94,17% a 63,33%.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6-0,8 GB en Q4_K_M (peso de 522 MB mas cache KV y overhead del runtime).
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4060); tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna y en iGPU con memoria compartida.
- Opciones de despliegue: llama.cpp, llama-server, Ollama, vLLM (con pesos safetensors), transformers, TGI.
- Latencia y throughput estimados: no disponible; el autor omite los tiempos porque las ejecuciones base y ajustada difieren en un factor de 4-4,6x por una cache de busqueda no fijada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BFCL Live Simple | IFEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Inkling-2-Distill-Qwen3.5-0.8B-v4 | 0,8B | no disponible | 60,08% | 39,74% | Apache 2.0 | HF (safetensors + GGUF) |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible | 35,66% (No-Think) | 52,68% (No-Think) | Apache 2.0 | HF |
| Inkling-2-Distill-Qwen3.5-2B-v4 | 2B | no disponible | 69,38% (think) / 55,43% (No-Think) | 55,08% / 58,78% | Apache 2.0 | HF (mismo autor) |
| Inkling-2-Distill-Qwen3.5-0.8B-v3 | 0,8B | no disponible | 51,94% | 16,82% | Apache 2.0 | HF (version anterior) |

La comparativa se limita a la familia Qwen3.5 y a las versiones del mismo autor, porque no se dispone de datos de benchmarks de otros modelos de 0,8B en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; no hay datos de rendimiento en castellano ni en otros idiomas.
- Riesgo de alucinacion en busquedas multi-hop: Bamboogle SubEM de 19,2% indica que la mayoria de las respuestas multi-salto no coinciden exactamente con la referencia.
- Regresion significativa en seguimiento de instrucciones: IFEval cae 12,94 puntos respecto al base (52,68% -> 39,74%).
- Regresion severa en abstencion: BFCL v3 Irrelevance baja de 94,17% a 63,33%, por lo que el modelo tiende a invocar herramientas cuando no deberia.
- La media no ponderada de 6 benchmarks (39,86%) es inferior a la del base No-Think (40,19%): las mejoras en tool calling y GSM8K se compensan con las perdidas en IFEval e Irrelevance.
- Los benchmarks son declarados por el autor y no estan verificados (`verified: false`); el propio autor advierte de inconsistencias de tiempos entre ejecuciones.
- El checkpoint recomendado por el autor es el WiSE-FT 0.5; el LoRA completo (alpha 1,0) tambien esta en el repositorio pero no se reportan sus metricas en la ficha.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento (CC-BY-4.0, ODC-BY, MIT) por si imponen atribucion.
- Modelo experimental con 136 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MoAusaf/Inkling-2-Distill-Qwen3.5-0.8B-v4
- Pesos GGUF: https://huggingface.co/MoAusaf/Inkling-2-Distill-Qwen3.5-0.8B-v4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Codigo y runtime C11: https://github.com/AusafMo/exp-edge-gpu-compute
- Dataset de trayectorias y logs de evaluacion: https://huggingface.co/datasets/MoAusaf/Inkling-2-Edge-Orchestrator-MultiTurn-v2
