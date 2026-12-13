# BashirEmran/ScoreVision

## Resumen

ScoreVision es un modelo publicado en Hugging Face por el usuario BashirEmran bajo el identificador `BashirEmran/ScoreVision`. Se distribuye como un artefacto ONNX orientado a la detección de objetos en imágenes, concretamente a la localización y clasificación de recipientes de bebida (vasos, latas y botellas) en el contexto de un reto de visión por computador. El repositorio tiene un tamaño declarado de 0.0 GB, 381 descargas y ningún "like", lo que sugiere un artefacto de competición más que un modelo de propósito general.

La model card describe un pipeline de dos ramas: una para imágenes de estilo antiguo con paleta de 224 colores y otra para imágenes a todo color. La primera rama reutiliza pesos previos (`weights.onnx`, versión v23) y la segunda emplea un detector YOLO26n propio, entrenado sobre 436 imágenes sintéticas a todo color anotadas con SAM3 y exportado como `weights_big.onnx` con entrada de 640 píxeles. La versión descrita en la model card se identifica como "v25b" y se presenta como candidata recomendada, aunque el autor indica explícitamente que no ha sido subida ni registrada.

No se dispone de información sobre arquitectura completa, número de parámetros, longitud de contexto, idiomas ni licencia. El modelo no es un modelo de lenguaje: es un detector de objetos ONNX, por lo que varias de las filas de especificaciones técnicas no aplican y se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos YOLO26n (rama a todo color) + pesos ONNX previos para imágenes de paleta de 224 colores |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible; se distribuye en ONNX (probablemente FP32/FP16, sin confirmar) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`weights.onnx`, `weights_big.onnx`) |
| Resolucion de entrada | 640 px en la rama a todo color; no disponible para la rama de paleta |
| Clases detectadas | cup / can / bottle |
| Umbral de confianza | `BIG_CONF = 0.45` en la rama a todo color |
| Tamano del artefacto | 16 MB (según la model card) |

## Arquitectura y entrenamiento

El modelo combina dos rutas de inferencia. Para imágenes con paleta de 224 colores (el formato "antiguo" del reto) se usan los pesos `weights.onnx`, idénticos a las versiones v23/v24 y con respuestas idénticas sobre 200 imágenes de prueba. Para imágenes a todo color (más de 300 colores en una rejilla gruesa, el formato introducido a partir del bloque 9.708.300) se emplea un YOLO26n propio denominado N001 "ds6s", exportado como `weights_big.onnx` con entrada de 640 píxeles y detección directa de las clases cup, can y bottle.

El entrenamiento de la rama a todo color se realizó sobre 436 imágenes sintéticas generadas con mezclas de entre 0 y más de 10 bebidas, anotadas mediante SAM3 siguiendo el criterio del validador del reto. No se especifican el número de épocas, la función de pérdida, el optimizador ni si hubo aumentos de datos adicionales. La model card menciona una prueba de paquete (`eval_pkg_t160.py`) con el código exacto enviado, pero no detalla hiperparámetros ni composición completa del dataset.

## Capacidades

- Detección de objetos en imágenes: localiza y clasifica recipientes de bebida en tres categorías (cup, can, bottle).
- Manejo de dos dominios visuales distintos: imágenes con paleta de 224 colores e imágenes a todo color.
- Detección en escenas con múltiples instancias: entrenado con mezclas de 0 a más de 10 bebidas por imagen.
- Inferencia en CPU/GPU vía ONNX Runtime (formato ONNX estándar).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No es un modelo generativo: no produce texto, código, matemáticas ni visión descriptiva.

## Casos de uso

- Detección de recipientes en imágenes de retos de visión por computador: el modelo está diseñado específicamente para este escenario, con dos ramas que cubren los formatos de imagen antiguo y nuevo del reto.
- Automatización de pipelines de evaluación en competiciones: puede integrarse como paso de inferencia en scripts de validación que procesen lotes de imágenes y comparen resultados contra respuestas conocidas.
- Procesamiento de imágenes sintéticas generadas: útil para validar generadores de escenas con múltiples bebidas, ya que fue entrenado sobre 436 imágenes sintéticas con mezclas de 0 a más de 10 objetos.
- Despliegue en entornos con recursos limitados: el artefacto de 16 MB y la latencia de 35 ms p80 en 2 hilos de GPU permiten ejecución en servidores modestos o en el propio checker del reto (límite de 110 ms).
- Clasificación y conteo de bebidas en imágenes de inventario o lineales: con las tres clases disponibles (cup, can, bottle) puede servir para conteo aproximado en fotografías de estanterías o mesas.
- Integración en pipelines ONNX Runtime: al ser un artefacto ONNX estándar, puede incorporarse en servicios de inferencia basados en ONNX Runtime, Triton o similares sin conversión adicional.
- Prototipado rápido de detección de objetos en dominios acotados: sirve como referencia para entrenar detectores YOLO26n con anotaciones automáticas vía SAM3.

## Benchmarks y rendimiento

Los únicos datos de rendimiento disponibles provienen de la model card y corresponden a pruebas internas del autor sobre el reto:

| Prueba | v25b | v24 | v25 (modelo de 840 imágenes) |
|---|---|---|---|
| 6 retos reales a todo color con respuestas conocidas | 0.564 | 0.443 | 0.508 |
| 160 imágenes sintéticas a todo color no vistas en entrenamiento | 0.587 | 0.272 | no disponible |
| 200 imágenes antiguas con mucha densidad | 0.5876 | 0.5876 | no disponible |
| Tiempo de inferencia a todo color (p80, 2 hilos GPU) | 35 ms | no disponible | no disponible |
| Tiempo estimado en el checker | ~92 ms (límite 110 ms) | no disponible | no disponible |

No se han publicado resultados de benchmarks estándar (COCO, MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el artefacto ocupa 16 MB, por lo que la huella de memoria es muy reducida y cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime (RTX 4090, A100, H100, etc.); el autor reporta 35 ms p80 usando 2 hilos de una GPU servidor no especificada.
- Cabe en GPU consumer: sí, con margen amplio, dado el tamaño del modelo y la resolución de entrada de 640 px.
- Opciones de despliegue: ONNX Runtime (principal), potencialmente TensorRT o OpenVINO previa conversión; no se mencionan vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: 35 ms p80 en 2 hilos de GPU servidor; ~92 ms estimados en el checker del reto (límite 110 ms). No se reporta throughput en imágenes por segundo.

## Comparativa con modelos similares

| Modelo | Tipo | Clases | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ScoreVision (v25b) | YOLO26n + ONNX previo | cup, can, bottle | 640 px | no disponible | Hugging Face (381 descargas) |
| YOLOv8n | Detector de objetos genérico | 80 clases COCO | 640 px | AGPL-3.0 (Ultralytics) | Público, ampliamente disponible |
| YOLO26n (base) | Detector de objetos genérico | 80 clases COCO | 640 px | no disponible | Público |

La comparativa es limitada porque ScoreVision es un artefacto de competición con clases específicas y sin licencia declarada. No se dispone de datos de rendimiento comparables con YOLOv8n o YOLO26n base en el mismo conjunto de prueba.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica si permite uso comercial; debe contactarse con el autor antes de cualquier uso en producción.
- Modelo de competición: diseñado para un reto concreto con dos formatos de imagen específicos; su generalización a otros dominios no está demostrada.
- Sin información sobre sesgos: no se reportan análisis de sesgo ni evaluación sobre datos reales diversos.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de falsos positivos y falsos negativos en detección, especialmente en escenas densas o con oclusiones.
- Idiomas: no aplica; el modelo no procesa texto.
- Contexto: no aplica; no es un modelo de lenguaje.
- La model card indica que la versión v25b "no ha sido subida ni registrada", lo que genera ambigüedad sobre qué artefacto contiene realmente el repositorio.
- El repositorio tiene 0.0 GB declarados, lo que puede indicar que los pesos no están efectivamente alojados o que el tamaño no se ha actualizado.
- Dependencia de anotaciones automáticas (SAM3) para el entrenamiento: puede introducir ruido en las etiquetas y limitar la precisión en casos límite.
- Sin pipeline declarado en Hugging Face: la integración con `transformers` o `pipeline` no está soportada de forma nativa.

## Enlaces

- Hugging Face: https://huggingface.co/BashirEmran/ScoreVision
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
