# alphaedge-ai/siglip2-base-patch16-512-som-16384

## Resumen

`siglip2-base-patch16-512-som-16384` es una versión podada (*trimmed*) del codificador visión-lenguaje `google/siglip2-base-patch16-512`, publicada por `alphaedge-ai`. El modelo reduce el vocabulario del tokenizador de 256.000 a 16.384 tokens mediante la técnica de *trimming* descrita por Hugging Face, lo que rebaja el número de parámetros de 375,8 millones a 191,8 millones (un 48,97 % menos) y reduce el tamaño del repositorio a 0,8 GB.

El podado se ha optimizado para el idioma somalí (`so`), usando 200.000 textos del conjunto de datos `lbourdois/fineweb-2-trimming` para seleccionar los tokens que se conservan. El resultado es un codificador SigLIP 2 con arquitectura ViT con parches de 16×16 y resolución de entrada de 512×512, pensado para clasificación de imágenes de cero disparos (*zero-shot image classification*) y similitud texto-imagen.

Su relevancia radica en que permite desplegar un codificador multimodal SigLIP 2 en entornos con memoria limitada y para un idioma de bajos recursos como el somalí, manteniendo el comportamiento del modelo original dentro de ese dominio lingüístico y con licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (codificador visión-lenguaje basado en ViT, parches 16×16, entrada 512×512) |
| Parámetros totales | 191.798.786 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings, no generativo) |
| Tipos de cuantización | no disponible (el repositorio se distribuye en safetensors; es posible cuantizar a posteriori con herramientas estándar) |
| Idiomas soportados | somalí (`so`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `google/siglip2-base-patch16-512`: un codificador de imágenes tipo Vision Transformer con parches de 16×16 sobre entradas de 512×512 píxeles, emparejado con un codificador de texto, entrenado con la función de pérdida SigLIP (sigmoide en lugar de softmax) que permite clasificación de cero disparos y cálculo de similitudes texto-imagen.

Sobre esa base, `alphaedge-ai` aplica el método de *trimming*: se analizan 200.000 textos en somalí del conjunto `lbourdois/fineweb-2-trimming` para determinar qué tokens del vocabulario original (256.000) son relevantes y se conservan únicamente 16.384 (una reducción del 93,60 %). Al eliminar filas de la matriz de embeddings y de la capa de salida del codificador de texto, el número de parámetros cae un 48,97 % respecto al modelo original. No se indica en la información disponible si hubo un reentrenamiento posterior al podado ni detalles sobre el proceso de ajuste fino.

## Capacidades

- Clasificación de imágenes de cero disparos (*zero-shot image classification*) con etiquetas candidatas en somalí.
- Generación de embeddings de imagen y de texto para búsqueda y recuperación multimodal.
- Cálculo de similitud texto-imagen mediante `sentence-transformers`.
- Procesamiento de imágenes a resolución 512×512 con parches de 16×16.
- Soporte multilingüe limitado al somalí tras el podado del vocabulario.
- No es un modelo generativo: no produce texto libre ni razonamiento multi-paso.
- No se documenta soporte de *tool calling*, agentes ni modo de razonamiento.

## Casos de uso

- Clasificación automática de imágenes en somalí: el modelo permite etiquetar fotografías con categorías escritas en somalí sin necesidad de entrenamiento específico, usando el pipeline `zero-shot-image-classification` de Transformers.
- Búsqueda multimodal en catálogos: generando embeddings de imagen y de texto con `sentence-transformers`, se puede construir un índice de recuperación que permita buscar imágenes mediante consultas en somalí.
- Moderación de contenido visual: clasificación de cero disparos para detectar categorías de riesgo en imágenes con etiquetas definidas en somalí, útil en plataformas que operan en esa lengua.
- Organización de archivos fotográficos: etiquetado automático de grandes colecciones de imágenes en función de descripciones textuales en somalí, reduciendo el coste frente a un modelo multilingüe completo.
- Despliegue en dispositivos con memoria limitada: al ocupar 0,8 GB y 191,8 millones de parámetros, el modelo cabe en GPUs de consumo y en entornos *edge* donde el SigLIP 2 original de 375,8 millones de parámetros resultaría más pesado.
- Investigación en visión-lenguaje para lenguas de bajos recursos: sirve como base para experimentos de adaptación de codificadores multimodales al somalí con un vocabulario compacto.
- Filtrado y curación de conjuntos de datos: clasificación de imágenes en pipelines de preparación de datos para proyectos que trabajen con contenido en somalí.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 0,8 GB de pesos más memoria de activaciones; en fp16/bf16, alrededor de 0,4 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo cabe con holgura en RTX 3060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con 2 GB o más de VRAM, e incluso en CPU para cargas por lotes pequeñas.
- Opciones de despliegue: `transformers` (pipeline de `zero-shot-image-classification`), `sentence-transformers`, y exportación a ONNX u otros formatos mediante herramientas estándar; no se documenta compatibilidad específica con vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos generativos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Idiomas | Licencia | Contexto / tarea |
|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-base-patch16-512-som-16384` | 191,8 M | 16.384 | somalí | Apache 2.0 | Clasificación de cero disparos y embeddings |
| `google/siglip2-base-patch16-512` | 375,8 M | 256.000 | multilingüe | Apache 2.0 | Clasificación de cero disparos y embeddings |
| Otros SigLIP 2 podados por idioma | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo comparado más directo es su base `google/siglip2-base-patch16-512`: el podado reduce parámetros y vocabulario a cambio de perder cobertura multilingüe, conservando el rendimiento esperado en somalí según la model card.

## Limitaciones y advertencias

- El podado del vocabulario elimina tokens no usados en somalí, por lo que el rendimiento en otros idiomas puede degradarse notablemente.
- La model card advierte de que el modelo "debería comportarse de forma similar" al original en somalí, pero no aporta métricas que lo confirmen.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones de sesgo ni de robustez; al ser un codificador de similitud, los errores se manifiestan como clasificaciones incorrectas.
- No es un modelo generativo: no debe usarse para tareas de generación de texto, razonamiento o diálogo.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base `google/siglip2-base-patch16-512` y del conjunto de datos de *mining*.
- El modelo tiene muy pocas descargas (27) y ningún "like", lo que indica una validación comunitaria escasa.
- No se dispone de información sobre cuantizaciones oficiales ni sobre latencia en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-base-patch16-512-som-16384
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-512
- Conjunto de datos de *mining*: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre *trimming*: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2 (arXiv:2502.14786): https://arxiv.org/abs/2502.14786
