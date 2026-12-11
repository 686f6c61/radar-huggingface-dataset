# Fysics-AI/OmniFysics-Captioner

## Resumen

OmniFysics-Captioner es un modelo multimodal desarrollado por Fysics-AI, construido sobre el modelo base Qwen/Qwen3-Omni-30B-A3B-Instruct. Su especialidad es la generacion de subtitulos densos y fisicamente fundamentados para video, con capacidad adicional de text-to-audio. El modelo resuelve el problema de describir escenas de video no solo a nivel semantico, sino incorporando razonamiento fisico: propiedades de materiales, dinámicas de movimiento, relaciones espaciales y plausibilidad de las interacciones representadas.

Con 31.719.205.488 parametros totales y una arquitectura heredada del stack Qwen3-Omni de tipo MoE (mezcla de expertos), el modelo se posiciona en la categoria de modelos multimodales de gran tamano orientados a tareas de grounding y captioning. Su relevancia actual radica en la combinacion de captioning de video con razonamiento fisico, un nicho poco cubierto por los modelos generalistas, y en su pipeline video-text-to-text, que permite integrarlo directamente en flujos de transformers.

El acceso al modelo esta restringido (gated) en Hugging Face y su licencia es apache-2.0-with-non-commercial, lo que limita el uso comercial sin autorizacion explicita. El repositorio ocupa 133.7 GB y los pesos se distribuyen en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_omni_moe (transformer multimodal con mezcla de expertos, heredada de Qwen3-Omni) |
| Parametros totales | 31.719.205.488 (~31.7 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles; el resto no disponible) |
| Licencia | apache-2.0-with-non-commercial |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-Omni-30B-A3B-Instruct |
| Pipeline | video-text-to-text |
| Tamano del repositorio | 133.7 GB |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

El modelo se apoya en la arquitectura qwen3_omni_moe del modelo base Qwen3-Omni-30B-A3B-Instruct, un transformer multimodal con mezcla de expertos disenado para procesar y generar contenido en multiples modalidades. La nomenclatura del modelo base sugiere aproximadamente 30 mil millones de parametros con unos 3 mil millones activos por token, aunque el dato de parametros activos no se ha publicado de forma explicita para este derivado. El tag text-to-audio indica que conserva la capacidad de generar audio ademas de texto, y el tag video-text-to-text confirma el procesamiento conjunto de video y texto.

No se dispone de informacion publica sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en el ajuste fino respecto al modelo base. La especializacion declarada en physical-reasoning y grounded-generation sugiere un ajuste orientado a tareas de descripcion fisicamente coherente, pero los detalles del corpus y del procedimiento de entrenamiento no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de subtitulos de video densos y descriptivos (video captioning).
- Razonamiento fisico sobre escenas: propiedades de materiales, dinámicas, causalidad e interacciones.
- Grounded generation: descripciones ancladas a elementos concretos de la escena.
- Generacion de audio a partir de texto (text-to-audio).
- Procesamiento multimodal video-text-to-text.
- Capacidades heredadas del modelo base Qwen3-Omni, cuyo detalle completo no se especifica en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo se declara ingles (en).

## Casos de uso

- Catalogacion de video en archivos audiovisuales: el modelo genera descripciones densas que permiten indexar y buscar contenido por propiedades fisicas de la escena, no solo por objetos.
- Accesibilidad audiovisual: produccion de audiodescripciones para personas con discapacidad visual, aprovechando tanto el captioning de video como la generacion de audio.
- Anotacion automatica para entrenamiento de modelos de vision: generacion de pares video-texto de alta calidad para datasets de investigacion en robotica y percepcion.
- Analisis de plausibilidad fisica en contenido sintetico: deteccion de inconsistencias en videos generados por IA, como objetos que flotan o colisiones mal resueltas.
- Supervision de sistemas roboticos: descripcion de secuencias de video de operaciones fisicas para validar que el comportamiento observado es fisicamente coherente.
- Investigacion en fisica intuitiva: generacion de anotaciones estructuradas sobre eventos fisicos para estudios de razonamiento en modelos y humanos.
- Moderacion y revision de contenido: descripcion detallada de escenas de video para pipelines de revision que requieren contexto fisico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~31.7 mil millones de parametros, en precision de 16 bits se requieren aproximadamente 63 GB solo para los pesos; en cuantizacion de 8 bits, unos 32 GB; en 4 bits, unos 16 GB (estimaciones teoricas, no confirmadas para este modelo).
- GPU recomendadas: A100 80 GB o H100 para inferencia en precision completa o media; multiples GPU para despliegues de produccion.
- Cabe en GPU de consumo: potencialmente en RTX 4090 (24 GB) con cuantizacion agresiva de 4 bits, aunque el procesamiento de video y audio anade overhead de memoria no cuantificado.
- Opciones de despliegue: transformers (libreria declarada); vLLM, llama.cpp, Ollama y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Acceso |
|---|---|---|---|---|---|
| OmniFysics-Captioner | ~31.7 B (MoE) | no disponible | Captioning de video con razonamiento fisico | apache-2.0-with-non-commercial | Gated |
| Qwen3-Omni-30B-A3B-Instruct | ~30 B (MoE) | no disponible | Multimodal generalista (texto, vision, audio) | no disponible | no disponible |
| Alternativas de captioning de video | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo ni de otras alternativas especificas de captioning fisico de video en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no comercial: apache-2.0-with-non-commercial restringe el uso comercial sin autorizacion expresa.
- Acceso restringido: requiere aceptar condiciones en Hugging Face antes de descargar los pesos.
- Idioma: solo se declara soporte de ingles; el rendimiento en castellano no esta verificado.
- Riesgo de alucinacion: como modelo generativo, puede describir elementos o propiedades fisicas inexistentes en el video.
- Sesgos: no se ha publicado informacion sobre sesgos conocidos.
- Contexto: la longitud de contexto no esta disponible, lo que dificulta planificar el procesamiento de videos largos.
- Madurez: el modelo tiene muy pocas descargas y likes, y fue creado en agosto de 2026, por lo que su validacion por la comunidad es limitada.
- Referencia a paper: el tag arxiv:2609.31714 apunta a una publicacion, pero su contenido no se ha verificado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Fysics-AI/OmniFysics-Captioner
- Modelo base: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
- Paper referenciado: https://arxiv.org/abs/2609.31714
