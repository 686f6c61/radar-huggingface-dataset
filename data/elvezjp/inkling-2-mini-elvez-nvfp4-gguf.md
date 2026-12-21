# elvezjp/Inkling-2-Mini-ELVEZ-NVFP4-gguf

## Resumen

Inkling-2-Mini-ELVEZ-NVFP4-gguf es una cuantización en formato GGUF del modelo multimodal Inkling-2-Mini, desarrollado originalmente por Thinking Machines y redistribuido por el usuario elvezjp en Hugging Face. Se trata de un modelo de tipo image-text-to-text, es decir, acepta imágenes y texto como entrada y genera texto como salida, con soporte para los idiomas japonés e inglés.

El modelo base cuenta con 26.197.792.256 parámetros (aproximadamente 26,2 mil millones) según los metadatos del Hub, y la cuantización emplea formatos NVFP4 y MXFP8, orientados a aceleración en hardware con soporte de precisión reducida (como GPU NVIDIA Blackwell o Apple Silicon con Metal). El repositorio ocupa 19,6 GB, lo que refleja una compresión significativa respecto a los pesos en precisión completa.

Su relevancia radica en que permite desplegar un modelo multimodal de gran tamaño en entornos con requisitos de memoria reducidos, manteniendo la licencia Apache 2.0 del modelo base. El acceso está restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face antes de descargarlo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 26.197.792.256 (según metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4, MXFP8 (formato GGUF) |
| Idiomas soportados | japonés (ja), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base Inkling-2-Mini en la información proporcionada. Los metadatos indican que se trata de un modelo multimodal de tipo image-text-to-text, con 26,2 mil millones de parámetros totales, pero no se especifica si emplea un transformer denso, una arquitectura MoE, ni detalles sobre el mecanismo de fusión de modalidades (vision encoder, projector, etc.).

Tampoco se dispone de datos sobre el proceso de entrenamiento: número de tokens, composición del dataset, uso de RLHF, DPO u otras técnicas de alineación. La cuantización NVFP4/MXFP8 realizada por elvezjp es una transformación post-entrenamiento orientada a reducir el tamaño de los pesos y acelerar la inferencia en hardware compatible, sin información pública sobre el impacto en precisión respecto al modelo original.

## Capacidades

- Generación de texto a partir de entradas multimodales (imagen + texto).
- Comprensión de imágenes combinada con instrucciones textuales (pipeline image-text-to-text).
- Conversación multi-turno (tag `conversational`).
- Soporte multilingüe limitado a japonés e inglés.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que sugiere integración con infraestructura de inferencia gestionada.
- No se dispone de información sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo de pensamiento (etiquetas think), visión avanzada, audio u otras capacidades específicas.

## Casos de uso

- Descripción y análisis de imágenes en inglés o japonés: el modelo puede recibir una imagen junto con una pregunta en texto y generar una respuesta descriptiva o analítica, adecuado para tareas de accesibilidad o catalogación de contenido visual.
- Atención al cliente multimodal: integración en chatbots que reciben capturas de pantalla o fotos de productos y responden en japonés o inglés, aprovechando la naturaleza conversacional del modelo.
- Extracción de información de documentos escaneados: procesamiento de facturas, formularios o recibos en japonés e inglés para extraer campos estructurados mediante prompting.
- Asistentes de soporte técnico con capturas de error: el usuario envía una captura de pantalla de un error y el modelo interpreta el contenido visual para sugerir diagnósticos.
- Moderación de contenido visual con contexto textual: clasificación de imágenes acompañadas de descripciones para detectar contenido inapropiado en plataformas con usuarios japoneses o angloparlantes.
- Generación de descripciones alternativas (alt text) para imágenes en sitios web bilingües japonés/inglés, mejorando la accesibilidad.
- Prototipado de aplicaciones de visión por computador conversacionales: gracias al formato GGUF y a la cuantización NVFP4/MXFP8, puede ejecutarse en estaciones de trabajo con GPU de gama alta o Apple Silicon para pruebas de concepto sin necesidad de infraestructura de servidor completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 19,6 GB en disco, por lo que se requiere al menos ~20 GB de memoria (VRAM o memoria unificada) para cargar los pesos cuantizados, más overhead para el contexto y el procesamiento de imágenes.
- GPU recomendadas: no se especifican modelos concretos en la información disponible. La cuantización NVFP4/MXFP8 sugiere hardware con soporte de formatos de precisión reducida (por ejemplo, GPU NVIDIA con soporte FP4 o Apple Silicon con Metal, según los tags `nvfp4`, `mxfp8` y `metal`).
- Cabe en GPU de consumo: potencialmente en GPU con 24 GB de VRAM (como RTX 4090) si el overhead de contexto lo permite, aunque no hay confirmación en la información proporcionada.
- Opciones de despliegue: al estar en formato GGUF, es compatible con llama.cpp y derivados como Ollama; el tag `endpoints_compatible` sugiere compatibilidad con infraestructura de endpoints gestionada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente sobre modelos comparables de la misma categoría (multimodales image-text-to-text de ~26B parámetros en japonés/inglés) en la información proporcionada para elaborar una comparativa rigurosa.

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Inkling-2-Mini-ELVEZ-NVFP4-gguf | 26,2B | no disponible | Apache 2.0 | GGUF (NVFP4/MXFP8) |
| Inkling-2-Mini (base) | 26,2B | no disponible | Apache 2.0 | no disponible |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se dispone de información sobre sesgos del modelo base ni del proceso de cuantización.
- Riesgo de alucinación: no cuantificado en la información disponible; como modelo generativo multimodal, es susceptible de generar descripciones inexactas de imágenes.
- Limitaciones de idioma: solo se declaran japonés e inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso al repositorio está restringido (gated) y requiere aceptar condiciones en Hugging Face.
- Caveats para producción: la cuantización NVFP4/MXFP8 puede degradar la precisión respecto al modelo base; no hay benchmarks publicados que cuantifiquen dicha degradación. La compatibilidad de hardware está limitada a plataformas con soporte de estos formatos. El repositorio tiene muy pocas descargas (6) y likes (0), lo que indica una validación comunitaria mínima.
- No se dispone de información sobre longitud de contexto, lo que dificulta planificar aplicaciones con entradas largas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/elvezjp/Inkling-2-Mini-ELVEZ-NVFP4-gguf
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
