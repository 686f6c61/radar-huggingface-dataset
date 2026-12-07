# bambocher/Qwen3.5-2B-oQ6e-mtp

## Resumen

Qwen3.5-2B-oQ6e-mtp es una cuantización mixta del modelo Qwen3.5-2B, publicada por el usuario bambocher en Hugging Face. Se trata de una conversión de precisión mixta realizada con la herramienta oQ (oMLX v0.7.3), pensada para ejecutarse en el framework MLX de Apple sobre hardware Apple Silicon. El checkpoint conserva el modelo de lenguaje, la torre de visión y una cabeza MTP (multi-token prediction), lo que indica que el modelo base es multimodal y soporta decodificación especulativa.

El resultado es un checkpoint de 2.274 millones de parámetros lógicos almacenados en 2.142 GiB, con una media efectiva de 8,09 bits por peso. La mayor parte de los pesos (76,6 %) se guarda en 6 bits afín con grupo de 64, mientras que un 15 % permanece en BF16 y un 8,4 % se eleva a 8 bits. Esta distribución busca preservar la calidad en capas sensibles (probablemente atención y proyecciones de visión) mientras comprime agresivamente el resto.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de cuantización mixta poco habitual en el ecosistema MLX; por otro, sirve como referencia práctica para quien quiera desplegar un modelo multimodal de ~2B en un Mac. No obstante, la información pública es escasa: no hay model card del modelo base, no se declaran idiomas ni licencia, y no se han publicado benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5) con cabeza MTP; cuantización mixta oQ |
| Parametros totales | 2.274.069.824 (2,274B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Afín 6-bit grupo 64 (76,6 %), afín 8-bit grupo 64 (8,4 %), BF16 (15,0 %); media efectiva 8,09 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX) |
| Tamano del repo | 4,6 GB (checkpoint lógico 2,142 GiB) |
| Desglose por componente | LM 1,882B / 1,468 GiB; visión 0,331B / 0,617 GiB; cabeza MTP 0,061B / 0,057 GiB |
| Libreria | mlx |
| Fecha de creacion / actualizacion | 2026-10-20 / 2026-11-12 |

## Arquitectura y entrenamiento

El checkpoint es una cuantización, no un entrenamiento desde cero. La arquitectura subyacente corresponde a Qwen3.5 en su variante de 2B, un transformer multimodal que integra una torre de visión (0,331B parámetros) junto al modelo de lenguaje (1,882B) y una cabeza MTP de 0,061B. La presencia de MTP sugiere que el modelo base fue entrenado con objetivos de predicción multi-token, lo que habilita decodificación especulativa nativa y mejora el throughput en inferencia.

La cuantización se realizó con oQ (oMLX v0.7.3), que aplica precisión mixta por tensor: los pesos se asignan a 6 bits, 8 bits o BF16 según su sensibilidad. El resultado es un checkpoint de 2,142 GiB con media de 8,09 bits/peso. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens, ni si hubo RLHF o DPO; tampoco se documenta la composición del corpus multimodal. La model card solo indica que se re-cuantizó el 2026-11-12 con oMLX v0.7.3 y que los usuarios deben volver a descargar si tenían una copia anterior.

## Capacidades

- Generación de texto y razonamiento: al derivar de Qwen3.5, se espera capacidad de conversación multi-turno y razonamiento, aunque no hay evaluación publicada para esta cuantización.
- Procesamiento de visión: el checkpoint incluye una torre de visión de 0,331B parámetros, por lo que soporta entrada de imágenes (descripción, VQA, OCR), si bien la cuantización de esta torre a 6/8 bits puede degradar ligeramente la precisión.
- Decodificación especulativa: la cabeza MTP permite generar varios tokens por paso, reduciendo latencia en MLX.
- Multilingüismo: no disponible; no se declaran idiomas en la model card.
- Tool calling / function calling: no disponible para esta variante; dependerá del modelo base.
- Modo thinking: no disponible; no se documenta para esta cuantización.
- Ejecución local en Apple Silicon: diseñado para MLX, lo que permite inferencia en Mac con memoria unificada.

## Casos de uso

- Asistente local en Mac: desplegar el modelo con MLX en un MacBook con 16 GB o más de memoria unificada para conversación y análisis de documentos, aprovechando el tamaño reducido del checkpoint (2,1 GiB).
- Análisis de imágenes en local: usar la torre de visión para describir capturas, extraer texto de facturas o clasificar imágenes sin enviar datos a la nube, útil en entornos con requisitos de privacidad.
- Prototipado de pipelines multimodales: integrar el modelo en scripts de MLX para validar flujos de VQA o captioning antes de escalar a modelos mayores.
- Generación de texto con baja latencia: aprovechar la cabeza MTP para decodificación especulativa en aplicaciones interactivas (chat, autocompletado) donde la latencia importa.
- Educación e investigación: usar la cuantización como caso de estudio de precisión mixta y medir la degradación frente al modelo base en tareas controladas.
- Inferencia en dispositivos con memoria limitada: el tamaño de 2,1 GiB permite cargar el modelo junto a otros procesos en equipos con 8-16 GB, algo inviable con el checkpoint BF16 original (~4,5 GB).
- Evaluación de robustez de cuantización: comparar salidas de esta variante con el modelo base para detectar regresiones en visión o razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta métricas de almacenamiento (bits por peso y tamaño), no de calidad.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~2,5-3 GB para cargar el checkpoint en MLX, más overhead de activaciones y caché KV (dependiente del contexto, no documentado).
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) por el uso de MLX; no está pensado para CUDA.
- ¿Cabe en consumer GPU? No aplica en el sentido tradicional: requiere Apple Silicon. En Mac con 8 GB de memoria unificada podría caber, pero con margen ajustado; se recomienda 16 GB o más.
- Opciones de despliegue: MLX (librería `mlx`), oMLX; no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI, ya que el formato es safetensors MLX y no GGUF.
- Latencia y throughput: no disponibles; la cabeza MTP debería mejorar el throughput, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-2B-oQ6e-mtp (este) | 2,274B | no disponible | no disponible | safetensors MLX | Cuantización mixta 8,09 bits/peso, incluye visión y MTP |
| Qwen3.5-2B (base) | ~2,27B | no disponible | no disponible | safetensors | Referencia sin cuantizar; mayor tamaño (~4,5 GB) |
| Otros modelos ~2B cuantizados en MLX | ~1-3B | variable | variable | safetensors MLX | Alternativas genéricas; no se dispone de comparación directa publicada |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar si el uso comercial está permitido; hay que consultar la licencia del modelo base Qwen3.5-2B antes de desplegarlo en producción.
- Idiomas no declarados: se desconoce el soporte multilingüe real de esta variante.
- Riesgo de degradación por cuantización: el 76,6 % de los pesos está a 6 bits; tareas sensibles (matemáticas, visión fina, código) pueden degradarse frente al BF16.
- Alucinación: como todo modelo generativo, puede inventar contenido; no hay evaluaciones publicadas de fidelidad.
- Sesgos: no documentados; al no haber model card del autor original, no se conocen los sesgos del modelo base.
- Contexto desconocido: no se declara la longitud de contexto, lo que impide planificar cargas de trabajo con documentos largos.
- Ecosistema limitado: solo MLX; no hay GGUF ni compatibilidad con vLLM/TGI, lo que restringe el despliegue a Apple Silicon.
- Repo con pocas descargas (48) y sin likes: poca validación comunitaria; conviene verificar la integridad de los pesos antes de usarlos.
- Fecha de actualización: la model card indica una re-cuantización el 2026-11-12; las copias anteriores pueden diferir.

## Enlaces

- Hugging Face: https://huggingface.co/bambocher/Qwen3.5-2B-oQ6e-mtp
- Repositorio oQ / oMLX: https://github.com/jundot/omlx
- Modelo base Qwen3.5-2B: no disponible en la información proporcionada
- Paper o documentación de Qwen3.5: no disponible en la información proporcionada
- Demos o blogs adicionales: no disponible en la información proporcionada
