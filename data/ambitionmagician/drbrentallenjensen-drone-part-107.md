# ambitionmagician/drbrentallenjensen-drone-part-107

## Resumen

Drone Part 107 Specialist (Demo) es un modelo de lenguaje especializado en material de estudio para el examen FAA Part 107 (certificación de piloto de drones en EE. UU.), desarrollado por el investigador independiente Dr. Brent Allen Jensen bajo el sello Radical Blueprinting Research. Se construye a partir del modelo base HuggingFaceTB/SmolLM3-3B, sobre el que se aplica un adaptador especializado fusionado y posteriormente se cuantiza a GGUF Q4_K_M (aproximadamente 1,9 GB).

El objetivo es ofrecer un asistente de estudio totalmente offline, sin dependencia de la nube ni de cuentas, ejecutable en hardware modesto. El autor reporta una mejora de +0,7762 en F1 medio de conjuntos de tokens sobre el modelo base en un examen interno de retención con ejercicios templados en distribución. Se trata de un modelo de demostración gratuito; el autor comercializa una versión Pro con un especialista mayor y una biblioteca de referencia consultable.

Su relevancia radica en el nicho: modelos pequeños, cuantizados y offline para dominios regulados concretos, donde la portabilidad y la ausencia de conectividad son requisitos operativos (trabajo de campo, aviación, zonas sin cobertura).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de SmolLM3-3B) |
| Parametros totales | 3B (modelo base SmolLM3-3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de HuggingFaceTB/SmolLM3-3B, un transformer decoder-only de 3.000 millones de parámetros. Sobre ese base se fusiona un adaptador especializado en el dominio Drone Part 107 desarrollado por el autor. El resultado se cuantiza a GGUF en formato Q4_K_M, lo que reduce el peso del fichero a aproximadamente 1,9 GB.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento del adaptador, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. El autor menciona un "sealed exam receipt" con una mejora de +0,7762 en F1 medio de conjuntos de tokens sobre el modelo base, medido en un examen de retención propio con ejercicios templados en distribución; no se especifica el protocolo completo de evaluación.

## Capacidades

- Generación de texto en inglés orientada a preguntas y respuestas sobre material de estudio FAA Part 107.
- Explicación de conceptos de espacio aéreo, meteorología y normativa de drones.
- Comparación de opciones y desarrollo de ejemplos paso a paso.
- Generación de preguntas tipo test para autoevaluación antes del examen.
- Redacción de preguntas para consultar a un experto humano.
- Funcionamiento completamente offline en hardware de consumo.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la metadata del modelo.
- Modo de razonamiento extendido, visión o audio: no disponibles.

## Casos de uso

- Estudio autónomo para el examen FAA Part 107: el modelo responde preguntas en lenguaje natural sobre espacio aéreo, meteorología y normativa, actuando como compañero de estudio offline en cualquier lugar sin conexión.
- Autoevaluación mediante preguntas generadas: el usuario puede pedir al modelo que genere preguntas tipo test sobre un tema concreto y comprobar sus respuestas antes del examen.
- Explicación simplificada de conceptos regulatorios: útil para repasar definiciones de clases de espacio aéreo, restricciones de vuelo o requisitos de certificación con explicaciones en lenguaje llano.
- Uso en campo sin cobertura: al ejecutarse en local con Ollama o llama.cpp, puede consultarse en zonas remotas, en avión o en instalaciones sin acceso a internet.
- Apoyo a instructores de formación: generación de borradores de preguntas y ejemplos trabajados para preparar sesiones de clase, siempre con verificación posterior contra fuentes primarias.
- Prototipado de asistentes de nicho: sirve como referencia para desarrolladores que quieran construir especialistas pequeños fusionando adaptadores sobre bases de 3B y distribuyéndolos en GGUF.
- Integración en pipelines locales de documentación: puede usarse como primer borrador de material de estudio o resúmenes que luego se revisan manualmente.

## Benchmarks y rendimiento

| Metrica | Resultado | Notas |
|---|---|---|
| F1 medio de conjuntos de tokens (examen interno Drone Part 107) | +0,7762 delta sobre el modelo base | Ejercicios templados en distribución; no es una garantía de rendimiento en campo |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB con cuantización Q4_K_M (fichero de ~1,9 GB más overhead de contexto).
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM es suficiente; también funciona en CPU.
- Cabe en GPU consumer: sí, en tarjetas como GTX 1650, RTX 3050, RTX 4060 y superiores; también en equipos sin GPU dedicada mediante CPU.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-drone-part-107`), llama.cpp y cualquier runner compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Drone Part 107 Specialist (Demo) | 3B | no disponible | Apache-2.0 | GGUF en Hugging Face y Ollama |
| HuggingFaceTB/SmolLM3-3B (base) | 3B | no disponible | Apache-2.0 | Hugging Face |
| Modelos especializados de nicho comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros especialistas comparables en el dominio FAA Part 107 en la información proporcionada.

## Limitaciones y advertencias

- El propio autor advierte de que es un modelo de demostración pequeño y que "puede ser fluido y estar equivocado"; toda información crítica debe verificarse contra fuentes primarias de la FAA.
- No sustituye el juicio de un profesional licenciado, la normativa vigente ni los procedimientos de sitio.
- El resultado de +0,7762 en F1 se obtuvo en ejercicios templados en distribución; el autor indica explícitamente que una puntuación en simulacro no garantiza el rendimiento en campo.
- Idioma limitado al inglés; no se declara soporte multilingüe.
- Longitud de contexto no disponible en la información proporcionada.
- Riesgo de alucinación en normativa regulatoria: cualquier dato normativo debe contrastarse con la reglamentación actual de la FAA.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache-2.0: permite uso comercial con atribución, pero el modelo se distribuye como demo y el autor comercializa una versión Pro separada.
- Cero descargas y cero likes en el momento de la consulta; no hay evidencia pública de validación por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-drone-part-107
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-drone-part-107
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
