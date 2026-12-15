# alphaedge-ai/siglip2-giant-opt-patch16-384-nld-32768

## Resumen

`siglip2-giant-opt-patch16-384-nld-32768` es una versión recortada (trimmed) del codificador visión-lenguaje SigLIP 2 de Google en su variante giant optimizada, adaptada específicamente al neerlandés mediante reducción de vocabulario. Lo publica el usuario `alphaedge-ai` y se distribuye bajo licencia Apache 2.0 con la librería `sentence-transformers`. El modelo no es generativo: produce embeddings conjuntos de imagen y texto para tareas de clasificación zero-shot y búsqueda multimodal.

La modificación principal consiste en reducir el vocabulario del tokenizador de 256.000 a 32.768 tokens, lo que elimina un 87,20 % de las entradas del vocabulario y reduce el número total de parámetros de 1.871.885.426 a 1.614.722.162 (un 13,74 % menos). El resultado es un modelo de aproximadamente 1,6 mil millones de parámetros con menor huella de memoria, pensado para aplicaciones en neerlandés donde el vocabulario multilingüe completo resulta redundante.

Su relevancia actual radica en que demuestra una técnica práctica de compresión de modelos multimodales sin reentrenamiento completo: el recorte de vocabulario permite desplegar encoders de visión-lenguaje grandes en entornos con restricciones de memoria manteniendo un comportamiento cercano al original en el idioma objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (vision-language encoder, transformer de doble torre con pérdida sigmoide) |
| Parametros totales | 1.614.722.162 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (encoder de texto con ventana limitada; no se especifica en la información) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones derivadas no documentadas) |
| Idiomas soportados | neerlandés (nl) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 de Google (paper arXiv:2502.14786), un codificador visión-lenguaje de doble torre que combina un encoder de imágenes ViT con parches de 16x16 a resolución 384 y un encoder de texto, entrenados con una función de pérdida sigmoide en lugar de softmax contrastivo. La variante "opt" corresponde a la versión optimizada del modelo giant de SigLIP 2.

Sobre esa base, `alphaedge-ai` aplica la técnica de trimming descrita en el blog de Hugging Face: se minaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` en neerlandés para identificar los tokens realmente utilizados, y se recortó el vocabulario del tokenizador a 32.768 entradas. Las filas de la matriz de embeddings correspondientes a tokens eliminados se descartan, lo que explica la reducción de parámetros. No se documenta reentrenamiento posterior ni ajuste fino adicional tras el recorte.

## Capacidades

- Clasificación de imágenes zero-shot mediante etiquetas candidatas en neerlandés.
- Generación de embeddings conjuntos de imagen y texto para similitud multimodal.
- Búsqueda y recuperación texto-imagen y imagen-texto (image-text retrieval).
- Similitud semántica entre imágenes y descripciones textuales en neerlandés.
- Integración con `sentence-transformers` para calcular matrices de similitud.
- Integración con el pipeline `zero-shot-image-classification` de Transformers.
- No es un modelo generativo: no produce texto libre ni razonamiento.

## Casos de uso

- Moderación de contenido visual en plataformas neerlandesas: clasificar imágenes entrantes contra etiquetas candidatas definidas por el operador (por ejemplo, categorías de contenido sensible) sin necesidad de entrenar un clasificador específico.
- Etiquetado automático de catálogos de producto: asignar categorías a imágenes de inventario comparándolas con descripciones textuales en neerlandés, aprovechando la reducción de memoria para servir el modelo en infraestructura modesta.
- Búsqueda visual en archivos digitales: indexar imágenes mediante embeddings y recuperarlas con consultas en neerlandés, útil en bibliotecas, museos o archivos fotográficos neerlandeses.
- Organización de fototecas personales o corporativas: agrupar y filtrar imágenes por similitud con descripciones textuales sin etiquetado manual previo.
- Filtrado de imágenes en pipelines de datos: descartar o clasificar imágenes de un corpus según criterios textuales antes de alimentar otros modelos, con menor coste de memoria que el modelo original.
- Sistemas de accesibilidad: generar descripciones o etiquetas en neerlandés para imágenes y verificar su correspondencia semántica en aplicaciones de lectura asistida.
- Detección de duplicados o near-duplicates visuales: comparar embeddings de imágenes para identificar contenido repetido en bases de datos grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo recortado "debería comportarse de forma similar al original" en neerlandés, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 6,5 GB de pesos (tamaño del repo), más overhead de activaciones; en fp16/bf16 alrededor de 3,2-3,5 GB.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción con alto throughput; RTX 4090 o A6000 para inferencia en fp16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM en fp16 (por ejemplo RTX 3070/4060 Ti en adelante); en cuantización de 8 bits o 4 bits podría caber en GPUs de 4-6 GB, aunque no se documentan cuantizaciones oficiales.
- Opciones de despliegue: `sentence-transformers`, pipeline de Transformers, y servidores de embeddings compatibles con sentence-transformers (por ejemplo, Text Embeddings Inference de Hugging Face). No se documenta soporte de llama.cpp ni Ollama, al no ser un modelo generativo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/siglip2-giant-opt-patch16-384-nld-32768 | 1.614.722.162 | 32.768 | nl | apache-2.0 | Versión recortada para neerlandés |
| google/siglip2-giant-opt-patch16-384 | 1.871.885.426 | 256.000 | multilingüe | apache-2.0 | Modelo base original |
| Otros SigLIP 2 recortados por idioma | no disponible | no disponible | varios | apache-2.0 | Familia de derivados con la misma técnica de trimming |

El modelo base de Google ofrece cobertura multilingüe completa con un 13,74 % más de parámetros y un vocabulario ocho veces mayor; la versión recortada sacrifica cobertura lingüística fuera del neerlandés a cambio de menor huella de memoria.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en neerlandés; el rendimiento en otros idiomas puede degradarse notablemente, según advierte la propia model card.
- No es un modelo generativo: no puede producir texto, responder preguntas ni razonar; solo genera embeddings y puntuaciones de similitud.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas en zero-shot cuando las etiquetas candidatas son ambiguas o el dominio visual está poco representado.
- La técnica de trimming puede introducir sesgos hacia el corpus de minería (`lbourdois/fineweb-2-trimming`, 200.000 textos), que puede no representar todos los registros del neerlandés (formal, coloquial, regional).
- No se han publicado benchmarks que verifiquen la degradación real frente al modelo original; la afirmación de rendimiento similar es una expectativa del autor, no un dato medido.
- Licencia Apache 2.0: permite uso comercial con atribución, pero conviene revisar las condiciones del modelo base de Google por si añaden restricciones adicionales.
- El modelo tiene pocas descargas (23) y ningún "like" en el momento de la consulta, lo que indica poca validación comunitaria.
- No se documentan cuantizaciones oficiales ni formatos GGUF/ONNX; el despliegue en entornos sin PyTorch requeriría conversión propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-giant-opt-patch16-384-nld-32768
- Modelo base: https://huggingface.co/google/siglip2-giant-opt-patch16-384
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
