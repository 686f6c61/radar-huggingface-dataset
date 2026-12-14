# GUIAgentt/kormo-stage2-vlm

## Resumen

Kormo-stage2-vlm es un modelo multimodal de tipo imagen-texto-a-texto desarrollado por GUIAgentt, publicado en Hugging Face con acceso restringido (gated). Se distribuye en formato safetensors bajo el identificador de arquitectura `kormo_q35v` y cuenta con aproximadamente 11,2 mil millones de parámetros según los metadatos del Hub. El modelo está orientado a conversación multimodal con soporte de coreano e inglés.

La ficha pública no incluye model card descriptiva, por lo que la mayor parte de los detalles técnicos (contexto, datos de entrenamiento, cuantizaciones, benchmarks) no están disponibles en la información proporcionada. Su relevancia actual radica en ser un checkpoint multimodal de la serie Kormo, con pipeline `image-text-to-text` y licencia de tipo "other" que requiere aceptación de condiciones antes de su descarga.

El repositorio ocupa 22,4 GB, lo que es coherente con pesos en precisión alta (probablemente bf16 o fp16) para un modelo de ~11B parámetros, aunque no se especifica el formato exacto de cuantización ni el tipo de visión encoder.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (identificador de arquitectura en el Hub: `kormo_q35v`) |
| Parametros totales | ~11,2 mil millones (11.212.634.864 según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se ha publicado información detallada sobre la arquitectura interna en la información disponible. El identificador `kormo_q35v` sugiere una arquitectura propia de la familia Kormo, pero no se especifica si se trata de un transformer denso, un modelo híbrido o una variante MoE. El pipeline declarado es `image-text-to-text`, lo que implica la presencia de un codificador visual acoplado a un modelo de lenguaje, aunque no se detallan los componentes concretos (tipo de vision encoder, resolución de entrada, mecanismo de proyección multimodal).

Tampoco hay datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas como decodificación especulativa o atención lineal. El nombre "stage2" sugiere una segunda fase de entrenamiento (posiblemente ajuste multimodal sobre un modelo base de texto), pero esta interpretación no está confirmada en la información proporcionada.

## Capacidades

- Generación de texto conversacional en coreano e inglés.
- Procesamiento de imágenes como entrada (pipeline `image-text-to-text`), lo que permite responder preguntas sobre contenido visual.
- Modo conversacional multi-turno (etiqueta `conversational` en el Hub).
- Capacidades de razonamiento visual y descripción de imágenes: no confirmadas explícitamente, pero plausibles dado el pipeline declarado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas a coreano e inglés según las etiquetas del Hub.
- Modo de razonamiento explícito (etiquetas think): no disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Atención al cliente multimodal en coreano: el modelo puede gestionar conversaciones multi-turno en las que el usuario adjunta capturas de pantalla, recibos o fotos de productos, respondiendo en coreano o inglés. Es adecuado por su pipeline `image-text-to-text` y su soporte nativo de ambos idiomas.
- Extracción de información de documentos escaneados: integrado en un pipeline de OCR asistido donde el modelo recibe una imagen de factura o formulario y devuelve campos estructurados en texto, aprovechando su naturaleza imagen-texto.
- Asistencia a usuarios con discapacidad visual: descripción de escenas o lectura de texto en imágenes en coreano e inglés, con respuestas conversacionales.
- Moderación de contenido visual en plataformas: clasificación y descripción de imágenes subidas por usuarios para detectar contenido inapropiado, usando el modelo como primer filtro antes de revisión humana.
- Soporte técnico con capturas de error: el usuario envía una captura de pantalla de un error y el modelo interpreta el mensaje y sugiere pasos de resolución en coreano.
- Análisis de productos en comercio electrónico: generación automática de descripciones y atributos a partir de fotos de producto, en coreano para el mercado local.
- Asistente educativo multimodal: explicación de diagramas, gráficos o ejercicios fotografiados, con respuestas en inglés o coreano según el idioma del estudiante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 22-24 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 32-40 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: ~12-13 GB de pesos, viable en GPUs de 24 GB (RTX 4090, A5000) con margen ajustado.
- VRAM estimada en cuantización de 4 bits: ~6-7 GB de pesos, viable en GPUs consumer de 12-16 GB (RTX 4070 Ti, RTX 4080) siempre que existan pesos GGUF/AWQ disponibles (no confirmados).
- GPU recomendadas para producción: A100 40/80 GB, H100, L40S; para desarrollo: RTX 4090 o A6000.
- Cabe en GPU consumer: previsiblemente sí en cuantización de 4-8 bits, aunque no se han publicado pesos cuantizados en la información disponible.
- Opciones de despliegue: vLLM, TGI o llama.cpp si se generan pesos GGUF; no se confirma compatibilidad con Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kormo-stage2-vlm | ~11,2B | no disponible | ko, en | other (gated) | Hugging Face, acceso restringido |
| Qwen2-VL-7B | ~8,3B | 32K (aprox., según documentación pública) | multilingüe | Apache 2.0 (según documentación pública) | Hugging Face, abierto |
| InternVL2-8B | ~8B | hasta 4K-8K según configuración | multilingüe | MIT (según documentación pública) | Hugging Face, abierto |
| Llama-3.2-11B-Vision | ~11B | 128K (según documentación pública) | en principalmente | Llama 3.2 Community License | Hugging Face, gated |

Nota: los datos de los modelos comparables provienen de conocimiento general y no de la información proporcionada en esta búsqueda; se incluyen únicamente como referencia orientativa. Kormo-stage2-vlm destaca por su enfoque específico en coreano, pero carece de documentación pública que permita comparar rendimiento real.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo; esto puede impedir su uso en pipelines automatizados sin gestión previa de credenciales.
- Licencia "other": no se especifican los términos exactos; es imprescindible revisar el acuerdo asociado antes de cualquier uso comercial.
- Ausencia de model card: no hay información sobre datos de entrenamiento, sesgos, mitigaciones ni evaluación, lo que dificulta una evaluación rigurosa.
- Idiomas limitados a coreano e inglés: no hay evidencia de soporte para español u otros idiomas.
- Riesgo de alucinación: no evaluado ni documentado; en tareas visuales y conversacionales debe asumirse un riesgo estándar de generación incorrecta.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto: no se especifica la longitud máxima de contexto, lo que impide planificar aplicaciones con documentos largos o conversaciones extensas.
- Caveat para producción: sin benchmarks públicos ni detalles de arquitectura, no se recomienda su despliegue en producción sin una evaluación interna previa.

## Enlaces

- Hugging Face: https://huggingface.co/GUIAgentt/kormo-stage2-vlm
