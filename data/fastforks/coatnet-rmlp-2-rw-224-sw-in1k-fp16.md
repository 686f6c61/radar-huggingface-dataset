# fastforks/coatnet-rmlp-2-rw-224-sw-in1k-fp16

## Resumen

`fastforks/coatnet-rmlp-2-rw-224-sw-in1k-fp16` es una conversión a float16 del modelo de clasificación de imágenes `timm/coatnet_rmlp_2_rw_224.sw_in1k`, publicada por el proyecto fastforks. No se trata de un modelo nuevo ni reentrenado: es el mismo conjunto de pesos de CoAtNet, con la precisión reducida de float32 a float16 para disminuir el tamaño del repositorio de 295,7 MB a 233,7 MB, manteniendo intactas las claves, las formas de los tensores y los tensores enteros.

El modelo subyacente es un CoAtNet (convolution + attention network) con configuración RMLP, resolución de entrada de 224x224 y pesos preentrenados en ImageNet-1k mediante la receta de `timm`. Combina bloques convolucionales en las etapas iniciales con bloques de autoatención en las etapas profundas, un diseño híbrido pensado para clasificación de imágenes con un equilibrio favorable entre coste computacional y precisión.

La relevancia de esta ficha es acotada: se trata de un artefacto de conversión de precisión, no de un modelo de propósito general. Resulta útil para quien quiera desplegar el clasificador CoAtNet con menor huella de memoria en GPU, pero no aporta capacidades nuevas ni mejoras de rendimiento respecto al original. La licencia Apache-2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CoAtNet (híbrido convolución + autoatención), variante RMLP |
| Parametros totales | no disponible (pesos en float16: 233,7 MB; original float32: 295,7 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224x224) |
| Tipos de cuantizacion | float16 (37 de 455 tensores flotantes convertidos; el resto permanece en float32) |
| Idiomas soportados | no disponible (clasificación de imágenes, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

CoAtNet es una arquitectura híbrida que apila bloques convolucionales en las primeras etapas y bloques de autoatención en las etapas más profundas, con el objetivo de combinar la eficiencia de las convoluciones para extraer características locales con la capacidad de modelado global de la atención. La variante RMLP incorpora capas MLP con conexiones residuales en los bloques, y los pesos `sw_in1k` corresponden a un preentrenamiento supervisado en ImageNet-1k según la receta de `timm`, con resolución de entrada de 224x224. No se dispone de detalles sobre el número exacto de tokens de entrenamiento ni sobre el uso de técnicas de ajuste fino adicionales.

Esta publicación concreta no implica ningún entrenamiento. El script `convert_fp16.py` de fastforks convierte cada valor float32 a su redondeo en float16, pero conserva en float32 un conjunto explícito de tensores: estadísticas de normalización, embeddings de posición y de token, tensores 0-d y 1-d, matrices que float16 alteraría de forma apreciable (valores absolutos mayores que 65504 o error relativo superior a 1e-3) y todos los tensores bajo los prefijos `stages.0`, `stages.1`, `stages.2`, `stages.3` y `stem` que el runner de fastforks calcula en float32 (plegados en convolución y repaquetados para el kernel). La conversión es determinista y se verificó que la carga en CUDA en float16 produce tensores byte a byte idénticos a los del original casteado, con la golden test del modelo superada.

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet-1k.
- Extracción de características visuales mediante el backbone CoAtNet, reutilizable para tareas de visión por transferencia.
- Procesamiento de imágenes de entrada a resolución 224x224.
- Inferencia en float16 en CUDA con equivalencia numérica verificada respecto al original float32.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking, visión generativa, audio ni ninguna capacidad multimodal más allá de la clasificación.

## Casos de uso

- Clasificación de imágenes en producción con restricciones de memoria: el archivo float16 ocupa 233,7 MB frente a 295,7 MB del original, lo que reduce la huella en GPU cuando se despliegan varias instancias del clasificador en paralelo.
- Etiquetado automático de datasets de imágenes: usar el modelo para preanotar las 1000 clases de ImageNet-1k y acelerar la revisión manual en pipelines de curación de datos.
- Backbone para transferencia en visión: congelar las primeras etapas convolucionales y ajustar las etapas de atención para tareas de clasificación específicas de dominio con datasets pequeños.
- Filtrado y moderación de contenido visual: clasificar imágenes entrantes en categorías genéricas como paso previo a un modelo más especializado o a una revisión humana.
- Extracción de embeddings visuales: usar las representaciones internas como entrada para sistemas de búsqueda por similitud o clustering de imágenes.
- Validación de pipelines de conversión de precisión: servir como caso de referencia para verificar que una conversión a float16 mantiene la salida del modelo original dentro de las tolerancias esperadas.
- Prototipado rápido en estaciones de trabajo con GPU de consumo: el tamaño reducido permite cargar el modelo en GPUs modestas para experimentos de clasificación sin necesidad de infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente documenta la verificación de equivalencia numérica de la conversión float16 frente al original float32 (comparación byte a byte de tensores y superación de la golden test), sin cifras de precisión (top-1, top-5) ni de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para los pesos en float16 (233,7 MB) más las activaciones de una entrada 224x224, holgadamente por debajo de 2 GB en la mayoría de configuraciones.
- GPU recomendadas: cualquier GPU NVIDIA con soporte de float16, incluidas RTX 3060, RTX 4060, RTX 4090, A100 y H100. La verificación de la conversión se realizó en una NVIDIA GeForce RTX 5060 Ti con torch 2.14.1+cu130.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna con al menos 2 GB de VRAM.
- Opciones de despliegue: el modelo está pensado para el runner de fastforks; también puede cargarse con `timm` (que soporta el modelo base) y exportarse a otros formatos. No se documenta soporte nativo para vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/coatnet-rmlp-2-rw-224-sw-in1k-fp16 | no disponible (233,7 MB en float16) | 224x224 | Equivalente numérico al original float32 (verificado) | Apache-2.0 | Hugging Face |
| timm/coatnet_rmlp_2_rw_224.sw_in1k | no disponible (295,7 MB en float32) | 224x224 | Referencia original en float32 | Apache-2.0 | Hugging Face |
| Otras variantes CoAtNet de timm | no disponible | 224x224 | no disponible | Apache-2.0 | Hugging Face |

La comparación relevante es exclusivamente con el modelo base del que deriva. No se dispone de datos de benchmarks que permitan comparar con arquitecturas alternativas de clasificación (ResNet, EfficientNet, ViT) de forma cuantitativa.

## Limitaciones y advertencias

- Es una conversión de precisión, no un modelo nuevo: no incorpora mejoras de precisión ni de capacidades respecto a `timm/coatnet_rmlp_2_rw_224.sw_in1k`.
- La reducción a float16 puede introducir diferencias numéricas mínimas en tensores no preservados en float32; aunque la verificación documentada las acota, conviene validar la salida en el dominio de uso concreto antes de desplegar en producción.
- El modelo está limitado a clasificación de imágenes en las 1000 clases de ImageNet-1k; no genera texto ni mantiene conversaciones.
- Riesgo de sesgos heredados del dataset ImageNet-1k y de la receta de entrenamiento original, no evaluados en esta publicación.
- No se documentan limitaciones de idioma porque el modelo no procesa lenguaje.
- La licencia Apache-2.0 permite uso comercial, pero el autor de la conversión (fastforks) no está afiliado a los autores del modelo original; conviene conservar la atribución correspondiente.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria adicional más allá de la verificación del propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/coatnet-rmlp-2-rw-224-sw-in1k-fp16
- Modelo base: https://huggingface.co/timm/coatnet_rmlp_2_rw_224.sw_in1k
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Script de conversión: `tools/convert_fp16.py` del repositorio fastforks (commit `ab4505eba`)
