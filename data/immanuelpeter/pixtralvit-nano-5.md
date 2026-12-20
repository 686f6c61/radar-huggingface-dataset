# immanuelpeter/PixtralViT-Nano-5

## Resumen

PixtralViT-Nano-5 es un paquete de pesos que extrae el codificador de visión (Tower) y el proyector (Projector) del modelo multimodal NemoChonk Nano 95B-A7B Preview de Mistral AI, publicado por el usuario immanuelpeter en Hugging Face. No es un modelo de lenguaje completo: es un adaptador de extracción de características visuales que reempaqueta 276 tensores del checkpoint original en nombres compatibles con la implementación `PixtralVisionModel` de Transformers.

El componente principal es un ViT de 30 bloques con dimensión oculta 2048, 16 cabezas de atención de 128 dimensiones, SwiGLU de 6144 y normalización RMSNorm, que procesa parches de 14 píxeles con RoPE axial 2D y sin token de clase. El proyector comprime los tokens visuales mediante un merge 2x2 de parches y dos capas lineales que proyectan de 8192 a 2048 y de 2048 a 3072, produciendo embeddings de 3072 dimensiones listos para alimentar un LLM multimodal.

Su relevancia es práctica: permite reutilizar el codificador visual de un modelo Mistral multimodal de forma aislada, sin cargar el modelo de lenguaje de 95B parámetros, lo que facilita la extracción de características de imagen en pipelines de visión por computador, sistemas de recuperación multimodal o experimentos de investigación. El repositorio incluye verificación de paridad tensor a tensor frente al checkpoint padre y un script de exportación reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT (PixtralVisionModel) con 30 bloques, atencion con RoPE axial 2D, SwiGLU y RMSNorm; proyector MLP con patch merger 2x2 |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; el repo ocupa 3.3 GB en BF16) |
| Parametros activos | No aplica (no es MoE; el modelo padre es MoE A7B, pero este paquete solo contiene vision) |
| Longitud de contexto | No disponible (no es un modelo de texto; a 448 px produce 1.024 tokens de Tower y 256 tokens proyectados) |
| Tipos de cuantizacion | No disponible (pesos distribuidos en BF16; no se documentan variantes GGUF o int8) |
| Idiomas soportados | No disponibles (modelo de vision, sin capacidades linguisticas propias) |
| Licencia | Mistral 5 Ecosystem Open-Weight License (pesos); MIT (codigo Python) |
| Formato de pesos | safetensors (`model.safetensors` con 272 tensores, `projector.safetensors` con 4 tensores) |

## Arquitectura y entrenamiento

La Tower es un transformer de vision con 30 bloques, ancho 2048, 16 cabezas de 128 dimensiones, MLP SwiGLU de 6144 y RMSNorm con epsilon 1e-5. Usa parches de 14 píxeles, RoPE axial 2D en lugar de embeddings posicionales aprendidos, y no incluye token de clase ni normalización final. El Projector aplica RMSNorm(2048), un patch merge 2x2 que eleva la dimensión a 8192, una capa lineal 8192→2048, otra 2048→3072, activación GELU con aproximación tanh y una capa lineal final 3072→3072, todo sin sesgos. A 448 píxeles, la Tower produce 1.024 tokens de ancho 2048, el merge los reduce a 256 tokens de ancho 2048 y la proyección final entrega 256 tokens de ancho 3072.

No se documenta el entrenamiento propio de este paquete: los pesos se exportan del checkpoint padre mistralai/NemoChonk-Nano-95B-A7B-Preview mediante un script que lee por rangos los 276 tensores de visión del shard indicado por el índice fijado, los renombra a la nomenclatura HF de Pixtral y reordena las cabezas de `wq` y `wk` de pares rotatorios intercalados a orden rotate-half. La validación compara los 276 tensores con el padre usando `torch.equal` y verifica que las salidas de Tower, merge y proyección coinciden en FP32 y BF16 a 448 y 1540 píxeles.

## Capacidades

- Extracción de características de imagen: genera embeddings visuales de 3072 dimensiones a partir de imágenes de entrada.
- Tokenización visual con compresión 2x2: reduce el número de tokens en un factor de 4 antes de la proyección.
- Procesamiento a resolución variable: validado a 448 y 1540 píxeles, con número de tokens proporcional al área.
- Compatibilidad con la API `PixtralVisionModel` y `PixtralImageProcessor` de Transformers.
- No incluye generación de texto, razonamiento, código, matemáticas, tool calling, agentes, capacidades multilingües, visión generativa, audio ni modo de razonamiento: es exclusivamente un codificador de características.
- No soporta chat ni conversación multi-turno por sí mismo; requiere acoplarse a un LLM para tareas multimodales completas.

## Casos de uso

- Recuperación multimodal (image-text retrieval): extraer embeddings de 3072 dimensiones de imágenes de un catálogo y combinarlos con embeddings de texto de un modelo aparte para búsqueda por similitud vectorial, aprovechando que el proyector ya está alineado con el espacio del LLM del padre.
- Indexación de bases de datos de imágenes: procesar lotes de imágenes con el codificador aislado y almacenar los vectores en un motor como FAISS o pgvector, sin cargar el modelo de lenguaje de 95B.
- Preprocesamiento para pipelines VLM: usar la Tower y el Projector como etapa previa a un LLM multimodal propio, sustituyendo el codificador visual original por este paquete compatible con Transformers.
- Investigación en representaciones visuales: analizar las activaciones de los 30 bloques o de los tokens proyectados en experimentos de interpretabilidad, con la ventaja de que la paridad con el checkpoint padre está verificada.
- Detección y clasificación con cabezas ligeras: congelar el codificador y entrenar cabezas lineales o MLP sobre los embeddings de 3072 dimensiones para tareas downstream con pocos datos etiquetados.
- Sistemas de moderación de contenido visual: extraer características de imágenes subidas por usuarios y pasarlas a un clasificador ligero para filtrar contenido antes de que llegue a un LLM de mayor coste.
- Prototipado de modelos multimodales en entornos con VRAM limitada: al no incluir el LLM de 95B, el codificador se puede cargar en GPUs de consumo para experimentar con la parte visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única validación documentada es la comprobación de paridad tensor a tensor (`torch.equal`) y de salidas numéricas en FP32 y BF16 frente al checkpoint padre a 448 y 1540 píxeles.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. El repositorio ocupa 3.3 GB en BF16, lo que da una cota inferior aproximada para cargar los pesos; el pico de memoria depende de la resolución de entrada y del tamaño de lote, no documentados.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del paquete (3.3 GB en BF16), es plausible que quepa en GPUs de consumo con 8 GB o más, pero no hay datos oficiales que lo confirmen.
- Cabe en consumer GPU: no confirmado oficialmente; el tamaño de pesos sugiere que sí en tarjetas con 8 GB o más, pendiente de verificar con la resolución objetivo.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (el repo incluye `modeling_pixtral_large4.py` con código personalizado); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PixtralViT-Nano-5 | Codificador visual + proyector | No disponible (repo 3.3 GB BF16) | No aplica (tokens por imagen) | Mistral 5 Ecosystem Open-Weight License | Hugging Face, 15 descargas |
| Codificador visual de Pixtral (Mistral) | Codificador visual + proyector | No disponible en esta informacion | No aplica | Licencia Mistral | Hugging Face |
| SigLIP / CLIP ViT | Codificador visual | 86M–1.000M segun variante | No aplica | Apache 2.0 / MIT | Hugging Face, ampliamente desplegado |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La diferencia principal de PixtralViT-Nano-5 frente a CLIP o SigLIP es que su proyector está alineado con el espacio de un LLM multimodal concreto (NemoChonk Nano), mientras que CLIP y SigLIP producen embeddings de propósito general para recuperación imagen-texto.

## Limitaciones y advertencias

- No es un modelo completo: no genera texto ni responde preguntas; solo produce características visuales.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño del modelo a partir del tamaño del repositorio.
- Licencia de pesos restrictiva: Mistral 5 Ecosystem Open-Weight License, con condiciones específicas para uso comercial que deben revisarse antes de producción; el código Python es MIT.
- Requiere `trust_remote_code=True` en Transformers por el uso de código personalizado (`modeling_pixtral_large4.py`), lo que implica ejecutar código del repositorio.
- No hay información sobre sesgos, idiomas ni comportamiento fuera de las resoluciones validadas (448 y 1540 píxeles).
- Riesgo de alucinación no aplica directamente al ser un extractor de características, pero los embeddings heredan los sesgos del entrenamiento del modelo padre.
- No se documentan cuantizaciones ni formatos alternativos (GGUF, ONNX), lo que limita el despliegue en entornos sin soporte de safetensors en BF16.
- El modelo base es una versión "Preview" de Mistral, lo que sugiere posible inestabilidad o cambios en versiones futuras del checkpoint padre.
- Repositorio con muy poca tracción (15 descargas, 0 likes) y creado en diciembre de 2026: no hay evidencia de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/immanuelpeter/PixtralViT-Nano-5
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Parity check: https://github.com/immanuel-peter/vision-tower-bench/blob/main/vtb/parity/mistral_large4.py
- Export script: https://github.com/immanuel-peter/vision-tower-bench/blob/main/vtb/adapters/mistral_large4.py
- Repositorio vision-tower-bench: https://github.com/immanuel-peter/vision-tower-bench
