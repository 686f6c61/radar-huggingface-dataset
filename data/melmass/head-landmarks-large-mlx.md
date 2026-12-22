# melmass/head-landmarks-large-mlx

## Resumen

`melmass/head-landmarks-large-mlx` es una conversión al formato MLX (Apple Silicon) del regresor de landmarks GLR v4 large de Google, un modelo de visión por computador que predice 729 puntos tridimensionales sobre una cabeza humana (663 de la cara y 66 de la lengua) a partir de un recorte facial de 448 × 448 píxeles. Cada punto corresponde a un vértice del modelo morfológico GNM v4.0 y el modelo devuelve, además de las coordenadas en píxeles del recorte, la varianza asociada a cada punto.

El modelo base es `google/glr-v4`, y esta conversión extrae los 614 tensores del fichero TFLite original (`v4_0/tflite/glr_head_large/model.tflite`, commit `e7139c9`) a un único `glr_large.safetensors` de 799,9 MB con 396.861.457 valores. Está pensado para usarse junto a `melmass/head-match-mlx` (que aporta el modelo GLR v4 small y la malla GNM v4.0) dentro de la librería `swift-toys`, en el nodo Head Match de Nodal, cuando el campo Points se configura como Large.

Su relevancia es acotada pero clara: permite ejecutar localmente en hardware Apple un modelo de reconstrucción facial densa de alta resolución sin depender de TensorFlow Lite, con pesos en float16 en las capas lineales y de patch embedding y float32 en el resto, lo que reduce el peso en memoria manteniendo la fidelidad numérica del original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer ViT-L (TIPSv2) con cabecera de decodificación densa GLR |
| Parametros totales | 396.861.457 valores (614 tensores) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 448 × 448 píxeles) |
| Tipos de cuantizacion | float16 (patch embedding y capas lineales) y float32 (resto de tensores); no se documentan cuantizaciones de menor precisión |
| Idiomas soportados | no disponible (modelo de visión, sin componente de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), `glr_large.safetensors` de 799,9 MB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GLR (GNM Landmark Regressor) v4 large: un backbone ViT-L de TIPSv2 que procesa el recorte facial de 448 × 448 píxeles dividido en parches de 14 × 14 (1024 parches de 3 canales), con 24 bloques pre-norm de 16 cabezas de dimensión 64. La normalización de la entrada está plegada en los pesos del patch embedding, de modo que el modelo consume directamente píxeles en rango 0–255. Tras el encoder hay una capa lineal con activación GELU sobre los 1026 tokens (1024 parches más 2 tokens aprendidos), seguida de un mecanismo de pooling con cuatro consultas aprendidas (`pool.queries` de forma [16, 4, 64]) y dos bloques pre-norm de resumen.

La decodificación densa consta de 8 capas de cross-attention sobre los cuatro tokens de pooling y los 1026 features, con consultas iniciales `decoder.queries` de forma [16, 729, 64] y un offset `decoder.offset` de forma [729, 1024]. Cada capa añade un paso 2D mediante su cabeza `head`, y la última capa incorpora `decoder.7.variance` para estimar la incertidumbre por punto. Detalles numéricos: GELU en forma tanh, epsilon de LayerNorm 1e-6, escalas de atención plegadas en `attn.q` y ningún escalado adicional de scores. No se documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO (es un modelo de visión, no de lenguaje).

## Capacidades

- Regresión de 729 landmarks sobre una cabeza humana a partir de un recorte facial de 448 × 448 píxeles: 663 puntos faciales y 66 de la lengua, cada uno correspondiente a un vértice de GNM v4.0.
- Salida de coordenadas en píxeles del recorte de entrada, junto con la varianza estimada de cada punto.
- Reconstrucción facial densa y ajuste de malla morfológica (GNM v4.0) mediante los vértices predichos.
- Inferencia local en Apple Silicon mediante MLX, sin dependencia de TensorFlow Lite.
- Integración con `swift-toys` (clase `MLXHeads` / `HeadLandmarksLarge`) y con el nodo Head Match de Nodal.
- No soporta generación de texto, tool calling, razonamiento multi-paso, capacidades multilingües ni visión general: es un modelo especializado de landmarks faciales.

## Casos de uso

- Reconstrucción facial 3D en aplicaciones de captura de movimiento: el modelo predice los 729 vértices GNM v4.0 sobre un recorte de 448 × 448, lo que permite ajustar una malla morfológica de cabeza completa con alta densidad de puntos en cara y lengua, adecuado para animación facial y rigging.
- Seguimiento facial en tiempo real en macOS/iOS: al ejecutarse en MLX sobre Apple Silicon y con pesos mayoritariamente float16, puede integrarse en pipelines de captura de vídeo donde el recorte facial se procesa fotograma a fotograma.
- Análisis de expresiones y movilidad facial en investigación clínica: los 663 puntos faciales con varianza por punto permiten cuantificar asimetrías y medir la fiabilidad de cada landmark, útil en estudios de parálisis facial o rehabilitación.
- Edición y retoque facial en herramientas de creación de contenido: la malla densa sirve para alinear texturas, aplicar deformaciones localizadas o transferir expresiones entre rostros.
- Detección de calidad y confianza en pipelines de visión: la varianza por punto permite descartar automáticamente predicciones poco fiables (oclusiones, ángulos extremos, iluminación pobre) antes de pasar a etapas posteriores.
- Integración en herramientas de creación 3D para escritorio (Nodal): el nodo Head Match puede conmutar entre GLR v4 small y GLR v4 large según la precisión requerida, usando este repositorio para el modo de alta densidad.
- Validación de paridad numérica: el directorio `parity/` incluye salidas de referencia del TFLite original sobre una cabeza media de GNM, ruido y gris plano, lo que permite verificar la conversión en entornos de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el fichero de pesos ocupa 799,9 MB; en inferencia con MLX y pesos float16/float32 mezclados, el consumo de memoria unificada se sitúa en torno a 1–2 GB, incluyendo activaciones para una entrada de 448 × 448.
- GPU recomendadas: hardware Apple Silicon con memoria unificada (series M1, M2, M3 y M4). No se documenta soporte para GPU NVIDIA ni CUDA, ya que el formato es MLX.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon; el tamaño de pesos (0,8 GB) es reducido para el estándar actual.
- Opciones de despliegue: MLX (librería `mlx`), integración con `swift-toys` mediante `MLXHeads` / `HeadLandmarksLarge`. No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `melmass/head-landmarks-large-mlx` (GLR v4 large) | 396,9 M valores | 448 × 448 | 729 landmarks + varianza | Apache 2.0 | Hugging Face, formato MLX |
| GLR v4 small (`melmass/head-match-mlx`) | no disponible | no disponible | landmarks GNM v4.0 | Apache 2.0 (según repo base) | Hugging Face, formato MLX |
| `google/glr-v4` (original) | 396,9 M valores (versión large) | 448 × 448 | 729 landmarks + varianza | Apache 2.0 | TensorFlow Lite (`model.tflite`) |

La diferencia principal frente al original de Google es el formato: TFLite frente a safetensors para MLX, con paridad numérica verificada mediante los ficheros de `parity/`. Frente a la variante small del mismo modelo, la large emplea un backbone ViT-L a 448 × 448 en lugar de una configuración de menor capacidad, a costa de un mayor consumo de memoria y cómputo.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en landmarks de cabeza humana: no realiza generación de texto, clasificación general de imágenes ni otras tareas de visión.
- Requiere un recorte facial de 448 × 448 como entrada; el rendimiento depende de la calidad del detector y del recorte previo, que no forman parte de este repositorio.
- Dependencia de hardware Apple: al estar en formato MLX, no se ejecuta directamente en GPU NVIDIA ni en entornos CUDA sin conversión adicional.
- La varianza por punto es una estimación del propio modelo y no una garantía calibrada de error; conviene validarla en el dominio de aplicación.
- No se documentan sesgos demográficos ni el conjunto de entrenamiento, por lo que el comportamiento en tonos de piel, edades o morfologías poco representadas en los datos originales es desconocido.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones de copyleft, pero debe conservarse el aviso de licencia y el reconocimiento al modelo base `google/glr-v4`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en diciembre de 2026; es una conversión reciente y poco validada por la comunidad.
- No se incluye la malla GNM v4.0 ni el modelo GLR v4 small: deben obtenerse por separado en `melmass/head-match-mlx`.

## Enlaces

- Hugging Face: https://huggingface.co/melmass/head-landmarks-large-mlx
- Modelo base: https://huggingface.co/google/glr-v4
- Repositorio complementario (GLR v4 small y GNM v4.0): https://huggingface.co/melmass/head-match-mlx
