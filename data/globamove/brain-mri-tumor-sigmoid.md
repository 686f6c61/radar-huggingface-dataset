# GlobaMove/brain-mri-tumor-sigmoid

## Resumen

`GlobaMove/brain-mri-tumor-sigmoid` es un clasificador de imagenes de resonancia magnetica cerebral exportado en formato Keras (`.h5`) por el usuario GlobaMove a partir del checkpoint `BrainTumor10Epochs.h5` del proyecto archivado de deteccion de cancer de Yorkinjon. La red es una CNN convolucional pequena que acepta lotes de imagenes de 64 x 64 pixeles y tres canales, y devuelve una unica puntuacion sigmoide por imagen. Se publica con fines de investigacion y educacion, sin validacion clinica independiente.

El modelo es relevante no por su rendimiento, que no esta documentado, sino como ejemplo de reexportacion reproducible de un checkpoint antiguo: el autor conserva la arquitectura y los parametros aprendidos, omite la configuracion de entrenamiento y el estado del optimizador, y documenta explicitamente las limitaciones de evidencia. La model card advierte de que la clase positiva y el umbral de decision no estan establecidos de forma independiente, y que las puntuaciones deben tratarse como no calibradas.

No se dispone de informacion sobre el numero de parametros, el dataset de entrenamiento ni metricas de evaluacion verificadas. El repositorio ocupa 0.0 GB, lo que sugiere un artefacto de muy pequeno tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN convolucional (3 bloques Conv + MaxPool con 32, 32 y 64 filtros; capa densa de 64 unidades; dropout 0.5) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija de 64 x 64 x 3) |
| Tipos de cuantizacion | no disponible (pesos en `.h5` sin cuantizar documentada) |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | GPL-3.0 |
| Formato de pesos | HDF5 de Keras (`.h5`) |
| Libreria | Keras (compatible con backend JAX, TensorFlow o PyTorch) |
| Entrada | Tensor de forma `(batch, 64, 64, 3)` |
| Salida | Una puntuacion sigmoide por imagen, forma `(batch, 1)` |
| Preprocesado | No documentado; el script companero softmax usa orden de canales BGR y normalizacion L2 sobre el eje de altura |

## Arquitectura y entrenamiento

La red sigue un diseno convolucional clasico de tres bloques de convolucion y max-pooling con 32, 32 y 64 filtros respectivamente, seguidos de una capa densa de 64 unidades y un dropout del 50 % antes de la capa de salida. La salida es una unica neurona con activacion sigmoide, lo que sugiere un problema de clasificacion binaria, aunque la model card indica que los archivos archivados no establecen de forma independiente cual es la clase positiva ni un umbral de decision validado.

El checkpoint procede de `BrainTumor10Epochs.h5`, del proyecto archivado de deteccion de cancer de Yorkinjon, cuyo propietario confirma que fue entrenado en equipo. Existen archivos identicos en otros repositorios, por lo que el historial de entrenamiento original no puede establecerse de forma independiente. La exportacion conserva la arquitectura y los parametros aprendidos, pero omite la configuracion de entrenamiento y el estado del optimizador. No se incluyen escaneos ni registros de pacientes. No hay informacion sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset, ni sobre el uso de tecnicas de ajuste como RLHF o DPO (no aplicables en un clasificador de vision).

## Capacidades

- Clasificacion binaria de imagenes de resonancia magnetica cerebral de 64 x 64 pixeles y tres canales.
- Devuelve una puntuacion sigmoide por imagen, interpretable como probabilidad no calibrada.
- Inferencia por lotes mediante Keras con backend JAX, TensorFlow o PyTorch.
- Carga directa desde Hugging Face con `hf_hub_download` y `keras.models.load_model`.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo de razonamiento extendido, vision general, audio ni otras modalidades.
- No localiza lesiones, no determina el tipo de tumor ni interpreta un escaneo completo.

## Casos de uso

- Docencia en vision por computador: el modelo sirve como ejemplo minimo de CNN convolucional para clasificacion de imagenes medicas, con un script de prueba de humo que verifica la forma de salida y la finitud de las puntuaciones.
- Investigacion metodologica sobre reexportacion de checkpoints: permite estudiar como se documenta la procedencia de un modelo (hash SHA-256 original, licencia, omision de estado del optimizador) y que evidencias faltan en una publicacion de este tipo.
- Pruebas de integracion de pipelines Keras: el modelo se carga con `keras.models.load_model(..., compile=False)` y se ejecuta en un backend JAX, lo que lo hace util para validar entornos de inferencia sin dependencias de entrenamiento.
- Comparacion de variantes de salida: el autor publica una variante softmax (`GlobaMove/brain-mri-tumor-softmax`) que permite contrastar el comportamiento de una salida sigmoide frente a una softmax sobre el mismo tipo de entrada.
- Reproducibilidad y auditoria de artefactos: el hash SHA-256 original (`236b657176a4c29999932cfa9a2f34efcb180c937d1e5cef07d959c7f661ca22`) permite verificar la integridad del checkpoint frente a copias en otros repositorios.
- Prototipado de preprocesado de imagenes medicas: aunque el preprocesado exacto no esta documentado, el script companero (orden BGR y normalizacion L2 sobre el eje de altura) sirve como punto de partida para experimentar con normalizacion de imagenes de RM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no acompanan a estos pesos metricas de evaluacion verificadas de forma independiente, ni una division a nivel de paciente, ni validacion clinica externa. El unico test incluido es un smoke test con entrada sintetica que comprueba que el modelo carga y devuelve la forma esperada, sin medir rendimiento clinico.

## Requisitos de hardware

- VRAM estimada: muy baja. Con entrada de 64 x 64 x 3 y una CNN de tres bloques con 32, 32 y 64 filtros, el modelo cabe holgadamente en cualquier GPU consumer; no se dispone de cifra exacta de parametros para calcularla con precision.
- GPU recomendadas: cualquier GPU con soporte para Keras/JAX, incluidas GTX 1060, RTX 3060, RTX 4090, A100 o H100; el modelo no requiere GPU de datacenter.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: Keras con backend JAX, TensorFlow o PyTorch; carga via `huggingface_hub` y `keras.models.load_model`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un clasificador de vision en `.h5`.
- Latencia y throughput estimados: no disponibles. Dado el tamano reducido de la entrada y de la red, se espera latencia de milisegundos por lote en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Salida | Licencia | Evidencia clinica |
|---|---|---|---|---|---|
| GlobaMove/brain-mri-tumor-sigmoid | CNN Keras (.h5) | 64 x 64 x 3 | Sigmoide (1 valor) | GPL-3.0 | No documentada |
| GlobaMove/brain-mri-tumor-softmax | CNN Keras (.h5) | 64 x 64 x 3 | Softmax | GPL-3.0 | No documentada |
| BrainTumor10Epochs.h5 (Yorkinjon, origen) | CNN Keras (.h5) | no disponible | no disponible | GPL-3.0 | No documentada |

No se dispone de informacion sobre parametros, contexto ni rendimiento de los modelos comparados mas alla de lo indicado. No se identifican en la informacion proporcionada otros modelos comparables de la misma categoria con datos verificables.

## Limitaciones y advertencias

- Uso exclusivamente de investigacion y educacion: la model card prohibe explicitamente su uso para diagnostico, cribado, triaje o decisiones de tratamiento.
- No localiza lesiones, no determina el tipo de tumor y no interpreta un escaneo completo; solo asigna una puntuacion a imagenes individuales.
- La clase positiva y el umbral de decision no estan establecidos de forma independiente; las puntuaciones deben tratarse como no calibradas.
- El preprocesado exacto del checkpoint no esta documentado; el script companero softmax usa orden BGR y normalizacion L2 sobre el eje de altura, lo que debe verificarse antes de comparar resultados.
- No hay metricas de evaluacion verificadas de forma independiente, ni division a nivel de paciente, ni validacion clinica externa.
- La procedencia del dataset, la cobertura de escaneres y el rendimiento entre grupos de pacientes son inciertos.
- El modelo puede producir tanto falsos positivos como falsos negativos.
- Existen archivos identicos en otros repositorios, por lo que el historial de entrenamiento original no puede establecerse de forma independiente.
- La licencia GPL-3.0 impone obligaciones de copyleft para uso comercial y redistribucion; debe revisarse antes de integrar el modelo en productos.
- No se incluyen escaneos ni registros de pacientes en el repositorio, pero el origen medico de los datos de entrenamiento exige cautela regulatoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GlobaMove/brain-mri-tumor-sigmoid
- Variante softmax: https://huggingface.co/GlobaMove/brain-mri-tumor-softmax
- Perfil del autor: https://huggingface.co/GlobaMove
