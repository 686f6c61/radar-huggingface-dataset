# ChangyuLiu/siglip2-so400m-patch16-naflex

## Resumen

SigLIP 2 SO400M/16 NaFlex Vision es un codificador de imagenes independiente extraido del modelo multimodal google/siglip2-so400m-patch16-naflex y empaquetado por el usuario ChangyuLiu. Se carga como `Siglip2VisionModel` en Transformers y su unica funcion es transformar imagenes en representaciones vectoriales (features de parches y un embedding global agrupado), sin cabecera de texto ni modulo de contraste imagen-texto. Es, por tanto, una pieza de infraestructura para construir sistemas de vision, no un modelo generativo.

El interes practico reside en su variante NaFlex (Native Flexible resolution): el codificador acepta resoluciones y relaciones de aspecto variables en lugar de forzar un recorte cuadrado fijo, lo que preserva informacion en imagenes panoramicas, documentos escaneados o capturas de pantalla. Con 27 capas, parches de 16 x 16 y features de 1152 dimensiones, ofrece un equilibrio entre calidad de representacion y coste computacional.

Es relevante ahora porque permite reutilizar el encoder de SigLIP 2 de forma aislada en pipelines de retrieval visual, clasificacion o como torre de vision en arquitecturas propias (VLM, detectores, sistemas de indexacion), con licencia Apache 2.0 y pesos en safetensors listos para `transformers`. El repositorio tiene un tamano de 1,7 GB y 427.888.064 parametros en FP32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de vision SigLIP 2 (NaFlex), 27 capas, parches 16 x 16 |
| Parametros totales | 427.888.064 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (resolucion nativa flexible; numero de tokens variable segun imagen) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos publicados en FP32) |
| Idiomas soportados | no disponible (modelo de vision, sin modulo de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es un encoder de vision tipo ViT con 27 capas, patch size de 16 x 16 y dimension de features de 1152. La variante NaFlex procesa la imagen a resolucion nativa y devuelve `spatial_shapes` junto con una `pixel_attention_mask` que identifica los parches validos, de modo que el consumidor puede filtrar features reales frente al padding. La salida incluye `last_hidden_state` (features por parche) y `pooler_output` (embedding global de imagen).

No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento, numero de tokens, composicion de datos ni si hubo fases de alineacion o ajuste fino posteriores. El modelo es una extraccion del checkpoint original de Google (commit cc24074f717b612951c2dead130904ab9b65a81e), empaquetado en FP32 como encoder autonomo; no se documenta ningun entrenamiento adicional por parte del autor del repositorio.

## Capacidades

- Extraccion de features de imagen a nivel de parche (`last_hidden_state`) y a nivel global (`pooler_output`).
- Soporte de resolucion y relacion de aspecto variables (NaFlex), sin recorte cuadrado obligatorio.
- Manejo explicito de parches validos mediante `pixel_attention_mask` y `spatial_shapes`.
- Uso como torre de vision en pipelines propios: retrieval visual, similitud de imagenes, clasificacion por embeddings.
- Integracion directa con `AutoImageProcessor` y `AutoModel` de Transformers.
- No incluye: generacion de texto, tool calling, agentes, capacidades multilingues, audio ni modo de razonamiento.
- No incluye cabecera de contraste imagen-texto; para busqueda texto-a-imagen hace falta anadir un encoder de texto y proyectar los embeddings.

## Casos de uso

- Busqueda visual inversa: indexar un catalogo de imagenes con `pooler_output` y recuperar las mas similares a una consulta mediante distancia coseno, aprovechando la resolucion nativa para no perder detalle en fotos de producto.
- Deduplicacion y near-duplicate detection en almacenes de imagenes: calcular embeddings globales y agrupar por umbral de similitud, con coste bajo al ser un encoder de 428 M de parametros.
- Clasificacion y etiquetado con cabecera ligera: congelar el encoder y entrenar una regresion logistica o MLP sobre `pooler_output` para tareas de dominio (control de calidad industrial, triaje de imagenes medicas, moderacion).
- Segmentacion y deteccion como backbone: usar los features por parche filtrados por `pixel_attention_mask` como entrada de cabeceras de segmentacion o de un detector, manteniendo la relacion de aspecto original de la imagen.
- Torre de vision en un VLM propio: conectar los features de parche a un proyector y a un LLM para construir un asistente multimodal a medida, reutilizando un encoder ya entrenado.
- Procesamiento de documentos y capturas: al soportar aspect ratios extremos, es adecuado para escaneres de facturas, tickets o pantallas moviles donde el recorte cuadrado destruiria el layout.
- Preprocesado en pipelines de datos: generar embeddings para clustering, curacion de datasets o filtrado por similitud antes de entrenar otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas de evaluacion ni comparaciones numericas con el checkpoint original.

## Requisitos de hardware

- VRAM estimada en FP32: en torno a 1,7 GB solo para pesos, mas activaciones; con imagenes de resolucion alta el consumo de memoria crece de forma proporcional al numero de parches.
- VRAM estimada en FP16/BF16: aproximadamente 0,9 GB para pesos, asumiendo que la conversion se realiza manualmente (no se documenta cuantizacion oficial).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM para inferencia en FP16; A100/H100 para procesamiento por lotes a gran escala.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y equivalentes, incluso en FP32 con lotes pequenos.
- Opciones de despliegue: `transformers` con PyTorch es la via documentada; al ser un encoder puro, tambien es convertible a ONNX o TensorRT para servir a mayor throughput, aunque no se documenta en el repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Contexto multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChangyuLiu/siglip2-so400m-patch16-naflex | 427,9 M | nativa flexible (NaFlex) | solo vision | Apache 2.0 | Hugging Face |
| google/siglip2-so400m-patch16-naflex | no disponible en la informacion | nativa flexible (NaFlex) | vision + texto | Apache 2.0 | Hugging Face |
| SigLIP 2 base (variantes menores) | no disponible en la informacion | no disponible | vision + texto | Apache 2.0 | Hugging Face |
| CLIP ViT-L/14 | no disponible en la informacion | 224 px fija | vision + texto | MIT (segun version) | Hugging Face / OpenAI |

La diferencia clave frente al checkpoint original de Google es el alcance: este repositorio expone unicamente el encoder de vision, mientras que el modelo base incluye la torre de texto y el objetivo de contraste. Frente a CLIP, la ventaja declarada es la resolucion nativa flexible; la comparacion cuantitativa de calidad no esta disponible.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, respuestas ni razonamiento; cualquier expectativa de chatbot o agente queda fuera de su alcance.
- No incluye torre de texto, por lo que no permite busqueda texto-a-imagen sin anadir un encoder de texto compatible y alinear los espacios de embedding.
- Sesgos: al derivar de SigLIP 2, hereda los sesgos del dataset de entrenamiento original, no documentados en este repositorio.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero los embeddings pueden producir similitudes espurias en dominios muy alejados del entrenamiento (imagenes medicas, satelitales, microscopicas).
- Resolucion variable: imagenes de muy alta resolucion generan muchos parches y disparan el coste de memoria y computo; conviene limitar el numero de tokens o redimensionar.
- El filtrado de parches validos depende de usar correctamente `pixel_attention_mask`; ignorarlo introduce padding en los features y degrada resultados.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia del checkpoint original de Google por si impone condiciones adicionales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion independiente del empaquetado.
- No se documentan versiones cuantizadas (GGUF, AWQ, GPTQ); el despliegue en CPU o en hardware limitado requiere conversion manual.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ChangyuLiu/siglip2-so400m-patch16-naflex
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch16-naflex
- Commit del checkpoint original: https://huggingface.co/google/siglip2-so400m-patch16-naflex/tree/cc24074f717b612951c2dead130904ab9b65a81e
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
