# alphaedge-ai/siglip2-so400m-patch16-512-som-16384

## Resumen

`siglip2-so400m-patch16-512-som-16384` es una versión recortada (trimmed) del codificador visión-lenguaje `google/siglip2-so400m-patch16-512` de Google, publicada por `alphaedge-ai` y optimizada específicamente para el idioma somalí mediante reducción de vocabulario. El recorte lleva el vocabulario de 256.000 a 16.384 tokens (una reducción del 93,60 %) y el total de parámetros de 1.136.555.698 a 860.518.066 (24,29 % menos), lo que se traduce en un repositorio de 3,4 GB y una huella de memoria notablemente menor.

El modelo mantiene la tarea original de SigLIP 2: clasificación de imágenes zero-shot y similitud texto-imagen mediante embeddings. La utilidad práctica del recorte es doble: por un lado reduce los requisitos de memoria y almacenamiento en despliegues de visión por computador; por otro, al eliminar del vocabulario los tokens poco frecuentes en somalí, el modelo queda especializado en ese idioma y deja de ser fiable para otros.

Es relevante ahora porque SigLIP 2 (publicado en 2025) es una de las familias de codificadores visión-lenguaje de referencia para tareas de recuperación y clasificación multimodal, y la técnica de trimming permite adaptar esos modelos a idiomas de bajos recursos sin reentrenar desde cero. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (codificador visión-lenguaje tipo transformer, patch 16, resolución 512) |
| Parámetros totales | 860.518.066 |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de embeddings; no aplica ventana de contexto generativa) |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantizaciones derivadas no documentadas) |
| Idiomas soportados | somalí (`so`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

Datos adicionales del repositorio: tamaño del repo 3,4 GB, librería `sentence-transformers`, pipeline `zero-shot-image-classification`, 39 descargas y 0 likes en el momento de la consulta, región `eu`.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 de `google/siglip2-so400m-patch16-512`: un codificador de visión con parches de 16×16 a resolución 512 y un codificador de texto emparejado mediante pérdida sigmoidea (SigLIP), diseñado para producir embeddings alineados de imagen y texto. La variante `so400m` corresponde al tamaño de 400 millones de parámetros del backbone de visión; el total reportado de 860.518.066 parámetros incluye ambos torres.

No se ha realizado un reentrenamiento completo. El proceso aplicado es el de trimming descrito en el blog de Hugging Face: se minaron 200.000 textos del conjunto `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes en somalí, se redujo el vocabulario de 256.000 a 16.384 tokens y se recortaron las filas correspondientes de la matriz de embeddings. El resultado es un modelo un 24,29 % más pequeño que, según el autor, debería comportarse de forma similar al original en somalí, pero que pierde cobertura para otros idiomas. No se documentan datos sobre número de tokens de entrenamiento, composición del dataset de preentrenamiento ni etapas de RLHF o DPO, ya que el modelo no se reentrenó.

## Capacidades

- Clasificación de imágenes zero-shot con etiquetas candidatas en somalí.
- Similitud texto-imagen mediante embeddings (recuperación y ranking).
- Generación de embeddings de imagen y de texto con `sentence-transformers` (`model.encode`).
- Soporte de la pipeline `zero-shot-image-classification` de Transformers.
- Capacidad multilingüe limitada al somalí; el autor advierte explícitamente de que el rendimiento puede degradarse en otros idiomas.
- No dispone de generación de texto, razonamiento, código, tool calling, agentes ni modo de pensamiento: es un modelo de representación multimodal, no un modelo generativo.

## Casos de uso

- Clasificación automática de imágenes en somalí: el modelo permite etiquetar fotografías con categorías escritas en somalí sin entrenamiento supervisado, usando la pipeline `zero-shot-image-classification` con listas de etiquetas candidatas.
- Búsqueda y recuperación de imágenes por texto en somalí: generando embeddings de imagen y de consultas textuales y calculando similitudes, se puede construir un motor de búsqueda visual para catálogos o archivos fotográficos en ese idioma.
- Moderación de contenido visual con etiquetas en somalí: clasificación zero-shot de imágenes frente a categorías predefinidas para filtrar contenido en plataformas dirigidas a hablantes de somalí.
- Organización de archivos fotográficos y DAM (gestión de activos digitales): etiquetado automático de imágenes con vocabulario en somalí, aprovechando la reducción de memoria para desplegar en infraestructura modesta.
- Sistemas de accesibilidad y descripción visual: emparejamiento de imágenes con descripciones textuales en somalí para asistentes o aplicaciones de lectura de escenas.
- Despliegue en el borde o en servidores con recursos limitados: al ser un 24,29 % más pequeño que el original, encaja mejor en entornos con VRAM o RAM restringidas donde el SigLIP 2 completo no cabría con holgura.
- Investigación en adaptación de modelos multilingües a idiomas de bajos recursos: sirve como caso de estudio reproducible de la técnica de trimming aplicada a un codificador visión-lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de tamaño (vocabulario 256.000 → 16.384 tokens, reducción del 93,60 %; parámetros 1.136.555.698 → 860.518.066, reducción del 24,29 %) y afirma que el modelo "debería comportarse de forma similar al original" en somalí, sin cifras de precisión, recall ni comparativas numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 860.518.066 parámetros en precisión completa (fp32) se necesitarían aproximadamente 3,4 GB solo para los pesos; en fp16/bf16, alrededor de 1,7 GB, más el overhead de activaciones y del codificador de visión a resolución 512.
- GPU recomendadas: no disponibles en la documentación. Por tamaño, el modelo es viable en GPUs de consumo con 8 GB o más de VRAM en fp16, y en GPUs de datacenter (A100, H100) para lotes grandes.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 8 GB o más (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090) en fp16; no hay datos oficiales que lo confirmen.
- Opciones de despliegue: `transformers` (pipeline `zero-shot-image-classification`) y `sentence-transformers`, según los ejemplos de la model card. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un codificador de embeddings de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-so400m-patch16-512-som-16384` | 860.518.066 | 16.384 | somalí | apache-2.0 | Versión recortada, 24,29 % más pequeña |
| `google/siglip2-so400m-patch16-512` | 1.136.555.698 | 256.000 | multilingüe | no disponible en la información | Modelo base original; mayor huella de memoria |
| Otros modelos de la familia SigLIP 2 | no disponible | no disponible | multilingüe | no disponible en la información | No se aportan datos concretos en la información disponible |

La comparativa se limita al modelo base del que deriva, ya que la información proporcionada no incluye otros modelos comparables con datos verificables.

## Limitaciones y advertencias

- Especialización extrema en somalí: el autor advierte de que el modelo puede no funcionar bien en otros idiomas porque se eliminaron del vocabulario los tokens poco frecuentes en somalí. No debe usarse como codificador multilingüe general.
- Riesgo de degradación frente al original: la afirmación de rendimiento "similar" no está respaldada por benchmarks publicados; conviene validar en el caso de uso concreto antes de producción.
- Sesgos: no se documentan sesgos específicos, pero al derivar de SigLIP 2 hereda los sesgos de su preentrenamiento, no descritos en la información disponible.
- Alucinación: al ser un modelo de clasificación y embeddings, no genera texto; el riesgo se traslada a falsos positivos o negativos en la clasificación zero-shot.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base `google/siglip2-so400m-patch16-512` tiene condiciones que no se detallan en la información disponible; conviene revisar la licencia del modelo original.
- Caveat para producción: el recorte del vocabulario puede afectar a la tokenización de textos con caracteres o préstamos no cubiertos; se recomienda probar con el vocabulario real de los textos de destino.
- Datos incompletos: no hay información sobre cuantizaciones, latencia, throughput ni benchmarks, lo que dificulta una evaluación cuantitativa previa al despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-so400m-patch16-512-som-16384
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch16-512
- Blog de introducción a trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper de SigLIP 2: https://arxiv.org/abs/2502.14786
