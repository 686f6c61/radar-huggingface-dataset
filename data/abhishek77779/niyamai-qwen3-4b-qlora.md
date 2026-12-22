# Abhishek77779/niyamai-qwen3-4b-qlora

## Resumen

NiyamAI Qwen3-4B QLoRA es un adaptador LoRA de rango 16 entrenado sobre el modelo base unsloth/Qwen3-4B-Instruct-2507, desarrollado por el usuario Abhishek77779. Su proposito es convertir clausulas de circulares regulatorias del RBI (Reserve Bank of India) y del SEBI (Securities and Exchange Board of India) en una lista JSON estructurada de obligaciones, una tarea de extraccion de informacion regulatoria.

El adaptador se entrena mediante QLoRA (base cuantizada a 4 bits) con las librerias Unsloth y TRL, aplicando la perdida unicamente sobre la respuesta, durante 2 epocas y sobre 2.929 ejemplos etiquetados por un profesor de 14B. El modelo esta pensado como apoyo a la decision en cumplimiento normativo, no como asesoramiento legal. Su relevancia radica en que demuestra que un adaptador de bajo coste (entrenado en una unica GPU Kaggle T4) puede alcanzar un F1 de campo de 0,835 y un 98,3 % de JSON valido en una tarea regulatoria especializada.

El repo ocupa 0,1 GB, se distribuye bajo licencia Apache 2.0 y esta etiquetado solo en ingles, aunque la tarea objetivo son normativas indias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-4B-Instruct-2507) con adaptador LoRA de rango 16 |
| Parametros totales | No disponible (el adaptador es LoRA; el modelo base Qwen3-4B tiene aproximadamente 4.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base entrenada en 4 bits (QLoRA); existe una version GGUF 4-bit para CPU |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); GGUF en el repo hermano |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 montado sobre Qwen3-4B-Instruct-2507. El entrenamiento se realizo con QLoRA: el modelo base se cuantizo a 4 bits y se entrenaron los pesos del adaptador con Unsloth y TRL. La perdida se calculo solo sobre la respuesta (loss on the answer only), con 2 epocas sobre 2.929 ejemplos etiquetados por un profesor de 14B, segun el dataset Abhishek77779/niyamai-obligations.

Se realizo una ablacion de rango con 60 pasajes de validacion, evaluando contra las etiquetas del profesor. El rango 16 obtuvo el mejor F1 de campo (0,835) y un 98,3 % de JSON valido, con un tiempo de entrenamiento de 162 minutos y 9,3 segundos por pasaje en una T4. El rango 8 quedo en 0,822 y el rango 32 en 0,814, con 96,7 % de JSON valido. Las puntuaciones se calculan contra etiquetas sinteticas de un profesor de 14B, no contra anotacion humana.

## Capacidades

- Extraccion de informacion regulatoria: convierte una clausula de una circular del RBI o del SEBI en una lista JSON de obligaciones.
- Generacion de JSON estructurado: 98,3 % de salidas con JSON valido en la validacion del autor.
- Razonamiento y generacion de texto heredados del modelo base Qwen3-4B-Instruct-2507.
- Soporte de tool calling y function calling: no disponible como capacidad verificada del adaptador (depende del modelo base).
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad verificada del adaptador.
- Capacidades multilingues: etiquetado solo en ingles; no se documenta soporte de otros idiomas.
- Capacidades especiales: etiquetas think del modelo base Qwen3; no se documenta su uso en el adaptador.

## Casos de uso

- Extraccion de obligaciones en cumplimiento normativo: el modelo recibe una clausula de una circular del RBI o SEBI y devuelve una lista JSON de obligaciones, lo que permite alimentar bases de datos de requisitos regulatorios de forma automatizada.
- Revision de contratos y politicas internas: se puede usar para convertir clausulas regulatorias en listas estructuradas que luego se comparan con las politicas de la entidad para detectar brechas de cumplimiento.
- Construccion de pipelines de auditoria: el JSON de salida se integra en flujos de validacion automatica para marcar obligaciones sin responsable asignado o con plazos vencidos.
- Asistencia a equipos legales y de compliance: como apoyo a la decision, el modelo reduce el tiempo de lectura de circulares extensas al preextraer las obligaciones clave, siempre con revision humana posterior.
- Clasificacion y etiquetado de documentacion regulatoria: el adaptador puede procesar lotes de clausulas para generar metadatos estructurados que alimenten sistemas de busqueda o gestion documental.
- Prototipado en entornos con recursos limitados: al existir una version GGUF 4-bit para CPU y haberse entrenado en una T4, el modelo es adecuado para pruebas de concepto en equipos sin GPU dedicada.
- Generacion de conjuntos de datos sinteticos de obligaciones: el formato JSON consistente permite crear datasets de entrenamiento o evaluacion para modelos mayores de cumplimiento.

## Benchmarks y rendimiento

Ablacion de rango del autor sobre validacion (60 pasajes, puntuada contra etiquetas del profesor de 14B):

| Rango | F1 de campo | JSON valido | Perdida de evaluacion | Entrenamiento (min) | Seg/pasaje (T4) |
|---|---|---|---|---|---|
| 8 | 0,822 | 98,3 % | 0,1429 | 150 | 8,8 |
| 16 | 0,835 | 98,3 % | 0,1425 | 162 | 9,3 |
| 32 | 0,814 | 96,7 % | 0,1429 | 163 | 9,3 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores corresponden a una evaluacion propia del autor contra etiquetas sinteticas, no a anotacion humana.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-4B en 4 bits requiere aproximadamente 3-4 GB de VRAM; en precision completa, en torno a 8-10 GB. El adaptador LoRA anade una cantidad marginal.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para el modelo base en 4 bits; el autor entreno en una Kaggle T4.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores con 8 GB o mas; la version GGUF 4-bit permite ejecucion en CPU.
- Opciones de despliegue: PEFT (carga del adaptador sobre el base), llama.cpp u Ollama mediante la version GGUF, y servidores compatibles con GGUF. No se documenta soporte especifico de vLLM o TGI para el adaptador.
- Latencia y throughput: el autor reporta 9,3 segundos por pasaje en una T4 durante la evaluacion; no se publican cifras de throughput en produccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NiyamAI Qwen3-4B QLoRA | Adaptador LoRA sobre Qwen3-4B | No disponible | Extraccion de obligaciones regulatorias RBI/SEBI | Apache 2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | Aproximadamente 4.000 millones | No disponible | Instrucciones generales | Apache 2.0 | Hugging Face |
| Modelos de extraccion de informacion generales | No disponible | No disponible | Extraccion de entidades/relaciones | Variable | Variable |

No se dispone de comparativas publicadas frente a otros adaptadores especializados en cumplimiento normativo indio. La comparacion con el modelo base es la mas directa: el adaptador anade la tarea especifica de extraccion de obligaciones en JSON a las capacidades generales de Qwen3-4B.

## Limitaciones y advertencias

- Las puntuaciones se calculan contra etiquetas sinteticas de un profesor de 14B, no contra anotacion humana; el rendimiento real en produccion puede diferir.
- El modelo es apoyo a la decision, no asesoramiento legal; las salidas deben revisarse por personal cualificado.
- Etiquetado solo en ingles, aunque la tarea objetivo son normativas indias; no se documenta comportamiento en otros idiomas.
- Longitud de contexto no disponible; no se garantiza el procesamiento de clausulas muy extensas.
- Riesgo de alucinacion inherente a los modelos de lenguaje: puede generar obligaciones inexistentes o mal estructuradas en clausulas ambiguas.
- Sesgos conocidos: no se documentan sesgos especificos del adaptador; hereda los del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B-Instruct-2507 debe verificarse por separado.
- El adaptador depende del modelo base concreto unsloth/Qwen3-4B-Instruct-2507; no es un modelo autonomo.
- Repo con 7 descargas y 0 likes en el momento de la consulta: ecosistema de soporte muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Abhishek77779/niyamai-qwen3-4b-qlora
- Version GGUF 4-bit: https://huggingface.co/Abhishek77779/niyamai-qwen3-4b-qlora-gguf
- Dataset de entrenamiento: https://huggingface.co/datasets/Abhishek77779/niyamai-obligations
- Modelo base: https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507
