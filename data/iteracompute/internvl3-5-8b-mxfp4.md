# IteraCompute/InternVL3.5-8B-MXFP4

## Resumen

InternVL3.5-8B-MXFP4 es una cuantización de pesos en formato OCP MXFP4 (W4A16) del modelo multimodal InternVL3.5-8B de OpenGVLab, publicada por IteraCompute. El modelo original es un vision-language model de 8B parámetros basado en la arquitectura InternVLChatModel, capaz de procesar imágenes y texto para tareas de image-text-to-text. Esta versión cuantizada reduce el tamaño del artefacto de 15,88 GiB (BF16) a 6,38 GiB, lo que supone una compresión del 59,8 %.

El objetivo de esta versión es hacer viable la inferencia en una única GPU de consumo de 8-12 GB de VRAM, manteniendo en precisión nativa BF16/FP32 los módulos sensibles: el codificador visual InternViT, el conector visión-lenguaje (mlp1), los embeddings, el lm_head y las capas de normalización. Los pesos cuantizados se distribuyen en formato compressed-tensors compatible con vLLM, con 252 matrices lineales cuantizadas (3,44 GiB empaquetados) y 2,95 GiB de módulos protegidos sin tocar.

Es relevante ahora porque permite desplegar un VLM de 8B en hardware de consumo con un formato estándar (MXFP4) y una herramienta de cuantización ampliamente soportada (compressed-tensors), sin recurrir a formatos propietarios. La licencia Apache-2.0 se hereda del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | InternVLChatModel (transformer multimodal con codificador visual InternViT + conector mlp1) |
| Parametros totales | No disponible (el recuento de parámetros aparece sin verificar en la información de Hugging Face) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MXFP4 weight-only W4A16 (compressed-tensors); módulos sensibles en BF16/FP32 |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), 2 shards, 6,38 GiB |

## Arquitectura y entrenamiento

El modelo base OpenGVLab/InternVL3_5-8B sigue la arquitectura InternVLChatModel, un vision-language model que combina un codificador visual InternViT (`vision_model.*`) con un conector visión-lenguaje (`mlp1.*`) que proyecta las características visuales al espacio del modelo de lenguaje. La cuantización de IteraCompute es "architecture-aware": aplica MXFP4 únicamente a las 252 matrices lineales del backbone, dejando intactos en BF16/FP32 el codificador visual, el conector, los embeddings, el lm_head y las capas de normalización (2,95 GiB en total).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO en el modelo base en la información proporcionada. La cuantización se verificó mediante SQNR de reconstrucción por tensor offline (media de 18,910 dB, mínimo 17,97 dB, equivalente a un RMSE del 11,34 %), comprobación de integridad estructural y verificación de que no hay valores NaN/Inf. El modelo base está fijado a la revisión `9bb6a56ad9cc69db95e2d4eeb15a52bbcac4ef79`.

## Capacidades

- Generación de texto e image-text-to-text: procesa imágenes junto con texto para responder preguntas sobre el contenido visual.
- Comprensión visual y extracción de características: la etiqueta `feature-extraction` indica soporte para extraer representaciones.
- Conversación multi-turno (etiqueta `conversational`).
- Capacidades multilingües limitadas a inglés (en) y chino (zh).
- Compatibilidad con vLLM mediante el formato compressed-tensors.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, audio): no disponible en la información proporcionada.

## Casos de uso

- Respuesta a preguntas sobre documentos escaneados: el modelo procesa la imagen de una página y genera respuestas en inglés o chino; su tamaño de 6,38 GiB permite ejecutarlo localmente en una GPU de 8-12 GB.
- Asistencia visual en escritorio: integrado en aplicaciones de escritorio (por ejemplo, IteraBot) para describir capturas de pantalla o extraer texto de imágenes sin enviar datos a la nube.
- Moderación de contenido visual: clasificación y descripción automática de imágenes en pipelines de revisión, aprovechando la extracción de características del codificador visual.
- Prototipado de aplicaciones VLM en GPU de consumo: desarrollo y pruebas de aplicaciones multimodal en una RTX de 8-12 GB antes de escalar a hardware mayor.
- Análisis de gráficos e infografías: extracción de valores y tendencias de imágenes de gráficos en flujos de informes automatizados.
- Búsqueda multimodal: generación de descripciones y características de imágenes para indexación y recuperación en catálogos.
- Soporte a usuarios con capturas de error: en un chatbot técnico, el usuario adjunta una captura y el modelo identifica el error y sugiere pasos de resolución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor declara únicamente métricas de reconstrucción de la cuantización:

| Metrica | Valor |
|---|---|
| SQNR medio de reconstruccion | 18,910 dB |
| SQNR minimo | 17,97 dB |
| RMSE equivalente | 11,34 % |
| Matrices lineales cuantizadas | 252 (3,44 GiB empaquetados) |
| Modulos protegidos en BF16/FP32 | 2,95 GiB |

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto de pesos ocupa 6,38 GiB; con KV cache y activaciones, la GPU objetivo declarada es una unidad de 8-12 GB de consumo.
- GPU recomendadas: una única GPU de consumo de 8-12 GB (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4080); no se especifican GPU de datacenter recomendadas.
- Cabe en GPU de consumo: sí, según el autor, en GPUs de 8-12 GB.
- Opciones de despliegue: vLLM (soporte de compressed-tensors/MXFP4), transformers con `custom_code` y el pipeline `image-text-to-text`. No se mencionan llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / precision | Disponibilidad |
|---|---|---|---|---|---|
| InternVL3.5-8B-MXFP4 (este) | No disponible | No disponible | Apache-2.0 | MXFP4 W4A16, 6,38 GiB | Hugging Face (IteraCompute) |
| OpenGVLab/InternVL3_5-8B | No disponible | No disponible | Apache-2.0 | BF16, 15,88 GiB | Hugging Face (OpenGVLab) |
| InternVL3.5-8B-NVFP4 (IteraCompute) | No disponible | No disponible | Apache-2.0 | NVFP4 | Hugging Face (IteraCompute) |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a otras alternativas; la única comparación cuantitativa disponible es el tamaño del artefacto y la SQNR de reconstrucción.

## Limitaciones y advertencias

- La cuantización es weight-only W4A16 y no se ha evaluado a nivel de tarea: no hay afirmación de precisión de leaderboard más allá del modelo base; hay que ejecutar evaluación downstream en el hardware objetivo antes de producción.
- La SQNR de reconstrucción media es de 18,910 dB (mínimo 17,97 dB, RMSE del 11,34 %), lo que implica una pérdida de fidelidad de pesos apreciable en las capas cuantizadas.
- Idiomas limitados a inglés y chino; no hay soporte declarado de castellano.
- Sesgos conocidos del modelo base: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información disponible; al ser un VLM, la generación sobre imágenes puede producir descripciones incorrectas.
- Longitud de contexto no disponible, lo que impide valorar el límite de documentos o imágenes largas.
- Licencia Apache-2.0: permite uso comercial con las obligaciones de atribución correspondientes; la cuantización hereda la licencia del modelo base.
- Requiere `custom_code` de transformers y, para MXFP4, soporte de compressed-tensors en la pila de inferencia (por ejemplo, vLLM); verificar compatibilidad de versión.
- El aviso de la model card indica que la cuantización no ha sido validada con benchmarks de tarea, solo con integridad estructural y SQNR.

## Enlaces

- [IteraCompute/InternVL3.5-8B-MXFP4 en Hugging Face](https://huggingface.co/IteraCompute/InternVL3.5-8B-MXFP4)
- [Modelo base OpenGVLab/InternVL3_5-8B](https://huggingface.co/OpenGVLab/InternVL3_5-8B)
- [Edicion NVFP4](https://huggingface.co/IteraCompute/InternVL3.5-8B-NVFP4)
- [Hub de IteraCompute](https://huggingface.co/IteraCompute)
- [Proyecto compressed-tensors (vLLM)](https://github.com/vllm-project/compressed-tensors)
- [IteraCompute](https://iteracompute.com/)
- [Catalogo de modelos de IteraCompute](https://iteracompute.com/models/)
- [IteraBot Desktop](https://iteracompute.com/harness/)
- [IteraBot en Microsoft Store](https://apps.microsoft.com/detail/9MT45W3LQC6N)
- [Documentacion de la API de IteraCompute](https://iteracompute.com/docs.html)
