# mertturedu/mertvox

## Resumen
MertVox es un modelo de síntesis de voz (text-to-speech) derivado de openbmb/VoxCPM2, publicado por el usuario mertturedu en Hugging Face. Está orientado a la narración de historias (storytelling) y a la generación de voz multilingüe, y cubre 32 idiomas según las etiquetas del repositorio, que es el mismo conjunto de locales que soporta la base VoxCPM2. El repositorio ocupa 5,1 GB en formato safetensors y se distribuye bajo licencia Apache 2.0. No es un modelo entrenado desde cero: es un modelo de la familia VoxCPM2 adaptado o empaquetado para el caso de uso específico de storytelling.

El modelo es relevante ahora porque la generación de voz con calidad de narrador en contexto multilingüe sigue siendo un cuello de botella para aplicaciones de podcasts sintéticos, audiolibros y agentes conversacionales. Que se apoye en VoxCPM2 implica que hereda sus capacidades de TTS, mientras que MertVox añade un peso específico hacia tono narrativo. El acceso está restringido (gated), por lo que cualquier uso necesita aceptar las condiciones del autor en Hugging Face.

Los datos públicos son escasos: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no hay model card con detalles de arquitectura, datos de entrenamiento o benchmarks. Por tanto, las secciones que siguen indican explícitamente qué información no está disponible, sin inferencias no verificadas.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de openbmb/VoxCPM2) |
| Parámetros totales | no disponible (el repo ocupa 5,1 GB en safetensors) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantizaciones GGUF/INT8 no publicadas) |
| Idiomas soportados | 32: tr, en, es, pt, de, fr, it, ru, ar, ja, zh, id, my, da, nl, fi, el, he, hi, km, ko, lo, ms, no, pl, sw, sv, tl, th, vi |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
No se ha publicado información técnica sobre la arquitectura en el repositorio de MertVox. Las etiquetas indican que es un modelo base-adaptado de `openbmb/VoxCPM2` (campo `base_model: openbmb/VoxCPM2`), lo que sugiere una adaptación ligera de ajuste fino o LoRA sobre la base VoxCPM2 para el dominio de storytelling. No se detalla el número de tokens de entrenamiento, la composición del dataset, ni si se usaron técnicas de alineación como RLHF o DPO.

Los metadatos tampoco indican innovaciones técnicas concretas propias de MertVox más allá de la herencia de VoxCPM2. Cualquier afirmación sobre attention lineal, decodificación especulativa o mécanicas de streaming del vocoder sería especulativa y no se incluye.

## Capacidades
- Síntesis de voz (text-to-speech) en pipeline `text-to-speech`.
- Multilingüe en 32 idiomas, incluyendo turco, español, inglés, alemán, francés, italiano, ruso, árabe, japonés, chino, indonesio, hindi, coreano y vietnamita, entre otros.
- Orientación específica a narración de historias (etiqueta `storytelling`), con control de prosodia orientado a lectura expresiva.
- Generación de audio a partir de texto en formato de voz natural.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio de entrada o modo thinking.
- No se documenta clonación de voz ni control de emoción en la información disponible.

## Casos de uso
- Narración de audiolibros: el modelo está etiquetado como storytelling y puede leer capítulos completos de forma expresiva; encaja en pipelines que convierten EPUB/Markdown en audio narrado.
- Podcasts sintéticos multilingües: la cobertura de 32 idiomas permite producir el mismo guion en múltiples idiomas sin cambiar de modelo.
- Aprendizaje de idiomas: generación de material de escucha para idiomas con recursos reducidos (mu, sw, km, lo, my, tl), donde escasean locuciones profesionales.
- Locución para vídeo y publicidad: TTS para inserción en pipelines de edición, narrando guiones con un tono orientado a narración.
- Accesibilidad: lectura en voz alta de artículos y documentos para usuarios con discapacidad visual, con salida en el idioma del lector.
- Prototipado de asistentes conversacionales: integrar MertVox como capa TTS en un sistema de diálogo para pruebas de concepto antes de escalar a soluciones comerciales.
- Traducción hablada: combinar un traductor automático y MertVox para doblar contenido entre idiomas soportados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- El repo pesa 5,1 GB en safetensors, lo que sugiere un modelo en rango de miles de millones de parámetros (el espacio de pesos coincide con modelos de ~2-3 B en FP16), pero el dato exacto no está confirmado.
- VRAM estimada: no disponible de forma oficial. Un tamaño de 5,1 GB en FP16 sugiere que la inferencia en FP16 requiere aproximadamente 6 GB de VRAM, y en BF16 una cifra similar; para cuantización a 8 bits o 4 bits bajaría a rangos de 3-4 GB y 2 GB respectivamente, pero son estimaciones basadas en el tamaño del repo, no en documentación oficial.
- GPU recomendadas: no documentadas. Por rango de tamaño, sería viable en RTX 3090, RTX 4090, L4, A10G y, con cuantización, incluso en GPUs de 8 GB.
- Opciones de despliegue: no hay documentación de vLLM, llama.cpp, Ollama, TGI ni pipelines específicos de TTS más allá del `pipeline: text-to-speech` de Hugging Face. Se desconoce si VoxCPM2 dispone de integración con servidores TTS dedicados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MertVox | no disponible | no disponible | no disponible | Apache 2.0 | Gated en HF |
| openbmb/VoxCPM2 | no disponible | no disponible | no disponible | no disponible | no disponible |
| XTTS v2 (Coqui) | ~0,5 B aprox. | no disponible | no disponible | Coqui Public Model License | HF público |
| Bark (Suno) | ~0,8 B aprox. | no disponible | no disponible | MIT | HF público |
| Piper TTS | < 0,1 B por voz | no disponible | no disponible | MIT | GitHub público |

Nota: las cifras de modelos comparables son referencias aproximadas de sus proyectos originales; no se dispone de benchmarks comparativos publicados en el repositorio de MertVox.

## Limitaciones y advertencias
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validación por la comunidad.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de la descarga; no es un modelo de uso directo.
- No hay documentación de la model card: falta información sobre arquitectura, dataset, entrenamiento y evaluación.
- Licencia Apache 2.0 permite uso comercial, pero el acceso gated puede imponer condiciones adicionales que conviene revisar en la página del repo.
- Riesgo de alucinación no aplica del mismo modo que en LLM, pero sí puede aparecer inestabilidad prosódica, mala pronunciación en lenguas de pocos recursos y artefactos en textos largos; sin benchmarks, la calidad es desconocida.
- Idiomas de bajos recursos como lo, km, my, sw o mu: no hay evaluación pública de su calidad en estos idiomas.
- Sin clonación de voz ni control de emoción documentados, lo cual limita aplicaciones que requieran personalización de hablante.
- Fecha de creación muy reciente (2026-12-27): puede tratarse de un checkpoint preliminar sin validación.
- No se ha confirmado compatibilidad con cuantizaciones GGUF/Ollama.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/mertturedu/mertvox
- Modelo base: https://huggingface.co/openbmb/VoxCPM2
- Paper o blog: no disponible
- Repositorio de código: no disponible
- Demo: no disponible
