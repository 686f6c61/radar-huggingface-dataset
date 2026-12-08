# EIDORA/ViT_Base_Patch16_224

## Resumen

EIDORA/ViT_Base_Patch16_224 es un modelo de extraccion de caracteristicas visuales publicado por EIDORA dentro de su catalogo de modelos (eidora-model-zoo). Se trata de una conversion a ONNX del checkpoint google/vit-base-patch16-224, un Vision Transformer Base entrenado originalmente por Google Research. En lugar de devolver probabilidades de clasificacion sobre las 1000 clases de ImageNet, el modelo elimina la cabeza de clasificacion y expone la representacion CLS de la ultima capa como un vector de embedding de 768 dimensiones por imagen.

El modelo resuelve el problema de obtener representaciones vectoriales de imagenes para tareas de comparacion visual, busqueda por similitud y agrupamiento. Al estar empaquetado en ONNX (opset 17) con un grafo de aproximadamente 343 MB, se puede ejecutar con ONNX Runtime sobre CPU, CUDA o CoreML sin necesidad de framework de deep learning adicional.

Su relevancia practica es la de un bloque de extraccion de features listo para produccion: la arquitectura es bien conocida (12 capas, 12 cabezas de atencion, parches de 16x16 pixeles sobre entradas de 224x224), la licencia Apache-2.0 permite uso comercial y el formato ONNX simplifica el despliegue en entornos heterogeneos. No es un modelo generativo ni un clasificador: es un extractor de embeddings.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer Base (ViT-B/16); 12 capas, 12 cabezas de atencion, parches de 16x16 |
| Parametros totales | Aproximadamente 86 M (ViT-Base, sin cabeza de clasificacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada fija de 224x224 pixeles por imagen |
| Tipos de cuantizacion | No se documentan cuantizaciones adicionales en la informacion disponible; el paquete se distribuye en float32 |
| Idiomas soportados | No disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17); tamano del grafo aproximadamente 343 MB |

## Arquitectura y entrenamiento

La arquitectura es un Vision Transformer estandar (ViT-Base) de 12 capas y 12 cabezas de atencion, con parches de 16x16 pixeles. Cada imagen se redimensiona a 224x224 pixeles, se convierte a RGB y se normaliza con media y desviacion tipica de 0.5 en cada canal. La salida es el token CLS de la ultima capa, un vector de 768 dimensiones que EIDORA normaliza con L2 para permitir comparaciones por similitud coseno.

El entrenamiento corresponde al checkpoint upstream google/vit-base-patch16-224: preentrenamiento supervisado en ImageNet-21K seguido de ajuste fino en ImageNet-1K a 224x224 pixeles, segun la model card del checkpoint fijado (revision 3f49326eb077187dfe1c2a2bb15fbd74e6ab91e3). EIDORA no declara entrenamiento adicional: unicamente elimina la cabeza de clasificacion, extrae el CLS y aplica normalizacion L2. La model card no proporciona un manifiesto completo de imagenes de entrenamiento.

## Capacidades

- Extraccion de embeddings de imagen: un vector float32 de 768 dimensiones por imagen.
- Comparacion visual mediante similitud coseno sobre los embeddings normalizados.
- Agrupamiento y proyeccion de imagenes para exploracion de colecciones.
- Comparacion de features supervisadas frente a modelos auto-supervisados (DINO) o CNN.
- Procesamiento por lotes de imagenes en formatos JPEG, PNG, BMP, GIF, TIFF y WebP.
- Ejecucion en ONNX Runtime con providers CUDA, CPU y CoreML (segun runtime y hardware instalados).
- No realiza deteccion de objetos, segmentacion ni prediccion de clases.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Busqueda visual por similitud: indexar los embeddings de 768 dimensiones de un catalogo de imagenes y recuperar las mas parecidas a una consulta mediante similitud coseno. Adecuado por la normalizacion L2 incluida y el formato ONNX listo para produccion.
- Deduplicacion de imagenes en repositorios digitales: calcular embeddings de una coleccion y agrupar vectores cercanos para detectar copias o variantes de una misma imagen.
- Organizacion de archivos fotograficos: proyectar los embeddings en 2D (por ejemplo con UMAP o t-SNE) para explorar visualmente una coleccion y detectar grupos tematicos.
- Comparacion de extractores de features: usar el modelo como referencia supervisada frente a DINO o redes CNN en estudios de representacion visual, tal como sugiere la model card.
- Filtrado previo en pipelines de vision: generar embeddings baratos en CPU o CoreML para prefiltrar candidatos antes de un modelo mas costoso.
- Analisis de colecciones culturales digitalizadas: agrupar fotografias, objetos e ilustraciones para exploracion, teniendo en cuenta que las categorias de ImageNet pueden no capturar distinciones especializadas.
- Integracion en aplicaciones de escritorio o moviles: el paquete ONNX con providers CoreML y CPU permite ejecutar la extraccion sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de retrieval, precision de clasificacion ni tiempos de inferencia.

## Requisitos de hardware

- VRAM estimada para inferencia: el grafo ONNX ocupa aproximadamente 343 MB; en float32 se puede ejecutar con menos de 1 GB de memoria, aunque el consumo real depende del tamano de lote y del runtime.
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente; no se requiere una A100 ni H100 para este tamano de modelo.
- Cabe en GPU de consumo: si, en cualquier GPU consumer moderna (por ejemplo, series RTX 30xx y 40xx) e incluso en CPU.
- Opciones de despliegue: ONNX Runtime (providers CUDA, CPU y CoreML); el paquete esta pensado para la aplicacion EIDORA, version minima 0.3.0.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Salida | Licencia | Formato |
|---|---|---|---|---|---|
| EIDORA/ViT_Base_Patch16_224 | Aproximadamente 86 M | 224x224 | Embedding CLS de 768 dim, L2 | Apache-2.0 | ONNX |
| google/vit-base-patch16-224 | Aproximadamente 86 M | 224x224 | Logits de 1000 clases | Apache-2.0 | Safetensors / PyTorch |
| facebook/dino-vitb16 | Aproximadamente 86 M | 224x224 | Embedding auto-supervisado | Apache-2.0 | PyTorch |
| Modelos CNN tipo ResNet-50 | Aproximadamente 25 M | 224x224 | Embedding o logits | Variable | Multiples |

La comparativa se limita a caracteristicas estructurales; no se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no localiza objetos ni produce predicciones de clase; solo genera embeddings.
- Las categorias de ImageNet pueden no capturar distinciones culturales o historicas especializadas, lo que limita la utilidad en dominios muy especificos.
- El redimensionado por defecto estira la imagen a 224x224, alterando las proporciones de imagenes no cuadradas; conviene revisar el efecto al interpretar similitudes.
- Solo se procesa el primer fotograma de imagenes animadas y la primera pagina de imagenes multipagina (GIF, TIFF).
- La calidad de la imagen (bordes, fondos, danos, reproduccion) puede afectar a las similitudes calculadas.
- Los grupos observados en una proyeccion no establecen por si mismos sujeto, autoria, fecha ni procedencia compartidos.
- Riesgo de sesgo heredado del entrenamiento en ImageNet-21K e ImageNet-1K.
- No hay datos publicados sobre alucinacion, latencia ni comportamiento en dominios fuera de distribucion.
- La licencia Apache-2.0 permite uso comercial, pero exige conservar la atribucion y los avisos aplicables.
- Los providers declarados (CUDA, CPU, CoreML) dependen del runtime, sistema operativo y hardware; la model card no confirma que todos hayan sido probados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EIDORA/ViT_Base_Patch16_224
- Checkpoint upstream: https://huggingface.co/google/vit-base-patch16-224
- Revision fijada del checkpoint upstream: https://huggingface.co/google/vit-base-patch16-224/blob/3f49326eb077187dfe1c2a2bb15fbd74e6ab91e3/README.md
- Paper original (ViT): https://arxiv.org/abs/2010.11929
- Web de EIDORA: https://www.eidora.org/
- Configuracion del paquete: https://huggingface.co/EIDORA/ViT_Base_Patch16_224/blob/main/config.yaml
