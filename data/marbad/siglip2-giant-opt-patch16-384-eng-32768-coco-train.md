# MarBad/siglip2-giant-opt-patch16-384-eng-32768-coco-train

## Resumen

SigLIP 2 Giant OPT es un modelo de vision-lenguaje de tipo contrastivo desarrollado originalmente por Google y publicado como `google/siglip2-giant-opt-patch16-384`. La variante aquí descrita, `MarBad/siglip2-giant-opt-patch16-384-eng-32768-coco-train`, es un ajuste fino de terceros que no modifica la arquitectura ni los pesos del codificador visual ni del codificador de texto, sino únicamente el vocabulario del tokenizador: lo reduce a 32.768 tokens seleccionados por frecuencia sobre el split de entrenamiento de COCO en inglés. El resto del modelo permanece idéntico a la base.

El modelo resuelve la tarea clásica de SigLIP 2: alineamiento imagen-texto mediante una función de pérdida sigmoide, lo que permite clasificación zero-shot, recuperación imagen-texto y texto-imagen, y sirve como backbone visual para pipelines multimodales. La poda de vocabulario busca reducir el tamaño de la matriz de embeddings de texto y acelerar la tokenización en dominios acotados (descripciones de imágenes en inglés), a costa de perder cobertura léxica fuera de ese dominio.

Con 1.614.722.162 parámetros y un repositorio de 6,5 GB en formato safetensors, es un modelo grande dentro de la familia SigLIP 2, pensado para inferencia en GPU de datacenter más que en hardware de consumo. Su relevancia práctica es limitada: se trata de un experimento de trimming de vocabulario con cero descargas y sin licencia declarada, por lo que debe evaluarse con cautela antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (vision transformer + text transformer con pérdida sigmoide contrastiva) |
| Parametros totales | 1.614.722.162 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el encoder de texto SigLIP 2 usa secuencias cortas, típicamente 64 tokens, pero no se confirma en la información) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | inglés (vocabulario podado sobre COCO en inglés); el resto de idiomas no está cubierto por el vocabulario recortado |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es SigLIP 2 en configuración "giant" con patch size 16 y resolución de entrada 384x384, con codificador de visión tipo ViT y codificador de texto transformer. SigLIP 2 sustituye la softmax contrastiva de CLIP por una pérdida sigmoide por par, lo que mejora el rendimiento con batches pequeños y habilita tareas densas como localización y segmentación zero-shot. El modelo base fue entrenado por Google con un corpus multimodal a gran escala y técnicas de destilación y ajuste multilingüe que no se detallan en la información disponible.

La modificación de esta variante es puramente de tokenizador: se conservan los 32.768 tokens más frecuentes del vocabulario original según su aparición en el split de entrenamiento de COCO, y se reindexan los embeddings de texto en consecuencia. El tokenizador pasa el texto a minúsculas, replicando el preprocesado de SigLIP 2. Según el autor, los textos íntegramente cubiertos por el vocabulario recortado producen exactamente los mismos vectores que el modelo base. No se documentan datos sobre volumen de entrenamiento, composición del dataset ni etapas de RLHF o DPO para esta variante.

## Capacidades

- Recuperación imagen-texto y texto-imagen mediante similitud de embeddings.
- Clasificación zero-shot de imágenes con etiquetas textuales en inglés.
- Generación de embeddings visuales y textuales para búsqueda semántica multimodal.
- Alineamiento fino entre descripciones cortas en inglés y contenido visual, gracias al vocabulario orientado a COCO.
- Compatibilidad con los pipelines de `transformers` para SigLIP 2 (carga de pesos safetensors).
- No soporta tool calling ni function calling: es un modelo contrastivo, no generativo.
- No dispone de modo de razonamiento, agentes ni capacidades de audio.
- Capacidad multilingüe muy reducida por el recorte de vocabulario a términos ingleses.

## Casos de uso

- Búsqueda de imágenes por texto en inglés: indexar un catálogo de imágenes con embeddings visuales y consultar con descripciones cortas; el vocabulario podado cubre bien el lenguaje típico de descripciones de escenas.
- Etiquetado automático de datasets de visión: generar etiquetas zero-shot sobre un conjunto de clases predefinidas en inglés para preanotar datos antes de revisión humana.
- Filtrado de contenido visual en pipelines de moderación: comparar embeddings de imágenes con prompts de categorías prohibidas, aprovechando la naturaleza contrastiva del modelo.
- Recuperación multimodal en bases de datos de producto: emparejar fotografías de producto con sus fichas textuales en inglés, donde el vocabulario de COCO cubre vocabulario cotidiano de objetos.
- Evaluación de modelos generativos de imagen: calcular puntuaciones de alineamiento CLIP-like entre imágenes generadas y sus prompts en inglés.
- Backbone visual para investigación en adaptadores multimodales: congelar el codificador visual y entrenar cabezas ligeras para tareas downstream, dado que los pesos visuales son idénticos a la base.
- Prototipado de sistemas de accesibilidad: describir imágenes mediante similitud con un banco de frases en inglés, útil en entornos controlados de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3,3 GB solo para pesos, más activaciones; en la práctica se recomienda al menos 8-12 GB para lotes pequeños a resolución 384.
- VRAM estimada en fp32: alrededor de 6,5 GB solo para pesos, más overhead del runtime.
- GPU recomendadas: A100, H100 o L40S para throughput alto; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para inferencia en fp16 con lotes moderados.
- Cabe en GPU de consumo con 8 GB o más si se usa fp16 y lotes pequeños; en 6 GB puede requerir cuantización o reducción de resolución, no documentada por el autor.
- Opciones de despliegue: `transformers` con PyTorch (safetensors), exportación a ONNX, y potencialmente TensorRT; no se publican pesos GGUF, por lo que llama.cpp y Ollama no están soportados de forma nativa.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto texto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MarBad/siglip2-giant-opt-patch16-384-eng-32768-coco-train | 1.614.722.162 | no disponible | no disponible | Hugging Face, 0 descargas |
| google/siglip2-giant-opt-patch16-384 (base) | no disponible en la información | no disponible | no disponible en la información | Hugging Face (modelo base) |
| SigLIP 2 variantes smaller (so400m, base) | no disponible en la información | no disponible | no disponible | Hugging Face |

La comparación cuantitativa con alternativas de la misma categoría no está disponible en la información proporcionada; únicamente se confirma que los pesos visuales y de texto son idénticos al modelo base de Google salvo por la matriz de embeddings de texto recortada.

## Limitaciones y advertencias

- El recorte de vocabulario elimina términos poco frecuentes; cualquier texto con palabras fuera de los 32.768 tokens retenidos se tokeniza de forma distinta al modelo base y puede degradar el embedding.
- El tokenizador fuerza minúsculas, lo que puede afectar a la distinción de entidades y acrónimos en inglés.
- Cobertura multilingüe prácticamente nula: el vocabulario se seleccionó sobre COCO en inglés.
- Es un modelo contrastivo, no generativo: no produce texto libre ni responde a instrucciones.
- No se declara licencia, lo que impide determinar si el uso comercial está permitido; debe contactarse con el autor antes de cualquier despliegue productivo.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de validación por parte de la comunidad.
- Riesgo de sesgos heredados del corpus de entrenamiento de SigLIP 2 y de COCO, incluyendo sesgos de género, etnia y geografía en las representaciones visuales.
- No se documentan evaluaciones de robustez, calibración ni alucinación (en el sentido de falsos positivos en clasificación zero-shot).
- El repositorio tiene 6,5 GB y solo safetensors; no hay versiones cuantizadas oficiales, lo que limita el despliegue en entornos con poca VRAM.
- La fecha de creación indicada (2026-12-07) es posterior a la fecha actual de referencia habitual; conviene verificar la integridad y procedencia de los pesos antes de usarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MarBad/siglip2-giant-opt-patch16-384-eng-32768-coco-train
- Modelo base: https://huggingface.co/google/siglip2-giant-opt-patch16-384
- No se han encontrado en la búsqueda web papers, blogs, repositorios ni demos adicionales asociados a esta variante concreta.
