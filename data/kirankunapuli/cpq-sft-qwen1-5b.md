# kirankunapuli/cpq-sft-qwen1.5b

## Resumen

`kirankunapuli/cpq-sft-qwen1.5b` es un adaptador LoRA (entrenado con QLoRA) sobre el modelo base Qwen2.5-1.5B-Instruct, publicado por el usuario kirankunapuli en Hugging Face. No es un modelo completo, sino un ajuste fino supervisado (SFT) orientado a una tarea muy concreta: convertir peticiones en lenguaje natural en secuencias de llamadas a herramientas (tool calls) dentro de un dominio de CPQ (Configure, Price, Quote) y facturación sobre un CRM.

El problema que aborda es específico y bien delimitado. El modelo base Qwen2.5-1.5B-Instruct no falla al emitir JSON ni se niega a responder, pero en 62 de 110 tareas de evaluación inventa identificadores (por ejemplo, un `opportunity id`) en lugar de consultarlos mediante una herramienta de búsqueda. El adaptador corrige ese comportamiento: pasa de 0/110 aciertos en el modelo base a 100/110 con el adaptador en la evaluación de tareas retenidas, eliminando además los 39 fallos de parseo y los 62 identificadores inventados.

Se entrenó sobre 872 trazas verificadas del dataset `kirankunapuli/cpq-tooluse-verified`, cada una validada replicando las llamadas contra un sandbox y comprobando que el estado final coincidía con el declarado. La relevancia actual reside en que demuestra un patrón de post-entrenamiento reproducible (SFT con verificación programática) para agentes de tool calling en dominios de negocio, con un modelo de 1.500 millones de parámetros que cabe en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA/QLoRA (PEFT) |
| Parametros totales | 1.500 millones (modelo base Qwen2.5-1.5B-Instruct); el adaptador LoRA añade un subconjunto no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | QLoRA 4-bit (bitsandbytes) para entrenamiento e inferencia; version fusionada en bf16 mencionada en la model card |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); libreria `peft` |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parámetros. El ajuste se realizó con QLoRA de rango 16 durante 3 épocas sobre 872 trazas verificadas del dataset `kirankunapuli/cpq-tooluse-verified`. La pérdida se aplica únicamente sobre los tokens de respuesta, y cada traza fue aceptada solo tras replicar sus llamadas en un sandbox y comprobar que el estado final del sistema coincidía exactamente con el declarado por la tarea.

La model card documenta también dos etapas posteriores de alineamiento que no mejoraron el resultado: DPO sobre 2.180 pares (bajó de 102/110 a 68/110 con lr 5e-5, y volvió a 102/110 con lr 5e-6) y GRPO sobre 200 prompts con 8 generaciones por prompt (sin cambio, 102/110, porque el 88,75% de los grupos fueron unánimes). El autor señala que el verificador del sandbox constituye ya una recompensa programática (RLVR) que haría viable un ciclo de RL. La innovación técnica destacable es el uso de verificación programática por replay como filtro de datos de SFT, no la arquitectura en sí.

## Capacidades

- Generación de secuencias de tool calls (function calling) a partir de peticiones en lenguaje natural en el dominio CPQ y facturación.
- Grounding de identificadores: consulta identificadores mediante herramientas de búsqueda en lugar de inventarlos.
- Razonamiento multi-paso con dependencias entre llamadas: por ejemplo, crear cotización, añadir línea, solicitar aprobación y activar.
- Cumplimiento de políticas de negocio codificadas en el prompt de sistema (por ejemplo, solicitar aprobación cuando el descuento de línea supera el 20%).
- Emisión de JSON válido y parseable en el 100% de las tareas de evaluación (0 fallos de parseo frente a 39 del modelo base).
- Dominio limitado a 16 esquemas de herramientas definidos en el prompt de sistema; sin capacidades de visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso

- Automatización de cotizaciones en CRM: el adaptador traduce una petición como "crea y activa una cotización para el cliente X con el precio Y y descuento Z" en la secuencia de llamadas necesaria, consultando los identificadores reales en lugar de inventarlos.
- Flujos con aprobaciones y políticas: en escenarios donde un descuento supera un umbral, el modelo inserta la llamada de solicitud de aprobación antes de la activación, respetando la política codificada en el prompt de sistema.
- Asistentes internos para equipos comerciales: integrado en una interfaz conversacional, permite a un comercial describir la operación en lenguaje natural y obtener las acciones ejecutadas sobre el CRM.
- Generación de trazas para pipelines de agentes: al producir llamadas JSON verificables, sirve como componente de un agente que necesita encadenar operaciones con estado (crear, modificar, activar) y validar el resultado.
- Prototipado de bajo coste en hardware de consumo: con 1.500 millones de parámetros y cuantización 4-bit, permite desplegar un agente de tool calling en una sola GPU consumer para pruebas y demos.
- Evaluación de técnicas de post-entrenamiento: el repositorio documenta el efecto de SFT, DPO y GRPO sobre la misma tarea, lo que lo convierte en un caso de referencia para estudiar cuándo cada etapa aporta o no.
- Sustitución de lógica de negocio frágil: donde antes había reglas ad hoc para mapear lenguaje natural a llamadas de API, el adaptador ofrece una alternativa entrenada y verificada contra un sandbox.

## Benchmarks y rendimiento

Evaluación sobre 110 tareas retenidas, puntuadas ejecutando las llamadas predichas y comparando el estado final:

| Metrica | Modelo base | Este adaptador |
|---|---:|---:|
| Tareas correctas | 0 / 110 | 100 / 110 |
| IC 95% | 0,000 a 0,034 | 0,841 a 0,950 |
| Fallos de parseo | 39 | 0 |
| Identificadores inventados | 62 | 0 |
| Delta pareado | — | +0,909 (IC 95% [+0,855, +0,955]) |

Desglose sobre las 71 tareas en las que el modelo base ya producía JSON válido (sin margen de mejora de formato):

| Metrica | Modelo base | Este adaptador |
|---|---:|---:|
| Tareas correctas | 0 | 62 |

La versión fusionada en bf16 del mismo adaptador obtiene 102/110; la diferencia de 2 tareas se atribuye a la cuantización, por lo que la comparación debe hacerse siempre contra el padre sobre el que se midió. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1-2 GB con cuantización 4-bit (bitsandbytes) para el modelo base de 1.500 millones más el adaptador; en bf16, aproximadamente 3 GB para los pesos.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para 4-bit; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son válidas, siendo las consumer suficientes para este tamaño.
- Cabe holgadamente en GPU consumer; el ejemplo de la model card usa `load_in_4bit=True` con `device_map="auto"`.
- Opciones de despliegue: transformers + PEFT (patrón documentado en la model card); vLLM, llama.cpp u Ollama requerirían fusionar el adaptador con el modelo base y exportar a safetensors o GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cpq-sft-qwen1.5b (este) | 1.500 M + LoRA | no disponible | Tool calling CPQ verificado | apache-2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct (base) | 1.500 M | no disponible | Instrucciones generales | apache-2.0 | Hugging Face |
| Qwen2.5-7B-Instruct | 7.000 M | no disponible | Instrucciones generales | apache-2.0 | Hugging Face |

La comparación relevante es contra su propio modelo base: mismo tamaño y licencia, pero 0/110 frente a 100/110 en la tarea objetivo. Frente a modelos mayores como Qwen2.5-7B-Instruct no hay datos de benchmark comparables en la información disponible; un modelo mayor generalista probablemente requeriría igualmente ajuste específico para el dominio CPQ.

## Limitaciones y advertencias

- El adaptador solo funciona con el prompt de sistema que contiene los 16 esquemas de herramientas; sin él, el modelo no conoce las herramientas y su salida carece de sentido.
- Dominio muy restringido: CPQ y facturación sobre un CRM concreto; no es un modelo generalista.
- Idioma limitado al inglés según la model card.
- Riesgo de alucinación de identificadores no eliminado por completo fuera del dominio de entrenamiento; la evaluación se hizo sobre 110 tareas del mismo dominio.
- El adaptador debe compararse siempre contra el modelo base exacto sobre el que se midió; la cuantización altera los resultados (100/110 en 4-bit frente a 102/110 en bf16 fusionado).
- Las etapas de DPO y GRPO documentadas no mejoraron el resultado e incluso lo degradaron con hiperparámetros inadecuados; no debe asumirse que añadir alineamiento adicional ayude.
- Licencia apache-2.0, que permite uso comercial, pero sin garantías del autor sobre el comportamiento en producción.
- Solo 99 descargas y 0 likes en el momento de la consulta; ecosistema de validación externa muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kirankunapuli/cpq-sft-qwen1.5b
- Dataset de entrenamiento: https://huggingface.co/datasets/kirankunapuli/cpq-tooluse-verified
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
