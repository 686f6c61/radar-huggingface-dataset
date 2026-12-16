# HaoyiZhong/Mover360

## Resumen

Mover360 es un adaptador LoRA para edición de imágenes panorámicas equirectangulares de 360 grados, desarrollado por HaoyiZhong y publicado en Hugging Face. Su función es mover, insertar y eliminar objetos dentro de panoramas 360°, una tarea de edición de imagen que los modelos de difusión estándar no resuelven bien debido a la distorsión geométrica de la proyección equirectangular. El adaptador se construye sobre el modelo base black-forest-labs/FLUX.2-klein-base-4B, un modelo de difusión de 4.000 millones de parámetros.

La relevancia de Mover360 radica en que un único checkpoint admite tres modalidades de guía: puntos, cajas delimitadoras y máscaras. Esto permite flujos interactivos sencillos, como dibujar una caja alrededor de un objeto y hacer clic en su destino, así como flujos automáticos por lotes. El repositorio incluye un benchmark de prueba y un demo interactivo en Gradio.

El checkpoint publicado contiene 37.421.440 parámetros entrenados (época 7, paso 30.219) en precisión FP32 original, correspondientes a 160 tensores LoRA de rango 32 y seis tensores para las proyecciones de imagen, máscara y máscara con profundidad. El tamaño del repositorio es de 0,1 GB, ya que omite los pesos congelados del modelo base y el estado del optimizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 32) sobre modelo de difusión FLUX.2-klein-base-4B |
| Parametros totales | 37.421.440 parámetros entrenados en el adaptador (el modelo base tiene 4.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | No disponible (checkpoint en FP32; el modelo base puede cuantizarse según su propia documentación) |
| Idiomas soportados | No disponible (modelo de imagen) |
| Licencia | No disponible |
| Formato de pesos | Checkpoint PyTorch (`mover360.ckpt`) con `state_dict` |

## Arquitectura y entrenamiento

Mover360 es un adaptador LoRA de rango 32 acoplado al modelo de difusión FLUX.2-klein-base-4B. El checkpoint incluye 160 tensores LoRA y seis tensores adicionales que implementan proyecciones para la imagen, la máscara y la máscara con profundidad. Para aplicar el adaptador es necesario usar el cargador específico de Mover360, que aplica tanto las capas LoRA como las proyecciones. El checkpoint publicado corresponde a la época 7, paso 30.219, y se guarda en FP32 sin los pesos congelados del modelo base ni el estado del optimizador.

El entrenamiento se realizó para la tarea de edición de objetos en panoramas equirectangulares, con soporte de tres tipos de guía (punto, caja delimitadora y máscara). El demo interactivo descarga además el modelo DA² (haodongli/DA-2), lo que sugiere que la inferencia utiliza estimación de profundidad como entrada auxiliar para la proyección de máscara con profundidad. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Edición de imágenes panorámicas equirectangulares de 360°: mover, insertar y eliminar objetos.
- Guía multimodal por punto: seleccionar un objeto y un destino con clics.
- Guía por caja delimitadora: dibujar una caja alrededor del objeto a editar.
- Guía por máscara: edición basada en máscara binaria, con variante de máscara con profundidad.
- Un único checkpoint cubre las tres modalidades de guía.
- Inferencia interactiva mediante demo Gradio y predicción por lotes mediante `predict.sh`.
- No se documentan capacidades de generación de texto, razonamiento, código, tool calling ni agentes.

## Casos de uso

- Edición interactiva de panoramas 360°: un usuario dibuja una caja alrededor de un objeto y hace clic en el destino; el modelo mueve el objeto respetando la geometría equirectangular. Es adecuado porque el adaptador está entrenado específicamente para esta proyección.
- Limpieza de panoramas para realidad virtual: eliminar objetos no deseados (mobiliario, personas, señalización) de capturas 360° antes de publicarlas en visores VR o recorridos virtuales.
- Composición de escenas para arquitectura e interiorismo: insertar muebles o elementos decorativos en panoramas de espacios vacíos usando guía por máscara o caja.
- Generación de datos sintéticos para entrenamiento: producir pares de panoramas antes/después con objetos movidos o insertados para aumentar datasets de percepción 360°.
- Evaluación por lotes de edición panorámica: usar `predict.sh` con el checkpoint para procesar un conjunto de panoramas y comparar resultados contra el benchmark Mover360-benchmark.
- Prototipado de herramientas de edición para fotografía inmersiva: integrar el checkpoint en un pipeline propio con el cargador de Mover360 para construir editores con guía por punto o máscara.
- Investigación en edición de imagen con proyecciones no euclidianas: el adaptador sirve como referencia para estudiar cómo los modelos de difusión manejan la distorsión equirectangular.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor enlaza un benchmark de prueba (HaoyiZhong/Mover360-benchmark), pero no se incluyen métricas numéricas en la model card.

## Requisitos de hardware

- El adaptador ocupa 0,1 GB en disco (37,4 millones de parámetros en FP32).
- La inferencia requiere cargar el modelo base FLUX.2-klein-base-4B (4.000 millones de parámetros) y, según el demo, el modelo DA² para profundidad.
- VRAM estimada para el modelo base en FP16: aproximadamente 8-10 GB; en cuantización de 8 bits, alrededor de 4-6 GB. No se dispone de cifras oficiales para Mover360.
- GPU recomendadas: no disponible en la documentación. El demo menciona requisitos específicos para CUDA 12.8 y GPU NVIDIA Blackwell (`requirements_cuda128.txt`).
- Compatibilidad con GPU de consumo: no confirmada; el modelo base de 4B es plausible en GPU de 12-16 GB en cuantización, pero no hay datos oficiales.
- Opciones de despliegue: demo Gradio (`interactive.py`) y predicción por lotes (`predict.sh`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas de texto).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia estructural, el único modelo relacionado explícito es el base FLUX.2-klein-base-4B, sobre el que se aplica el adaptador; no se han encontrado alternativas de edición panorámica 360° con las que comparar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- La licencia no está disponible en la model card; no se puede confirmar el uso comercial sin consultar al autor o al modelo base.
- El checkpoint omite los pesos del modelo base y el estado del optimizador: para reanudar entrenamiento con `--resume` se necesita un checkpoint completo, no el publicado.
- Es obligatorio usar el cargador de Mover360 para aplicar correctamente las capas LoRA y las proyecciones; cargar el `state_dict` de forma genérica no funcionará.
- El demo depende de descargas adicionales (FLUX.2-klein-base-4B y DA²) y de un entorno CUDA concreto (Python 3.10; CUDA 12.8 para Blackwell).
- No hay información sobre sesgos, tasas de alucinación ni limitaciones idiomáticas (es un modelo de imagen).
- Al ser un adaptador de bajo rango sobre un modelo de difusión, la calidad de la edición está acotada por la del modelo base y por la precisión de la máscara o caja de guía.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica que es un proyecto reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HaoyiZhong/Mover360
- Página del proyecto: https://zhonghaoyi.github.io/Mover360/
- Código: https://github.com/zhonghaoyi/Mover360
- Benchmark de prueba: https://huggingface.co/datasets/HaoyiZhong/Mover360-benchmark
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Modelo DA²: https://huggingface.co/haodongli/DA-2
- Checkpoint directo: https://huggingface.co/HaoyiZhong/Mover360/resolve/main/mover360.ckpt
