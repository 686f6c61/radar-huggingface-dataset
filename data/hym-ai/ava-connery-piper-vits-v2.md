# hym-ai/ava-connery-piper-vits-v2

## Resumen

`hym-ai/ava-connery-piper-vits-v2` es un modelo de síntesis de voz (text-to-speech) en persa/farsi desarrollado por el usuario `hym-ai` y publicado en Hugging Face. Está construido sobre la arquitectura VITS y empaquetado en formato ONNX para su uso con Piper, el motor de TTS ligero y de baja latencia orientado a inferencia local. El modelo se distribuye con la librería `piper` y la pipeline `text-to-speech`, lo que permite integrarlo en aplicaciones de lectura en voz alta, asistentes y sistemas embebidos sin depender de servicios en la nube.

Es relevante porque la oferta de voces neuronales de calidad para persa sigue siendo reducida en comparación con inglés u otros idiomas europeos, y Piper ofrece una vía práctica de despliegue en CPU. El repositorio ocupa 6,4 GB, un tamaño inusualmente grande para un modelo Piper típico (que suele rondar decenas o pocos cientos de megabytes), lo que sugiere la presencia de múltiples variantes, checkpoints de entrenamiento o artefactos auxiliares. El acceso está restringido (gated): requiere aceptar las condiciones en Hugging Face antes de descargar. No se dispone de información sobre licencia, número de parámetros ni datos de entrenamiento en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end TTS), exportada a ONNX para Piper |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS; la longitud de entrada depende del texto a sintetizar) |
| Tipos de cuantizacion | no disponible (Piper distribuye habitualmente ONNX en fp32/fp16/int8, pero no se confirma en la informacion proporcionada) |
| Idiomas soportados | persa/farsi (`fa`) |
| Licencia | no disponible |
| Formato de pesos | ONNX (compatible con Piper) |

## Arquitectura y entrenamiento

El modelo emplea VITS, una arquitectura end-to-end de síntesis de voz que combina un codificador de texto, un módulo de alineamiento monotónico (MAS) y un decodificador generativo basado en flujos normalizadores y un vocoder integrado. VITS permite generar audio de forma directa desde texto sin un pipeline separado de vocoder, lo que reduce la latencia y simplifica el despliegue. La exportación a ONNX y el empaquetado para Piper indican que el modelo está optimizado para inferencia en CPU con el runtime de Piper.

No se dispone de información sobre el conjunto de datos de entrenamiento, el número de horas de audio, la composición del corpus, la duración del entrenamiento ni si se aplicaron técnicas de ajuste como fine-tuning sobre un checkpoint base multilingüe. Tampoco hay datos sobre innovaciones técnicas adicionales más allá de las propias de VITS y de la exportación a ONNX. El nombre del modelo (`ava-connery-piper-vits-v2`) sugiere una segunda versión de una voz concreta, pero no se documenta en la información disponible qué cambios introduce respecto a la v1.

## Capacidades

- Síntesis de voz (text-to-speech) en persa/farsi a partir de texto de entrada.
- Generación de audio mediante VITS con vocoder integrado, sin pipeline separado.
- Inferencia local mediante Piper y ONNX, orientada a CPU y dispositivos de bajos recursos.
- Integración con la librería `piper` y la pipeline `text-to-speech` de Hugging Face.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión, audio de entrada ni modo de pensamiento (etiquetas think): es un modelo exclusivamente TTS.
- Capacidades multilingües: limitadas al persa/farsi según el campo de idiomas del repositorio.

## Casos de uso

- Lectura en voz alta de contenido web o documentos en persa: el modelo convierte texto persa en audio mediante Piper, lo que permite integrarlo en lectores de pantalla, extensiones de navegador o aplicaciones de accesibilidad que necesitan síntesis local sin conexión.
- Asistentes de voz para atención al cliente en persa: al ejecutarse en local con Piper, se puede desplegar en servidores modestos para generar respuestas habladas en centros de contacto, reduciendo la dependencia de APIs de TTS en la nube.
- Audiolibros y narración de artículos: el modelo puede sintetizar párrafos largos de texto persa para generar narraciones automatizadas en plataformas de contenido, con la ventaja de que el procesamiento ocurre en el propio entorno.
- Sistemas de navegación y avisos por voz en persa: integrado en dispositivos embebidos o aplicaciones móviles, Piper permite generar indicaciones habladas con baja latencia y sin conexión a internet.
- Accesibilidad para personas con discapacidad visual: el modelo puede servir como motor de lectura de pantalla para usuarios persa-hablantes, convirtiendo texto de interfaces y documentos en audio inteligible.
- Generación de voces para vídeos y contenido educativo: creadores de contenido en persa pueden usar el modelo para doblar o narrar material didáctico de forma local, evitando costes por carácter de servicios comerciales.
- Prototipado de interfaces conversacionales: desarrolladores que construyen chatbots en persa pueden emplear el modelo para añadir una capa de voz en fases de prueba, gracias a su integración con la librería Piper.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al tratarse de un modelo Piper en ONNX, la inferencia está pensada para ejecutarse en CPU; el consumo de memoria dependerá del tamaño real de los pesos, que no se detalla (el repositorio ocupa 6,4 GB en total, pero puede incluir múltiples artefactos).
- GPU recomendadas: no disponible. Piper no requiere GPU; puede ejecutarse en CPU. Si se desea aceleración, cualquier GPU con soporte ONNX Runtime serviría, pero no hay datos específicos.
- Cabe en GPU de consumo: previsiblemente sí, dado que los modelos Piper suelen ser ligeros, aunque no se confirma el tamaño de los pesos en la información proporcionada.
- Opciones de despliegue: Piper (librería `piper`), ONNX Runtime, y la pipeline `text-to-speech` de Hugging Face. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a modelos TTS de este tipo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. Como referencia cualitativa, otros modelos TTS en persa podrían incluir voces de Piper para farsi o modelos multilingües como XTTS de Coqui, pero no se aportan datos de parámetros, contexto, rendimiento ni licencia para establecer una comparativa rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hym-ai/ava-connery-piper-vits-v2 | no disponible | no aplica (TTS) | no disponible | no disponible | gated en Hugging Face |
| Alternativas TTS en persa | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan. Al ser un modelo entrenado para una voz concreta en persa, puede presentar sesgos de pronunciación, prosodia o cobertura léxica limitada a la variedad de persa representada en sus datos de entrenamiento.
- Riesgo de alucinación: en TTS, el riesgo se traduce en errores de pronunciación, omisiones o artefactos de audio en texto fuera del dominio de entrenamiento; no se dispone de evaluaciones al respecto.
- Limitaciones de contexto o idioma: el modelo está orientado exclusivamente al persa/farsi (`fa`). No se garantiza un rendimiento adecuado con texto en otros idiomas, mezclas de idiomas o caracteres especiales.
- Restricciones de licencia para uso comercial: la licencia no está disponible en la información proporcionada, por lo que no puede confirmarse si el uso comercial está permitido. Además, el acceso es restringido (gated) y requiere aceptar condiciones en Hugging Face.
- Caveats para producción: el repositorio ocupa 6,4 GB, lo que puede indicar artefactos adicionales o múltiples variantes; conviene inspeccionar el contenido antes de desplegar. No hay datos sobre calidad objetiva (MOS), latencia ni estabilidad, por lo que se recomienda evaluar el modelo con el dominio de texto previsto antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hym-ai/ava-connery-piper-vits-v2
- No se han encontrado otros enlaces relevantes (papers, blogs, repos, demos) en la información proporcionada.
