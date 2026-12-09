# nathanb1/scm-dinov2-small-reg-onnx

## Resumen

`nathanb1/scm-dinov2-small-reg-onnx` es una exportación a formato ONNX del modelo de visión `facebook/dinov2-with-registers-small` de Meta AI, publicada por el usuario nathanb1. No se trata de un modelo nuevo ni de un fine-tuning: es un artefacto de despliegue que convierte los pesos originales de PyTorch a un grafo ONNX con batch dinámico y resolución espacial fija de 224×224, pensado para ser consumido por la herramienta SCM mediante el comando `scm encoders pull`.

El modelo subyacente es un Vision Transformer (ViT) pequeño de DINOv2 con cuatro tokens de registro adicionales, una modificación introducida por Meta para corregir artefactos de atención en los mapas de características de los ViT auto-supervisados. Genera embeddings visuales densos y un vector pooled de 384 dimensiones, útiles como extractor de características congelado para tareas de clasificación, recuperación o segmentación.

Su relevancia es práctica: permite ejecutar un encoder visual robusto en entornos donde no se dispone de PyTorch, con ONNX Runtime como único runtime, y con verificación numérica documentada frente al modelo original (error absoluto máximo de 8,82e-6 y coseno de 1,0 en el embedding pooled). El repositorio es muy pequeño (0,1 GB) y la licencia Apache-2.0 se hereda del modelo fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) DINOv2 con 4 tokens de registro |
| Parametros totales | no disponible (el fichero ONNX pesa 86.723.595 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen fija 224×224; secuencia de 261 tokens: 1 CLS + 4 registros + 256 parches) |
| Tipos de cuantizacion | no disponible (el repo solo contiene pesos float32) |
| Idiomas soportados | no aplica (modelo de visión, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opsets 17, `model.onnx` + `manifest.json`) |

## Arquitectura y entrenamiento

La arquitectura es un ViT pequeño de la familia DINOv2: parches de 14×14 sobre una imagen de 224×224, lo que produce 256 tokens de parche, más un token CLS y cuatro tokens de registro, para una secuencia total de 261 posiciones. La dimensión oculta es 384, coherente con la variante "small". La exportación a ONNX se realizó con torch 2.15.0+cpu, transformers 4.57.6, onnx 1.23.2 y onnxruntime 1.32.0, con batch dinámico y tamaño espacial fijo.

El entrenamiento original de DINOv2 es auto-supervisado (destilación de un profesor con objetivos DINO e iBOT, más regularización KoLeo), sobre un corpus curado de imágenes sin etiquetas; los detalles exactos de datos y cómputo no se recogen en la información disponible de esta ficha. La innovación relevante aquí son los tokens de registro, que absorben el exceso de atención global y mejoran la calidad de los mapas de atención. La exportación añade una salida adicional no estándar, `hidden_states_normed_last4`, con las cuatro últimas capas normalizadas.

## Capacidades

- Extracción de características visuales densas: `last_hidden_state` de forma `[batch, 261, 384]`.
- Embedding global pooled de 384 dimensiones mediante `pooler_output`.
- Representaciones intermedias de las cuatro últimas capas normalizadas (`hidden_states_normed_last4`).
- Batch dinámico en la primera dimensión, apto para servir peticiones de tamaño variable.
- Inferencia en CPU mediante ONNX Runtime, sin dependencia de PyTorch.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de visión generativa: es exclusivamente un encoder.

## Casos de uso

- Búsqueda visual y recuperación de imágenes: usar `pooler_output` como embedding de 384 dimensiones e indexar en una base vectorial para búsqueda por similitud coseno.
- Clasificación de imágenes con cabeza lineal: congelar el encoder ONNX y entrenar una regresión logística o MLP sobre los embeddings pooled, útil cuando el dataset es pequeño.
- Deduplicación y clustering de imágenes: agrupar `pooler_output` con k-means para detectar duplicados o agrupar un catálogo visual.
- Segmentación y detección con cabezas ligeras: alimentar `last_hidden_state` a un decodificador que consuma los 256 tokens de parche con su disposición espacial 16×16.
- Moderación de contenido visual: clasificador ligero sobre embeddings para filtrar imágenes en pipelines de ingesta, ejecutable en CPU.
- Despliegue en entornos sin PyTorch: servicios en contenedores mínimos con solo ONNX Runtime, reduciendo el tamaño de la imagen y el tiempo de arranque.
- Preprocesado en pipelines de datos: generar embeddings de un corpus de imágenes por lotes antes de entrenar otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta la verificación de equivalencia numérica entre la exportación ONNX y el modelo PyTorch original: error absoluto máximo de 8,82e-6 y similitud coseno de 1,0 en el embedding pooled.

## Requisitos de hardware

- VRAM estimada: el grafo ONNX ocupa unos 87 MB en float32; la inferencia cabe holgadamente en 1-2 GB de memoria, incluyendo activaciones para batches moderados.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; no requiere A100 ni H100. Una RTX 4090 o una T4 son más que suficientes.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en CPU.
- Opciones de despliegue: ONNX Runtime (CPU o CUDA), con la herramienta SCM (`scm encoders pull`); también puede servirse detrás de un microservicio propio.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño del modelo (ViT-small, 224×224) se espera un coste bajo por imagen, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Salida | Licencia | Formato |
|---|---|---|---|---|---|
| scm-dinov2-small-reg-onnx | no disponible (ViT-small, dim. 384) | 224×224 fija | embeddings 384-d + tokens | Apache-2.0 | ONNX |
| facebook/dinov2-with-registers-small | mismo encoder original | 224×224 (flexible en torch) | embeddings 384-d + tokens | Apache-2.0 | safetensors (PyTorch) |
| facebook/dinov2-small | ViT-small, dim. 384 | 224×224 | embeddings 384-d | Apache-2.0 | safetensors |
| CLIP ViT-B/32 | ViT-base, dim. 512 | 224×224 | embeddings imagen-texto | MIT (variante OpenAI) | PyTorch/ONNX |

La diferencia frente al modelo fuente es exclusivamente el formato: esta exportación fija la resolución espacial a 224 y elimina la dependencia de PyTorch, a cambio de perder la flexibilidad de resolución del original. Frente a CLIP, DINOv2 no está alineado con texto, por lo que no sirve para búsqueda texto-imagen sin un adaptador adicional.

## Limitaciones y advertencias

- Resolución espacial fija a 224×224: no admite entradas de otro tamaño sin reexportar el grafo.
- Es un encoder puro: no genera texto ni responde a prompts; no debe presentarse como modelo de lenguaje.
- El repositorio tiene 0 descargas y 0 likes, y el autor no es el desarrollador original; conviene validar la integridad mediante los hashes SHA-256 publicados en la model card.
- La model card no documenta sesgos del dataset de entrenamiento original; DINOv2 se entrenó con datos web curados y puede heredar sesgos de representación.
- No se especifican cuantizaciones disponibles; el uso en CPU con float32 es correcto pero no óptimo en memoria frente a una versión int8.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo fuente de Meta AI.
- La salida `hidden_states_normed_last4` es una extensión no estándar del exportador; los consumidores deben conocer su semántica exacta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nathanb1/scm-dinov2-small-reg-onnx
- Modelo base: https://huggingface.co/facebook/dinov2-with-registers-small
- Paper DINOv2: https://arxiv.org/abs/2304.07193
- Repositorio oficial DINOv2 (Meta AI): https://github.com/facebookresearch/dinov2
