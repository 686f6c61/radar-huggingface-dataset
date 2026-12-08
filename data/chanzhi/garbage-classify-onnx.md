# chanzhi/garbage-classify-onnx

## Resumen

`chanzhi/garbage-classify-onnx` es un modelo publicado en Hugging Face por el usuario `chanzhi` bajo el identificador de un clasificador de residuos ("garbage classify") exportado a formato ONNX. El repositorio, creado el 8 de diciembre de 2026, no incluye una model card convencional: el README es en realidad un tutorial en chino que describe cómo desplegar una demo en Hugging Face Spaces mediante Gradio y ONNX Runtime, con código de ejemplo que carga `model.onnx` y clasifica imágenes en cuatro categorías de residuos (reciclable, peligroso, orgánico y otros).

La información técnica disponible es muy escasa. El código de la demo sugiere una entrada de imagen RGB redimensionada a 640x640 con normalización a [0,1] y un tensor de salida compatible tanto con el formato de detección YOLOv8 (`[1, 84, 8400]`) como con una salida de clasificación plana (`[1, 4]`). Esto apunta a un modelo de visión por computador, probablemente derivado de una arquitectura YOLO o de un clasificador CNN, pero no se confirma en la documentación.

El tamaño del repositorio figura como 0.0 GB y no se declaran licencia, idiomas, pipeline ni métricas. Por tanto, esta ficha debe leerse como una descripción de lo que el repositorio *parece* contener a partir del código de la demo, no como una especificación verificada del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el código de la demo sugiere un modelo de visión, posiblemente YOLOv8 o CNN clasificador) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en ONNX; el código usa `model.onnx` sin cuantización explícita) |
| Idiomas soportados | no disponible (las etiquetas de salida están en chino: 可回收物, 有害垃圾, 厨余垃圾, 其他垃圾) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`model.onnx`) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna, el dataset de entrenamiento, el número de tokens o imágenes procesadas, ni sobre técnicas de aumento de datos o regularización. El README no describe el proceso de entrenamiento: es un tutorial de despliegue.

El único indicio técnico es el código de inferencia incluido en la demo, que:
- Redimensiona la imagen a 640x640 píxeles.
- Convierte a RGB, normaliza a [0,1] y transpone a formato CHW con batch de 1.
- Ejecuta una sesión de ONNX Runtime.
- Interpreta la salida de forma dual: si la salida tiene 3 dimensiones asume el formato YOLOv8 (`[1, 84, 8400]`) y extrae las puntuaciones de clase a partir del índice 4; si es plana, aplica `argmax` directamente sobre 4 clases.

Ese doble camino sugiere que el autor no tenía certeza del formato exacto de salida o que quería hacer la demo robusta ante distintas exportaciones. No hay información sobre decodificación especulativa, atención lineal ni otras innovaciones.

## Capacidades

- Clasificación de imágenes en cuatro categorías de residuos: reciclable (可回收物), peligroso (有害垃圾), orgánico/cocina (厨余垃圾) y otros (其他垃圾).
- Inferencia en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Entrada de imagen RGB redimensionada a 640x640.
- Salida con etiqueta de clase y puntuación de confianza (el código devuelve `conf` como porcentaje).
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, texto, audio ni modo thinking.
- Capacidad multilingüe: no documentada; las etiquetas están en chino.

## Casos de uso

- Clasificación automática de residuos en plantas de reciclaje: el modelo podría recibir imágenes de cintas transportadoras y asignar cada residuo a una de las cuatro categorías, aunque la falta de métricas impide validar su precisión en producción.
- Demo educativa en navegador: el tutorial del README permite desplegar una interfaz Gradio en CPU Basic gratuita de Hugging Face Spaces, útil para talleres de concienciación ambiental.
- Prototipo de app móvil de reciclaje: al ser ONNX, puede integrarse en aplicaciones móviles o de escritorio con ONNX Runtime, siempre que se valide su precisión con datos propios.
- Etiquetado asistido de datasets: el modelo podría pre-anotar imágenes de residuos para revisión humana, acelerando la creación de datasets de reciclaje.
- Prueba de concepto en robótica de recogida de basura: un brazo robótico podría usar la clasificación para decidir en qué contenedor depositar el objeto, aunque requeriría validación adicional.
- Filtro de imágenes en sistemas de gestión de residuos urbanos: para descartar imágenes no relevantes o preclasificar antes de un modelo más grande.
- Material docente para enseñar despliegue de modelos ONNX con Gradio: el README es en sí mismo un tutorial paso a paso de creación de Spaces.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser ONNX y ejecutarse en CPU en la demo, se asume que el modelo es ligero (compatible con CPU Basic gratuita de Hugging Face Spaces), pero no se confirma el tamaño del archivo.
- GPU recomendadas: no disponibles; el código de la demo usa ONNX Runtime en CPU por defecto.
- Compatibilidad con GPU de consumo: probablemente sí (RTX 4090, RTX 3060, etc.) si se configura ONNX Runtime con `CUDAExecutionProvider`, pero no está documentado.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), Gradio en Hugging Face Spaces, integración en aplicaciones Python mediante `onnxruntime.InferenceSession`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables de clasificación de residuos en cuatro categorías con licencia y métricas públicas en la información proporcionada. Alternativas genéricas como YOLOv8 de Ultralytics o clasificadores ResNet/EfficientNet preentrenados podrían servir de base, pero no se dispone de datos para comparar rendimiento.

## Limitaciones y advertencias

- La model card no es una ficha técnica: es un tutorial de despliegue en chino, por lo que no hay información verificable sobre entrenamiento, datos o métricas.
- No se declara licencia, lo que impide confirmar si el uso comercial está permitido.
- El repositorio figura con 0.0 GB de tamaño, lo que podría indicar que el archivo `model.onnx` no está realmente subido o que el tamaño no se ha actualizado; conviene verificar antes de usarlo.
- El código de la demo asume cuatro clases y un formato de salida incierto (YOLOv8 o clasificador plano); si el modelo real difiere, la demo fallará o dará resultados incorrectos.
- Riesgo de alucinación/clasificación errónea: sin métricas publicadas no se puede estimar la precisión real; las etiquetas en chino pueden no corresponder a la taxonomía local de residuos de otros países.
- El modelo no está diseñado para texto, razonamiento ni agentes; no debe usarse fuera de tareas de visión.
- Sin información sobre sesgos: podría tener sesgos según la composición del dataset de entrenamiento (no documentada), por ejemplo en tipos de envases o condiciones de iluminación.

## Enlaces

- Repositorio del modelo: https://huggingface.co/chanzhi/garbage-classify-onnx
- Tutorial de creación de Space (referenciado en el README): https://huggingface.co/new-space
- ONNX Runtime (dependencia del código de demo): https://onnxruntime.ai/
- Gradio (framework de la demo): https://gradio.app/
