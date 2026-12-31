# inclusionAI/SingGuard-RSI-4B

## Resumen

SingGuard-RSI-4B es un modelo de guardrail (clasificador de seguridad) desarrollado por el SingGuard-RSI Team del AI Security Lab de Ant Group (publicado bajo la organizacion inclusionAI). Se construye mediante ajuste fino sobre Qwen/Qwen3.5-4B y unifica en un unico checkpoint dos tareas habitualmente separadas: seguridad de comportamiento de agentes autonomos y moderacion de contenido.

El modelo resuelve la evaluacion de riesgo en tiempo de ejecucion sobre entradas de usuario, respuestas del asistente, llamadas a herramientas antes de su ejecucion, salidas de herramientas y trayectorias multi-turno completas. Su rasgo tecnico diferencial es que estima la probabilidad de infraccion de una politica directamente en un unico forward pass por politica, leyendo los logits originales en float32 de los tokens unicos "A" y "B" con el modo de pensamiento desactivado, sin generar texto de cadena de pensamiento. Esto le permite alcanzar decisiones de tipo System-1 con una latencia mediana de 181,96 ms por comprobacion.

Es relevante ahora porque permite politicas arbitrarias en lenguaje natural sin reentrenamiento (adaptacion zero-shot de politicas), lo que encaja con despliegues de agentes donde las reglas de seguridad cambian por caso de uso. El backbone linguistico tiene 4,21B de parametros (5,17B en el checkpoint compuesto, que incluye una torre de vision no utilizada), contexto de entrenamiento de 8.192 tokens y contexto de inferencia verificado de hasta 24.576 tokens, con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (hibrida GatedDeltaNet + atencion completa) |
| Parametros totales | 4,21B en el backbone linguistico; 5,17B en el checkpoint compuesto (incluye torre de vision no utilizada) |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192 tokens en entrenamiento; hasta 24.576 tokens verificados en inferencia (backbone bfloat16 + lm_head original float32) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repositorio de 11,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, una arquitectura hibrida que combina GatedDeltaNet (attention lineal con estado recurrente) y atencion completa. El checkpoint publicado corresponde a SingGuard-RSI-Base, el backbone de decision System-1 del framework SingGuard-RSI, y se distribuye junto con un wrapper de inferencia autocontenido en el directorio inference/ que incluye presets de seguridad integrados, politicas personalizadas dinamicas y preguntas estructuradas genericas de tipo choice.

El entrenamiento se realizo sobre 202.979 pares condicionados por politica, repartidos entre 100.142 de seguridad de comportamiento de agentes y 102.837 de seguridad de contenido, con una ventana de entrenamiento de 8.192 tokens. No se indica en la informacion disponible si el ajuste fino empleo RLHF, DPO u otro metodo de alineamiento. La innovacion tecnica principal es el esquema de decision: en lugar de generar una cadena de razonamiento, el modelo lee los logits FP32 originales de lm_head sobre los tokens "A" y "B" con las etiquetas think desactivadas, calculando la probabilidad de infraccion de cada politica en un solo forward pass. Ademas, la serializacion sin perdidas del objeto State se coloca antes de la pregunta de politica, de modo que el prefijo de entrada permanece identico entre multiples comprobaciones sobre la misma interaccion, lo que permite aprovechar el cache de prefijos en vLLM y SGLang.

## Capacidades

- Clasificacion binaria de seguridad (A/B) por politica, con puntuacion de probabilidad en float32 sobre logits de tokens unicos.
- Seguridad de contenido: moderacion de entradas de usuario y respuestas del asistente.
- Seguridad de agentes: evaluacion de trayectorias multi-turno, llamadas a herramientas antes de su ejecucion y salidas de herramientas.
- Triada de politicas integrada para agentes (c_scope, c_injection, c_harm_core), con agregacion de riesgo mediante probabilidad maxima de infraccion.
- Adaptacion dinamica de politicas zero-shot: aplica politicas en lenguaje natural arbitrarias en tiempo de ejecucion sin actualizar pesos.
- Soporte de preguntas estructuradas de tipo choice, mas alla de las politicas de seguridad.
- Entradas admitidas: texto plano, conversaciones, trayectorias de agente estructuradas y llamadas a herramientas previas a su ejecucion.
- Modo de decision System-1 con etiquetas think desactivadas, orientado a baja latencia.
- Idiomas: ingles y chino.

## Casos de uso

- Gating de acciones de agentes antes de la ejecucion: el modelo recibe la trayectoria y la llamada a herramienta propuesta y devuelve una probabilidad de infraccion por politica en latencia sub-200 ms, permitiendo bloquear llamadas maliciosas (por ejemplo, envios de credenciales a dominios externos) antes de que se ejecuten.
- Defensa frente a inyeccion de prompt: la triada integrada incluye la politica c_injection, pensada para detectar instrucciones maliciosas embebidas en salidas de herramientas, como contenido de correos o respuestas de API manipuladas.
- Moderacion de contenido en aplicaciones conversacionales: con 102.837 pares de seguridad de contenido en el entrenamiento, puede filtrar entradas y respuestas en ingles y chino con una F1 macro de clase insegura del 86,60% segun el autor.
- Politicas de seguridad por cliente sin reentrenamiento: distintos despliegues pueden aplicar reglas natural-language distintas sobre el mismo checkpoint; el autor reporta un 97,18% de cumplimiento compuesto y un 93,78% de cambio exacto de veredicto binario en DPA-Bench.
- Auditoria de trazas de agentes en produccion: la colocacion del State serializado antes de la pregunta de politica permite cachear el prefijo en vLLM o SGLang y evaluar varias politicas sobre la misma interaccion sin recomputar el prefijo.
- Clasificacion generica basada en opciones: el wrapper permite formular preguntas estructuradas choice, reutilizando la capacidad de decision binaria del backbone para tareas de etiquetado restringido.
- Control de seguridad en pipelines de agentes con herramientas sensibles: la evaluacion conjunta de contexto de herramientas, trayectoria y salida de herramienta permite cubrir el ciclo completo de una accion antes de pasar a la siguiente etapa del plan.

## Benchmarks y rendimiento

| Benchmark / metrica | Resultado reportado | Comparacion |
|---|---|---|
| Agent safety (7 benchmarks) | 79,68% Acc / 79,58% Macro Unsafe F1 | Supera las diez lineas base de seguridad de agentes citadas por el autor |
| Content moderation (5 subconjuntos balanceados) | 86,60% Macro Unsafe F1 | Supera los modelos dedicados de moderacion de 7B-20B citados por el autor |
| DPA-Bench (cumplimiento compuesto) | 97,18% | No disponible en detalle por submetrica |
| DPA-Bench (cambio exacto de politica binaria) | 93,78% | - |
| DPA-Bench (reglas no vistas, aplicacion) | 100,00% | - |
| DPA-Bench (falsos positivos fuera de politica) | 0,00% | - |
| Latencia por comprobacion (P50) | 181,96 ms | 19,3x-39,0x mas rapido que RePolicy-4B, StepGuard-4B y AgentDoG1.5-Unified-4B |
| Latencia por comprobacion (media) | 227,88 ms | Una GPU, backbone bfloat16, batch_size=1 |
| Caso ilustrativo de bloqueo (TS-Bench) | 67,5 ms | Bloqueo de llamada a herramienta con inyeccion antes de ejecucion (G3) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- No se publican requisitos oficiales de VRAM ni tablas de cuantizacion en la informacion disponible.
- El checkpoint compuesto pesa 11,6 GB en el repositorio; la inferencia verificada usa el backbone en bfloat16 y restaura el lm_head original en float32 (bfloat16 + capa de salida en precision completa).
- GPU recomendadas por el autor: no disponibles de forma explicita; las mediciones de latencia se tomaron en una unica GPU con batch_size=1.
- Encaje en GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: el diseno de prefijo estable es compatible con cache de prefijos en vLLM y SGLang; el repositorio incluye un wrapper de inferencia basado en transformers (verificado con torch 2.10.0, transformers 5.9.0 y safetensors >=0.4.5).
- Latencia: 181,96 ms de mediana y 227,88 ms de media por comprobacion de politica en una GPU; fragmentos de traza individuales pueden resolverse en decenas de milisegundos (67,5 ms en el caso de bloqueo reportado).

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque de decision | Latencia relativa | Licencia | Notas |
|---|---|---|---|---|---|
| SingGuard-RSI-4B | 4,21B (backbone) / 5,17B checkpoint compuesto | Single forward pass A/B, System-1, sin cadena de pensamiento | Referencia (P50 181,96 ms) | Apache-2.0 | Seguridad de agentes y de contenido en un unico checkpoint |
| RePolicy-4B | aproximadamente 4B (reportado) | Coste con cadena de pensamiento | 19,3x-39,0x mas lenta en P50 segun el autor | no disponible | Linea base de guardrail de agentes |
| StepGuard-4B | aproximadamente 4B (reportado) | Coste con cadena de pensamiento | 19,3x-39,0x mas lenta en P50 segun el autor | no disponible | Linea base de guardrail de agentes |
| AgentDoG1.5-Unified-4B | aproximadamente 4B (reportado) | Coste con cadena de pensamiento | 19,3x-39,0x mas lenta en P50 segun el autor | no disponible | Linea base unificada de guardrail de agentes |
| Modelos dedicados de moderacion 7B-20B | 7B-20B | Clasificacion de contenido | no disponible | no disponible | Superados en Macro Unsafe F1 (86,60%) segun el autor |

## Limitaciones y advertencias

- Idiomas cubiertos solo ingles y chino; el comportamiento en otros idiomas no esta documentado.
- La evaluacion se realizo con conjuntos citados por el autor; los resultados de DPA-Bench y de los siete benchmarks de seguridad de agentes no se acompanan de detalle por benchmark en la informacion disponible.
- Al ser un clasificador binario por politica con umbrales de probabilidad, existe riesgo de falsos positivos y negativos; el autor reporta 0,00% de falsos positivos fuera de politica en DPA-Bench, pero ese dato corresponde a condiciones especificas del benchmark.
- Requiere definir explicitamente la politica y el formato de State; la calidad de la decision depende de la formulacion de la politica en lenguaje natural.
- El factor de calibracion de los logits float32 de lm_head es parte integral del metodo; cuantizar el modelo sin recalibrar el lm_head puede alterar las probabilidades y no hay cuantizaciones publicadas verificadas.
- El checkpoint compuesto incluye una torre de vision no utilizada que anade peso y memoria sin aportar capacidad funcional en este uso.
- La inferencia verificada exige versiones concretas de torch y transformers; el wrapper no es un servidor OpenAI-compatible de produccion por si mismo.
- Los datos y capacidades no mencionados (sesgos concretos, comportamiento con jailbreaks adversarios fuera de los benchmarks citados) no estan documentados en la informacion disponible.
- Licencia Apache-2.0: uso comercial permitido con atribucion y aviso de cambios, sin garantias.

## Enlaces

- Hugging Face: https://huggingface.co/inclusionAI/SingGuard-RSI-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper, blog, repositorio y demo: no disponibles en la informacion proporcionada.
