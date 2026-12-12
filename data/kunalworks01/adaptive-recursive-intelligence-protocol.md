# kunalworks01/adaptive-recursive-intelligence-protocol

## Resumen

ARIP (Adaptive Recursive Intelligence Protocol) es un repositorio publicado por el usuario kunalworks01 en Hugging Face que se presenta como una "capa de comportamiento" para modelos de lenguaje, construida sobre Qwen/Qwen2.5-1.5B-Instruct. No se trata de un modelo entrenado desde cero, sino de un conjunto de artefactos de prompting estructurado, código de enrutamiento, configuración, un puntero a un dataset de SFT y utilidades de entrenamiento LoRA y evaluación. El autor es explícito en la model card: el repositorio no contiene todavía pesos personalizados entrenados; el adaptador solo aparecería tras ejecutar el script de entrenamiento y superar la evaluación.

El protocolo propone un flujo de deliberación en tres lentes (analista de primeros principios, escéptico adversarial y sintetizador cross-domain para tareas de pensamiento; estratega de audiencia, editor y calibrador de tono para escritura; arquitecto de sistemas, depurador adversarial y pragmático de producción para tareas técnicas), junto con autocrítica recursiva, memoria de sesión y compresión de señal según dificultad. La relevancia actual es limitada: se trata de un experimento de ingeniería de prompts y andamiaje de evaluación sobre un modelo base pequeño de 1.500 millones de parámetros, con cero descargas y cero likes en el momento de la consulta.

La arquitectura subyacente es la del modelo base Qwen2.5-1.5B-Instruct, un transformer decoder-only denso. ARIP no modifica esa arquitectura; añade una capa de instrucciones y un pipeline de entrenamiento LoRA opcional. El contexto, la tokenización y las capacidades reales del sistema dependen enteramente del modelo base, no del protocolo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (heredada de Qwen2.5-1.5B-Instruct); ARIP añade capa de prompting y LoRA opcional |
| Parametros totales | 1.500 millones (modelo base); el adaptador LoRA no está publicado |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (depende del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | No disponible en la información proporcionada (el modelo base admite cuantizaciones estándar, pero no se documentan aquí) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible; el repositorio no contiene pesos propios, solo artefactos de texto, configuración y scripts |

## Arquitectura y entrenamiento

El sistema se apoya en Qwen/Qwen2.5-1.5B-Instruct como modelo base, un transformer decoder-only denso de 1.500 millones de parámetros. Sobre él, ARIP define un protocolo de comportamiento compuesto por un system prompt completo (`system_prompt_full.md`), una variante compacta de menos de 1.500 caracteres (`system_prompt_compact.txt`), un fichero de configuración legible por máquina (`config.json`) y un conjunto de lentes de razonamiento con enrutamiento por palabras clave y expresiones regulares.

El entrenamiento previsto consiste en un ajuste fino supervisado (SFT) mediante LoRA usando el stack PEFT/TRL, implementado en `training/train_lora.py`, con opción de publicar en el Hub y de fusionar el adaptador. El dataset de SFT es un conjunto de demostraciones escritas a mano de tamaño pequeño (n pequeño), alojado en un repositorio separado. No se documentan volúmenes de tokens, composición del corpus ni uso de RLHF o DPO. La evaluación se realiza con `eval/run_eval.py` y `eval/eval_prompts.jsonl`, un conjunto de diez ítems con rúbrica falsable, verificadores deterministas y criterios de bloqueo de publicación; los prompts de evaluación se mantienen separados de las filas de entrenamiento para evitar inflación por imitación de formato.

## Capacidades

- Generación de texto y razonamiento estructurado mediante deliberación multi-pase con tres lentes por modo (pensamiento, escritura, técnico).
- Autocrítica recursiva: borrador, auditoría con rol de experto y versión mejorada, con etiquetado de afirmaciones como verificadas, inferencia fuerte o inciertas.
- Memoria de sesión: las correcciones del usuario se convierten en reglas persistentes y los avances complejos se cierran con un "Distilled Rulebook" de tres viñetas.
- Compresión de señal: la profundidad de la respuesta escala con la dificultad de la consulta.
- Comprobación de premisas: detección de supuestos defectuosos o variables ausentes antes de responder.
- Enrutamiento por modo mediante palabras clave y expresiones regulares, con posibilidad de anulación manual en la demo.
- Soporte de tool calling y function calling: no documentado en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo de pensamiento con etiquetas think: no documentado en la información proporcionada.

## Casos de uso

- Diseño de sistemas con trade-offs explícitos: el modo técnico activa arquitecto de sistemas, depurador adversarial y pragmático de producción, lo que permite generar propuestas de diseño (por ejemplo, un rate limiter) con análisis de compromisos y riesgos, adecuado para documentación técnica interna.
- Revisión y edición de textos: el modo escritura encadena estratega de audiencia, editor implacable y calibrador de tono, útil para pulir documentación de producto o artículos antes de publicación.
- Análisis de problemas complejos con trazabilidad: el etiquetado de afirmaciones como verificadas, inferencia fuerte o inciertas facilita la revisión por parte de un humano en informes de investigación exploratoria.
- Prototipado de asistentes con memoria de sesión: la conversión de correcciones del usuario en reglas persistentes sirve para construir demos de asistentes que retienen preferencias durante una conversación.
- Evaluación comparativa de protocolos de prompting: los scripts de evaluación con rúbrica falsable y verificadores deterministas permiten medir de forma reproducible si un protocolo mejora o no las respuestas frente al modelo base sin protocolo.
- Educación y divulgación técnica: la comprobación de premisas y la profundidad adaptativa lo hacen adecuado para explicar conceptos con nivel de detalle ajustado a la pregunta, en entornos de bajo coste computacional.
- Experimentación con LoRA sobre modelos pequeños: el repositorio sirve como plantilla reproducible para entrenar y evaluar adaptadores sobre Qwen2.5-1.5B-Instruct en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una evaluación propia de diez ítems con rúbrica y verificadores deterministas, incluidos controles de verdaderos positivos y falsos positivos en la comprobación de premisas, pero no se proporcionan puntuaciones numéricas ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica para ARIP; para el modelo base Qwen2.5-1.5B-Instruct en precisión completa se requieren del orden de 3-4 GB, y menos con cuantización de 8 o 4 bits, aunque estas cifras no se documentan en la información proporcionada.
- GPU recomendadas: no documentadas. Por el tamaño del modelo base, es plausible su ejecución en GPU de consumo, pero no se confirma en la información disponible.
- Cabe en GPU de consumo: no confirmado en la documentación; el tamaño del modelo base lo hace verosímil, pero no se aportan datos.
- Opciones de despliegue: el ejemplo de la model card usa `huggingface_hub.InferenceClient` con el modelo base y el system prompt como mensaje de sistema. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: la model card advierte que la deliberación multi-pase multiplica la latencia y recomienda un solo pase en CPU básica para consultas estándar, reservando dos pases para consultas complejas. No se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ARIP (sobre Qwen2.5-1.5B-Instruct) | 1.500 M (base) | No disponible | Apache 2.0 | Repositorio con protocolo, sin pesos propios | Capa de prompting y LoRA opcional; 0 descargas |
| Qwen2.5-1.5B-Instruct | 1.500 M | No disponible en esta ficha | Apache 2.0 | Pesos publicados en Hugging Face | Modelo base subyacente; capacidades reales del sistema |
| Alternativas de 1-2B con instrucciones | No disponible | No disponible | No disponible | No disponible | No se identifican comparables concretos en la información proporcionada |

No se dispone de datos de rendimiento comparativo entre ARIP y otras propuestas de prompting estructurado o modelos de tamaño similar.

## Limitaciones y advertencias

- El repositorio no contiene pesos entrenados: solo el protocolo, el código y las herramientas. Cualquier uso actual se limita a aplicar el system prompt sobre el modelo base.
- Las lentes y pases comparten los pesos de un único modelo, por lo que persisten puntos ciegos correlacionados y la autocrítica puede racionalizar errores.
- La deliberación multi-pase incrementa la latencia de forma proporcional al número de pases.
- El enrutamiento es por palabras clave y expresiones regulares, de modo que consultas ambiguas, en hinglish o mixtas pueden enrutarse incorrectamente; se requiere anulación manual.
- El dataset de SFT son demostraciones escritas a mano con n pequeño, lo que limita la generalización del adaptador si llegara a entrenarse.
- Idioma: solo inglés declarado; el rendimiento en castellano no está evaluado.
- Riesgo de alucinación: inherente al modelo base de 1.500 millones de parámetros; el etiquetado de certeza del protocolo no elimina el riesgo.
- Licencia Apache 2.0 permite uso comercial, pero al no existir pesos propios, las condiciones efectivas son las del modelo base Qwen2.5-1.5B-Instruct.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en producción ni validación externa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kunalworks01/adaptive-recursive-intelligence-protocol
- Demo en Spaces: https://huggingface.co/spaces/kunalworks01/adaptive-recursive-intelligence
- Dataset de SFT: https://huggingface.co/datasets/kunalworks01/arip-sft-dataset
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
