# lm-kit/nomic-embed-vision-1.5-gguf

## Resumen

Nomic Embed Vision v1.5 en formato GGUF es una cuantizacion del modelo de embeddings visuales nomic-ai/nomic-embed-vision-v1.5, publicada por lm-kit para su ejecucion en el motor nativo de LM-Kit.NET y LM-Kit One. Convierte una imagen RGB de 224 x 224 en un vector de 768 dimensiones que comparte espacio de representacion con Nomic Embed Text v1.5, lo que permite busqueda de imagenes por ejemplo o por texto.

El modelo cuenta con 92.380.544 parametros y se distribuye como un unico archivo GGUF de aproximadamente 101 MB con matrices en Q8_0. Su relevancia practica radica en que ofrece embeddings multimodales alineados con texto en un formato ligero ejecutable en CPU o NPU Intel, sin necesidad de GPU, y con una fidelidad declarada de al menos 0,9997 de similitud coseno frente al modelo original en precision completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de extraccion de caracteristicas de imagen; red neuronal descrita como programa del ejecutor de LM-Kit) |
| Parametros totales | 92.380.544 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada fija de imagen 224 x 224 RGB normalizada) |
| Tipos de cuantizacion | Q8_0 (matrices en Q8_0, resto en precision completa) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`nomic-embed-vision-1.5-Q8_0.gguf`, 100.988.544 bytes) |
| Dimension de salida | 768 valores por imagen |
| Entrada | imagen 224 x 224 RGB, normalizada |
| SHA-256 del archivo | `17fef9f807414fe8e607eb47b35cf07f40bd34e4d1ffdbf012a65b7c8ddf62ed` |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (tipo de backbone, capas, atencion o datos de entrenamiento). Se sabe que nomic-ai/nomic-embed-vision-v1.5 es un modelo de extraccion de caracteristicas de imagen cuyo proposito es generar embeddings alineados con los de Nomic Embed Text v1.5, de modo que imagenes y texto puedan compararse directamente en el mismo espacio vectorial.

Esta version GGUF proviene de `model.safetensors` del repositorio original (SHA-256 `4616912a7cc91c06115ce7ccb9807095516b3d63a560ebf88057f626fb3535d6`). Las matrices se almacenan en Q8_0 y el resto de tensores en precision completa. El autor declara que, sobre 12 fotos, la similitud coseno entre el vector generado por este archivo y el del modelo en precision completa es de al menos 0,9997. El archivo describe la red como un programa del ejecutor de red de LM-Kit, por lo que otras herramientas GGUF no pueden ejecutarlo.

## Capacidades

- Extraccion de embeddings de imagen: genera un vector de 768 dimensiones a partir de una imagen RGB de 224 x 224 normalizada.
- Busqueda de imagenes por ejemplo: comparacion de vectores entre imagenes mediante similitud coseno.
- Busqueda de imagenes por texto: al compartir espacio vectorial con Nomic Embed Text v1.5, los vectores de imagen son comparables con embeddings de texto.
- Ejecucion en CPU o NPU Intel, sin requerir GPU.
- Integracion nativa con LM-Kit.NET mediante `LM.LoadFromModelID("nomic-embed-vision")` y la clase `Embedder`.
- No dispone de generacion de texto, razonamiento, tool calling, agentes ni capacidades multilingues: es exclusivamente un modelo de embeddings.

## Casos de uso

- Busqueda visual en catalogos de producto: indexar las imagenes de un catalogo como vectores de 768 dimensiones y recuperar los productos visualmente mas similares a una imagen de consulta mediante similitud coseno.
- Busqueda multimodal por texto en bibliotecas de imagenes: combinar este modelo con Nomic Embed Text v1.5 para recuperar imagenes a partir de una descripcion textual, gracias al espacio vectorial compartido entre ambos.
- Deduplicacion y agrupacion de imagenes: calcular embeddings de un corpus de fotos y detectar duplicados o clusters visuales comparando vectores.
- Moderacion y clasificacion visual por similitud: comparar imagenes entrantes contra un conjunto de referencia etiquetado para filtrar contenido, sin necesidad de entrenar un clasificador nuevo.
- Sistemas de recomendacion visual: usar la similitud entre embeddings de imagenes vistas y del catalogo para sugerir contenido relacionado en aplicaciones de escritorio o servidor con CPU.
- Procesamiento en entornos sin GPU: despliegue en equipos con CPU o NPU Intel donde no hay acelerador grafico disponible, aprovechando el tamano reducido del archivo (aproximadamente 101 MB).
- Indexacion de archivos locales en aplicaciones .NET: integrar la extraccion de embeddings en herramientas de gestion documental o de fotos construidas con LM-Kit.NET.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de fidelidad proporcionado es que, sobre 12 fotos, la similitud coseno entre los vectores de esta cuantizacion Q8_0 y los del modelo en precision completa es de al menos 0,9997.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el archivo pesa aproximadamente 101 MB y puede ejecutarse en CPU o NPU Intel.
- GPU recomendadas: no aplica; el modelo esta pensado para CPU o NPU Intel.
- Cabe en cualquier equipo consumer: si, dado su tamano reducido (92,4 millones de parametros, archivo de ~101 MB).
- Opciones de despliegue: motor nativo de LM-Kit.NET y LM-Kit One. Otras herramientas GGUF (llama.cpp, Ollama, vLLM, TGI) no pueden ejecutarlo segun la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lm-kit/nomic-embed-vision-1.5-gguf | 92.380.544 | imagen 224 x 224 RGB | vector de 768 | Apache 2.0 | GGUF para LM-Kit |
| nomic-ai/nomic-embed-vision-v1.5 | no disponible en la informacion | imagen 224 x 224 RGB | vector de 768 | Apache 2.0 | safetensors en Hugging Face |
| nomic-embed-vision-1.5-lmk (archivo anterior) | no disponible | no disponible | no disponible | Apache 2.0 | formato LM-Kit; vectores no intercambiables con esta version |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no aplica directamente al ser un modelo de embeddings, aunque la calidad de la recuperacion depende de la representacion aprendida del modelo base.
- Limitaciones de entrada: solo acepta imagenes de 224 x 224 RGB normalizadas; no procesa texto ni otros formatos directamente.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial con atribucion y avisos correspondientes.
- Compatibilidad: el archivo solo funciona en el motor de LM-Kit; otras herramientas GGUF no pueden ejecutarlo.
- Interoperabilidad de vectores: los vectores del archivo anterior `nomic-embed-vision-1.5-lmk` no son intercambiables con los de esta version; es necesario volver a generar los embeddings de las imagenes almacenadas.
- Idiomas: no disponible; el modelo no procesa texto, por lo que el soporte linguistico depende del modelo de texto emparejado (Nomic Embed Text v1.5).

## Enlaces

- Hugging Face: https://huggingface.co/lm-kit/nomic-embed-vision-1.5-gguf
- Modelo base: https://huggingface.co/nomic-ai/nomic-embed-vision-v1.5
- Modelo de texto emparejado: https://huggingface.co/lm-kit/nomic-embed-text-1.5
- Producto LM-Kit.NET: https://lm-kit.com/products/lm-kit-net/
