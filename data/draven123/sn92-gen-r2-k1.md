# draven123/sn92-gen-r2-k1

## Resumen

draven123/sn92-gen-r2-k1 es un modelo multimodal de tipo image-text-to-text derivado del modelo base MachinePulseAI/karpo-decision-31B, publicado por el usuario draven123 en Hugging Face. Con 31.273.088.876 parámetros totales (aproximadamente 31,3 mil millones) y un repositorio de 62,6 GB en formato safetensors, se distribuye bajo licencia Apache 2.0, aunque el acceso está restringido y requiere aceptar las condiciones en la plataforma. La nomenclatura del identificador sugiere una relación con el subnet 92 de Bittensor (sn92) y con el framework Reax, lo que apunta a un modelo entrenado o ajustado dentro de un pipeline de incentivos descentralizados.

El modelo emplea la arquitectura Gemma 4, según la etiqueta `gemma4` de Hugging Face, y está orientado a tareas conversacionales con entrada conjunta de imagen y texto. Su pipeline declarado es image-text-to-text, lo que implica que acepta imágenes y prompts de texto y genera respuestas textuales. La librería de referencia es transformers y los pesos se publican en safetensors, lo que facilita su carga con las herramientas estándar del ecosistema Hugging Face.

La relevancia de esta ficha es acotada: se trata de una publicación con 17 descargas y 0 likes, sin model card pública detallada ni datos de entrenamiento, benchmarks o idiomas declarados. Es un artefacto de un proceso de entrenamiento probablemente ligado a una competición o subnet de Bittensor, más que un modelo de propósito general con documentación de producción. Cualquier evaluación rigurosa debe partir de esa base: la información disponible es mínima y muchos parámetros quedan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 (transformer multimodal image-text-to-text, según etiqueta del repo) |
| Parametros totales | 31.273.088.876 (31,3 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | MachinePulseAI/karpo-decision-31B |
| Pipeline | image-text-to-text |
| Acceso | restringido (gated), requiere aceptar condiciones |
| Tamano del repo | 62,6 GB |
| Libreria | transformers |
| Descargas / likes | 17 / 0 |

## Arquitectura y entrenamiento

La etiqueta `gemma4` indica que el modelo se construye sobre la familia Gemma 4 de Google, una arquitectura transformer con capacidades multimodales de entrada imagen-texto. El número de parámetros (31,3 B) y el tamaño del repositorio (62,6 GB) son coherentes con pesos en precisión de 16 bits (bf16/fp16) para ese recuento, sin que se documente una variante cuantizada. No se dispone de información sobre el número de capas, dimensión oculta, cabezas de atención ni configuración del codificador visual.

El modelo deriva de MachinePulseAI/karpo-decision-31B, pero no se detalla en la información proporcionada qué tipo de ajuste se aplicó (SFT, DPO, RLHF u otro), ni el volumen o composición del dataset de entrenamiento. Las etiquetas `reax` y `bittensor-sn92` sugieren que el entrenamiento o el ajuste fino se realizó en el contexto de una subnet de Bittensor, probablemente mediante un proceso de evaluación por incentivos. No hay información sobre innovaciones técnicas como decodificación especulativa, atención lineal o modos de razonamiento explícito.

## Capacidades

- Generación de texto conversacional multi-turno, según la etiqueta `conversational`.
- Comprensión conjunta de imagen y texto (pipeline image-text-to-text): el modelo acepta una o varias imágenes junto con un prompt textual y produce una respuesta.
- Generación de descripciones, respuestas a preguntas sobre imágenes y tareas de grounding visual básico, derivadas del pipeline declarado.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`), lo que permite desplegarlo a través de Inference Endpoints de Hugging Face.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Asistencia conversacional con soporte visual: el modelo puede mantener un diálogo multi-turno en el que el usuario adjunta imágenes (capturas, fotos de producto, diagramas) y formula preguntas; es adecuado por su pipeline image-text-to-text y su naturaleza conversacional.
- Descripción automática de imágenes en catálogos: generar pies de foto y descripciones estructuradas para inventarios de e-commerce a partir de las imágenes de producto, aprovechando la entrada multimodal.
- Extracción de información de documentos escaneados: responder preguntas sobre facturas, tickets o formularios fotografiados, integrando el modelo en un pipeline de digitalización.
- Moderación de contenido visual asistida: clasificar o describir imágenes subidas por usuarios y generar un resumen textual para revisión humana, como paso previo a un sistema de moderación.
- Accesibilidad: generar descripciones textuales de imágenes para lectores de pantalla en aplicaciones web o móviles, con un modelo de 31 B desplegado en servidor.
- Prototipado de agentes visuales: usar el modelo como componente de percepción en un agente que recibe capturas de pantalla y debe responder en lenguaje natural, siempre que se valide previamente su calidad en ese dominio concreto.
- Evaluación comparativa en subnets de Bittensor: servir como checkpoint candidato en un pipeline de evaluación por incentivos, dado su origen en sn92.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 62,6 GB solo para los pesos, más overhead de activaciones y caché KV; en la práctica se necesitan 70-80 GB de VRAM para una inferencia cómoda.
- GPU recomendadas: A100 80 GB, H100 80 GB, o configuraciones multi-GPU (por ejemplo, 2× A100 40 GB con tensor parallelism). Una RTX 4090 de 24 GB no puede alojar los pesos en bf16.
- Cabe en GPU de consumo solo mediante cuantización agresiva (por ejemplo, 4 bits, ~16-18 GB), pero no se documentan variantes GGUF/AWQ/GPTQ oficiales; habría que generarlas a partir de los safetensors.
- Opciones de despliegue: transformers con accelerate para sharding multi-GPU, vLLM o TGI para serving de alto throughput (siempre que la arquitectura Gemma 4 multimodal esté soportada por la versión correspondiente), y llama.cpp/Ollama solo tras convertir los pesos a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Acceso |
|---|---|---|---|---|---|
| draven123/sn92-gen-r2-k1 | 31,3 B | no disponible | si (image-text-to-text) | Apache 2.0 | restringido (gated) |
| MachinePulseAI/karpo-decision-31B (base) | ~31 B | no disponible | no disponible | no disponible | no disponible |
| Familia Gemma 4 (modelos oficiales de Google) | variable (no disponible en la informacion) | no disponible | si en variantes multimodales | Gemma Terms of Use | publico |
| Alternativas open de ~30 B multimodales | no disponible | no disponible | si | variable | publico |

No se dispone de datos de rendimiento comparativo ni de especificaciones detalladas de los modelos de referencia en la información proporcionada.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de descargar los pesos.
- Documentación mínima: no hay model card con detalles de entrenamiento, datos, evaluación o limitaciones; cualquier uso en producción exige una evaluación propia.
- Idiomas no declarados: no se puede asumir un rendimiento multilingüe sin validación.
- Riesgo de alucinación: inherente a los modelos generativos de este tamaño; especialmente relevante en tareas de descripción de imágenes y extracción de datos de documentos, donde los errores pueden ser sutiles.
- Sesgos: no documentados; al derivar de un modelo base sin información sobre su dataset, no se pueden caracterizar los sesgos de género, raza, cultura o dominio.
- Licencia Apache 2.0 en los pesos publicados, pero el modelo base MachinePulseAI/karpo-decision-31B puede tener condiciones propias que conviene verificar antes de un uso comercial.
- Origen en una subnet de Bittensor: el checkpoint puede estar optimizado para las métricas de esa competición y no para uso general; su calidad fuera de ese dominio es desconocida.
- Sin variantes cuantizadas oficiales: desplegarlo en hardware de consumo requiere un proceso de cuantización propio y validación posterior.
- Fecha de creación declarada en 2026: conviene verificar la integridad y procedencia de los pesos antes de confiar en ellos.

## Enlaces

- Hugging Face: https://huggingface.co/draven123/sn92-gen-r2-k1
- Modelo base: https://huggingface.co/MachinePulseAI/karpo-decision-31B
- No se han encontrado en la información proporcionada papers, blogs, repositorios o demos adicionales.
