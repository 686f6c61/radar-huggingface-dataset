# mohananup/qwen3-4b-okf-toolcall-grpo

## Resumen

Qwen3-4B OKF tool-calling (GRPO LoRA adapter) es un adaptador LoRA sobre el modelo base Qwen/Qwen3-4B, entrenado mediante aprendizaje por refuerzo con GRPO (Group Relative Policy Optimization) para forzar el uso de herramientas antes de responder preguntas sobre un catálogo de métricas. Lo desarrolla el usuario de Hugging Face mohananup como proyecto de aprendizaje, y el propio autor lo describe explicitamente como "no un modelo de produccion". El adaptador ocupa 0,4 GB y se distribuye bajo licencia Apache 2.0.

El problema que aborda es el de la fundamentacion (grounding): en lugar de responder de memoria, el modelo aprende a invocar herramientas como `list_metrics`, `get_metric` o `okf_file_access_read` para leer el dato real antes de contestar, y a admitir cuando una metrica no existe. El entrenamiento se realizo sobre un catalogo sintetico de 27 metricas inventadas, sin datos de clientes ni trazas de produccion.

Su relevancia es acotada pero instructiva: demuestra que un ajuste GRPO corto (60 pasos, unos 55 minutos en una unica GPU L4) puede elevar la tasa de uso de herramientas del 74,2% al 96,6% y la precision completa del 45% al 73% en un conjunto de test sintetico. No obstante, el propio autor advierte que la mayor parte de la mejora proviene del uso de herramientas y no de un razonamiento mas profundo, y que el conjunto de test comparte plantillas de preguntas con el de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder-only (Qwen3-4B); adaptador r=16, alpha=32, todas las capas lineales |
| Parametros totales | No disponible (adaptador LoRA de 0,4 GB; el modelo base Qwen3-4B tiene 4 000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B, un transformer decoder-only de 4 000 millones de parametros. El ajuste es un LoRA de rango 16 y alpha 32 sobre todas las capas lineales, entrenado con `GRPOTrainer` de la libreria TRL. La recompensa es de un solo paso: 0,1 por una llamada a herramienta valida mas 0,9 multiplicado por la proporcion de hechos correctos encontrados en el primer resultado de la herramienta; las respuestas que omiten las herramientas se puntuan al 20% (recompensa fundamentada). Hiperparametros: learning rate 1e-5, beta KL 0,04, temperatura de muestreo 1,1 y 60 pasos de entrenamiento.

Los datos son completamente sinteticos: un bundle OKF falso con 27 metricas inventadas. El conjunto de entrenamiento tiene 459 preguntas generadas automaticamente a partir de 20 metricas (plantillas para 8 campos, pares, multicampo, no encontrado y aclaracion); el de test, 89 preguntas generadas a partir de 7 metricas retenidas que el modelo nunca vio, con las mismas plantillas; y el golden set, 20 preguntas escritas y verificadas a mano, solo para evaluacion. El esquema de herramientas es fijo (`tools_v1.json`) e incluye `okf_file_access_read`, `okf_file_access_read_lines`, `okf_file_access_ls`, `okf_file_access_grep`, `list_metrics`, `get_metric` y `get_metrics`.

Una innovacion destacable es la documentacion de un fallo de entrenamiento: la primera ejecucion (lr 2e-5, sin penalizacion KL) colapso, con entropia cayendo a ~0,007 y recompensas identicas por grupo, lo que anulo el gradiente. La segunda anadio penalizacion KL, menor learning rate y mayor temperatura, manteniendo la entropia cerca de 0,1 y el entrenamiento estable.

## Capacidades

- Llamada a herramientas (tool calling) con esquema JSON fijo: selecciona y ejecuta `list_metrics`, `get_metric`, `get_metrics` y las funciones de acceso a ficheros.
- Respuesta fundamentada: lee el resultado de la herramienta y responde a partir de el en lugar de hacerlo de memoria.
- Deteccion de metricas inexistentes: debe indicar que una metrica no existe cuando la busqueda no la encuentra.
- Preguntas de aclaracion y consultas multicampo sobre el catalogo.
- Generacion de texto y razonamiento heredados del modelo base Qwen3-4B.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: la model card recomienda `enable_thinking=False` en `apply_chat_template`, por lo que el flujo esperado es sin etiquetas think.
- No se documentan capacidades de vision, audio ni agentes multi-paso.

## Casos de uso

- Asistente interno de catalogo de metricas: el adaptador recibe una pregunta como "cual es la base de la metrica X" e invoca `get_metric` para recuperar el dato antes de contestar, reduciendo respuestas inventadas en un dominio donde la exactitud importa.
- Prototipo de agente de consulta de metadatos: sirve como banco de pruebas para validar un esquema de herramientas y un flujo de recuperacion antes de invertir en un modelo mayor o en datos reales.
- Generacion de respuestas con cita de fuente: al leer el fichero de la metrica y responder desde su contenido, facilita la trazabilidad de la respuesta hasta el registro concreto.
- Deteccion de metricas inexistentes en soporte: el modelo aprende a responder "no existe" en lugar de alucinar un valor, util en mesas de ayuda sobre catalogos de datos.
- Investigacion en RL para tool calling: el repositorio documenta hiperparametros, curvas y un fallo de colapso, por lo que es material de referencia para quien quiera reproducir un ajuste GRPO con TRL.
- Evaluacion de pipelines de grounding: el golden set de 20 preguntas y el checker normalizado permiten comparar variantes de adaptadores o de esquemas de herramientas con una metrica reproducible.
- Base para un futuro agente multi-paso: el autor senala el RL agentico multi-paso como siguiente etapa, por lo que este adaptador sirve como punto de partida para quien amplie la recompensa a varias llamadas.

## Benchmarks y rendimiento

Resultados publicados por el autor con decodificacion greedy, modelo base frente al adaptador GRPO (mayor es mejor):

| Medida | Base | + GRPO |
|---|---|---|
| Test set: totalmente correctas | 40/89 (45%) | 65/89 (73%) |
| Test set: recompensa fundamentada | 0,501 | 0,771 |
| Test set: uso de herramientas | 74,2% | 96,6% |
| Golden set: totalmente correctas | 7/20 (35%) | 11/20 (55%) |
| Golden set: recompensa fundamentada | 0,497 | 0,583 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 0,4 GB; el modelo base Qwen3-4B en precision completa requiere aproximadamente 8 GB en bf16/fp16, mas el adaptador.
- Entrenamiento realizado en una unica GPU NVIDIA L4 en unos 55 minutos para 60 pasos.
- En cuantizacion de 4 bits el modelo base cabe en GPUs de consumo con 6-8 GB de VRAM (por ejemplo, RTX 3060, RTX 4060); en bf16 requiere del orden de 10-12 GB, apto para RTX 4080, RTX 4090 o A100.
- Despliegue: carga mediante `transformers` + `peft` (patron documentado en la model card); compatible con vLLM y TGI si se fusiona el adaptador en el modelo base; llama.cpp y Ollama requeririan convertir el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B OKF tool-calling (este) | 4B (base) + LoRA | No disponible | Tool calling con GRPO sobre catalogo sintetico | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B (base) | 4B | No disponible en esta ficha | Modelo generalista con soporte de herramientas nativo | Apache 2.0 | Hugging Face |
| Alternativas especializadas en tool calling de 4B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparables con otros adaptadores de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Proyecto de aprendizaje: el autor lo declara explicitamente no apto para produccion.
- La mayor parte de la mejora es uso de herramientas (74% a 97%), no razonamiento mas profundo.
- El conjunto de test comparte plantillas de preguntas con el de entrenamiento, por lo que sobreestima la generalizacion; solo las metricas son nuevas.
- El golden set es de 20 preguntas; una mejora de 4 aciertos es indicativa, no estadisticamente solida.
- La recompensa solo puntua la primera llamada a herramienta; el modelo falla en preguntas que requieren leer un fichero (5 fallos del golden set) o reintentar tras una busqueda fallida (3 fallos).
- Solo probado sobre un catalogo falso; el comportamiento frente a un servicio de metadatos real es desconocido.
- Riesgo de alucinacion fuera del dominio sintetico entrenado y con esquemas de herramientas distintos de `tools_v1.json`.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; el entrenamiento se realizo sobre preguntas en ingles.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B impone sus propios terminos, que deben verificarse por separado.
- El adaptador requiere cargar el modelo base y fusionarlo o aplicarlo con PEFT; no es un modelo autonomo.

## Enlaces

- Hugging Face: https://huggingface.co/mohananup/qwen3-4b-okf-toolcall-grpo
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Libreria TRL (GRPOTrainer): https://github.com/huggingface/trl
- Libreria PEFT: https://github.com/huggingface/peft
- Paper de GRPO (DeepSeekMath): https://arxiv.org/abs/2402.03300
