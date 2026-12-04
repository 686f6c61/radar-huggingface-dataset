# fastforks/pplcnet

## Resumen

PP-LCNet doc orientation es un clasificador de imágenes basado en la arquitectura PP-LCNet x1.0, desarrollado originalmente por Baidu (PaddleX, 2025) y redistribuido por el proyecto fastforks. Su tarea es determinar la rotación de una página de documento, clasificando la imagen en una de cuatro clases (0, 90, 180 o 270 grados), que indican el ángulo en sentido horario que hay que girar la página para dejarla en posición vertical. Es un componente del preprocesador de documentos de PaddleOCR 3, utilizado por la función `ocr.scan` para enderezar páginas antes del reconocimiento de texto.

El repositorio de fastforks no contiene pesos: es únicamente una model card que documenta cómo descargar los pesos originales de PaddlePaddle, verificarlos mediante SHA-256 e integrarlos en el runtime de fastforks. El modelo está pensado para clasificación de imágenes con entrada fija de 224x224 píxeles y salida de logits (en concreto, log-probabilidades tras una capa softmax exportada del programa Paddle original).

Es relevante para desarrolladores que construyen pipelines de OCR y procesamiento documental, ya que resuelve el problema previo de normalizar la orientación de las páginas antes de aplicar reconocimiento. El modelo es muy ligero (0,0 GiB de memoria pico en fp16) y está pensado para ejecutarse en GPU de consumo con latencias del orden de milisegundos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PP-LCNet x1.0 (CNN de clasificación de imágenes) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada fija de 224x224) |
| Tipos de cuantizacion | fp32 (original), fp16 (portable y kernels) |
| Idiomas soportados | no disponible (la tarea es de orientación de imagen, no lingüística) |
| Licencia | Apache-2.0 (código y pesos) |
| Formato de pesos | `inference.json` + `inference.pdiparams` (formato Paddle Inference); no se distribuyen safetensors ni GGUF en este repositorio |

## Arquitectura y entrenamiento

PP-LCNet es una red neuronal convolucional diseñada por Baidu para clasificación de imágenes eficiente, con un factor de escala x1.0 en esta variante. El modelo original de PaddleX está especializado en la clasificación de la orientación de páginas de documento, con cuatro clases de salida correspondientes a rotaciones de 0, 90, 180 y 270 grados. La salida del programa Paddle exportado termina en una capa softmax, de modo que el runner de fastforks devuelve el logaritmo de esas probabilidades (log-probabilidades).

Los datos de entrenamiento, según la documentación de PaddleX, consisten en una mezcla de imágenes de documentos y certificados, aunque los conjuntos concretos no están listados. No se dispone de información sobre el número de tokens (no aplica, al ser un modelo de visión), la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no procede en un clasificador). La innovación técnica destacable en el contexto de fastforks es la disponibilidad de un backend de kernels CUDA propios (`cudnn_hacc`, `fvm_conv`, `fvm_extra`, `fvm_mb`, `fvm_r3`) que acelera la inferencia entre 1,7 y 2,5 veces respecto al código original y al backend portable, respectivamente.

## Capacidades

- Clasificación de la orientación de páginas de documento en cuatro clases (0, 90, 180 y 270 grados).
- Salida de logits (log-probabilidades) para las cuatro clases, con acceso a top-k mediante `result.top(5)`.
- Entrada de una única imagen RGB redimensionada a 224x224 (redimensionado con lado corto 256 y recorte central).
- Ejecución en backend portable (PyTorch) y backend kernels (CUDA propio), con selección automática mediante `mode="auto"`.
- Verificación de integridad de pesos mediante SHA-256.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües, al ser un clasificador de imagen especializado.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Preprocesado de pipelines de OCR: el modelo se usa como primer paso para enderezar páginas escaneadas antes de pasarlas a un motor de reconocimiento de texto como PaddleOCR 3, reduciendo errores de lectura por orientación incorrecta.
- Digitalización masiva de archivos: en lotes de documentos escaneados con orientaciones mixtas, el clasificador permite normalizar automáticamente cada página con una latencia de ~1-2 ms por imagen en GPU, lo que hace viable procesar miles de páginas por minuto.
- Integración en la función `ocr.scan` de PaddleOCR: el modelo es el componente oficial de rotación de páginas de ese pipeline, por lo que su uso está indicado cuando se despliega PaddleOCR 3 en producción.
- Corrección de fotografías de documentos móviles: aplicaciones de escaneo con cámara pueden usar el clasificador para detectar si el usuario ha capturado la página girada y corregirla automáticamente antes de mostrarla o procesarla.
- Verificación de calidad en sistemas de gestión documental: antes de archivar un documento, el modelo permite comprobar que la orientación es la esperada y marcar casos anómalos para revisión manual.
- Procesamiento en dispositivos con GPU de consumo: gracias a su bajo consumo de memoria (38 MiB asignados en el backend portable) y a la disponibilidad de un backend de kernels CUDA, puede desplegarse en estaciones de trabajo con RTX 5060 Ti u otras GPU consumer para tareas de preprocesado en local.

## Benchmarks y rendimiento

Los datos disponibles corresponden a mediciones de velocidad y memoria realizadas por fastforks en una RTX 5060 Ti 16 GB (sm_120), no a benchmarks de precisión estándar (MMLU, HumanEval, etc., no aplican a este modelo).

Clasificación sintética, entrada 224x224:

| Modelo | Tiempo original fp32 (ms) | Original (ms) | Portable (ms) | Kernels (ms) | Aceleración kernels vs original | Aceleración kernels vs portable | Memoria pico asignada/reservada original (MiB) | Portable (MiB) | Kernels (MiB) |
|---|---|---|---|---|---|---|---|---|---|
| `pplcnet-doc-ori` | 2,90 | 3,21 | 2,06 | 1,19 | 2,5x | 1,7x | 62 / 62 | 38 / 48 | 38 / 46 |

Carga y primera llamada:

| Modelo | Carga original (s) | Carga portable (s) | Carga kernels (s) | Primera llamada original (s) | Primera llamada portable (s) | Primera llamada kernels (s) |
|---|---|---|---|---|---|---|
| `pplcnet-doc-ori` | 0,61 | 1,89 | 1,82 | 0,63 | 0,61 | 0,10 |

torch.compile y TensorRT:

| Modelo | Entrada | Portable | compile | TensorRT (fp16) | kernels | Preparación compile (primera llamada en frío) | Construcción ONNX + engine | Memoria pico portable (MiB) | compile (MiB) | kernels (MiB) | TensorRT (MiB) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `pplcnet-doc-ori` | 224x224 | 2,06 ms | 1,51 ms | 0,269 ms | 1,19 ms | 5,52 s | 32,0 s | 38 / 48 | 70 / 88 | 38 / 46 | 68 / 78 |

Paridad con el código original: en CPU y float32, la diferencia máxima absoluta es <= 0,002; en GPU y float16 (por defecto), la diferencia media es <= 0,008 y el p99 <= 0,015 sobre los logits de salida.

## Requisitos de hardware

- VRAM estimada para inferencia: 38 MiB asignados en el backend portable y en kernels (fp16); 62 MiB en el original fp32. El modelo cabe holgadamente en cualquier GPU.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA reciente; las mediciones se realizaron en una RTX 5060 Ti 16 GB (sm_120). Para el backend kernels se requiere un kernel precompilado para la arquitectura de la GPU, descargado desde `fastforks/kernels` en el primer uso.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna con CUDA (por ejemplo, RTX 3060, RTX 4060, RTX 5060 Ti).
- Opciones de despliegue: runtime `fastforks` (`pip install fastforks`), con modos `portable` (PyTorch) y `kernels` (CUDA propio); selección automática con `mode="auto"`. También es posible exportar a ONNX y TensorRT (0,269 ms con TensorRT fp16).
- Latencia: 2,06 ms (portable), 1,19 ms (kernels), 1,51 ms (torch.compile) y 0,269 ms (TensorRT fp16) por imagen de 224x224. Primera llamada: 0,10 s en kernels. Carga del modelo: entre 0,61 y 1,89 s según backend.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PP-LCNet x1.0 doc orientation (este) | PP-LCNet x1.0 | no disponible | 224x224 | Clasificación de orientación documental (4 clases) | Apache-2.0 | Pesos en PaddlePaddle; card en fastforks |
| PP-LCNet x1.0 (clasificación ImageNet) | PP-LCNet x1.0 | no disponible | 224x224 | Clasificación ImageNet-1k | Apache-2.0 | Pesos en PaddlePaddle |
| Otros clasificadores de orientación documental | no disponible | no disponible | no disponible | Rotación de documentos | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con alternativas en la información proporcionada.

## Limitaciones y advertencias

- Los logits devueltos son log-probabilidades, no probabilidades: el programa Paddle exportado termina en softmax y el runner devuelve su logaritmo. Hay que tenerlo en cuenta al interpretar las salidas.
- Diferencia en el redimensionado: PaddleX usa interpolación lineal de OpenCV (sin antialiasing, tamaños redondeados), mientras que fastforks redimensiona con antialiasing como el resto de sus clasificadores. Esto puede introducir pequeñas diferencias respecto al pipeline original.
- El repositorio no contiene pesos: es solo una model card. Los pesos se descargan de los repositorios de PaddlePaddle y se verifican con SHA-256; sin conexión a esos enlaces el modelo no es utilizable.
- El backend kernels requiere un kernel precompilado para la arquitectura de la GPU y un driver NVIDIA reciente; si no hay kernel disponible lanza `BackendUnavailableError` y no cae silenciosamente al backend portable.
- La licencia Apache-2.0 permite uso comercial, pero la model card advierte de que el paquete es de uso de investigación y recomienda revisar las cadenas de licencia originales antes de cualquier otro uso.
- No se documentan sesgos conocidos ni riesgos de alucinación (no es un modelo generativo), pero al ser un clasificador especializado puede fallar en documentos con orientaciones intermedias, páginas en blanco o imágenes no documentales.
- Los datos de entrenamiento no están listados con detalle, lo que limita la evaluación de posibles sesgos en tipos de documento no representados.
- No soporta otros idiomas ni tareas más allá de la clasificación de orientación en cuatro clases.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/pplcnet
- Repositorio de código de fastforks: https://github.com/kleinicke/fastforks
- Kernels para el backend kernels: https://huggingface.co/fastforks/kernels
- Pesos originales (PaddlePaddle): https://huggingface.co/PaddlePaddle/PP-LCNet_x1_0_doc_ori
- Código original (PaddleOCR, commit `dab3fe353790`): https://github.com/PaddlePaddle/PaddleOCR
- Documentación de benchmarks de fastforks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Fichero `card.toml` con hashes SHA-256 completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/classification/models/pplcnet/card.toml
- Evidencia de licencia (README de PaddlePaddle): https://huggingface.co/PaddlePaddle/PP-LCNet_x1_0_doc_ori/blob/d3b95a6dff5fe8a94f2748e12b61cb26818a0df8/README.md
