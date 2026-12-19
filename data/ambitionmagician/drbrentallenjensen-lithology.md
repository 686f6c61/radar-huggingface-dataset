# ambitionmagician/drbrentallenjensen-lithology

## Resumen

Lithology Specialist (Demo) es un modelo de lenguaje especializado en litología, desarrollado por el investigador independiente Dr. Brent Allen Jensen bajo el sello Radical Blueprinting Research. Se trata de un ajuste fino (fine-tune) del modelo base HuggingFaceTB/SmolLM3-3B, con un adaptador especializado fusionado y cuantizado en formato GGUF Q4_K_M (aproximadamente 1,9 GB), pensado para ejecutarse de forma completamente offline en hardware convencional.

El modelo resuelve un problema muy concreto: ofrecer respuestas claras y enfocadas sobre tipos de roca, texturas y lo que estas registran, sin necesidad de conexión a internet ni de cuentas en la nube. Está orientado a estudiantes, geólogos de campo y aficionados que necesitan un asistente de estudio o consulta rápida sobre muestras de mano, preparación de exámenes o trabajo de campo.

Su relevancia radica en su naturaleza de especialista ligero y desplegable localmente: con solo 3B parámetros en el modelo base y una cuantización Q4_K_M de 1,9 GB, puede ejecutarse en equipos modestos. Es una demo gratuita; el autor comercializa por separado un kit "Pro" con un especialista mayor y una biblioteca de referencia consultable.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de SmolLM3-3B) con adaptador especializado fusionado |
| Parametros totales | 3B (modelo base SmolLM3-3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (aproximadamente 1,9 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (también disponible el modelo base/adapter en Hugging Face) |

## Arquitectura y entrenamiento

El modelo parte de HuggingFaceTB.SmolLM3-3B, un transformer de 3.000 millones de parámetros, sobre el que se ha aplicado un adaptador especializado en litología que posteriormente se fusionó con los pesos base y se cuantizó a GGUF Q4_K_M. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

El autor reporta una "sealed exam receipt" (recibo de examen sellado) con una mejora de +0,6514 en F1 medio por conjunto de tokens (mean token-set F1) respecto al modelo base, evaluado sobre un examen de litología propio y retenido, compuesto por ejercicios plantillados dentro de la distribución. El propio autor advierte que una puntuación en ejercicios de entrenamiento no garantiza el rendimiento en campo. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en inglés sobre temas de litología: tipos de roca, texturas y su interpretación.
- Descripción de muestras de roca en lenguaje natural.
- Clasificación y ordenación de muestras de mano.
- Explicaciones simplificadas de conceptos geológicos.
- Comparación entre opciones o tipos de roca.
- Resolución de ejemplos trabajados paso a paso.
- Generación de preguntas tipo test para preparación de exámenes.
- Ayuda para redactar preguntas dirigidas a un experto humano.
- Ejecución completamente offline, sin nube ni cuenta.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Estudio y preparación de exámenes de geología: el modelo actúa como compañero de estudio que explica conceptos, compara opciones y plantea preguntas tipo test, aprovechando su especialización en litología y su ejecución local sin coste de API.
- Trabajo de campo sin conexión: al ejecutarse en local con Ollama o llama.cpp, permite consultar dudas sobre muestras de roca en zonas sin cobertura, como salidas geológicas o vuelos.
- Descripción y clasificación de muestras de mano: el usuario describe una roca en lenguaje natural y el modelo ayuda a ordenarla o identificar sus rasgos texturales, como apoyo a la observación directa.
- Apoyo a la docencia: profesores o monitores pueden generar preguntas y ejemplos trabajados sobre litología para material de clase, revisando siempre el contenido antes de usarlo.
- Borrador de preguntas para especialistas: el modelo ayuda a formular preguntas concretas y bien estructuradas que el usuario llevará después a un geólogo profesional.
- Prototipado de asistentes especializados en dominio: desarrolladores pueden usar este modelo como ejemplo de fine-tune ligero sobre SmolLM3-3B para crear otros especialistas verticales desplegables en local.

## Benchmarks y rendimiento

| Evaluación | Resultado | Notas |
|---|---|---|
| Examen de litología propio (held-out) | +0,6514 de mejora en mean token-set F1 frente al modelo base | Ejercicios plantillados dentro de la distribución; el autor advierte que no garantiza rendimiento en campo |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB con cuantización GGUF Q4_K_M (archivo de unos 1,9 GB).
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM es suficiente; también funciona en CPU.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso integradas con suficiente memoria compartida.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-lithology`), llama.cpp y cualquier runner compatible con GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lithology Specialist (Demo) | 3B | No disponible | Litología | Apache-2.0 | Hugging Face y Ollama |
| SmolLM3-3B (base) | 3B | No disponible | Generalista | Apache-2.0 | Hugging Face |
| Modelos especializados en geología de 3B | No disponible | No disponible | Geología | No disponible | No disponible |

El modelo se diferencia del SmolLM3-3B base por su ajuste específico en litología y su empaquetado GGUF listo para ejecución local. No se han identificado en la información disponible otros especialistas comparables de tamaño similar.

## Limitaciones y advertencias

- Es un modelo de demostración pequeño: el propio autor advierte que puede ser fluido y estar equivocado ("can be fluent and wrong").
- Riesgo de alucinación: cualquier dato crítico debe verificarse contra fuentes primarias.
- No sustituye el juicio profesional licenciado, la normativa vigente ni los procedimientos de sitio.
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- La puntuación de mejora (+0,6514 F1) proviene de ejercicios plantillados dentro de la distribución y no garantiza rendimiento en campo.
- La licencia Apache-2.0 permite uso comercial, pero el modelo es una demo gratuita y el autor comercializa un kit "Pro" separado.
- Longitud de contexto no documentada; no se recomienda para tareas que requieran ventanas extensas sin verificación previa.
- Sin soporte documentado de tool calling, agentes, visión ni audio.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-lithology
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-lithology
- Modelo base SmolLM3-3B: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
