# KRxEspork-JiWu/JiWu-SysAgent-1.0-35b-1.2-distilled-flash

## Resumen

JiWu-SysAgent-1.0-35b-1.2-distilled-flash es un modelo de lenguaje publicado por el colectivo KRxEspork-JiWu en Hugging Face, derivado por destilación del modelo base JiWu-SysAgent-1.0-Ultra-70b. El nombre indica un proceso de destilación (distilled) hacia un tamaño de 35B parámetros y una variante orientada a baja latencia (flash), dentro de una familia de modelos de agentes de sistema (SysAgent) especializada en chino tradicional y con enfoque en Taiwán. La model card pública no aporta detalles sobre arquitectura interna, composición del dataset ni metodología de entrenamiento más allá de las etiquetas de Hugging Face.

El modelo se distribuye con licencia Apache 2.0, pero el acceso está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. La información disponible es muy limitada: no hay pipeline declarado, cero descargas y cero likes en el momento de la consulta, lo que sugiere un lanzamiento reciente y sin validación comunitaria. Los pesos se sirven a través de la librería transformers y el repositorio declara compatibilidad con endpoints.

Por su orientación declarada a agentes de sistema y su idioma principal (zh, con etiqueta Traditional-Chinese y Taiwan), el modelo parece pensado para tareas de automatización, orquestación de herramientas y asistentes en entornos de habla china tradicional. No obstante, cualquier evaluación de rendimiento real debe hacerse por cuenta del usuario, ya que no se han publicado benchmarks ni detalles técnicos verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta transformers; probablemente transformer decoder-only, sin confirmar) |
| Parametros totales | 35B (según el nombre del modelo; no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | zh (chino; etiquetas Traditional-Chinese y Taiwan) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (repositorio transformers; safetensors probable, sin confirmar) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo. Por el nombre y la etiqueta de librería (transformers) se infiere una arquitectura transformer decoder-only, pero no hay confirmación en la model card. El identificador indica un proceso de destilación a partir de JiWu-SysAgent-1.0-Ultra-70b, un modelo de 70B, hacia una variante de 35B; se desconoce si la destilación es de logits, de datos o una combinación, así como el número de tokens de entrenamiento, la composición del corpus y si hubo etapas de RLHF o DPO.

Tampoco hay información sobre innovaciones técnicas (atención lineal, decodificación especulativa, modos de razonamiento) ni sobre el tokenizador o el vocabulario. La única información estructural fiable es la relación de dependencia declarada con el modelo base de 70B y el enfoque declarado en agentes de sistema para chino tradicional.

## Capacidades

- Generación de texto en chino, con orientación declarada al chino tradicional y al contexto de Taiwán.
- Capacidades de agente de sistema (SysAgent) según el nombre del modelo; no se detalla qué herramientas o protocolos soporta.
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Razonamiento multi-paso y planificación de agentes: no confirmado.
- Capacidades multilingües: limitadas al chino según la etiqueta de idioma; no se declaran otros idiomas.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Automatización de tareas de sistema en entornos de chino tradicional: el modelo, por su denominación SysAgent, se orienta a la orquestación de acciones y llamadas a herramientas en flujos administrativos o de soporte técnico en Taiwán.
- Asistentes conversacionales en chino tradicional: adecuado para atención al usuario donde se requiera registro lingüístico de Taiwán, aunque la longitud de contexto no está confirmada y debe validarse antes de desplegar conversaciones multi-turno largas.
- Destilación y ajuste fino sobre el modelo base de 70B: al ser una variante destilada, puede servir como punto de partida más ligero para equipos que quieran adaptar el comportamiento del Ultra-70b con menos recursos de inferencia.
- Prototipado de agentes con tool calling: si el modelo hereda las capacidades de agente del base, podría integrarse en pipelines que requieran invocar APIs, siempre tras validar el soporte real de function calling.
- Investigación en destilación de modelos de agente: útil como caso de estudio de cómo se transfiere comportamiento agéntico de un modelo de 70B a uno de 35B.
- Despliegue en endpoints compatibles: la etiqueta endpoints_compatible sugiere su uso en infraestructura de inferencia gestionada, útil para pruebas de integración sin montar un stack propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de 35B, en FP16 se necesitarían del orden de 70 GB de VRAM solo para pesos, y en cuantización de 8 bits alrededor de 35-40 GB; en 4 bits, en torno a 20-25 GB. Estas cifras son estimaciones generales por tamaño, no datos del modelo.
- GPU recomendadas: para FP16, A100 80 GB o H100; para cuantizaciones de 8 bits, una A100 40 GB o dos RTX 4090; para 4 bits, potencialmente una RTX 4090 de 24 GB, sujeto a validación.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) solo con cuantización agresiva de 4 bits; no confirmado.
- Opciones de despliegue: transformers (declarado); vLLM, llama.cpp, Ollama o TGI no están confirmados para este modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| JiWu-SysAgent-1.0-35b-1.2-distilled-flash | 35B (según nombre) | no disponible | Apache 2.0 | Gated | Destilado de un 70B; enfoque en chino tradicional y agentes |
| JiWu-SysAgent-1.0-Ultra-70b (modelo base) | 70B | no disponible | no disponible | no disponible | Modelo del que deriva; mayor tamaño y presumiblemente mayor coste de inferencia |
| Alternativas comparables de 30-40B | no disponible | no disponible | no disponible | no disponible | No se dispone de información verificable para una comparación rigurosa |

## Limitaciones y advertencias

- Información técnica muy escasa: no hay model card detallada, benchmarks ni especificaciones de contexto, lo que impide garantizar comportamiento en producción.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad y la automatización de descargas.
- Idiomas: solo se declara chino; el rendimiento en castellano u otros idiomas es desconocido y probablemente deficiente.
- Riesgo de alucinación: sin datos de evaluación, no puede descartarse; en tareas de agente el riesgo se amplifica si el modelo invoca herramientas de forma incorrecta.
- Sesgos: no hay información sobre el corpus de entrenamiento ni sobre sesgos conocidos; el enfoque regional en Taiwán puede introducir sesgos de dominio.
- Licencia Apache 2.0 permite uso comercial, pero al ser un modelo derivado conviene revisar las condiciones del modelo base Ultra-70b y del acceso gated.
- Cero descargas y cero likes: ausencia de validación comunitaria; no se recomienda su uso en producción sin una evaluación propia previa.

## Enlaces

- Hugging Face: https://huggingface.co/KRxEspork-JiWu/JiWu-SysAgent-1.0-35b-1.2-distilled-flash
- Modelo base: https://huggingface.co/KRxEspork-JiWu/JiWu-SysAgent-1.0-Ultra-70b
