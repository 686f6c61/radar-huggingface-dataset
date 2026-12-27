# c4tdr0ut/TEST

## Resumen

TEST es un ajuste fino (finetune) multimodal del modelo Gemma 3 de 12 000 millones de parámetros, publicado por el usuario c4tdr0ut bajo licencia Apache 2.0. El modelo parte de `grimjim/gemma-3-12b-it-norm-preserved-biprojected-abliterated`, una variante "abliterated" (con las capas de rechazo suprimidas) del Gemma 3 12B instruct original de Google, que ha sido posteriormente reentrenada con la librería Unsloth y TRL de Hugging Face.

La ficha se centra en un modelo de la familia Gemma 3 orientado a tareas de image-text-to-text (comprensión de imagen y texto) y generación de texto conversacional. El repositorio ocupa 53,5 GB e incluye pesos en safetensors y GGUF, lo que facilita su despliegue tanto en infraestructura GPU como en entornos de inferencia local con llama.cpp.

Es relevante porque ejemplifica el ecosistema de finetunes comunitarios de Gemma 3: una arquitectura de vanguardia de Google, liberada con licencia permisiva (Apache 2.0 en esta variante), que la comunidad reentrena y cuantiza para tareas específicas. No obstante, al tratarse de un repositorio con 0 descargas y 0 likes, debe considerarse un modelo experimental sin validación pública.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 3, image-text-to-text) |
| Parámetros totales | 12 000 millones (según nombre del modelo base; no verificado en el repo) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF (incluido en el repo); otras no disponibles |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 3 12B de Google, un transformer multimodal con codificador de visión integrado, diseñado para tareas de image-text-to-text y generación de texto conversacional. El modelo base intermedio (`grimjim/gemma-3-12b-it-norm-preserved-biprojected-abliterated`) es una variante "abliterated" que modifica las representaciones internas para eliminar la tendencia al rechazo, conservando las normas (norm-preserved) y aplicando proyecciones biproyectadas.

Sobre esa base, c4tdr0ut realizó un ajuste fino adicional utilizando Unsloth (que acelera el entrenamiento aproximadamente 2x) junto con la librería TRL de Hugging Face. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO en este finetune. El pipeline declarado es `image-text-to-text` y las etiquetas incluyen `text-generation-inference` y `transformers`. Tampoco se documentan innovaciones técnicas específicas más allá de la base Gemma 3 y el método de abliteración heredado.

## Capacidades

- Generación de texto conversacional con modo instruct.
- Comprensión de imagen y texto (image-text-to-text): descripción de imágenes y razonamiento visual.
- Razonamiento y matemáticas básicas, heredadas de Gemma 3.
- Generación y análisis de código (capacidad no verificada específicamente en este finetune).
- Soporte de tool calling / function calling: no confirmado en la información disponible, aunque la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia.
- Capacidades multilingües limitadas: el modelo declara únicamente inglés (`en`).
- Modo conversacional con plantilla de chat de Gemma 3 (no detallada).
- Nota: al ser una variante abliterated, se espera una menor tendencia al rechazo, aunque esto no está validado en el repositorio.

## Casos de uso

- Atención al cliente multimodal: el modelo puede procesar capturas de pantalla o fotos enviadas por usuarios y responder en inglés con contexto conversacional, aunque la ventana de contexto no está documentada y debe verificarse.
- Análisis de documentos con imágenes: extracción de información de facturas, formularios o gráficos escaneados, combinando el codificador de visión de Gemma 3 con generación de texto.
- Asistentes de accesibilidad: descripción automática de imágenes para usuarios con discapacidad visual, aprovechando el pipeline image-text-to-text.
- Generación de código asistida en inglés: integración en editores o pipelines CI/CD, sujeta a verificación previa de calidad dado que el modelo no ha sido evaluado en benchmarks públicos.
- Prototipado de aplicaciones de visión conversacional: ejemplos con transformers y TGI, aprovechando la etiqueta `endpoints_compatible` para servir el modelo detrás de una API compatible.
- Experimentación en entornos con recursos limitados: la inclusión de pesos GGUF permite probar el modelo en GPU de consumo mediante llama.cpp u Ollama, aunque el rendimiento real no está medido.
- Investigación sobre modelos abliterated: análisis comparativo del impacto de la supresión de rechazo en modelos Gemma 3 de 12B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; el repo ocupa 53,5 GB, lo que sugiere múltiples formatos y cuantizaciones. Para un modelo de ~12B, una cuantización GGUF de 4 bits requiere aproximadamente 8-10 GB de VRAM, y en precisión completa (bf16) alrededor de 24 GB, aunque estos valores son estimaciones estándar y no se han confirmado en el repo.
- GPU recomendadas: no documentadas en la información proporcionada; por el tamaño de un modelo de 12B, serían habituales A100, H100, L40S o RTX 4090, pero no se especifica.
- Cabe en GPU de consumo: probablemente sí en tarjetas con 24 GB (p. ej. RTX 3090/4090) usando cuantización; no verificado en el repositorio.
- Opciones de despliegue: transformers (librería declarada), TGI (etiqueta `text-generation-inference`), llama.cpp/Ollama por los pesos GGUF, y Unsloth para entrenamiento/inferencia optimizada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Multimodal | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 3 12B IT (Google) | ~12B | No disponible en esta búsqueda | Gemma Terms | Sí | Público |
| grimjim/gemma-3-12b-it-norm-preserved-biprojected-abliterated | ~12B | No disponible | Apache 2.0 | Sí | Público |
| c4tdr0ut/TEST | ~12B (no verificado) | No disponible | Apache 2.0 | Sí | 0 descargas |

La comparativa se limita a modelos de la misma familia, ya que no se dispone de datos de rendimiento de benchmarks. La principal diferencia respecto al Gemma 3 12B IT original es la abliteración (menor rechazo) y la licencia Apache 2.0 en lugar de los términos de uso de Gemma; respecto al modelo base de grimjim, c4tdr0ut añade un finetune adicional con Unsloth/TRL cuyo dataset no está documentado.

## Limitaciones y advertencias

- Riesgo elevado de alucinación: es un finetune comunitario sin evaluación pública; no hay benchmarks ni validación de calidad.
- La variante abliterated elimina mecanismos de rechazo, lo que puede aumentar la probabilidad de generar contenido inapropiado o sesgado y debe filtrarse en producción.
- El modelo solo declara inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- No se documenta la longitud de contexto efectiva, lo que dificulta planificar casos de uso con conversaciones o documentos largos.
- Licencia Apache 2.0 declarada en el repo, pero al derivar de Gemma 3 conviene verificar la compatibilidad con los términos originales de Google antes de uso comercial.
- El recuento de parámetros no está verificado oficialmente; no debe inferirse el tamaño exacto de los pesos ni la VRAM a partir del tamaño del repositorio (53,5 GB).
- Repositorio con 0 descargas y 0 likes: sin señales de uso o mantenimiento de la comunidad.
- No se confirma soporte de tool calling, agentes ni razonamiento multi-paso; estas capacidades, si existen, provienen únicamente de la familia Gemma 3 original.

## Enlaces

- Hugging Face: https://huggingface.co/c4tdr0ut/TEST
- Modelo base: https://huggingface.co/grimjim/gemma-3-12b-it-norm-preserved-biprojected-abliterated
- Unsloth (GitHub): https://github.com/unslothai/unsloth
- TRL (Hugging Face): https://huggingface.co/docs/trl
- Gemma 3 (Google): no se proporcionó enlace en la información disponible.
