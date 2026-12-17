# GlobaMove/brain-mri-tumor-softmax

## Resumen

`GlobaMove/brain-mri-tumor-softmax` es un clasificador de imagenes de resonancia magnetica cerebral publicado en Hugging Face por el usuario GlobaMove. Se trata de una red neuronal convolucional (CNN) pequena implementada en Keras que recibe lotes de imagenes de 64 × 64 pixeles con tres canales y devuelve dos puntuaciones softmax por imagen, correspondientes a las etiquetas "sin tumor" (indice 0) y "tumor" (indice 1). El modelo se distribuye como exportacion de inferencia de un checkpoint previo denominado `BrainTumor10EpochsCategorical.h5`, procedente de un proyecto archivado de deteccion de cancer.

El modelo se publica con una finalidad explicita de investigacion y educacion, y su propia model card advierte de que no puede localizar lesiones, determinar el tipo de tumor ni interpretar un estudio completo. No acompana metricas de evaluacion verificadas de forma independiente, ni particiones a nivel de paciente, ni validacion clinica externa. Su relevancia es, por tanto, la de un ejemplo reproducible de pipeline de clasificacion de imagenes medicas con Keras, no la de una herramienta con utilidad clinica demostrada.

La arquitectura es una CNN secuencial con tres bloques de convolucion y max-pooling (32, 32 y 64 filtros), seguida de una capa densa de 64 unidades y un dropout del 50 %. El repositorio ocupa 0.0 GB y no incluye escaneos ni registros de pacientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN secuencial: 3 bloques de convolucion + max-pooling (32, 32 y 64 filtros), capa densa de 64 unidades, dropout 0.5, salida softmax de 2 clases |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija de 64 × 64 × 3) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | GPL-3.0 |
| Formato de pesos | HDF5 de Keras (`model.h5`) |
| Entrada | Lote de imagenes 64 × 64 × 3, orden de canales BGR |
| Salida | Vector de 2 puntuaciones softmax (indice 0: sin tumor, indice 1: tumor) |
| Preprocesamiento | Lectura con OpenCV, redimensionado con Pillow a 64 × 64 conservando orden BGR, normalizacion L2 a lo largo del eje de altura (axis 1 del array por lotes) |
| Libreria | Keras (compatible con backend JAX segun el smoke test de la model card) |
| Pipeline en Hugging Face | image-classification |
| Tamano del repositorio | 0.0 GB |

## Arquitectura y entrenamiento

La red es una CNN de clasificacion de imagenes de muy baja resolucion (64 × 64). Consta de tres bloques de convolucion y max-pooling con 32, 32 y 64 filtros respectivamente, seguidos de una capa densa de 64 unidades con dropout del 50 % y una capa de salida softmax de dos clases. El script de entrenamiento asigna el indice 0 a la etiqueta "sin tumor" y el indice 1 a "tumor". Las puntuaciones deben tratarse como no calibradas.

El checkpoint exportado corresponde a `BrainTumor10EpochsCategorical.h5`, procedente del proyecto archivado de deteccion de cancer de Yorkinjon, cuyo propietario confirma que fue entrenado en equipo. Existen archivos identicos en otros repositorios, por lo que el historial de entrenamiento original no puede establecerse de forma independiente. La exportacion conserva la arquitectura y los parametros aprendidos, pero omite la configuracion de entrenamiento y el estado del optimizador. El SHA-256 original del archivo es `2924209e82862d91198416ad7b81051a29e0d44c8755dda8a1c66b6a4e73124d`.

No se dispone de informacion sobre el numero de tokens (no aplica), el volumen del conjunto de datos, la composicion del dataset, la cobertura de escaneres ni si se aplicaron tecnicas de ajuste fino como RLHF o DPO. Tampoco se documenta ninguna innovacion tecnica destacable: es una CNN estandar sin mecanismos de atencion, decodificacion especulativa ni arquitecturas hibridas.

## Capacidades

- Clasificacion binaria de imagenes de resonancia magnetica cerebral en dos categorias: sin tumor (indice 0) y tumor (indice 1).
- Procesamiento por lotes de imagenes de 64 × 64 pixeles con tres canales en orden BGR.
- Salida de puntuaciones softmax no calibradas que deben interpretarse con cautela.
- Carga y ejecucion mediante Keras, con backend JAX en el smoke test proporcionado por el autor.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo de razonamiento, vision de alta resolucion, audio ni otras modalidades.
- No localiza lesiones ni determina el tipo de tumor: solo asigna dos puntuaciones por imagen.

## Casos de uso

- Docencia y formacion en vision por computador aplicada a imagen medica: el modelo sirve como ejemplo reproducible de pipeline completo (lectura con OpenCV, redimensionado con Pillow, normalizacion L2 y clasificacion con Keras) para explicar el flujo de trabajo de una CNN de clasificacion binaria.
- Pruebas de integracion de infraestructura de inferencia: su reducido tamano y su entrada fija de 64 × 64 × 3 permiten usarlo como modelo de humo para validar despliegues de Keras o de servidores de inferencia antes de cargar modelos mayores.
- Comparacion de variantes de funcion de activacion: el autor publica una variante con salida sigmoide (`GlobaMove/brain-mri-tumor-sigmoid`), lo que permite estudiar en un entorno controlado las diferencias entre clasificacion binaria con softmax de dos clases y con sigmoide.
- Reproduccion de experimentos academicos sobre conjuntos de imagenes de resonancia magnetica: el checkpoint permite reproducir la inferencia de un proyecto archivado y contrastar resultados con otros modelos de la misma familia.
- Analisis de procedencia y trazabilidad de checkpoints: el SHA-256 documentado y la existencia de archivos identicos en otros repositorios lo convierten en un caso de estudio sobre verificacion de procedencia de pesos publicados.
- Evaluacion critica de riesgos en IA medica: la model card detalla explicitamente las limitaciones (sin metricas verificadas, sin particion a nivel de paciente, sin validacion clinica externa), lo que lo hace util como material para discutir buenas practicas de documentacion y advertencias en modelos de salud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no acompana metricas de evaluacion verificadas de forma independiente, ni particiones a nivel de paciente, ni validacion clinica externa. El unico test incluido es un smoke test con entrada sintetica que comprueba que el modelo carga y devuelve la forma esperada `(1, 2)` con valores finitos, sin medir rendimiento clinico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por la arquitectura (tres bloques convolucionales con 32, 32 y 64 filtros, capa densa de 64 unidades y entrada de 64 × 64 × 3) el modelo es muy pequeno y cabe holgadamente en cualquier GPU consumer, e incluso puede ejecutarse en CPU.
- GPU recomendadas: no se especifican; cualquier GPU consumer (por ejemplo, series RTX 30/40) es sobrada. No se requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer y tambien en CPU.
- Opciones de despliegue: Keras con backend JAX (segun el smoke test de la model card), TensorFlow/Keras, y exportacion a otros formatos no documentada. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.
- Tamano del repositorio: 0.0 GB, lo que confirma que los pesos son de muy baja huella en disco.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GlobaMove/brain-mri-tumor-softmax | no disponible | Imagen 64 × 64 × 3 | Sin metricas verificadas | GPL-3.0 | Hugging Face (0 descargas, 0 likes) |
| GlobaMove/brain-mri-tumor-sigmoid | no disponible | Imagen 64 × 64 × 3 (variante sigmoide) | Sin metricas verificadas | no disponible en la informacion | Hugging Face |
| BrainTumor10EpochsCategorical.h5 (proyecto de Yorkinjon) | no disponible | Imagen (checkpoint original) | Sin metricas verificadas | GPL-3.0 segun la model card | Proyecto archivado; archivos identicos en otros repositorios |

No se dispone de datos de rendimiento de ninguno de los modelos comparados, por lo que la comparativa se limita a aspectos de disponibilidad, licencia y formato de entrada. No se identifican en la informacion proporcionada otros modelos comparables de la misma categoria con metricas publicadas.

## Limitaciones y advertencias

- Uso exclusivamente de investigacion y educacion: la model card prohibe explicitamente usar las salidas para diagnostico, cribado, triaje o decisiones de tratamiento.
- El modelo no localiza lesiones, no determina el tipo de tumor y no interpreta un estudio completo; solo asigna dos puntuaciones por imagen individual.
- Las puntuaciones softmax no estan calibradas y deben tratarse como tales.
- No existen metricas de evaluacion verificadas de forma independiente, ni particion a nivel de paciente, ni validacion clinica externa.
- La procedencia del conjunto de datos, la cobertura de escaneres y el rendimiento entre distintos grupos de pacientes son inciertos.
- El modelo puede producir tanto falsos positivos como falsos negativos.
- El checkpoint es una exportacion de inferencia de un proyecto archivado; existen archivos identicos en otros repositorios, por lo que el historial de entrenamiento original no puede establecerse de forma independiente.
- La exportacion omite la configuracion de entrenamiento y el estado del optimizador, lo que limita la reproducibilidad del entrenamiento.
- El preprocesamiento es especifico y sensible: lectura con OpenCV, redimensionado a 64 × 64 conservando orden BGR y normalizacion L2 a lo largo del eje de altura (axis 1 del array por lotes). Aplicar un preprocesamiento distinto puede invalidar las predicciones.
- Licencia GPL-3.0: impone obligaciones de copyleft para obras derivadas y puede resultar restrictiva para su integracion en productos propietarios; conviene revisar las implicaciones antes de un uso comercial.
- No se incluyen escaneos ni registros de pacientes en el repositorio.
- El modelo no procesa texto ni dispone de capacidades multilingues, de tool calling ni de agentes.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GlobaMove/brain-mri-tumor-softmax
- Variante sigmoide: https://huggingface.co/GlobaMove/brain-mri-tumor-sigmoid
- Perfil del autor en Hugging Face: https://huggingface.co/GlobaMove
- Checkpoint original citado en la model card: `BrainTumor10EpochsCategorical.h5` (proyecto archivado de Yorkinjon; no se proporciona URL en la informacion disponible)
- SHA-256 del archivo original: `2924209e82862d91198416ad7b81051a29e0d44c8755dda8a1c66b6a4e73124d`
