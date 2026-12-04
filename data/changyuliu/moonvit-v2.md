# ChangyuLiu/moonvit-v2

## Resumen

MoonViT-V2 Vision es un codificador de imágenes independiente extraído del modelo multimodal Kimi K3.1 Pro de Moonshot AI. El autor del repositorio, ChangyuLiu, ha aislado el componente de visión del modelo original para ofrecerlo como un extractor de características de imagen autónomo, utilizable sin necesidad de cargar el modelo lingüístico completo. Se trata, por tanto, de un modelo de tipo base fine-tuned sobre el codificador original, no de un modelo generativo.

El codificador consta de 27 capas que operan sobre parches de 14 × 14 píxeles y agrupa cuatro características de anchura 1024 por cada bloque espacial de 2 × 2, lo que da lugar a una salida con forma `(num_blocks, 4, 1024)`. La proyección original de fusión de parches (patch-merger) de anchura 7168 se distribuye por separado en el fichero `projector.safetensors`. El conjunto de parámetros del codificador asciende a 401.214.464.

Su relevancia radica en que permite reutilizar la torre de visión de un modelo frontera de Moonshot AI como extractor de características para tareas de visión por computador, sin arrastrar el coste de inferencia del modelo completo. La licencia es la propia de Kimi K3.1 Pro, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) de 27 capas, parches 14 × 14, agrupación 2 × 2 |
| Parametros totales | 401.214.464 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de extracción de características, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | kimi-k3-1-pro (licencia "other" de Kimi K3.1 Pro) |
| Formato de pesos | safetensors (BF16) + `projector.safetensors` separado |

## Arquitectura y entrenamiento

El modelo es un codificador de visión basado en transformer, con 27 capas y parches de 14 × 14 píxeles. Cada bloque espacial de 2 × 2 parches se agrupa en cuatro características de anchura 1024, de modo que la salida del codificador tiene la forma `(num_blocks, 4, 1024)`. La proyección de fusión de parches original, de anchura 7168, se proporciona aparte en `projector.safetensors` y se aplica mediante la clase `PatchMergerMLPV2` incluida en el repositorio.

Los pesos proceden del codificador de visión de Kimi K3.1 Pro, extraídos en una revisión concreta del repositorio de Moonshot AI, y la implementación de referencia es la de Kimi K3, cuya configuración de visión coincide con la de K3.1 Pro. El procesador de imágenes utiliza los ajustes y el código de transformación de K3.1 Pro. No se dispone de información sobre el dataset de entrenamiento, el número de tokens vistos ni si hubo etapas de ajuste fino adicionales sobre el codificador extraído.

## Capacidades

- Extracción de características de imagen: genera representaciones latentes por bloques espaciales de 2 × 2 parches.
- Codificación de imágenes en BF16 mediante `AutoModel` y `AutoImageProcessor` de Transformers.
- Proyección opcional a un espacio de anchura 7168 mediante el projector original de Kimi.
- Integración con `trust_remote_code=True` para cargar las clases personalizadas del repositorio.
- No incluye generación de texto, razonamiento, código, matemáticas ni capacidades lingüísticas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión generativa, audio ni otras capacidades especiales más allá de la codificación visual.

## Casos de uso

- Búsqueda visual y recuperación de imágenes: el codificador produce embeddings por bloques espaciales que pueden indexarse en un motor vectorial para búsqueda por similitud, aprovechando que la salida conserva estructura espacial.
- Sistemas de descripción de imágenes: combinado con un modelo lingüístico externo, las características del codificador pueden alimentar un decodificador de texto para generar pies de foto o descripciones.
- Detección y segmentación asistida: la representación por bloques de 2 × 2 parches permite alimentar cabezas de detección o segmentación que exploten la estructura espacial de la salida.
- Clasificación de imágenes a gran escala: las características extraídas pueden servir como entrada a clasificadores lineales o cabezas ligeras, reduciendo el coste frente a ejecutar un modelo multimodal completo.
- Moderación de contenido visual: el codificador puede emplearse para extraer representaciones que alimenten clasificadores de contenido sensible en pipelines de moderación.
- Investigación en alineación visión-lenguaje: al disponer del projector original, se puede reconstruir la interfaz entre visión y lenguaje de Kimi K3.1 Pro para estudiar su comportamiento sin cargar el modelo completo.
- Preprocesamiento en pipelines de visión por computador: como extractor de características intermedio en arquitecturas de dos etapas, sustituyendo codificadores genéricos por el de un modelo frontera.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 401 millones de parámetros en BF16, lo que supone aproximadamente 0,8 GB de pesos; con activaciones y procesador de imagen, el consumo se mantiene por debajo de 2 GB en la mayoría de configuraciones.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; se recomiendan RTX 3060, RTX 4060, RTX 4090, A100 o H100 para lotes grandes.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna con 4 GB o más de VRAM.
- Opciones de despliegue: Transformers con `trust_remote_code=True`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este repositorio.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoonViT-V2 (este) | 401 M | no aplica | Extracción de características de imagen | kimi-k3-1-pro | Hugging Face |
| SigLIP (ViT) | variable (aprox. 400 M en variantes base) | no aplica | Extracción de características de imagen | Apache 2.0 / otras | Hugging Face |
| CLIP ViT-L/14 | aprox. 428 M (torre visual) | no aplica | Extracción de características de imagen | MIT | Hugging Face |
| DINOv2 ViT-B/14 | aprox. 86 M | no aplica | Extracción de características de imagen | Apache 2.0 | Hugging Face |

La comparación se limita a la categoría de codificadores visuales; no se dispone de datos de rendimiento comparativo para MoonViT-V2 en la información proporcionada.

## Limitaciones y advertencias

- Licencia "other" vinculada a Kimi K3.1 Pro: es necesario revisar el fichero `LICENSE` antes de cualquier uso comercial, ya que puede imponer restricciones.
- El código de referencia de visión conserva avisos upstream y la licencia de Kimi K3 (`LICENSE_KIMI_K3`), lo que añade obligaciones de atribución.
- Riesgo de alucinación: no aplica directamente al ser un extractor de características, pero cualquier modelo lingüístico que consuma sus salidas puede alucinar.
- Sesgos: no se documentan sesgos específicos, pero al proceder de un modelo entrenado con datos no especificados, puede heredar sesgos de ese corpus.
- Limitaciones de idioma: no aplica, al no procesar texto.
- Limitaciones de contexto: no aplica, al no ser un modelo de contexto textual.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del repositorio; conviene auditar el código antes de usarlo en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- El projector se distribuye por separado y debe cargarse manualmente; un uso incorrecto puede producir características con forma incompatible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ChangyuLiu/moonvit-v2
- Modelo base Kimi K3.1 Pro: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Implementación de referencia Kimi K3: https://huggingface.co/moonshotai/Kimi-K3
- Licencia Kimi K3.1 Pro: https://huggingface.co/ChangyuLiu/moonvit-v2/blob/main/LICENSE
- Licencia Kimi K3: https://huggingface.co/ChangyuLiu/moonvit-v2/blob/main/LICENSE_KIMI_K3
