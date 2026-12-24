# DeSTA-ntu/DeSTA2.5-Audio-Llama-3.1-8B

## Resumen

DeSTA2.5-Audio-Llama-3.1-8B es un modelo de lenguaje de audio a gran escala (LALM, *large audio language model*) desarrollado por el grupo DeSTA-ntu, que combina un codificador de audio con el modelo de lenguaje Llama-3.1-8B-Instruct de Meta para tareas de comprensión y conversación sobre audio. El modelo acepta audio y texto como entrada y genera texto como salida, lo que permite describir, analizar y razonar sobre clips de audio dentro de una conversación multi-turno.

Su principal aportación es el marco de entrenamiento *self-generated cross-modal alignment* presentado en el artículo arXiv:2507.02768, que alinea las representaciones de audio con el espacio del modelo de lenguaje mediante datos generados automáticamente a partir del propio modelo, sin necesidad de datos de ajuste de instrucciones específicos por tarea. Esto reduce el olvido catastrófico de las capacidades lingüísticas originales de Llama-3.1 y simplifica el escalado del entrenamiento.

El modelo se publica con licencia Llama 3.1, en formato safetensors compatible con la librería `transformers`, y va acompañado del conjunto de datos DeSTA-AQA5M (5 millones de pares audio-texto procedentes de 7.000 horas de audio). Es relevante ahora porque ofrece una alternativa abierta y reproducible para construir asistentes de voz y sistemas de comprensión de audio sobre un backbone de lenguaje ampliamente conocido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje Llama-3.1-8B-Instruct acoplado a un codificador de audio mediante alineamiento cross-modal (familia DeSTA) |
| Parametros totales | No disponible de forma desglosada; el repositorio declara 131.540.224 parametros en los pesos publicados (0,5 GB), lo que corresponde a los módulos de audio/alineamiento, no al backbone completo de 8B |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Llama-3.1-8B-Instruct, que soporta hasta 128K tokens, aunque no se confirma en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el backbone Llama-3.1 soporta multiples idiomas, pero la model card no detalla los idiomas del modulo de audio) |
| Licencia | Llama 3.1 |
| Formato de pesos | safetensors (compatible con `transformers`) |

## Arquitectura y entrenamiento

DeSTA2.5-Audio sigue la estela de la familia DeSTA (Interspeech 2024, ICASSP 2025) y combina un codificador de audio con Llama-3.1-8B-Instruct como modelo de lenguaje. El entrenamiento se basa en un marco de alineamiento cross-modal auto-generado: en lugar de depender de datos de instrucciones específicos por tarea, el propio modelo genera descripciones y pares audio-texto que se utilizan para alinear las representaciones de audio con el espacio semántico del LLM. Según la model card, este enfoque es escalable, eficiente y evita el olvido catastrófico de las capacidades lingüísticas del modelo base.

El conjunto de datos asociado, DeSTA-AQA5M, contiene 5 millones de pares audio-texto extraídos de 7.000 horas de audio, y se construye a partir de Llama-3.1-8B-Instruct. La model card no detalla el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; estos datos no están disponibles en la información proporcionada. Tampoco se especifica si se emplean innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Comprensión de audio: descripción, análisis y razonamiento sobre clips de audio proporcionados como entrada.
- Conversación audio-texto multi-turno: el modelo mantiene diálogos en los que el usuario puede alternar texto y audio.
- Generación de texto a partir de audio: transcripción descriptiva, resúmenes y respuestas a preguntas sobre el contenido sonoro.
- Capacidades lingüísticas heredadas de Llama-3.1-8B-Instruct: generación de texto, razonamiento y código (no verificadas específicamente en la model card para el modo audio).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no detalladas en la model card.
- Capacidades especiales (modo thinking, visión, audio adicional): no disponible.

## Casos de uso

- Asistentes de voz conversacionales: el modelo puede gestionar diálogos multi-turno en los que el usuario envía fragmentos de audio y recibe respuestas textuales, gracias a la integración de un codificador de audio con un LLM de 8B parámetros.
- Descripción automática de contenido sonoro: etiquetado y generación de descripciones de grabaciones para archivos, podcasts o bibliotecas multimedia, usando el pipeline `audio-text-to-text`.
- Análisis de reuniones y llamadas: resumen y extracción de información de grabaciones de audio en un flujo de chat, aprovechando la ventana de contexto del backbone Llama-3.1.
- Accesibilidad: generación de descripciones textuales de audio para personas con discapacidad auditiva, integrable en aplicaciones web o móviles mediante la API de `transformers`.
- Investigación en LALM: base reproducible para experimentar con alineamiento cross-modal y comparar con otros modelos de audio-lenguaje, dado que se publican checkpoints, scripts de entrenamiento y el dataset DeSTA-AQA5M.
- Moderación y clasificación de audio: análisis de clips para detectar contenido relevante o clasificar eventos sonoros en pipelines de producción.
- Prototipado de agentes de voz: combinación del modelo con un TTS externo para construir asistentes de voz completos, aprovechando que el backbone Llama-3.1 soporta instrucciones complejas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia, el backbone Llama-3.1-8B-Instruct en precisión FP16 requiere aproximadamente 16 GB de VRAM, a lo que hay que sumar el codificador de audio y los módulos de alineamiento (los pesos publicados en el repo suman 0,5 GB).
- GPU recomendadas: no especificadas en la model card. Por el tamaño del backbone, se esperan GPU con al menos 16-24 GB de VRAM (A100, H100, RTX 4090) para FP16.
- Cabe en GPU de consumo: previsiblemente sí en RTX 4090 (24 GB) en FP16; en GPUs con menos VRAM sería necesario cuantizar, aunque no se documentan tipos de cuantización.
- Opciones de despliegue: la model card muestra inferencia con la librería `transformers` y el paquete `desta` (`DeSTA25AudioModel.from_pretrained`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeSTA2.5-Audio-Llama-3.1-8B | Backbone 8B + módulos de audio (131,5M en repo) | No disponible | Llama 3.1 | Hugging Face, transformers |
| Alternativas de la misma categoría (LALM) | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al heredar el backbone Llama-3.1, es previsible que arrastre sesgos del modelo base, aunque no se detallan.
- Riesgo de alucinación: no se cuantifica; como todo LLM, puede generar descripciones inexactas del audio.
- Limitaciones de contexto o idioma: la model card no especifica la longitud de contexto efectiva ni los idiomas soportados por el módulo de audio.
- Restricciones de licencia: licencia Llama 3.1, que impone condiciones de uso comercial y requiere aceptar los términos de la licencia de Meta; es necesario revisarla antes de desplegar en producción.
- Caveats para producción: el modelo tiene un uso muy limitado en el Hub (260 descargas, 8 likes en el momento de la consulta) y no se publican benchmarks ni datos de latencia; conviene validarlo exhaustivamente antes de usarlo en entornos reales. El repositorio declara 131,5M de parámetros en los pesos publicados, por lo que es necesario descargar también el backbone Llama-3.1-8B-Instruct para la inferencia completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DeSTA-ntu/DeSTA2.5-Audio-Llama-3.1-8B
- Paper: https://arxiv.org/abs/2507.02768
- Repositorio GitHub: https://github.com/kehanlu/DeSTA2.5-Audio
- Colección DeSTA2.5-Audio: https://huggingface.co/collections/DeSTA-ntu/desta25-audio-686a6b9e71afd92e1dd87486
- Dataset DeSTA-AQA5M: https://huggingface.co/datasets/DeSTA-ntu/DeSTA-AQA5M-FROM-Llama3.1-8B-Instruct
