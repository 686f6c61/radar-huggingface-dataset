# IronKitty/HyperVision

## Resumen

HyperVision es el primer backbone preentrenado para imágenes hiperespectrales de captura en tierra (ground-based), desarrollado por el autor IronKitty y aceptado en BMVC 2026. Resuelve un problema doble: la ausencia de representaciones preentrenadas específicas para este dominio y la heterogeneidad espectral de los sensores (distinto número y rango de bandas), que impide usar backbones ViT estándar sin adaptación. Para ello introduce un mecanismo de embedding dinámico adaptativo a los canales que proyecta entradas con configuraciones espectrales arbitrarias a un espacio de tokens unificado.

El modelo se presenta en tres variantes (HyperVision-B, -L y -H, siendo -H la configuración por defecto), con tamaño de parche ViT de 16 y atención global selectiva en las capas 15, 23 y 31 en la variante H. El entrenamiento combina pseudoetiquetado multinúcleo (estructura espacial de SAM2 y materiales finos de HyperFree) con destilación de conocimiento desde un modelo RGB preentrenado, sobre 15 000 imágenes de 26 conjuntos de datos hiperespectrales terrestres.

Su relevancia práctica es que permite adaptación únicamente con la cabeza de tarea, sin ajustar el backbone, y supera en tres tareas downstream a métodos especializados bajo configuraciones de sensores variables. El repositorio ocupa 4,9 GB e incluye pesos en formato `.pth` (PyTorch) y utilidades de lector de datos hiperespectrales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT con embedding dinamico adaptativo a canales, patch merging en indices [8, 32] y atencion global en [15, 23, 31] (configuracion H) |
| Parametros totales | no disponible (tres variantes: B, L y H) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (tamano de entrada configurable, ejemplo con image_size=512, patch 16) |
| Tipos de cuantizacion | no disponible (no hay pesos GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | no disponible (modelo de vision, sin interfaz textual) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch `.pth` (safetensors, GGUF u otros no disponibles) |

## Arquitectura y entrenamiento

HyperVision es un transformer de vision con un mecanismo de embedding dinámico adaptativo a los canales: en lugar de asumir un número fijo de bandas, mapea entradas hiperespectrales con configuraciones espectrales heterogéneas a un espacio de tokens común. La variante H usa parches de 16 píxeles, fusiona parches en las capas 8 y 32, y restringe la atención global a las capas 15, 23 y 31, lo que reduce el coste cuadrático de la atención sobre resoluciones altas. El modelo acepta una lista de longitudes de onda junto con la imagen, lo que permite razonar con la información espectral real de cada sensor.

El preentrenamiento es autosupervisado. Por un lado, se emplea pseudoetiquetado multinúcleo que fusiona la estructura espacial producida por SAM2 con la información de materiales de HyperFree, lo que permite unificar esquemas de etiquetado dispares. Por otro, se aplica destilación de conocimiento multimodal desde un modelo de visión RGB preentrenado para transferir semántica. El corpus son 15 000 imágenes procedentes de 26 conjuntos de datos hiperespectrales de captura en tierra. No se indica en la información disponible el número exacto de tokens de entrenamiento ni si hubo fases de RLHF o DPO (no aplica a un backbone de visión).

## Capacidades

- Extracción de características hiperespectrales a partir de matrices H×W×C con número de bandas arbitrario, siempre que se aporte la lista de longitudes de onda.
- Segmentación semántica hiperespectral mediante adaptación de la cabeza (mask decoder con `class_number` configurable).
- Detección de objetos salient (salient object detection) y seguimiento de objetos, según las tareas evaluadas en el artículo.
- Generación de características multi-etapa (`multi_stage_features`) desde el encoder, reutilizables porcabezas downstream.
- Robustez ante configuraciones de sensores dispares gracias al embedding adaptativo a canales.
- Compatible con el lector `hyperspectral_image_reader` y con el proyecto `hsi-reader`, que da soporte a 28 conjuntos de datos adicionales.
- No dispone de interfaz de texto, tool calling, agentes ni capacidades multilingües: es un modelo puramente de visión y se procesa en inglés en su documentación y código.

## Casos de uso

- Segmentación de materiales en escenas terrestres: clasificar superficies (suelo, vegetación, materiales artificiales) con etiquetas finas usando la cabeza de segmentación y la extracción de características del backbone.
- Agricultura de precisión: analizar estrés hídrico o estado nutricional de cultivos a partir de firmas espectrales, adaptando solo una cabeza de clasificación por parcela y sensor.
- Inspección industrial y control de calidad: detectar contaminantes o mezclas de materiales en líneas de producción mediante lightness de características preentrenadas sin reentrenar el backbone.
- Investigación geológica y de suelos: clasificación de minerales a partir de bandas estrechas, aprovechando la adaptación a longitudes de onda propias de cada espectrómetro de campo.
- Seguimiento de objetos en secuencias hiperespectrales: usar el encoder como extractor de descriptores en pipelines de tracking con AUC de seguimiento mejorado según el artículo.
- Prototipado rápido en nuevos sensores: al admitir configuraciones de bandas variables, permite desplegar un modelo preentrenado en un sensor nuevo con una tattoo de adaptación ligera en lugar de un entrenamiento completo.
- Docencia y benchmarking reproducible: las tres variantes B/L/H y los lectores de 28 conjuntos permiten comparar métodos bajo un protocolo común de evaluación hiperespectral.

## Benchmarks y rendimiento

Resultados declarados en el resumen del artículo (mejoras relativas frente al estado del arte en adaptación solo de cabeza):

| Tarea | Metrica | Mejora relativa |
|---|---|---|
| Segmentacion semantica hiperespectral | Acc_M | +16,3 % |
| Seguimiento de objetos | AUC | +2,1 % |
| Deteccion de objetos salient | MAE | -35,5 % |

No se han publicado en la información disponible resultados absolutos por benchmark individual (MMLU, HumanEval o equivalentes no aplican a un backbone de visión). Comparaciones con modelos concretos: no disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio pesa 4,9 GB en formato PyTorch, por lo que una inferencia en FP16 requiere del orden de 8-10 GB de VRAM en la variante H, aunque el dato exacto no está publicado.
- GPU recomendadas: no especificadas en la información disponible. Por tamaño del repositorio, encajan GPU de gama alta (A100, H100) y probablemente RTX 4090 para una sola imagen a 512 px, sin dato confirmado.
- Cabe en GPU de consumo: no confirmado; la variante B es la candidata natural, pero no se publican requisitos.
- Opciones de despliegue: código PyTorch oficial en el repositorio GitHub; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un backbone de visión en `.pth`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada backbones hiperespectrales de captura en tierra comparables; el artículo presenta HyperVision como el primero de su categoría. Como referencia cercana, sería comparable a backbones de visión RGB como SAM2 o ViT preentrenados, que se usan dentro del proceso de destilado, pero no hay datos comparativos publicados en el material disponible.

## Limitaciones y advertencias

- Modelo 100 % de visión: no admite texto, tool calling ni agentes; no es un LLM.
- Requiere que el usuario aporte la lista de longitudes de onda del sensor; un mapeo incorrecto degrada la representación.
- Solo cubre captura en tierra (ground-based); su comportamiento en sensores aéreos o satelitales no está documentado en la información disponible.
- El rendimiento declarado se mide con adaptación solo de cabeza; no hay evidencia de cómo escala con fine-tuning completo.
- Licencia Apache-2.0: uso comercial permitido con atribución y mantenimiento de avisos, sin restricciones adicionales conocidas.
- Riesgo de sesgo derivado de los 26 conjuntos de entrenamiento (posible sobrerrepresentación de escenas y materiales frecuentes en esos datasets).
- No hay cuantizaciones publicadas (GGUF/ONNX/AWQ), lo que complica el despliegue en entornos sin GPU CUDA.
- Sin resultados absolutos de benchmarks en la información disponible, la comparación con estado del arte se basa en mejoras relativas declaradas por los autores.

## Enlaces

- Hugging Face: https://huggingface.co/IronKitty/HyperVision
- Artículo (arXiv): https://arxiv.org/abs/2605.17286
- Código (GitHub): https://github.com/lronkitty/HyperVision
- Lector de datasets HSI: https://github.com/lronkitty/hsi-reader
- DOI: https://doi.org/10.5244/C.40.76
- Conferencia BMVC 2026: https://bmvc2026.bmva.org/
