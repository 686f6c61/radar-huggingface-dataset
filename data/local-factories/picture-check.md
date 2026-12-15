# local-factories/picture-check

## Resumen

`local-factories/picture-check` no es un modelo entrenado por su publicador, sino un espejo de descarga (mirror) de un clasificador de imagenes ajeno. Concretamente, replica byte a byte los archivos de `Falconsai/nsfw_image_detection` (revision `96cb0d03`), un clasificador de imagenes de Falcons.ai afinado a partir del backbone `google/vit-base-patch16-224-in21k` de Google. El publicador declara explicitamente que no ha reentrenado, convertido ni editado ningun archivo, y que la pagina no esta afiliada ni respaldada por los autores originales.

El modelo resuelve una tarea concreta: clasificar imagenes en dos etiquetas (contenido seguro frente a contenido NSFW) para su uso como filtro de contenido. Su relevancia practica radica en que permite desplegar un filtro de moderacion de imagenes ligero (unos 343 MB en `safetensors`, aproximadamente 86 M de parametros de tipo ViT-Base) con licencia Apache-2.0, sin depender de la disponibilidad de la pagina original.

La informacion disponible es escasa: la model card del espejo solo documenta la procedencia, los hashes SHA-256 y la licencia. No hay datos de pipeline, idiomas, benchmarks ni detalles de entrenamiento mas alla de los que se citan del autor original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Base, patch 16, 224x224), afinado desde `google/vit-base-patch16-224-in21k` |
| Parametros totales | Aproximadamente 86 M (deducido del tamano del checkpoint: 343.223.968 bytes en safetensors; no declarado en la card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | No disponible (solo se publican pesos en `safetensors`; no se documentan variantes GGUF, ONNX ni cuantizadas) |
| Idiomas soportados | No disponible (clasificador de imagenes; las etiquetas del clasificador son dos clases, no idiomas) |
| Licencia | Apache-2.0 (tanto el modelo original como este espejo) |
| Formato de pesos | `safetensors` (`content_filter/model.safetensors`) |

## Arquitectura y entrenamiento

El modelo subyacente es un Vision Transformer de tipo ViT-Base con parches de 16x16 y resolucion de entrada de 224x224, inicializado desde el checkpoint preentrenado `google/vit-base-patch16-224-in21k` de Google y afinado por Falcons.ai para una tarea de clasificacion binaria de imagenes (contenido seguro frente a NSFW). El `config.json` incluido es el del autor original y conserva las dos etiquetas del clasificador y la referencia a su pagina.

No se dispone de informacion sobre el numero de imagenes de entrenamiento, la composicion del dataset, el regimen de afinado (epocas, learning rate, aumentos de datos) ni si se aplicaron tecnicas de alineacion como RLHF o DPO, que por otra parte no son habituales en un clasificador de vision. El autor original advierte en su card que los resultados del clasificador dependen de los datos con los que fue entrenado y que el usuario debe comprobar su idoneidad antes de confiar en el.

## Capacidades

- Clasificacion de imagenes en dos clases (contenido seguro frente a contenido NSFW) a partir de una imagen de entrada de 224x224.
- Extraccion de caracteristicas visuales mediante el backbone ViT-Base, reutilizable para otras tareas de vision si se reemplaza la cabeza de clasificacion.
- Inferencia ligera: el checkpoint ocupa unos 343 MB, lo que permite ejecutarlo en CPU o en GPU de gama baja.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento (etiquetas think) ni de entrada de audio o video.
- No se documentan capacidades de deteccion de objetos, segmentacion ni OCR.

## Casos de uso

- Moderacion de imagenes subidas por usuarios: el clasificador se ejecuta como paso previo al almacenamiento de una imagen y bloquea o marca las que se clasifiquen como NSFW, con un coste de inferencia minimo gracias a sus aproximadamente 86 M de parametros.
- Filtrado de datasets de entrenamiento: se pasa cada imagen de un corpus por el clasificador para eliminar contenido no apto antes de entrenar otros modelos, algo habitual en pipelines de curación de datos.
- Pre-filtrado en plataformas de contenidos generados por IA: se aplica a las salidas de un generador de imagenes para evitar que se publiquen resultados inapropiados sin revision humana.
- Revision asistida en foros y comunidades: el modelo prioriza las imagenes sospechosas para que un moderador humano las revise, reduciendo el volumen de revision manual.
- Control parental o filtros de red: integrado en un proxy o pasarela que inspecciona imagenes antes de servirlas a menores, con la ventaja de que el modelo cabe en hardware modesto.
- Clasificacion por lotes en entornos sin GPU: al ser un ViT-Base de 343 MB, puede procesar lotes en CPU en un servidor de bajo coste, lo que resulta adecuado para tareas de auditoria retrospectiva de archivos ya almacenados.
- Base para reentrenamiento: su licencia Apache-2.0 y su backbone ViT permiten reutilizarlo como punto de partida para clasificadores de contenido mas especificos (por ejemplo, violencia o desnudez parcial) con un conjunto de datos propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del espejo no incluye metricas de precision, recall, F1 ni AUC, y no se ha podido verificar el contenido de la card original de Falcons.ai mas alla de lo citado.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,35 GB para los pesos, mas activaciones; en la practica, menos de 1 GB.
- En fp16/bf16: aproximadamente 0,17 GB de pesos; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM (GTX 1050 Ti, RTX 2060, RTX 3060, RTX 4090, A100, H100). El modelo no requiere GPU de datacenter.
- Cabe en GPU consumer y tambien en CPU: al tratarse de un ViT-Base de unos 86 M de parametros, la inferencia en CPU es viable para lotes pequenos.
- Opciones de despliegue: `transformers` (con `ViTImageProcessor` y `ViTForImageClassification`), `torch.compile`, ONNX Runtime si se exporta manualmente, y servidores de inferencia genericos como TorchServe o Triton. No se publican pesos GGUF, por lo que `llama.cpp` y Ollama no son aplicables directamente.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Como referencia cualitativa, un ViT-Base a 224x224 suele procesar decenas de imagenes por segundo en GPU consumer y del orden de unidades por segundo en CPU, pero no hay mediciones publicadas para este checkpoint concreto.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `local-factories/picture-check` | ViT-Base (espejo de Falcons.ai) | ~86 M | Clasificacion NSFW binaria | Apache-2.0 | Hugging Face (espejo) |
| `Falconsai/nsfw_image_detection` | ViT-Base | ~86 M | Clasificacion NSFW binaria | Apache-2.0 | Hugging Face (original) |
| `google/vit-base-patch16-224-in21k` | ViT-Base | ~86 M | Backbone preentrenado (ImageNet-21k) | Apache-2.0 | Hugging Face |
| Otros clasificadores NSFW de la comunidad (p. ej. basados en ResNet o CLIP) | CNN o CLIP | Variable | Clasificacion NSFW | Variable | Hugging Face |

La comparativa se limita a los modelos citados en la informacion disponible. No se dispone de datos de rendimiento comparativo entre ellos.

## Limitaciones y advertencias

- Este repositorio es un espejo no oficial: el publicador no es el autor del modelo y no ofrece soporte ni garantias. Cualquier incidencia debe contrastarse con la pagina original de Falcons.ai.
- La clasificacion es binaria y depende del dataset de entrenamiento del autor original; el propio autor advierte que los resultados pueden no ser fiables fuera de la distribucion de datos con la que se entreno.
- Riesgo de falsos positivos y falsos negativos en imagenes artisticas, medicas, de lactancia o parcialmente desnudas, dado que no se documentan umbrales ni curvas de calibracion.
- No se documentan sesgos demograficos ni de otro tipo; al ser un clasificador visual, puede heredar sesgos del dataset de entrenamiento del autor original.
- No hay informacion sobre el pipeline, los idiomas ni la resolucion de entrada mas alla de la derivada del backbone ViT (224x224); las imagenes de mayor resolucion deberan redimensionarse.
- La licencia Apache-2.0 permite uso comercial, pero el usuario debe verificar que el uso previsto cumple con la legislacion aplicable en materia de moderacion de contenido y proteccion de datos.
- Al ser un espejo, la integridad del contenido depende de los hashes SHA-256 publicados; conviene verificarlos tras la descarga.
- No se publican pesos en formatos alternativos (GGUF, ONNX), por lo que el despliegue en entornos sin PyTorch requiere conversion manual.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/local-factories/picture-check
- Modelo original (Falcons.ai): https://huggingface.co/Falconsai/nsfw_image_detection
- Backbone preentrenado (Google): https://huggingface.co/google/vit-base-patch16-224-in21k
