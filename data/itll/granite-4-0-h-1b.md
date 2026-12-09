# ITLL/granite-4.0-h-1b

## Resumen

Granite-4.0-H-1B es un modelo de lenguaje instruct ligero desarrollado por el equipo Granite de IBM, presentado en octubre de 2025 y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un fine-tuning del modelo base Granite-4.0-H-1B-Base, entrenado con una combinación de datasets de instrucciones de código abierto con licencia permisiva y datos sintéticos generados internamente. Con 1.461.538.368 parámetros totales, está diseñado para despliegues en dispositivo (on-device) y casos de uso de investigación donde el coste computacional es una restricción crítica.

El modelo emplea la arquitectura `granitemoehybrid` (un transformer híbrido con componentes de mezcla de expertos), según los tags del repositorio. Su tamaño compacto lo hace apto para fine-tuning en dominios especializados sin necesidad de grandes clústeres de GPU, y su soporte para tool calling, RAG y tareas de código lo sitúan como una opción práctica para pipelines de agentes ligeros y asistentes conversacionales multilingües.

La relevancia actual del modelo radica en su combinación de licencia Apache 2.0 (sin restricciones de uso comercial), soporte para 12 idiomas y capacidades de function calling, en un rango de tamaño que permite ejecución en hardware de consumo. Es una pieza clave de la familia Granite 4.0 Nano de IBM, orientada a llevar capacidades de IA avanzada a entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | granitemoehybrid (transformer híbrido con MoE) |
| Parametros totales | 1.461.538.368 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Inglés, alemán, español, francés, japonés, portugués, árabe, checo, italiano, coreano, neerlandés y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura `granitemoehybrid`, una variante híbrida de transformer que incorpora componentes de mezcla de expertos (MoE), según los tags del repositorio. No se dispone de información detallada sobre el número de expertos, la proporción de parámetros activos ni la composición exacta de las capas híbridas en la información proporcionada.

El entrenamiento combina supervised fine-tuning (SFT), aprendizaje por refuerzo (RL) y model merging, partiendo del modelo base Granite-4.0-H-1B-Base. Los datos de instrucción provienen de datasets de código abierto con licencia permisiva y de datasets sintéticos generados internamente por IBM. No se especifica el número total de tokens de entrenamiento ni la composición detallada del dataset. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal más allá de la arquitectura híbrida MoE.

## Capacidades

- Generación de texto y razonamiento general en tareas de instrucción.
- Resumen de documentos (summarization).
- Clasificación de texto.
- Extracción de información estructurada.
- Question-answering sobre contexto proporcionado.
- Retrieval Augmented Generation (RAG).
- Tareas relacionadas con código, incluyendo Fill-In-the-Middle (FIM) para completado de código.
- Tool calling / function calling con esquema compatible con OpenAI.
- Diálogo multilingüe en 12 idiomas.
- Fine-tuning en dominios especializados gracias a su tamaño compacto.

## Casos de uso

- Asistentes conversacionales en dispositivo: el modelo cabe en hardware de consumo y puede gestionar diálogos multi-turno en aplicaciones móviles o de escritorio sin depender de la nube, reduciendo latencia y costes de inferencia.
- Tool calling en agentes ligeros: gracias a su soporte de function calling con esquema OpenAI, puede integrarse en pipelines de agentes que consulten APIs externas (clima, bases de datos, calendarios) con un coste computacional mínimo.
- RAG en entornos con recursos limitados: su tamaño permite desplegar sistemas de generación aumentada por recuperación en servidores modestos o incluso en el borde, con contexto de documentos recuperados.
- Completado de código en IDE: la capacidad FIM lo hace adecuado para asistentes de autocompletado de código en editores, ejecutándose localmente sin enviar código a servicios externos.
- Clasificación y extracción de texto a escala: puede procesar grandes volúmenes de documentos para tareas de etiquetado, extracción de entidades o resumen automático en pipelines de datos.
- Atención al cliente multilingüe: con soporte para 12 idiomas, puede gestionar consultas de usuarios en español, francés, alemán, etc., en sistemas de soporte automatizado.
- Fine-tuning de dominio: investigadores pueden adaptar el modelo a sectores específicos (legal, médico, financiero) con recursos de GPU limitados, gracias a sus 1.460 millones de parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de ~1.460 millones de parámetros, una estimación orientativa en fp16 sería de ~3 GB, y en cuantización de 4 bits de ~1 GB, aunque estos valores no están confirmados por el autor.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: por su tamaño, es probable que quepa en GPU de consumo (por ejemplo, RTX 3060, RTX 4060, RTX 4090), aunque no se confirma oficialmente.
- Opciones de despliegue: la model card solo documenta uso con `transformers` y `accelerate`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Granite-4.0-H-1B | 1.461.538.368 | no disponible | Apache 2.0 | Hugging Face |
| no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- No se documentan sesgos conocidos en la información disponible; como modelo entrenado con datos sintéticos y de código abierto, puede heredar sesgos de esas fuentes.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de fidelidad factual.
- La longitud de contexto no está especificada, lo que limita la planificación de casos de uso con documentos largos.
- Aunque soporta 12 idiomas, no se detalla el rendimiento relativo por idioma; el español está incluido, pero no se garantiza paridad con el inglés.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero se recomienda revisar los términos de los datasets de entrenamiento subyacentes.
- El modelo está etiquetado con `arxiv:0000.00000`, lo que sugiere que no hay paper asociado o el identificador no es válido.
- No se especifican parámetros activos ni detalles de la arquitectura MoE, lo que dificulta estimar el coste real de inferencia.
- La model card incluye un comentario interno (`<todo>Need to test the examples...`) que indica que los ejemplos de tool calling y RAG no han sido verificados por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/ITLL/granite-4.0-h-1b
- Colección Granite 4.0 Nano: https://huggingface.co/collections/ibm-granite/granite-40-nano-language-models-68e5775c80b60e43b72cfa16
- Repositorio GitHub: https://github.com/ibm-granite/granite-4.0-nano-language-models
- Documentación Granite: https://www.ibm.com/granite/docs/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Esquema de function calling de OpenAI: https://platform.openai.com/docs/guides/function-calling?api-mode=responses#defining-functions
