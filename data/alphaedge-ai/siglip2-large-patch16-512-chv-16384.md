# alphaedge-ai/siglip2-large-patch16-512-chv-16384

## Resumen

`siglip2-large-patch16-512-chv-16384` es una versión recortada (trimmed) del codificador visión-lenguaje `google/siglip2-large-patch16-512` de Google, adaptada específicamente al idioma chuvasio (cv) mediante reducción de vocabulario. Lo publica la organización `alphaedge-ai` y se distribuye bajo licencia Apache 2.0. El modelo mantiene la arquitectura SigLIP 2 original (par de codificadores de imagen y texto con pérdida sigmoidea) pero reduce el vocabulario de 256.000 a 16.384 tokens, lo que elimina el 93,60% de las entradas del vocabulario y reduce el número total de parámetros de 882.313.218 a 636.946.434 (un 27,81% menos).

El objetivo es ofrecer un modelo de clasificación de imágenes zero-shot y de similitud imagen-texto con una huella de memoria notablemente menor, orientado a un único idioma de destino (chuvasio). Es relevante porque permite desplegar un codificador SigLIP 2 en entornos con recursos limitados cuando solo se necesita trabajar con ese idioma, a costa de perder cobertura multilingüe. El modelo se integra con las librerías `transformers` (pipeline `zero-shot-image-classification`) y `sentence-transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (par de codificadores imagen-texto, transformer con pérdida sigmoidea) |
| Parametros totales | 636.946.434 (modelo recortado); 882.313.218 en el original |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base se etiqueta como `quantized` en el Hub por la reducción de vocabulario) |
| Idiomas soportados | cv (chuvasio) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 de `google/siglip2-large-patch16-512`: un codificador de visión con parches de 16x16 a resolución 512 y un codificador de texto, entrenados conjuntamente con una función de pérdida sigmoidea en lugar de softmax contrastivo. La innovación de esta variante es el método de *trimming* descrito en el blog de Hugging Face "Introduction to Trimming": se reduce el vocabulario del tokenizador y se recortan las filas correspondientes de la matriz de embeddings del codificador de texto, conservando solo los tokens más relevantes para el idioma objetivo.

Según la model card, el vocabulario se reduce de 256.000 a 16.384 tokens (93,60% de reducción) y el total de parámetros baja un 27,81%. La minería de tokens se realizó sobre 77.005 textos del conjunto de datos `lbourdois/fineweb-2-trimming`. No se detallan en la información disponible el número de tokens de entrenamiento, la composición completa del dataset ni si hubo fases de ajuste fino posteriores al recorte.

## Capacidades

- Clasificación de imágenes zero-shot: el pipeline `zero-shot-image-classification` permite asignar etiquetas candidatas en chuvasio a una imagen sin entrenamiento adicional.
- Similitud imagen-texto: mediante `sentence-transformers` se generan embeddings de imagen y de texto y se calcula su similitud coseno.
- Recuperación multimodal: búsqueda de imágenes por descripción textual (y viceversa) en chuvasio.
- Representaciones densas de imagen y texto para tareas de retrieval y clustering.
- Capacidad multilingüe limitada: al haberse eliminado los tokens no frecuentes en chuvasio, el rendimiento en otros idiomas puede degradarse.
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso, visión generativa ni modo de razonamiento.

## Casos de uso

- Clasificación automática de imágenes en chuvasio: usar el pipeline `zero-shot-image-classification` con etiquetas candidatas en chuvasio para etiquetar catálogos de imágenes sin necesidad de un conjunto de entrenamiento específico.
- Búsqueda semántica de imágenes en un archivo digital en chuvasio: generar embeddings con `sentence-transformers` y recuperar imágenes por consultas textuales en ese idioma.
- Moderación de contenido visual con etiquetas en chuvasio: clasificar imágenes entrantes contra un conjunto de categorías definidas por el operador en chuvasio.
- Organización de archivos fotográficos o patrimoniales: agrupar imágenes por similitud con embeddings densos y etiquetas textuales en chuvasio.
- Sistemas de recomendación visual de bajo coste: desplegar el modelo recortado en entornos con memoria limitada donde solo se requiere el idioma chuvasio, aprovechando la reducción del 27,81% en parámetros.
- Accesibilidad y descripción de imágenes: emparejar imágenes con descripciones textuales en chuvasio para generar metadatos o alt-text.
- Filtrado de imágenes en pipelines de datos: usar la similitud imagen-texto para descartar o priorizar imágenes según criterios textuales en chuvasio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 636.946.434 parámetros en safetensors (repo de 2,5 GB), la inferencia en precisión completa requiere del orden de varios GB de VRAM, y menos con cuantización, aunque no se documentan cifras concretas.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible (no se especifican modelos concretos).
- Opciones de despliegue: `transformers` (pipeline `zero-shot-image-classification`) y `sentence-transformers`, según la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-large-patch16-512-chv-16384` | 636.946.434 | 16.384 | cv | apache-2.0 | Versión recortada para chuvasio |
| `google/siglip2-large-patch16-512` | 882.313.218 | 256.000 | multilingüe | no disponible en la información | Modelo base original |
| Otras variantes trimmed de SigLIP 2 | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos |

La comparativa directa más fiable es con el modelo base: el recortado reduce parámetros un 27,81% y vocabulario un 93,60%, a cambio de perder cobertura multilingüe y conservar solo chuvasio. No se dispone de resultados de benchmarks para comparar el rendimiento frente al original.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens no frecuentes en chuvasio, por lo que el rendimiento en otros idiomas puede degradarse notablemente.
- La model card advierte explícitamente de que el modelo puede no funcionar bien para otros idiomas distintos del chuvasio.
- No se han publicado benchmarks que confirmen que el rendimiento en chuvasio sea equivalente al del modelo original.
- Riesgo de sesgos heredados del modelo base y de los datos de minería (`lbourdois/fineweb-2-trimming`), no documentados en la información disponible.
- Riesgo de alucinación en la generación de etiquetas o descripciones: no disponible (el modelo es un codificador, no un generador de texto libre).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datos de minería.
- El modelo tiene pocas descargas (27) y 0 likes en el Hub, lo que indica una validación comunitaria muy limitada.
- No se documentan requisitos de hardware ni latencias, por lo que el despliegue en producción requiere validación propia.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-large-patch16-512-chv-16384
- Modelo base: https://huggingface.co/google/siglip2-large-patch16-512
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
