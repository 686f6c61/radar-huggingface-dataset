# alphaedge-ai/siglip2-so400m-patch16-512-swe-16384

## Resumen

`siglip2-so400m-patch16-512-swe-16384` es una versión recortada (trimmed) del codificador visión-lenguaje `google/siglip2-so400m-patch16-512`, publicada por alphaedge-ai. El modelo reduce el vocabulario del tokenizador original de 256.000 a 16.384 tokens, seleccionados específicamente para sueco (código `sv`), lo que disminuye el tamaño total de pesos un 24,29 % (de 1.136.555.698 a 860.518.066 parámetros) y reduce la huella de memoria.

Se trata de un modelo multimodal de tipo SigLIP 2, con parches de 16x16 y resolución de entrada de 512 píxeles, orientado a tareas de clasificación de imágenes zero-shot y similitud texto-imagen mediante embeddings. Su relevancia radica en que permite desplegar un codificador visión-lenguaje en entornos con restricciones de memoria para aplicaciones en sueco, manteniendo el comportamiento del modelo base en ese idioma.

La poda del vocabulario se realizó con el método de trimming descrito en el blog de Hugging Face, usando 200.000 textos en sueco del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens más frecuentes. El modelo se distribuye bajo licencia Apache 2.0 y en formato safetensors, con integración en `sentence-transformers` y en el pipeline de `transformers` para clasificación de imágenes zero-shot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (codificador visión-lenguaje, transformer con parches de 16x16 y resolución 512) |
| Parametros totales | 860.518.066 (24,29 % menos que el modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings, no generativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | sueco (`sv`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3,4 GB |
| Tamano de vocabulario | 16.384 tokens (frente a 256.000 del original) |
| Modelo base | google/siglip2-so400m-patch16-512 |
| Libreria | sentence-transformers |
| Pipeline | zero-shot-image-classification |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 del modelo base de Google: un codificador de imágenes basado en transformer con tokenización por parches de 16x16 píxeles a resolución 512, emparejado con un codificador de texto. SigLIP 2 introduce mejoras sobre SigLIP original en comprensión semántica, localización y características densas, según el paper arXiv:2502.14786.

El proceso de trimming no reentrena el modelo desde cero: se identifican los 16.384 tokens más relevantes para el sueco a partir de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, se recorta el vocabulario del tokenizador y se eliminan las filas correspondientes de la matriz de embeddings del codificador de texto. El resto de pesos se conserva del modelo base. Según la model card, el modelo debería comportarse de forma similar al original en sueco, pero puede degradarse en otros idiomas cuyos tokens fueron eliminados.

## Capacidades

- Clasificación de imágenes zero-shot: permite asignar etiquetas candidatas en sueco a una imagen y obtener puntuaciones de similitud.
- Similitud texto-imagen: genera embeddings de imágenes y de textos en sueco para búsqueda y recuperación multimodal.
- Codificación de imágenes: produce representaciones vectoriales de imágenes para tareas de recuperación y clustering.
- Codificación de texto en sueco: genera embeddings de texto compatibles con el espacio de imágenes.
- Integración con `sentence-transformers` y con el pipeline `zero-shot-image-classification` de `transformers`.
- No es un modelo generativo: no produce texto libre ni soporta tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Clasificación automática de imágenes en sueco: en un sistema de gestión de activos digitales, se pueden pasar etiquetas candidatas en sueco (por ejemplo, categorías de producto) y obtener la clase más probable para cada imagen sin entrenamiento adicional.
- Búsqueda multimodal en sueco: indexar un catálogo de imágenes mediante embeddings y permitir consultas en texto sueco, recuperando las imágenes más similares por similitud coseno.
- Moderación de contenido visual: etiquetar imágenes con categorías predefinidas en sueco para filtrar contenido no deseado en plataformas orientadas a usuarios suecos.
- Organización de archivos fotográficos: agrupar y etiquetar automáticamente imágenes por similitud semántica usando los embeddings de imagen generados.
- Recomendación visual: calcular similitud entre imágenes y descripciones en sueco para sugerir productos o contenidos relacionados.
- Análisis de redes sociales: clasificar imágenes publicadas en sueco con etiquetas temáticas para estudios de contenido o monitorización de tendencias.
- Verificación de accesibilidad: asociar descripciones textuales en sueco a imágenes para comprobar su correspondencia semántica en pipelines de generación de texto alternativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 860 millones de parámetros en safetensors (aproximadamente 3,4 GB de pesos en fp32), la inferencia en fp32 requiere del orden de 3,5-4 GB de VRAM; en fp16/bf16 se reduce a unos 1,7-2 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp32 o 2 GB para fp16; GPU de gama alta como A100, H100 o RTX 4090 no son necesarias y resultan sobredimensionadas para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 (12 GB), RTX 4060 (8 GB) o superiores, así como en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: `sentence-transformers`, pipeline de `transformers`, y servidores de embeddings compatibles con la API de `sentence-transformers`. No se ha confirmado soporte específico en vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto / Pipeline |
|---|---|---|---|---|---|
| alphaedge-ai/siglip2-so400m-patch16-512-swe-16384 | 860.518.066 | 16.384 | sueco | Apache 2.0 | zero-shot-image-classification |
| google/siglip2-so400m-patch16-512 | 1.136.555.698 | 256.000 | multilingue | Apache 2.0 | zero-shot-image-classification |
| Otros modelos SigLIP 2 de Google | no disponible | no disponible | multilingue | Apache 2.0 | no disponible |

La principal diferencia frente al modelo base es la reducción del vocabulario (93,60 %) y del tamaño de pesos (24,29 %), a cambio de perder cobertura multilingüe fuera del sueco.

## Limitaciones y advertencias

- El modelo está optimizado exclusivamente para sueco; el rendimiento en otros idiomas puede degradarse significativamente porque se eliminaron tokens no frecuentes en sueco.
- No es un modelo generativo: no produce texto, no soporta razonamiento, tool calling ni agentes.
- El proceso de trimming no reentrena el modelo, por lo que puede haber pequeñas pérdidas de rendimiento respecto al modelo base incluso en sueco.
- Riesgo de alucinación en clasificación: las puntuaciones de similitud no son probabilidades calibradas y pueden asignar etiquetas incorrectas cuando ninguna candidata es adecuada.
- Sesgos: hereda los sesgos del modelo base SigLIP 2 y de los datos de entrenamiento originales; no se documentan análisis de sesgo específicos para esta versión recortada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base y del dataset de trimming.
- Para producción: verificar el rendimiento real en el dominio de aplicación antes de desplegar, dado que no hay benchmarks publicados para esta versión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-so400m-patch16-512-swe-16384
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch16-512
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
