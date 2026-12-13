# imsobluu/document-orientation

## Resumen

Document Orientation es un clasificador de imágenes experimental publicado por el usuario imsobluu en Hugging Face. Su función es determinar la rotación en grados (en sentido antihorario) de un documento escaneado o fotografiado, de modo que un pipeline posterior pueda enderezar la imagen antes de aplicar OCR u otras tareas de visión. Se distribuye como un modelo ONNX de tipo CNN en escala de grises, con una entrada de 96x96 píxeles en formato Float32 NCHW y un único artefacto de 188.079 bytes.

El modelo es extremadamente pequeño (menos de 200 KB) y está pensado para ejecutarse en CPU mediante ONNX Runtime con un solo hilo intra-op y un solo hilo inter-op, lo que lo hace apto para entornos con recursos muy limitados o para evaluación offline. El autor lo etiqueta explícitamente como "experimental" y señala que la precisión en producción y la latencia extremo a extremo no han sido verificadas de forma independiente.

La relevancia de este modelo es acotada: no es un modelo de lenguaje ni un sistema multimodal general, sino una pieza concreta dentro de un pipeline de procesamiento documental. Resulta útil como componente de preprocesado (detección de orientación) antes de motores de OCR, pero su estado experimental, la ausencia de datos de entrenamiento publicados y la falta de benchmarks externos limitan su adopción en producción sin una validación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN sobre imágenes en escala de grises (detalles de capas no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificación de imágenes) |
| Tipos de cuantizacion | exportación fp32 por defecto; el autor menciona un flag `--variant` para seleccionar otras exportaciones, pero no detalla cuáles |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`models/document-orientation-fp32.onnx`, 188.079 bytes) |
| Entrada | Float32 NCHW, forma `['dynamic', 1, 96, 96]` |
| Salida | clasificación de rotación en grados (sentido antihorario) |
| Runtime | ONNX Runtime CPU, 1 hilo intra-op y 1 hilo inter-op |
| Tamaño del repo | 0,0 GB |

## Arquitectura y entrenamiento

La información disponible describe el modelo como una CNN para imágenes en escala de grises que predice la rotación de un documento en grados en sentido antihorario. No se detalla el número de capas, el número de parámetros ni la estructura interna de la red. La entrada es un tensor Float32 en formato NCHW con forma dinámica en la primera dimensión y 1 canal de 96x96 píxeles; el llamador debe proporcionar píxeles ya enderezados en cuanto a EXIF, ya que la rotación EXIF se deja fuera del alcance del modelo.

El entrenamiento utilizó 1.716 cuartos de vuelta (quarter turns) de documentos aprobados por un profesor o revisor ("teacher-approved documents"). No se especifica el número de tokens (no aplica), la composición del dataset, ni si hubo etapas de ajuste fino con RLHF o DPO (no aplica a un clasificador de este tipo). El repositorio contiene un resumen de entrenamiento y los artefactos de inferencia, pero los datos de entrenamiento y el estado del optimizador permanecen fuera del repositorio. No se documenta ninguna innovación técnica destacable más allá del reducido tamaño del modelo y su ejecución en CPU con un solo hilo.

## Capacidades

- Clasificación de orientación de documentos: predice la rotación observada en grados (sentido antihorario) de una imagen de documento en escala de grises.
- Entrada de imagen de 96x96 píxeles en un solo canal, lo que reduce el coste computacional y el tamaño del modelo.
- Ejecución en CPU con ONNX Runtime, con un solo hilo intra-op y un solo hilo inter-op.
- Diseñado para integrarse como paso de preprocesado antes de OCR u otras tareas de visión documental.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo de razonamiento (thinking mode), visión general, audio ni otras capacidades especiales.

## Casos de uso

- Preprocesado antes de OCR: el modelo detecta la rotación de un documento escaneado y permite enderezarlo antes de pasarlo a un motor de OCR, mejorando la tasa de reconocimiento en documentos mal orientados.
- Digitalización masiva de archivos: en un pipeline por lotes, cada imagen se clasifica con este modelo (188 KB, ejecución en CPU) y se rota según la predicción antes de almacenarse o indexarse.
- Procesamiento en dispositivos con recursos limitados: al ser un modelo de menos de 200 KB y ejecutarse en CPU con un solo hilo, puede desplegarse en entornos embebidos o servidores sin GPU.
- Validación de calidad en escaneo: detectar documentos introducidos con orientación incorrecta en un escáner o aplicación móvil y rechazarlos o corregirlos automáticamente.
- Normalización de imágenes en aplicaciones móviles de captura de documentos: el modelo puede ejecutarse en el servidor (o en el dispositivo vía ONNX Runtime) para corregir la orientación antes de enviar la imagen a un servicio de OCR en la nube.
- Evaluación offline de pipelines documentales: dado su carácter experimental, sirve como componente de prueba en entornos de evaluación controlados donde se valide la precisión con etiquetas independientes antes de automatizar decisiones.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Holdout interno | 368/380 aciertos | Conjunto de validación interno del autor; no verificado de forma independiente |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no aplican a un clasificador de orientación de imágenes. La precisión en producción y la latencia extremo a extremo permanecen sin verificar según el propio autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está diseñado para ejecutarse en CPU mediante ONNX Runtime.
- GPU recomendadas: no aplica; no se documenta soporte GPU.
- ¿Cabe en GPU consumer? El modelo es de 188 KB, por lo que cabría en cualquier GPU, pero el autor lo orienta a CPU.
- Opciones de despliegue: ONNX Runtime (CPU) con Python 3.12; el repositorio incluye `requirements.txt`, `SHA256SUMS` e `infer.py`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles; el autor indica que la latencia extremo a extremo no ha sido verificada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (clasificación de orientación documental) ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Estado experimental: el propio autor lo etiqueta como candidato experimental para evaluación offline; la precisión en producción no está verificada de forma independiente.
- Datos de entrenamiento no publicados: el repositorio no incluye los datos de entrenamiento ni el estado del optimizador, lo que impide auditar el modelo.
- Entrada restringida: solo acepta imágenes en escala de grises de 96x96 píxeles en formato Float32 NCHW; el llamador debe gestionar la rotación EXIF por su cuenta.
- Riesgo de error en la predicción de rotación: el holdout interno de 368/380 no garantiza un comportamiento equivalente en documentos de otros dominios, idiomas o calidades de escaneo.
- Sesgos conocidos: no disponibles; no se documentan sesgos específicos, pero al entrenarse con documentos "aprobados por un profesor" podría heredar sesgos de ese conjunto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los materiales de terceros conservan sus propias licencias; conviene revisar el archivo LICENSE del repositorio.
- Caveat para producción: el autor recomienda usar etiquetas independientes antes de tomar decisiones automatizadas; no debe desplegarse en producción sin una validación propia.

## Enlaces

- Hugging Face: https://huggingface.co/imsobluu/document-orientation
- Repositorio GitHub: https://github.com/imsobluu/document-orientation
- Licencia: https://huggingface.co/imsobluu/document-orientation/blob/main/LICENSE
