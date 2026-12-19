# ambitionmagician/drbrentallenjensen-physiology

## Resumen

Physiology Specialist (Demo) es un modelo de lenguaje especializado en fisiología humana, desarrollado por el investigador independiente Dr. Brent Allen Jensen bajo el sello Radical Blueprinting Research. Se construye a partir del modelo base SmolLM3-3B de Hugging Face, al que se le ha aplicado un adaptador especializado en fisiología que posteriormente se fusiona con los pesos base y se cuantiza en formato GGUF Q4_K_M.

El objetivo declarado es ofrecer un asistente de estudio offline capaz de responder preguntas sobre el funcionamiento de sistemas corporales (corazón, pulmón, sistema nervioso, etc.) en hardware convencional, sin necesidad de conexión a internet ni de cuentas en la nube. Es, según el autor, una demostración gratuita de un producto más amplio de pago ("Pro kit") que combina un especialista mayor con una biblioteca de referencia consultable.

Su relevancia radica en el enfoque de especialización vertical sobre un modelo pequeño (3B parámetros) y en su distribución en GGUF Q4_K_M (aproximadamente 1,9 GB), lo que permite ejecutarlo localmente en equipos de consumo mediante Ollama o cualquier runtime compatible con llama.cpp. El autor reporta una mejora de +0,7105 en F1 medio de conjunto de tokens sobre el modelo base en un examen de fisiología retenido, aunque advierte explícitamente que se trata de un modelo de demostración que puede ser fluido y equivocado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM3-3B); adaptador de especialización fusionado |
| Parametros totales | No disponible (el modelo base SmolLM3-3B tiene 3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (cuantizado Q4_K_M, ~1,9 GB) |

## Arquitectura y entrenamiento

El modelo parte de SmolLM3-3B, un transformer decoder-only de 3.000 millones de parámetros desarrollado por Hugging Face. Sobre esta base, el autor ha aplicado un adaptador especializado en fisiología que posteriormente se fusiona con los pesos del modelo base y se cuantiza a GGUF Q4_K_M para su distribución.

No se dispone de información detallada sobre el conjunto de datos de entrenamiento del adaptador, el número de tokens utilizados, la composición del corpus ni si se emplearon técnicas de RLHF o DPO. El autor menciona un "examen de fisiología retenido" (held-out Physiology exam) con ejercicios templados en distribución, sobre el cual el modelo especializado obtiene una mejora de +0,7105 en F1 medio de conjunto de tokens respecto al modelo base. El autor advierte que esta métrica de examen no constituye una garantía de rendimiento en uso real.

## Capacidades

- Generación de texto en inglés orientada a preguntas y explicaciones sobre fisiología humana (corazón, pulmón, sistema nervioso, etc.).
- Explicación de conceptos de forma sencilla, comparación de opciones fisiológicas o clínicas y desarrollo de ejemplos trabajados.
- Generación de preguntas de examen y elaboración de cuestionarios de estudio.
- Asistencia para redactar preguntas dirigidas a un experto humano.
- Funcionamiento completamente offline, sin necesidad de conexión a internet ni de cuentas en la nube.
- Ejecución en hardware de consumo gracias a su cuantización Q4_K_M.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Estudio de fisiología para exámenes: el modelo actúa como compañero de estudio que explica conceptos, compara alternativas y genera preguntas de repaso, aprovechando su especialización entrenada sobre un examen retenido de la materia.
- Repaso offline en entornos sin conectividad: al ejecutarse en local vía Ollama o llama.cpp, permite consultar dudas de fisiología en un avión, en el campo o en zonas sin cobertura.
- Preparación de preguntas para un profesional sanitario: el modelo puede ayudar a redactar y estructurar preguntas concretas que el usuario llevará a un médico o especialista, como apoyo previo a la consulta.
- Lectura crítica de información de salud: el modelo puede explicar conceptos subyacentes en textos divulgativos o artículos para que el usuario los comprenda mejor antes de contrastarlos con fuentes primarias.
- Docencia y materiales de repaso: generación de explicaciones introductorias y cuestionarios para asignaturas de fisiología en niveles preuniversitarios o de grado inicial.
- Demostración de especialización vertical sobre modelos pequeños: caso de uso para desarrolladores e investigadores interesados en cómo un adaptador sobre un modelo de 3B puede mejorar una tarea concreta con recursos muy limitados.

## Benchmarks y rendimiento

| Metrica | Resultado | Notas |
|---|---|---|
| F1 medio de conjunto de tokens en examen de fisiología retenido | +0,7105 sobre el modelo base | Ejercicios templados en distribución; el autor advierte que no garantiza rendimiento en campo |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2-3 GB para inferencia con cuantización Q4_K_M (~1,9 GB de pesos), más overhead del runtime.
- Cabe en GPU de consumo: cualquier GPU con 4 GB o más de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060) y también en CPU con suficiente RAM.
- GPU recomendadas: no se especifican; para un modelo de 3B en Q4_K_M no se requiere hardware de datacenter.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-physiology`) y cualquier runtime compatible con llama.cpp que acepte GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Physiology Specialist (Demo) | Base 3B (adaptador fusionado) | No disponible | Apache-2.0 | GGUF en HF y Ollama | Especializado en fisiología en inglés |
| SmolLM3-3B (modelo base) | 3B | No disponible en esta ficha | Apache-2.0 | HF | Modelo generalista; el especialista reporta +0,7105 F1 sobre él en el examen de fisiología |
| Otros especialistas sobre SmolLM3-3B | 3B | No disponible | Variable | HF | No se dispone de datos comparativos específicos |

No se dispone de información sobre modelos comparables adicionales en la misma categoría (especialistas de fisiología de tamaño similar).

## Limitaciones y advertencias

- El propio autor advierte que es un modelo de demostración pequeño y que "puede ser fluido y equivocado"; no debe usarse como sustituto del juicio de un profesional sanitario, de normativa vigente ni de procedimientos de sitio.
- Riesgo de alucinación: al ser un modelo de 3B especializado, puede generar afirmaciones fisiológicas plausibles pero incorrectas; el autor recomienda verificar cualquier dato crítico contra fuentes primarias.
- Soporte únicamente en inglés; no se documenta capacidad multilingüe.
- La métrica de mejora (+0,7105 F1) proviene de un examen retenido con ejercicios templados en distribución, no de evaluación en campo.
- No se documentan mecanismos de tool calling, agentes, visión ni modo de razonamiento.
- Aunque la licencia es Apache-2.0 (permisiva para uso comercial), el modelo se presenta como demo gratuita de un producto de pago; no se detallan restricciones adicionales.
- No se especifica la longitud de contexto soportada, lo que limita la planificación de casos de uso con documentos largos.
- El modelo está etiquetado como especialista en fisiología; su uso fuera de ese dominio no está evaluado.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-physiology
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-physiology
- Modelo base: HuggingFaceTB/SmolLM3-3B (referenciado en la model card; sin enlace directo proporcionado en la información disponible)
