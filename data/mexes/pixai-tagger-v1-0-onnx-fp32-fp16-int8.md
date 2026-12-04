# Mexes/pixai-tagger-v1.0-onnx-fp32-fp16-int8

## Resumen

PixAI Tagger v1.0 en formato ONNX es una exportación no oficial del modelo `pixai-labs/pixai-tagger-v1.0`, un clasificador de imágenes especializado en etiquetado automático de ilustraciones de estilo anime con el vocabulario de Danbooru. El autor de la conversión es Mexes, que publica cuatro variantes de precisión (FP32, FP16, FP16 con atención fusionada e INT8 dinámico) listas para ejecutarse exclusivamente con ONNX Runtime. El modelo resuelve el problema de inferir automáticamente etiquetas generales, de personaje, de copyright, de estilo, meta y de clasificación por edad a partir de una imagen, sin depender de PyTorch ni de la pila de Hugging Face Transformers.

La entrada es un tensor de coma flotante de 32 bits con forma `[batch, 3, 1008, 1008]` en formato RGB y NCHW, y la salida es un vector de 30.877 probabilidades (la función sigmoide ya está incluida en el grafo). El modelo emplea atención con embeddings rotatorios (RoPE) y se exporta con opset 17. La variante FP16 con atención fusionada sustituye el núcleo de atención de cada bloque por un nodo `MultiHeadAttention` de `com.microsoft`, lo que reduce el tiempo por imagen de 450 ms a 295 ms en DirectML sobre una Radeon RX 9060 XT.

La relevancia de esta ficha radica en que ofrece una vía de despliegue ligera y portable (Windows con DirectML, Linux con CUDA o CPU) para un etiquetador de anime, con métricas de acuerdo entre precisiones publicadas y comparación contra las etiquetas reales de Danbooru en cinco imágenes posteriores al corte de entrenamiento. La licencia Apache 2.0 facilita su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención y embeddings rotatorios (RoPE); exportado a ONNX opset 17 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificación de imagen, entrada fija 1008×1008) |
| Tipos de cuantizacion | FP32, FP16, FP16 con atención fusionada (MultiHeadAttention), INT8 dinámico (MatMul/Gemm, per-channel) |
| Idiomas soportados | no disponible (etiquetas en inglés según vocabulario Danbooru) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`, `model_fp16.onnx`, `model_fp16_mha.onnx`, `model_int8.onnx`) más `selected_tags.csv` y `preprocess.json` |
| Entrada | float32 `[batch, 3, 1008, 1008]`, RGB, NCHW |
| Salida | float32 `[batch, 30877]`, probabilidades con sigmoide incluida en el grafo |
| Tamano de los ficheros | FP32 1,89 GB; FP16 947 MB; FP16 MHA 946 MB; INT8 523 MB |
| Tamano del repositorio | 4,5 GB |
| Runtime | ONNX Runtime (`onnxruntime`, `onnxruntime-directml`, `onnxruntime-gpu`) |
| Modelo base | `pixai-labs/pixai-tagger-v1.0` |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de clasificación de imágenes con atención multi-cabeza y embeddings rotatorios, adaptado al etiquetado multi-etiqueta sobre el vocabulario de Danbooru (30.877 etiquetas). La exportación a ONNX conserva los pesos del modelo original y añade la sigmoide al grafo, de modo que la salida ya son probabilidades independientes por etiqueta. La variante `model_fp16_mha.onnx` reemplaza el cálculo explícito de `q·kᵀ → softmax → ·v` de cada bloque por un único nodo `MultiHeadAttention` del dominio `com.microsoft`, manteniendo los embeddings rotatorios sin cambios y los mismos pesos; requiere los operadores contrib de ONNX Runtime y está pensada para GPU.

No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card de esta exportación no los detalla y remite al modelo base. La innovación técnica destacable de esta conversión es la fusión de atención para DirectML (aceleración de aproximadamente 1,5×) y la cuantización INT8 dinámica por canal en las operaciones MatMul y Gemm, que reduce el tamaño a 523 MB a costa de una pérdida de acuerdo con FP32 (Jaccard 0,951 y hasta 4 etiquetas perdidas y 13 añadidas de 317 evaluadas).

## Capacidades

- Clasificación multi-etiqueta de imágenes de anime con 30.877 etiquetas del vocabulario de Danbooru.
- Predicción por categorías: general, style, copyright, character, meta y rating, cada una con su umbral recomendado.
- Detección de personajes y de la franquicia u obra de origen (copyright).
- Clasificación por edad (rating) con umbral de 0,41.
- Procesamiento por lotes (`batch`) gracias a la dimensión dinámica de entrada.
- Ejecución en CPU, GPU NVIDIA (CUDA) y GPU con DirectML en Windows.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es exclusivamente un clasificador de imagen.
- Capacidades multilingües: no aplica; las etiquetas de salida están en inglés.

## Casos de uso

- Etiquetado automático de galerías de ilustración anime: el modelo procesa cada imagen a 1008×1008 y devuelve las etiquetas Danbooru con probabilidad, lo que permite indexar y buscar por personaje, copyright o atributos generales en bases de datos de decenas de miles de imágenes.
- Moderación y clasificación por edad: la categoría `rating` con umbral 0,41 permite filtrar contenido según la clasificación predicha, integrándose en pipelines de revisión previa a publicación.
- Preprocesado para entrenamiento de modelos de difusión: las etiquetas generadas sirven como captions automáticos para fine-tuning de modelos texto-a-imagen sobre datasets propios.
- Búsqueda por similitud semántica: las etiquetas de personaje y copyright permiten construir índices invertidos y motores de búsqueda facetados sobre colecciones de anime.
- Despliegue en estaciones Windows sin GPU dedicada de gama alta: la variante INT8 (523 MB) corre en CPU con instrucciones VNNI y la FP16 con DirectML aprovecha GPUs de 4 GB o más.
- Análisis de datasets a gran escala: la variante FP16 con atención fusionada procesa imágenes de unos 5 megapíxeles en 295 ms por imagen en una RX 9060 XT, lo que permite etiquetar miles de imágenes por hora en una sola GPU de consumo.
- Enriquecimiento de metadatos en plataformas de arte: integración vía ONNX Runtime en servicios backend para autocompletar etiquetas y facilitar la recomendación por personaje o estilo.

## Benchmarks y rendimiento

Acuerdo con FP32 en CPU (diferencias de probabilidad y similitud de conjuntos de etiquetas):

| Modelo | Dispositivo | Dif. máx. prob. | Dif. media prob. | Jaccard | Etiquetas perdidas / añadidas (de 317) |
|---|---:|---:|---:|---:|---|
| FP32 | DirectML | 6 × 10⁻⁶ | 2 × 10⁻⁸ | 1,000 | 0 / 0 |
| FP16 | CPU | 0,002 | 7 × 10⁻⁷ | 1,000 | 0 / 0 |
| FP16 | DirectML | 0,012 | 6 × 10⁻⁶ | 0,997 | 1 / 0 |
| INT8 | CPU | 0,103 | 6 × 10⁻⁵ | 0,951 | 4 / 13 |

Comparación contra etiquetas reales de Danbooru en 5 imágenes posteriores al corte de entrenamiento:

| Modelo | General P / R / F1 | Character P / R | Copyright P / R | Rating |
|---|---|---|---|---|
| FP32 | 0,50 / 0,73 / 0,59 | 6/6 · 6/8 | 6/7 · 6/6 | 5/5 |
| FP16 (DirectML) | 0,50 / 0,72 / 0,59 | 6/6 · 6/8 | 6/7 · 6/6 | 5/5 |
| INT8 | 0,49 / 0,73 / 0,59 | 7/7 · 7/8 | 6/8 · 6/6 | 5/5 |

Latencia con atención fusionada en DirectML (Radeon RX 9060 XT 16 GB, Ryzen 5 9600X, batch 1, imágenes de unos 5 megapíxeles):

| Modelo | Tiempo por imagen | Coincidencia con `model_fp16.onnx` |
|---|---:|---|
| `model_fp16.onnx` | 450 ms | — |
| `model_fp16_mha.onnx` | 295 ms | 12 / 12 imágenes: mismo rating, personajes y etiquetas generales |

Notas del autor: la precisión general mostrada es una cota inferior porque las listas de etiquetas de Danbooru suelen estar incompletas; las etiquetas de referencia fuera del vocabulario del modelo se excluyen (3 generales, 1 de personaje, 1 de copyright); con 5 imágenes, una diferencia de una etiqueta entre variantes está dentro del ruido.

## Requisitos de hardware

- VRAM estimada: FP32 requiere unos 3,2 GB de VRAM en GPU (cabe justo en 4 GB); FP16 y FP16 MHA ocupan aproximadamente la mitad; INT8 unos 0,5 GB.
- RAM en CPU: el pico incluye la inicialización de sesión; FP32 alcanza brevemente 9,4 GB durante la carga.
- GPU recomendadas: cualquier GPU con soporte DirectML (AMD Radeon RX 580X 4 GB validada, RX 9060 XT 16 GB para la variante fusionada) o NVIDIA con CUDA; en CPU, procesadores con AVX-512 VNNI para INT8 (Ryzen 5 9600X validado).
- Cabe en GPU de consumo: sí; FP16 en GPUs de 4 GB o más, INT8 en CPU sin GPU.
- Opciones de despliegue: ONNX Runtime con `onnxruntime-directml` (Windows), `onnxruntime-gpu` (CUDA) u `onnxruntime` (CPU); no requiere vLLM, llama.cpp ni Ollama.
- Latencia: 295 ms por imagen con FP16 fusionado en DirectML (5 MP, batch 1); 450 ms con FP16 sin fusionar; en CPU, FP16 es más lento que FP32 por falta de aritmética nativa FP16; INT8 puede ser más lento que FP32 en CPUs sin VNNI.
- Throughput: no disponible de forma agregada; se puede estimar a partir de la latencia por imagen en batch 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PixAI Tagger v1.0 ONNX (esta ficha) | no disponible | Imagen 1008×1008, 30.877 etiquetas | General F1 0,59; rating 5/5 en 5 imágenes | Apache 2.0 | ONNX en Hugging Face |
| `pixai-labs/pixai-tagger-v1.0` (original) | no disponible | Imagen 1008×1008 | Referencia de la exportación; sin métricas propias en esta información | no disponible en esta información | Pesos originales en Hugging Face |
| Tagger de Danbooru de la familia WD (p. ej. WD14) | no disponible | Imagen, vocabulario Danbooru | no disponible en esta información | no disponible en esta información | no disponible en esta información |

No se dispone de datos verificados de benchmarks de alternativas en la información proporcionada, por lo que la comparación cuantitativa con WD14 u otros etiquetadores queda como no disponible.

## Limitaciones y advertencias

- Es una exportación no oficial: el autor no es el desarrollador del modelo base y no se garantiza paridad exacta con los pesos originales más allá de las métricas publicadas.
- El acuerdo INT8 con FP32 es limitado (diferencia máxima de probabilidad 0,103 y 4 etiquetas perdidas de 317); para producción con requisitos estrictos de fidelidad conviene FP16 o FP32.
- La evaluación contra Danbooru se basa en solo 5 imágenes, por lo que las métricas de precisión y recall tienen alta incertidumbre.
- Riesgo de alucinación de etiquetas: el modelo puede predecir etiquetas no presentes en la imagen, especialmente en categorías generales con umbral bajo (0,17), y las etiquetas de Danbooru de referencia suelen ser incompletas.
- Sesgos: el vocabulario y los datos de Danbooru reflejan la distribución de esa comunidad; personajes, estilos y franquicias poco representados pueden etiquetarse peor.
- La variante FP16 está pensada para GPU; en CPU es más lenta que FP32, e INT8 puede degradar en CPUs sin VNNI.
- La variante con atención fusionada depende de operadores contrib de ONNX Runtime y no funciona en runtimes ONNX genéricos.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia y las condiciones del modelo base `pixai-labs/pixai-tagger-v1.0`.
- No soporta texto, tool calling ni agentes; su uso está restringido a clasificación de imágenes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Mexes/pixai-tagger-v1.0-onnx-fp32-fp16-int8
- Modelo base: https://huggingface.co/pixai-labs/pixai-tagger-v1.0
- ONNX Runtime: https://onnxruntime.ai/
- Documentación de operadores contrib de ONNX Runtime: https://onnxruntime.ai/docs/reference/operators/contrib-operators.html
- DirectML: https://learn.microsoft.com/en-us/windows/ai/directml/dml
- Danbooru: https://danbooru.donmai.us/
