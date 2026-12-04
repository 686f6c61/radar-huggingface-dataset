# Cosmocean/ZTF_Light_Curves_Classification

## Resumen

Cosmocean/ZTF_Light_Curves_Classification es un modelo publicado en Hugging Face por el usuario Cosmocean, orientado a la clasificacion de curvas de luz del Zwicky Transient Facility (ZTF). El repositorio contiene artefactos de tipo TensorBoard y ONNX, lo que sugiere que se distribuye como modelo exportado para inferencia mas que como pesos en formato nativo de un framework de deep learning. La model card publicada es practicamente vacia: solo declara la licencia MIT, sin descripcion, sin arquitectura, sin datos de entrenamiento ni metricas.

La relevancia de este modelo es limitada por la escasez de documentacion. El tamano del repositorio (40,2 GB) es llamativamente grande para una tarea de clasificacion de curvas de luz, lo que puede deberse a la inclusion de checkpoints de TensorBoard, artefactos intermedios o pesos en multiples formatos. No se dispone de informacion sobre el numero de parametros, la longitud de contexto (concepto poco aplicable a series temporales astronomicas), los idiomas ni el pipeline de Hugging Face.

En el estado actual, el modelo no es evaluable de forma rigurosa: no hay benchmarks, no hay descripcion de la arquitectura y no hay instrucciones de uso. Cualquier adopcion en produccion requeriria inspeccionar directamente el repositorio y el grafo ONNX para reconstruir la interfaz de entrada/salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible (tarea de series temporales, no aplica directamente) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX y artefactos TensorBoard (segun tags del repositorio) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura en la model card. Los tags del repositorio indican la presencia de TensorBoard (registros de entrenamiento) y ONNX (grafo exportado para inferencia), pero no se especifica si se trata de una CNN 1D, una RNN/LSTM, un transformer para series temporales o un modelo hibrido. Tampoco se detalla el numero de tokens o muestras de entrenamiento, la composicion del dataset ZTF utilizado, ni si hubo etapas de ajuste fino supervisado o aprendizaje autosupervisado.

La unica innovacion tecnica inferible es la exportacion a ONNX, que facilitaria el despliegue en entornos sin PyTorch/TensorFlow. No hay informacion sobre decodificacion especulativa, atencion lineal ni otras tecnicas, que por otra parte no encajan con la naturaleza de la tarea.

## Capacidades

- Clasificacion de curvas de luz: la tarea nominal del modelo es asignar clases a series temporales fotometricas del ZTF (posiblemente tipos de transitorios o variables).
- Inferencia via ONNX: el formato exportado permite ejecutar el modelo con ONNX Runtime en CPU o GPU.
- No consta soporte de tool calling ni function calling.
- No consta soporte de agentes ni razonamiento multi-paso.
- No consta capacidad multilingue (no es un modelo de lenguaje).
- No consta modo thinking, vision ni audio.
- No se documentan capacidades adicionales.

## Casos de uso

- Clasificacion por lotes de curvas de luz ZTF: cargar el grafo ONNX con ONNX Runtime y procesar catalogos historicos de curvas para etiquetar transitorios, siempre que se reconstruya el preprocesado de entrada a partir del repositorio.
- Filtrado previo en pipelines de alertas astronomicas: usar el modelo como clasificador rapido de baja latencia en CPU para priorizar alertas antes de un analisis mas costoso.
- Integracion en entornos sin framework de deep learning: al estar en ONNX, puede desplegarse en servicios en C++, C# o Java mediante ONNX Runtime, util en infraestructura astronomica legacy.
- Reproduccion de experimentos: los artefactos de TensorBoard permiten inspeccionar curvas de entrenamiento y validacion si el autor los incluyo completos.
- Punto de partida para transfer learning: si el repositorio contiene pesos entrenados, podria servir como inicializacion para clasificadores de curvas de luz de otros surveys (por ejemplo, LSST/Rubin), aunque esto requiere validacion manual.
- Docencia e investigacion en astronomia computacional: util como ejemplo de exportacion ONNX de un modelo de series temporales, con la cautela de la falta de documentacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; depende de la arquitectura real, que no se documenta.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no determinable sin conocer el tamano del grafo ONNX.
- Opciones de despliegue: ONNX Runtime (CPU/GPU) es la via natural dado el tag onnx; TensorBoard solo sirve para inspeccionar registros, no para inferencia.
- Latencia y throughput: no disponibles.
- Nota: el repositorio ocupa 40,2 GB, pero ese tamano incluye probablemente artefactos de entrenamiento y no refleja necesariamente el tamano del modelo exportado.

## Comparativa con modelos similares

No disponible. No se conocen en la informacion proporcionada modelos comparables de clasificacion de curvas de luz ZTF con los que establecer una comparacion fiable de parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Documentacion practicamente inexistente: la model card solo declara la licencia, sin descripcion, arquitectura ni instrucciones de uso.
- Imposibilidad de validar el rendimiento: sin benchmarks ni metricas, no se puede recomendar su uso en produccion sin una evaluacion propia.
- Riesgo de sesgo en los datos ZTF: cualquier clasificador entrenado con un survey concreto hereda sus sesgos de seleccion, cobertura y ruido fotometrico; no se documenta nada al respecto.
- Riesgo de alucinacion no aplica en el sentido de modelos generativos, pero si existe riesgo de clasificaciones erroneas no calibradas.
- Restricciones de licencia: MIT permite uso comercial y modificacion, pero sin garantias; conviene revisar si los datos de entrenamiento subyacentes imponen condiciones adicionales.
- Interfaz de entrada/salida desconocida: habria que inspeccionar el grafo ONNX para conocer la forma y el preprocesado esperado de las curvas.
- Repositorio de gran tamano (40,2 GB): descarga costosa y posiblemente con artefactos redundantes.
- Sin descargas ni likes: no hay evidencia de uso comunitario ni de validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Cosmocean/ZTF_Light_Curves_Classification
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados al modelo.
