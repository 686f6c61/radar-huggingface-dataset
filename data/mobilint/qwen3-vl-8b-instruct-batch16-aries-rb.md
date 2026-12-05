# mobilint/Qwen3-VL-8B-Instruct-Batch16-aries-rb

## Resumen

Este repositorio contiene una compilación optimizada del modelo Qwen3-VL-8B-Instruct para su despliegue sobre la NPU (unidad de procesamiento neuronal) de Mobilint. No se trata de un modelo entrenado desde cero, sino de una conversión del modelo multimodal de Alibaba Qwen, empaquetada para ejecutarse dentro del stack de aceleración propietario de Mobilint (etiquetado como "aries-rb" y "batch16"). El objetivo es permitir la inferencia de un modelo visión-lenguaje de 8 mil millones de parámetros sobre hardware de aceleración específico con un rendimiento optimizado.

El modelo base, Qwen3-VL-8B-Instruct, es un transformer multimodal que procesa entradas de imagen y texto para generar respuestas conversacionales. Esta versión mantiene la licencia Apache 2.0 del original y declara soporte únicamente para inglés. La relevancia de esta ficha radica en que documenta una variante de despliegue de hardware específico, no un modelo de propósito general: su uso está restringido al entorno de ejecución de Mobilint.

Conviene señalar una discrepancia importante: el campo de parámetros totales reportado en los safetensors (624.984.064) no concuerda con el tamaño nominal de 8B del modelo base. Esta cifra probablemente refleja solo una parte de los pesos empaquetados o componentes del artefacto compilado, no el total del modelo, por lo que debe interpretarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje), basada en Qwen3-VL-8B-Instruct; empaquetada para NPU Mobilint |
| Parametros totales | 8B (modelo base); 624.984.064 según safetensors del repo (dato parcial, no representativo del total) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (artefacto compilado para NPU, no cuantización estándar GGUF/AWQ) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (custom_code, librería mobilint) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Qwen3-VL-8B-Instruct, un transformer multimodal de la familia Qwen3-VL de Alibaba que combina un codificador visual con un modelo de lenguaje para tareas de image-text-to-text. Esta variante concreta no añade entrenamiento propio: es una compilación y optimización del modelo base para el stack de aceleración de Mobilint, con configuraciones específicas de despliegue ("batch16", "aries-rb"). El repositorio usa código personalizado (custom_code) y la librería mobilint, lo que implica que la carga y ejecución requieren ese entorno.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en esta ficha, ya que esos detalles pertenecen al modelo base original y no se reproducen en la model card de esta compilación. Tampoco se documentan innovaciones técnicas adicionales más allá de la optimización para NPU.

## Capacidades

- Generación de texto conversacional a partir de entradas de imagen y texto (pipeline image-text-to-text).
- Comprensión de imágenes y respuesta en lenguaje natural, heredada del modelo base Qwen3-VL.
- Soporte multilingüe limitado: la model card declara únicamente inglés.
- Ejecución optimizada en hardware NPU de Mobilint con configuración por lotes (batch16).
- Capacidades de tool calling, agentes o razonamiento multi-paso: no disponibles en la información proporcionada.
- Capacidades de audio o thinking mode: no disponibles en la información proporcionada.

## Casos de uso

- Despliegue en entornos con hardware Mobilint: el modelo está compilado específicamente para la NPU de Mobilint, por lo que su caso de uso principal es la inferencia en ese stack, aprovechando la configuración batch16 para procesar lotes de peticiones.
- Procesamiento por lotes de imágenes con descripción textual: en escenarios donde se requiere generar descripciones o respuestas sobre conjuntos de imágenes, la configuración batch16 permite agrupar peticiones y mejorar el throughput en la NPU.
- Asistentes visuales en inglés: al declarar solo inglés, es adecuado para aplicaciones de asistencia basada en imágenes dirigidas a usuarios angloparlantes.
- Análisis documental con imágenes: extracción de información y respuesta a preguntas sobre documentos escaneados o capturas, siempre que el entorno de ejecución sea el de Mobilint.
- Prototipado en infraestructura Mobilint: útil para equipos que ya operan con el stack de aceleración de Mobilint y necesitan un modelo visión-lenguaje listo para desplegar.
- Evaluación de la cadena de compilación: sirve como referencia para validar el pipeline de conversión de modelos Qwen3-VL al formato NPU de Mobilint antes de escalar a otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU de Mobilint (stack "aries-rb"), no GPU de propósito general.
- VRAM estimada: no aplicable directamente; el modelo está empaquetado para NPU, no para inferencia en GPU convencional.
- GPU recomendadas: no disponible; el artefacto depende del entorno de ejecución de Mobilint.
- Compatibilidad con GPU de consumo: no disponible; no se documenta soporte para RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: librería mobilint con custom_code; no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; la etiqueta batch16 sugiere optimización para procesamiento por lotes, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mobilint/Qwen3-VL-8B-Instruct-Batch16-aries-rb | 8B (base) | no disponible | apache-2.0 | Solo stack Mobilint |
| Qwen/Qwen3-VL-8B-Instruct (base) | 8B | no disponible | apache-2.0 | Hugging Face, uso general |
| Otros modelos visión-lenguaje de ~8B | no disponible | no disponible | no disponible | no disponible |

La comparación directa con alternativas de la misma categoría no está disponible en la información proporcionada; la diferencia principal frente al modelo base es el empaquetado para NPU y la restricción de ejecución.

## Limitaciones y advertencias

- Dependencia de hardware propietario: el modelo está compilado para la NPU de Mobilint y no puede ejecutarse en entornos GPU estándar sin el stack correspondiente.
- Idioma: solo se declara inglés, lo que limita su uso en aplicaciones en castellano u otros idiomas.
- Discrepancia en parámetros: el dato de safetensors (624.984.064) no coincide con el tamaño nominal de 8B, lo que puede inducir a error sobre el contenido real del repositorio.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se documentan medidas específicas de mitigación en esta compilación.
- Sesgos: no se dispone de información sobre sesgos conocidos del modelo base ni de esta variante.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del stack de Mobilint para el despliegue en producción.
- Sin benchmarks publicados: no hay evidencia de rendimiento comparativo en esta ficha, por lo que la evaluación debe hacerse en el entorno real.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/Qwen3-VL-8B-Instruct-Batch16-aries-rb
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Web de Mobilint: https://mobilint.com
