# IteraCompute/InternVL2-1B-MXFP4

## Resumen

InternVL2-1B-MXFP4 es una cuantización arquitectura-consciente en formato OCP MXFP4 (perfil W4A16, implementada con `compressed-tensors`) del modelo visión-lenguaje InternVL2-1B de OpenGVLab. La publica IteraCompute, que comprime los pesos originales en bfloat16 de 1,75 GiB a 1,26 GiB (-28,0 %), preservando en BF16/FP32 las partes sensibles: el codificador visual InternViT (`vision_model.*`), el conector visión-lenguaje (`mlp1.*`), los embeddings, `lm_head` y las normalizaciones.

El objetivo es el despliegue en hardware de borde: el repositorio apunta a una única GPU de 2-4 GB de VRAM o a un portátil. El modelo base es un VLM conversacional de 1.000 millones de parámetros con soporte de inglés y chino, licencia MIT heredada del modelo original y pipeline `image-text-to-text`.

Es relevante ahora porque la cuantización FP4 estándar (MXFP4, integrada en vLLM vía `compressed-tensors`) permite ejecutar modelos multimodales en GPUs de consumo y de borde sin reentrenamiento, con una pérdida de reconstrucción medida (SQNR medio de 18,852 dB) y sin afirmaciones de rendimiento downstream por parte del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | InternVLChatModel (VLM: codificador visual InternViT + conector MLP + LLM) |
| Parametros totales | 1B (modelo base InternVL2-1B; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MXFP4 W4A16 (`compressed-tensors`), 168 matrices lineales cuantizadas (0,18 GiB empaquetados); 1,08 GiB de módulos sensibles en BF16/FP32 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | MIT (heredada de OpenGVLab/InternVL2-1B) |
| Formato de pesos | safetensors (1 shard, 1,26 GiB) |

## Arquitectura y entrenamiento

El modelo es una cuantización *weight-only* derivada de OpenGVLab/InternVL2-1B (revisión fijada `0d75ccd166b1d0b79446ae6c5d1a4a667f1e6187`). La arquitectura original es la de InternVL2: un codificador visual InternViT seguido de un conector MLP (`mlp1.*`) que proyecta las características visuales al espacio del modelo de lenguaje, más un LLM de 1B parámetros. El proceso de cuantización de IteraCompute deja intactos el codificador visual, el conector, los embeddings, `lm_head` y las capas de normalización, y aplica MXFP4 únicamente a 168 matrices lineales del bloque de lenguaje.

No se dispone de información sobre los datos de entrenamiento del modelo base (tokens, composición del dataset, uso de RLHF o DPO) ni sobre innovaciones técnicas como decodificación especulativa o attention lineal. La cuantización se verificó mediante comprobaciones offline de SQNR por tensor (media 18,852 dB, mínimo 17,73 dB, equivalente a RMSE 11,41 %), integridad estructural, ausencia de valores NaN/Inf y sumas SHA-256 publicadas.

## Capacidades

- Generación de texto conversacional a partir de imágenes y texto (pipeline `image-text-to-text`).
- Comprensión de imágenes: descripción, respuesta a preguntas visuales y diálogo multimodal multiturno.
- Extracción de características (`feature-extraction` en las etiquetas del repositorio).
- Soporte multilingüe limitado a inglés y chino.
- Compatibilidad con vLLM mediante el formato `compressed-tensors`, y con Transformers con `custom_code`.
- No hay evidencia en la información disponible de tool calling, function calling, modo de razonamiento, capacidades de audio o razonamiento agéntico multi-paso.

## Casos de uso

- Asistente visual en portátil o dispositivo de borde: con 1,26 GiB de pesos y un objetivo de GPU de 2-4 GB, el modelo cabe en GPUs integradas o de consumo para describir capturas, documentos escaneados o fotos sin conexión a la nube.
- Atención al cliente con soporte de imágenes: clasificación y respuesta a consultas donde el usuario adjunta una captura de pantalla o un recibo; el tamaño reducido permite desplegarlo en un contenedor junto al resto del stack.
- Accesibilidad: descripción automática de imágenes de baja latencia en aplicaciones de escritorio, con la ventaja de ejecutarse localmente y no enviar contenido sensible a terceros.
- Procesamiento de documentos en lotes pequeños: extracción de texto de formularios o etiquetas fotografiadas en entornos con recursos limitados.
- Prototipado e investigación en VLMs: el formato `compressed-tensors` permite cargar el modelo en vLLM con soporte FP4 y comparar el impacto de la cuantización frente al BF16 original con poco consumo de memoria.
- Demostraciones educativas y notebooks: el tamaño del repositorio (1,4 GB) hace viable descargarlo y ejecutarlo en entornos de desarrollo modestos.
- Moderación o verificación visual básica embebida en pipelines locales, donde no se requiere exactitud de un modelo de mayor escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El `model-index` del modelo declara una lista de resultados vacía y el autor indica explícitamente que no se afirma ningún rendimiento de precisión a nivel de tarea más allá del modelo base upstream; recomienda evaluar downstream en el hardware objetivo antes de producción. El único dato cuantitativo publicado es la fidelidad de reconstrucción de pesos: SQNR medio de 18,852 dB (mínimo 17,73 dB, RMSE equivalente al 11,41 %).

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 1,26 GiB (1,35 GB); con activaciones y caché KV, se recomienda un margen total de 2-4 GB, que es el objetivo declarado por el autor.
- GPU recomendadas: no se indican modelos concretos; el repositorio señala "1x 2-4 GB Edge GPU / Laptop".
- GPU de consumo: por el tamaño de pesos, es compatible con GPUs de portátil y de escritorio de gama de entrada con al menos 2-4 GB de VRAM; la ejecución en FP4 puede requerir soporte de kernels MXFP4 según el backend.
- Opciones de despliegue: vLLM (etiquetado en el repositorio), Transformers con `custom_code`; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InternVL2-1B-MXFP4 (este) | VLM 1B (cuantizado MXFP4) | No disponible | Sin benchmarks publicados; SQNR 18,852 dB | MIT | Hugging Face (IteraCompute) |
| OpenGVLab/InternVL2-1B (BF16) | VLM 1B | No disponible | Modelo base de referencia; sin datos en la información proporcionada | MIT | Hugging Face (OpenGVLab) |
| IteraCompute/InternVL2-1B-NVFP4 | VLM 1B | No disponible | No disponible | MIT | Hugging Face (IteraCompute) |

No se dispone de datos suficientes en la información proporcionada para comparar con otros modelos de la misma categoría (por ejemplo, otros VLMs de ~1B); los parámetros de contexto y rendimiento de las alternativas no están disponibles.

## Limitaciones y advertencias

- La cuantización MXFP4 introduce pérdida de fidelidad de pesos (RMSE equivalente del 11,41 % en la reconstrucción); no se han publicado evaluaciones de tarea que cuantifiquen la degradación real de precisión.
- El autor declara explícitamente que no se afirma ningún resultado de benchmark downstream; debe evaluarse en el caso de uso concreto antes de producción.
- Idiomas limitados a inglés y chino; el castellano no está soportado oficialmente.
- Como todo LLM, el modelo base es susceptible de alucinación; la cuantización puede agravarla en entradas visuales ambiguas.
- Los sesgos conocidos del modelo base no están documentados en la información disponible.
- Requiere `trust_remote_code` en Transformers (`custom_code` en las etiquetas), lo que implica ejecutar código del repositorio.
- La longitud de contexto no está documentada en la información disponible y puede ser inferior a la del modelo base si la cuantización altera el pipeline de posición.
- Licencia MIT: permite uso comercial con atribución, pero debe mantenerse el aviso de licencia del proyecto upstream.
- El repositorio se creó y actualizó el mismo día (1 de enero de 2027) con 0 descargas y 0 likes: no hay evidencia de validación comunitaria.
- El autor menciona servicios propios (API de pago, IteraBot) en la model card; no afectan a la licencia del modelo pero deben considerarse al evaluar dependencias.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/InternVL2-1B-MXFP4
- Modelo base: https://huggingface.co/OpenGVLab/InternVL2-1B
- Variante NVFP4: https://huggingface.co/IteraCompute/InternVL2-1B-NVFP4
- Hub de IteraCompute: https://huggingface.co/IteraCompute
- Formato compressed-tensors (vLLM): https://github.com/vllm-project/compressed-tensors
- Web de IteraCompute: https://iteracompute.com/
- Catálogo de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
- Documentación de la API: https://iteracompute.com/docs.html
- Releases de IteraBot en GitHub: https://github.com/IteraCompute/IteraBot-Releases
