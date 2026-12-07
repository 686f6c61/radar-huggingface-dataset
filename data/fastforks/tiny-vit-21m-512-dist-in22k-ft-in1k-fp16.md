# fastforks/tiny-vit-21m-512-dist-in22k-ft-in1k-fp16

## Resumen

`fastforks/tiny-vit-21m-512-dist-in22k-ft-in1k-fp16` es una conversión a float16 del checkpoint `timm/tiny_vit_21m_512.dist_in22k_ft_in1k`, un modelo de clasificación de imágenes de la familia TinyViT con 21 millones de parámetros y resolución de entrada de 512x512. Lo publica el proyecto fastforks, que no está afiliado a los autores originales del modelo, y se limita a reducir la precisión de los pesos sin reentrenar ni modificar la arquitectura.

El modelo base procede de la librería timm y fue entrenado en dos fases: preentrenamiento con destilación sobre ImageNet-22k y ajuste fino posterior sobre ImageNet-1k. TinyViT es una arquitectura híbrida que combina atención con convoluciones locales para reducir el coste computacional de los transformers de visión en resoluciones altas, lo que lo hace atractivo para clasificación de imágenes en entornos con recursos limitados.

La relevancia de esta ficha concreta es acotada: no es un modelo nuevo ni un avance técnico, sino un artefacto de cuantización pensado para cargarse directamente en float16 sobre CUDA con el runner de fastforks. El archivo resultante ocupa 46,1 MB frente a los 85,2 MB del original en float32, con verificación byte a byte de que la inferencia produce la misma salida que el checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TinyViT (transformer de vision hibrido con atencion y convoluciones locales) |
| Parametros totales | 21 M (aproximado, segun el nombre del checkpoint) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, entrada de imagen 512x512) |
| Tipos de cuantizacion | float16 (pesos); 50 de 269 tensores flotantes convertidos, el resto permanece en float32 |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin modulo linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint base es TinyViT, una arquitectura de vision que combina bloques de atencion con operaciones convolucionales locales para reducir el coste cuadratico de la atencion en imagenes de alta resolucion. El sufijo del nombre indica el pipeline de entrenamiento: `dist_in22k` corresponde a preentrenamiento con destilacion sobre ImageNet-22k y `ft_in1k` al ajuste fino posterior sobre ImageNet-1k. La entrada del modelo es de 512x512 píxeles.

Esta publicación concreta no entrena ni modifica el modelo: aplica una conversión determinista de float32 a float16 mediante el script `convert_fp16.py` del repositorio fastforks (commit `858bf2383`). Se convierten 50 de los 269 tensores flotantes; el resto se mantiene en float32 por decisión explícita: estadísticas de normalización, embeddings de posición y de tokens, tensores de dimensión 0 y 1, matrices que float16 alteraría de forma apreciable (valores absolutos superiores a 65504 o error relativo mayor que 1e-3) y todos los tensores bajo `head.`, `patch_embed.`, `stages.0.`, las convoluciones locales y los downsampling de las etapas 1 a 3, que el runner calcula en float32. Los nombres de claves, las formas y los tensores enteros no cambian.

## Capacidades

- Clasificación de imágenes con 1000 clases (ImageNet-1k) a resolución de 512x512.
- Extracción de características visuales mediante el tronco del modelo (uso como backbone).
- Inferencia en float16 sobre CUDA con el runner de fastforks, con salida verificada idéntica al original float32.
- Carga como safetensors estándar en cualquier framework compatible con `load_state_dict` (los tensores float16 se castean al dtype del modelo).
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No incluye visión generativa, detección, segmentación ni OCR; es exclusivamente un clasificador.

## Casos de uso

- Clasificación de imágenes a escala en servidores con GPU modesta: el checkpoint de 46,1 MB permite mantener muchos modelos en memoria o servir varias instancias por GPU, con una precisión numérica verificada equivalente al original.
- Etiquetado automático de catálogos de producto: al operar a 512x512 captura detalle fino en imágenes de e-commerce y devuelve una de las 1000 clases de ImageNet como etiqueta gruesa para enrutar el contenido.
- Filtrado previo en pipelines de datos: usar el modelo como primer clasificador barato para descartar o etiquetar imágenes antes de pasarlas a modelos mayores, reduciendo el coste total del pipeline.
- Extracción de embeddings visuales para búsqueda o agrupamiento: el tronco del modelo sirve como backbone ligero para generar representaciones y alimentar índices vectoriales.
- Prototipado rápido en investigación: el tamaño reducido y la licencia Apache-2.0 permiten integrarlo en experimentos sin fricción legal ni requisitos de hardware elevados.
- Despliegue en dispositivos de borde con GPU integrada: los 21 M de parámetros y el formato float16 encajan en entornos con memoria limitada, siempre que se use el runner de fastforks para aprovechar la conversión.
- Moderación de contenido visual a gran volumen: como clasificador de 1000 clases puede señalar categorías problemáticas en un primer filtro, con revisión humana posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta la verificación numérica de la conversión, no métricas de precisión sobre ImageNet u otros conjuntos:

| Modo | Error medio / máximo en logits (este archivo) | Error medio / máximo en logits (original) | Salida frente al original | Resultado |
|---|---|---|---|---|
| portable | 0,003409 / 0,0124 (cota 0,0095 / 0,031) | 0,003409 / 0,0124 (cota 0,0095 / 0,031) | idéntica | PASS |
| kernels | 0,003042 / 0,01153 (cota 0,0095 / 0,031) | 0,003042 / 0,01153 (cota 0,0095 / 0,031) | idéntica | PASS |

La verificación se realizó el 2026-12-07 sobre una NVIDIA GeForce RTX 5060 Ti con torch 2.14.1+cu130, comprobando que cada tensor que el runner mantiene en memoria (parámetros, buffers y copias de kernels plegadas y reempaquetadas) es byte a byte idéntico en modo portable y en modo kernels.

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 1 GB; el archivo de pesos ocupa 46,1 MB y el modelo tiene 21 M de parámetros.
- GPU recomendadas: cualquier GPU CUDA con soporte para float16; la verificación se hizo en una RTX 5060 Ti, por lo que tarjetas de gama media como RTX 3060, RTX 4060 o superiores son suficientes.
- Cabe holgadamente en GPU de consumo, incluidas las de gama de entrada con al menos 4 GB de VRAM.
- Opciones de despliegue: runner de fastforks (modo portable o kernels) para aprovechar la conversión; carga estándar como safetensors con `load_state_dict` en PyTorch; integración en timm si se castean los tensores float16 al dtype del modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución | Contexto de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/tiny-vit-21m-512-dist-in22k-ft-in1k-fp16 | 21 M | 512x512 | destilación en ImageNet-22k + ajuste en ImageNet-1k | Apache-2.0 | Hugging Face (fastforks) |
| timm/tiny_vit_21m_512.dist_in22k_ft_in1k | 21 M | 512x512 | idéntico | Apache-2.0 | Hugging Face (timm) |
| Otros TinyViT de timm (p. ej. variantes de 11 M o 5 M) | 5-21 M | 224x224 o 512x512 | pipelines similares en ImageNet | Apache-2.0 | Hugging Face (timm) |

La comparativa directa más relevante es con el checkpoint original de timm, del que este archivo es una conversión: misma arquitectura, mismos pesos efectivos y misma licencia, con la diferencia de tamaño (46,1 MB frente a 85,2 MB) y de precisión (float16 parcial frente a float32). Para alternativas de la misma categoría conviene consultar el catálogo de timm; no se dispone de datos de benchmarks que permitan comparar rendimiento entre ellas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo nuevo: es una conversión de precisión de un checkpoint existente, sin reentrenamiento ni ajuste. Cualquier limitación del modelo base se mantiene.
- Clasificador cerrado de 1000 clases de ImageNet: no reconoce categorías fuera de ese vocabulario y no ofrece descripciones en lenguaje natural.
- Riesgo de sesgo heredado del dataset de entrenamiento (ImageNet-22k e ImageNet-1k), con posibles desequilibrios por clase, contexto geográfico y demografía visual.
- Riesgo de alucinación en el sentido de falsos positivos: el modelo siempre devuelve una clase entre las 1000, incluso ante imágenes ambiguas o fuera de distribución.
- La conversión solo es óptima con el runner de fastforks; sin él, el archivo se carga como safetensors estándar y los tensores float16 se castean al dtype del modelo, perdiendo parte de la ventaja de tamaño.
- La verificación numérica se realizó en una única GPU (RTX 5060 Ti) y una única versión de torch; no se documentan pruebas en otras plataformas.
- Licencia Apache-2.0 permite uso comercial, pero los derechos de autor permanecen con los autores originales; la conversión es de los mantenedores de fastforks.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de adopción ni mantenimiento por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/tiny-vit-21m-512-dist-in22k-ft-in1k-fp16
- Modelo base en Hugging Face: https://huggingface.co/timm/tiny_vit_21m_512.dist_in22k_ft_in1k/tree/b6c3eef72d538073842c74813600f4816f1c9915
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Script de conversión (commit referenciado): `tools/convert_fp16.py` en el repositorio fastforks, commit `858bf2383`
- Referencia de licencia en timm: https://huggingface.co/timm/tiny_vit_11m_224.dist_in22k_ft_in1k
