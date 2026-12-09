# nathanb1/scm-dinov2-small-onnx

## Resumen

`nathanb1/scm-dinov2-small-onnx` es una exportación a formato ONNX del modelo de visión `facebook/dinov2-small` de Meta AI, publicada por el usuario nathanb1. No se trata de un modelo de lenguaje ni de un modelo entrenado desde cero, sino de una conversión de pesos destinada a su uso dentro del ecosistema SCM (concretamente mediante el comando `scm encoders pull`). Su valor, por tanto, reside en la portabilidad y en la reproducibilidad del grafo exportado, no en capacidades nuevas.

DINOv2 es un modelo de codificador visual (vision transformer) entrenado con aprendizaje autosupervisado, diseñado para producir representaciones de imagen robustas y transferibles sin necesidad de etiquetas. La variante `small` emplea parches de 14×14 sobre recortes de 224×224, lo que da una secuencia de 257 tokens (1 token CLS más 256 parches) y una dimensión de embedding de 384. La exportación fija el tamaño espacial en 224 y deja el batch dinámico, con opset 17.

La relevancia de esta ficha es acotada: se trata de un artefacto derivado con cero descargas y cero likes en el momento de la consulta, útil para quien necesite ejecutar DINOv2-small en entornos ONNX Runtime en CPU sin depender de PyTorch. La verificación frente a la implementación de referencia en torch reporta una diferencia máxima absoluta de 1,83e-5 y una similitud coseno de 1.0 sobre el embedding agrupado (pooled).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer (ViT) DINOv2, parches 14×14, crop 224×224 |
| Parametros totales | no disponible (no declarado en la model card; el fichero ONNX pesa 86.713.391 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; secuencia visual fija de 257 tokens (1 CLS + 256 parches) |
| Tipos de cuantizacion | no disponible (exportacion en float32) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx`), opset 17, batch dinamico, tamano espacial fijo 224 |

## Arquitectura y entrenamiento

El modelo base `facebook/dinov2-small` es un vision transformer autosupervisado desarrollado por Meta AI, presentado en el articulo *DINOv2: Learning Robust Visual Features without Supervision* (arXiv:2304.07193, 2023). DINOv2 combina objetivos de destilacion autosupervisada (autodistillation) con tecnicas de aumento de datos y regularizacion para aprender representaciones visuales generales que funcionan como features congelados en tareas downstream (clasificacion, segmentacion, recuperacion, profundidad, etc.). No se dispone en la informacion proporcionada del numero exacto de tokens de entrenamiento ni de la composicion del dataset LVD-142M original.

La exportacion concreta se realizo con `tools/encoders/onnx_export.py` de SCM, convirtiendo de torch a ONNX en CPU con torch 2.15.0+cpu, transformers 4.57.6, onnx 1.23.2 y onnxruntime 1.32.0. El grafo resultante tiene una entrada `pixel_values` de tipo float32 con forma `[batch, 3, 224, 224]` y tres salidas: `last_hidden_state` `[batch, 257, 384]`, `pooler_output` `[batch, 384]` y `hidden_states_normed_last4` `[batch, 4, 257, 384]`. La verificacion frente a torch reporta max-abs 1.83e-5 y coseno 1.0 sobre el pooled embedding, lo que indica una fidelidad numerica alta.

## Capacidades

- Extraccion de features visuales densas a partir de imagenes RGB de 224×224, con salida de 257 tokens de dimension 384.
- Embedding global de imagen (`pooler_output`, vector de 384 dimensiones) apto para recuperacion, similitud y clasificacion lineal.
- Representaciones de las cuatro ultimas capas normalizadas (`hidden_states_normed_last4`) para tareas que requieren features multinivel.
- Soporte de batch dinamico en la dimension de lote.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje.
- No dispone de capacidades multilingues, vision-lenguaje, audio ni modo thinking.
- No incluye cabezas de tarea especificas (clasificacion, deteccion, segmentacion); solo el codificador.

## Casos de uso

- Recuperacion de imagenes por similitud: usar `pooler_output` como embedding de 384 dimensiones e indexar en un motor vectorial para busqueda visual; la fidelidad numerica verificada frente a torch permite sustituir la inferencia PyTorch por ONNX Runtime sin recalibrar indices.
- Clasificacion de imagenes con features congelados: extraer embeddings y entrenar una regresion logistica o un MLP ligero encima, aprovechando la calidad de las representaciones autosupervisadas de DINOv2 sin reentrenar el codificador.
- Deduplicacion y control de calidad de datasets visuales: calcular embeddings por imagen y detectar duplicados o imagenes corruptas mediante distancia coseno, con despliegue en CPU sin GPU.
- Segmentacion semantica ligera: usar `hidden_states_normed_last4` como entrada a una cabeza de segmentacion o a un decoder tipo linear probe, ya que se exponen features de multiples capas.
- Preprocesado en pipelines de vision clasicos: servir el codificador como microservicio ONNX en entornos sin PyTorch (por ejemplo, contenedores minimos) gracias a que solo depende de ONNX Runtime.
- Prototipado de sistemas de recomendacion visual: generar embeddings de catalogo de productos y calcular similitudes para recomendaciones "mas como esto", con latencia baja en CPU y batch dinamico.
- Integracion en SCM: descargar el encoder con `scm encoders pull` para pipelines internos que ya consumen el manifiesto y el grafo exportado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la verificacion numerica de la exportacion frente a torch: max-abs 1.83e-5 y similitud coseno 1.0 sobre el pooled embedding. No se aportan cifras de throughput ni latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero ONNX ocupa aproximadamente 86,7 MB en float32; en GPU el consumo es bajo (por debajo de 1 GB incluyendo activaciones para batch pequeno), aunque no se proporcionan cifras oficiales.
- GPU recomendadas: cualquier GPU con soporte de ONNX Runtime (por ejemplo, RTX 3060 en adelante); para cargas de alto throughput, A100 o H100 si se procesan lotes grandes, aunque el modelo es pequeno y probablemente limitado por CPU en muchos escenarios.
- Cabe en GPU de consumo: si, con margen amplio, en cualquier GPU moderna con al menos 2 GB de VRAM.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), con soporte de batch dinamico; el tamano espacial esta fijo en 224, por lo que no admite otras resoluciones sin reexportar.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `nathanb1/scm-dinov2-small-onnx` | no disponible | imagen 224×224, secuencia 257 | Apache-2.0 | ONNX | Exportacion derivada de DINOv2-small, verificada frente a torch |
| `facebook/dinov2-small` | no disponible | imagen 224×224, secuencia 257 | Apache-2.0 | safetensors / PyTorch | Modelo original de Meta AI; requiere PyTorch |
| `facebook/dinov2-base` | no disponible | imagen 224×224 (parches 14) | Apache-2.0 | safetensors / PyTorch | Variante mayor de la misma familia, mayor coste computacional |
| `openai/clip-vit-base-patch32` | no disponible | imagen 224×224 + texto | MIT (segun repositorio) | safetensors / PyTorch | Codificador vision-lenguaje, no equivalente puro de vision |

La comparacion se limita a la familia DINOv2 y a alternativas de codificador visual; no se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de vision sin capacidades de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- Entrada restringida: tamano espacial fijo en 224×224; no admite resoluciones distintas sin reexportar el grafo.
- Sin cabezas de tarea: solo codificador; cualquier tarea downstream requiere anadir una cabeza y entrenarla.
- Sesgos: al derivar de DINOv2-small, hereda los sesgos del dataset de entrenamiento original (LVD-142M), no documentados en esta ficha.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero los embeddings pueden producir similitudes erroneas en dominios muy alejados de los datos de entrenamiento.
- Licencia Apache-2.0: permite uso comercial, pero conviene conservar el aviso de licencia y la atribucion a Meta AI y al autor de la exportacion.
- Artefacto con cero descargas y cero likes: sin validacion comunitaria; la unica garantia es la verificacion numerica declarada por el autor.
- No hay informacion sobre cuantizaciones disponibles ni sobre soporte de otros formatos de pesos.
- La fecha de creacion indicada (2026-11-25) es posterior a la de esta ficha; conviene verificar la vigencia del repositorio antes de usarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nathanb1/scm-dinov2-small-onnx
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Paper DINOv2: https://arxiv.org/abs/2304.07193
- Revision del modelo base citada: `ed25f3a31f01632728cabb09d1542f84ab7b0056`
