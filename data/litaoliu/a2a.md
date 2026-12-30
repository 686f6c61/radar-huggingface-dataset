# LitaoLiu/a2a

## Resumen

A2A-GroundingModel es el modelo de grounding de partes orientado a tarea del proyecto Affordance2Action (A2A), desarrollado por Litao Liu y colaboradores y publicado en IEEE Robotics and Automation Letters en 2026. Recibe una imagen y una instruccion textual en lenguaje natural ("abre el microondas", "sirve el te") y predice la mascara de las partes del objeto sobre las que actua la tarea, en lugar de segmentar el objeto completo.

Tecnicamente, parte de un backbone SAM3 congelado al que anade adaptadores de instruccion y prompts visuales condicionados por texto. El entrenamiento se realiza en tres fases (descripciones oraculares de partes, instrucciones de tarea y fase conjunta) sobre el conjunto A2A-Bench. El repositorio de 7,6 GB incluye tambien un adaptador LoRA de la politica de clics A2A-AffordGen, cuya base es Qwen/Qwen3.5-9B.

Su relevancia radica en que resuelve un cuello de botella concreto de la manipulacion robotica: pasar de la comprension semantica de una instruccion a una region accionable en la imagen, en tiempo real y con un modelo pensado para integrarse en un pipeline de control.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM3 congelado con adaptadores de instruccion y prompts visuales condicionados por texto |
| Parametros totales | no disponible (el checkpoint contiene 3486 tensores; no se publica el recuento de parametros) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de vision; no se especifica ventana textual) |
| Tipos de cuantizacion | no disponible (se distribuye en precision original en PyTorch) |
| Idiomas soportados | ingles |
| Licencia | CC BY 4.0 (los componentes upstream, SAM3 y Qwen3.5-9B, conservan sus propias licencias) |
| Formato de pesos | PyTorch pickle (`.pt`) y LoRA en safetensors dentro de `A2A-AffordGen-LoRA/` |

## Arquitectura y entrenamiento

El modelo se construye sobre un backbone SAM3 congelado. Sobre el se anaden adaptadores de instruccion y prompts visuales condicionados por texto que permiten que la representacion visual se ajuste a la instruccion de tarea. Esto implica que no basta con cargar el checkpoint con un loader generico de SAM3: los cargadores estandar filtran claves desconocidas y descartan los tensores de prompt visual y de adaptadores, produciendo un modelo distinto. El checkpoint corresponde a la fase III, epoca 6, con el estado del optimizador eliminado.

El entrenamiento se divide en tres etapas: primera, con descripciones oraculares de las partes relevantes; segunda, con instrucciones de tarea; y tercera, conjunta. Los datos provienen del pool de entrenamiento de A2A-Bench, alojado en el repositorio de Hugging Face `LitaoLiu/a2a`. No se publican en la informacion disponible el numero de tokens, la composicion detallada del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Segmentacion de partes condicionada por tarea: devuelve una mascara booleana `(H, W)` de las regiones sobre las que actua la instruccion.
- Grounding por referencia textual: admite instrucciones cortas en ingles del tipo "open the microwave oven" o "pour the tea".
- Segmentacion de partes de objeto (part-segmentation) y segmentacion referida (referring-segmentation).
- Deteccion de affordances orientada a manipulacion robotica.
- Inferencia en tiempo real segun el propio autor del modelo.
- Prediccion de politica de clics mediante el adaptador LoRA `A2A-AffordGen`, construido sobre Qwen/Qwen3.5-9B.
- No se documentan capacidades de vision-lenguaje generativa, tool calling, razonamiento multi-paso ni audio.

## Casos de uso

- Picking robotico en almacen: dada una imagen del puesto de trabajo y la instruccion "coge la caja pequena", el modelo devuelve la mascara de la parte asible y el brazo planifica la prension sobre el centroide de la region.
- Manipulacion domestica asistida: en tareas como "abre el microondas", el modelo aislal el tirador o la manilla en lugar del electrodomestico completo, que es la region que necesita el manipulador para ejecutar la accion.
- Politica de clics para interfaces de robot: junto con el LoRA A2A-AffordGen sobre Qwen3.5-9B, el grounding se usa para seleccionar puntos de interaccion en la imagen antes de enviar comandos de movimiento.
- Evaluacion de modelos de affordance: el pipeline de inferencia y evaluacion del repositorio permite comparar modelos de grounding de partes sobre la particion de test de A2A-Bench.
- Preetiquetado de datasets de segmentacion de partes: el modelo genera mascaras candidatas a partir de instrucciones, que luego se revisan manualmente, reduciendo el coste de anotacion en nuevos dominios.
- Integracion en bucles de control de tiempo real: al ser un modelo de inferencia rapida con una unica pasada por frame, puede consultarse a frecuencia de camara para reajustar la region objetivo durante la tarea.
- Prototipado de tareas de "sirve el te" o "abre la cajonera" en entornos simulados antes de transferir al robot fisico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card y los enlaces asociados no incluyen cifras de metricas como IoU, mAP ni comparativas numericas con otros modelos de affordance o de segmentacion referida.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 7,6 GB e incluye el checkpoint del grounding y el adaptador LoRA, por lo que el peso del checkpoint del grounding es un orden de magnitud menor que el total del repositorio.
- GPU recomendadas: no disponible. El backbone SAM3 con adaptadores es compatible con GPUs NVIDIA con soporte CUDA, segun el ejemplo de uso con `device="cuda"`.
- Cabe en GPU consumer: no se especifica; no es posible confirmarlo sin conocer el recuento de parametros y la precision del checkpoint.
- Opciones de despliegue: el modelo se carga con `build_a2a_grounding_model` desde el codigo del repositorio `arc-l/a2a`; hay un script `scripts/infer.py` para linea de comandos y un `GroundingPredictor` en Python. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor lo describe como modelo en tiempo real, pero no se publican cifras de latencia ni de frames por segundo.

## Comparativa con modelos similares

No se han publicado comparativas en la informacion disponible. Los modelos de referencia del ambito serian SAM3 en su uso estandar de segmentacion y los modelos de affordance condicionados por lenguaje, pero la ficha no dispone de datos numericos para comparar parametros, contexto, rendimiento ni disponibilidad.

| Modelo | Enfoque | Licencia | Datos comparativos |
|---|---|---|---|
| A2A-GroundingModel | SAM3 congelado + adaptadores de instruccion, grounding de partes | CC BY 4.0 | no disponible |
| SAM3 generico | Segmentacion visual sin adaptadores de instruccion | licencia upstream SAM3 | no disponible |
| SAM3 con loader generico del checkpoint A2A | Descarta tensores de adaptadores y prompt visual | no disponible | no disponible (el autor advierte que produce un modelo distinto) |

## Limitaciones y advertencias

- Riesgo de alucinacion y de mascaras incorrectas: el modelo devuelve siempre una mascara por instruccion, y el umbral de confianza (`threshold=0.5` en el ejemplo) determina la cantidad de falsos positivos; no se publican curvas de precision-recall.
- Idiomas: el modelo esta etiquetado unicamente en ingles, por lo que las instrucciones en castellano pueden degradar el grounding.
- Licencia: los pesos son CC BY 4.0, que permite uso comercial con atribucion, pero los componentes upstream (SAM3, Qwen3.5-9B) mantienen sus propias licencias y sus condiciones deben revisarse por separado en el repositorio de codigo.
- Integridad del checkpoint: es un fichero PyTorch pickle y solo debe cargarse desde este repositorio; existen sumas SHA256 en `SHA256SUMS` para verificarlo.
- Carga incorrecta: usar un loader generico de SAM3 descarta los adaptadores y el prompt visual sin avisar, lo que produce resultados silenciosamente distintos.
- Sesgos: no hay informacion publicada sobre sesgos de genero, raza u objetos, ni sobre el dominio de las imagenes de entrenamiento (previsiblemente escenas de manipulacion).
- Entrenamiento: el checkpoint corresponde a la fase III, epoca 6, y no se detalla si es el mejor checkpoint de la validacion.
- Uso en produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion independiente ni de soporte activo.

## Enlaces

- Hugging Face: https://huggingface.co/LitaoLiu/a2a
- Dataset A2A-Bench: https://huggingface.co/datasets/LitaoLiu/a2a
- Codigo (inferencia, evaluacion y entrenamiento): https://github.com/arc-l/a2a/tree/main/A2A-GroundingModel
- Codigo del adaptador A2A-AffordGen: https://github.com/arc-l/a2a/tree/main/A2A-AffordGen
- Pagina del proyecto: https://arc-l.github.io/a2a/
- Paper: https://doi.org/10.1109/LRA.2026.3764850
- Modelo base del adaptador LoRA: https://huggingface.co/Qwen/Qwen3.5-9B
