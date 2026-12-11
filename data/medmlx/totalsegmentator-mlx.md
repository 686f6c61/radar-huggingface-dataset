# MedMLX/totalsegmentator-mlx

## Resumen

TotalSegmentator MLX es un repositorio de pesos del modelo TotalSegmentator v2 convertidos al formato nativo de MLX para ejecutar segmentación de tomografías computarizadas (TC) de cuerpo completo en Apple Silicon. No es un modelo nuevo: los pesos, el método de entrenamiento y la arquitectura pertenecen a Jakob Wasserthal y coautores, publicados en Radiology: Artificial Intelligence en 2023. Este repositorio se limita a repaquetar los archivos oficiales de pesos v2.0.0, cambiando nombres y disposición de tensores para que funcionen con el framework MLX de Apple; los modelos no se han reentrenado.

La relevancia actual del repositorio es de infraestructura: permite ejecutar un modelo médico consolidado de segmentación anatómica en hardware de consumo Apple (chips de la serie M) sin GPU dedicada ni CUDA, algo que hasta ahora exigía el ecosistema PyTorch/nnU-Net. Incluye los cinco modelos estándar de 1,5 mm (carpetas 291 a 295), el modelo rápido de 3 mm (297), el modelo grueso de 6 mm (298) y el modelo de recorte corporal (300), cada uno con sus planes nnU-Net y metadatos.

El tamaño del repositorio es de 0,8 GB, la licencia es Apache-2.0 para las tareas `total` y `body`, y está orientado explícitamente a investigación y educación, sin validación para uso clínico. El pipeline declarado es image-segmentation y la librería es mlx.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net (redes U-Net con configuración automática de preprocesado y entrenamiento); pesos convertidos a MLX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imágenes, no de texto) |
| Tipos de cuantizacion | no disponible; pesos en safetensors sin cuantización documentada |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache-2.0 (tareas `total` y `body`) |
| Formato de pesos | safetensors (formato nativo MLX) |
| Variantes incluidas | modelos 1,5 mm (291–295), 3 mm rápido (297), 6 mm grueso (298), recorte corporal (300) |
| Tamaño del repositorio | 0,8 GB |
| Framework | MLX (Apple Silicon) |

## Arquitectura y entrenamiento

La arquitectura subyacente es nnU-Net, el framework de segmentación médica que configura automáticamente el preprocesado, la arquitectura U-Net y las estrategias de entrenamiento a partir de las propiedades del dataset. TotalSegmentator se entrenó para segmentar 104 estructuras anatómicas en TC, con variantes a distintas resoluciones espaciales (1,5 mm, 3 mm y 6 mm) que equilibran precisión y coste computacional. Los detalles de composición del dataset, número de volúmenes y esquema de aumento de datos están en la publicación original y no se reproducen en la información disponible de este repositorio.

La conversión a MLX cambia únicamente los nombres y la disposición de los tensores; no hay reentrenamiento, ajuste fino ni RLHF. Cada carpeta de modelo incluye los planes nnU-Net y los metadatos necesarios para la inferencia. El repositorio no documenta innovaciones técnicas propias más allá del port a MLX.

## Capacidades

- Segmentación de TC de cuerpo completo en 104 estructuras anatómicas (según la publicación original).
- Variantes de resolución: modelos estándar de 1,5 mm, modelo rápido de 3 mm y modelo grueso de 6 mm.
- Modelo de recorte corporal (`body`) para aislar el cuerpo del paciente en la imagen.
- Inferencia nativa en Apple Silicon mediante MLX, sin CUDA.
- Entrada en formato NIfTI (`.nii.gz`) y salida de máscaras de segmentación.
- Integración con la CLI de MedMLX y con un servidor MCP.
- Uso como librería Python mediante `totalsegmentator_mlx.run(...)`.
- No soporta tool calling, agentes, texto ni razonamiento; no es un modelo de lenguaje.

## Casos de uso

- Investigación en imagen médica: segmentar cohortes de TC para extraer volumetría de órganos y tejidos en estudios poblacionales, aprovechando la cobertura de 104 estructuras y la reproducibilidad de nnU-Net.
- Prototipado en portátiles Apple: desarrollar y depurar pipelines de segmentación en un Mac con chip M sin acceso a GPU NVIDIA, gracias a la inferencia MLX.
- Docencia y formación: generar máscaras anatómicas de referencia para materiales didácticos de radiología usando el modelo rápido de 3 mm, que reduce el coste computacional.
- Preprocesado de datasets: usar el modelo `body` para recortar el cuerpo del paciente antes de pasos posteriores de análisis o registro de imágenes.
- Evaluación comparativa de frameworks: medir el rendimiento de MLX frente a PyTorch/nnU-Net ejecutando los mismos pesos convertidos sobre el mismo volumen.
- Integración en herramientas de escritorio: incorporar segmentación automática en aplicaciones locales para macOS mediante la CLI de MedMLX o el servidor MCP, sin enviar datos a la nube.
- Análisis morfológico cuantitativo: calcular volúmenes de órganos y tejidos a partir de las máscaras generadas para estudios de composición corporal en investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de Dice, tiempo de inferencia ni comparaciones numéricas con la implementación original en PyTorch.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon (chips de la serie M) mediante MLX; no requiere GPU NVIDIA ni CUDA.
- VRAM estimada: no disponible; depende del volumen de entrada y de la variante de resolución elegida.
- GPU recomendadas: no aplica en el sentido habitual; el repositorio está pensado para GPU integrada de Apple Silicon.
- ¿Cabe en hardware de consumo? Sí, es precisamente su propósito: ejecución en equipos Apple de consumo.
- Opciones de despliegue: CLI `medmlx run totalsegmentator`, paquete `totalsegmentator-mlx` como librería Python, y servidor MCP de MedMLX.
- Latencia y throughput: no disponibles en la información proporcionada.
- Requisito de software: Python 3.13 según los ejemplos de instalación de la model card.

## Comparativa con modelos similares

| Modelo | Arquitectura | Cobertura | Framework | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TotalSegmentator MLX (este repo) | nnU-Net convertido a MLX | 104 estructuras, TC cuerpo completo | MLX (Apple Silicon) | Apache-2.0 (tareas `total` y `body`) | Hugging Face, 0,8 GB |
| TotalSegmentator original (wasserth) | nnU-Net en PyTorch | 104 estructuras, TC cuerpo completo | PyTorch | Ver repositorio upstream | GitHub, pesos v2.0.0 |
| Otros modelos de segmentación médica | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación relevante es con el TotalSegmentator original: mismos pesos y misma arquitectura, distinto runtime. La diferencia práctica es el soporte de Apple Silicon en este repositorio frente al ecosistema PyTorch/CUDA del original.

## Limitaciones y advertencias

- No validado para uso clínico; la model card lo restringe explícitamente a investigación y educación.
- Al ser una conversión de pesos, hereda cualquier limitación del modelo original: dominios de imagen distintos de TC (por ejemplo, resonancia o contraste) pueden degradar la segmentación.
- No hay datos publicados sobre sesgos demográficos ni sobre el rendimiento en subpoblaciones específicas en la información disponible.
- Riesgo de segmentaciones erróneas en anatomías atípicas, artefactos de imagen o campos de visión incompletos; requiere revisión humana en cualquier contexto sensible.
- La licencia Apache-2.0 se declara para las tareas `total` y `body`; conviene revisar el archivo NOTICE y el repositorio upstream para atribuciones y posibles restricciones adicionales.
- Dependencia de MLX limita el despliegue a hardware Apple; no es portable a Linux con GPU NVIDIA sin volver a los pesos originales.
- El repositorio tiene muy poca tracción (17 descargas, 0 likes en el momento de la consulta), por lo que el soporte comunitario es limitado.
- No procesa texto ni lenguaje natural; no debe evaluarse como modelo generativo.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/totalsegmentator-mlx
- Página del modelo en MedMLX: https://medmlx.org/models/totalsegmentator-mlx/
- Repositorio GitHub del port: https://github.com/MedMLX/totalsegmentator-mlx
- Repositorio GitHub de MedMLX: https://github.com/MedMLX/medmlx
- Repositorio original de TotalSegmentator: https://github.com/wasserth/TotalSegmentator
- Pesos originales v2.0.0: https://github.com/wasserth/TotalSegmentator/releases/tag/v2.0.0-weights
- Paper original (Radiology: Artificial Intelligence, 2023): https://doi.org/10.1148/ryai.230024
- Paper de MedMLX (medRxiv): https://www.medrxiv.org/content/10.64898/2026.10.28.26366762v1
- Archivos del repositorio: https://huggingface.co/MedMLX/totalsegmentator-mlx/tree/main
- Licencia: https://huggingface.co/MedMLX/totalsegmentator-mlx/blob/main/LICENSE
- Aviso de atribución: https://huggingface.co/MedMLX/totalsegmentator-mlx/blob/main/NOTICE
