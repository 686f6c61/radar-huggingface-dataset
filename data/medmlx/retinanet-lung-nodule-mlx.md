# MedMLX/retinanet-lung-nodule-mlx

## Resumen

RetinaNet lung nodule detection MLX es un checkpoint de deteccion de objetos derivado del bundle `lung_nodule_ct_detection` de MONAI Consortium, que implementa la arquitectura RetinaNet de Lin et al. (2017). El repositorio, publicado por MedMLX, no entrena un modelo nuevo: reempaqueta los pesos originales de MONAI para ejecutarlos de forma nativa en MLX sobre Apple Silicon (Metal), pensando en inferencia local en Mac.

El modelo resuelve la deteccion de candidatos a nodulos pulmonares en TAC de torax 3D en formato NIfTI, devolviendo cajas delimitadoras con puntuaciones de confianza. Su relevancia actual es de infraestructura: permite ejecutar un modelo medico de deteccion en un portatil Apple sin depender de CUDA ni de servicios en la nube, algo relevante para investigacion y prototipado con datos clinicos sensibles que conviene no sacar del entorno local.

El repo ocupa 0,1 GB, se distribuye bajo Apache-2.0 y esta etiquetado para investigacion y educacion, sin validacion clinica. El pipeline de Hugging Face es `object-detection` y la libreria es `mlx`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RetinaNet (detector denso de una etapa con Focal Loss), ejecutado en 3D sobre TAC de torax |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos MLX; no se documentan variantes cuantizadas) |
| Idiomas soportados | en (etiqueta de idioma del repo; la tarea es de imagen, no textual) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (pesos convertidos para Apple Silicon / Metal); modelo base en safetensors de MONAI |

Otros datos del repo: tamano 0,1 GB, 132 descargas, 0 likes, creado el 2026-10-13, actualizado el 2026-12-24. Inferencia declarada en la model card como `inference: false`, aunque el README describe ejecucion local mediante el CLI de MedMLX o el paquete `lung-nodule-mlx`.

## Arquitectura y entrenamiento

La arquitectura es RetinaNet, un detector de objetos de una sola etapa con backbone de extraccion de caracteristicas, feature pyramid network y cabezas separadas de clasificacion y regresion de cajas, entrenado con Focal Loss para mitigar el desequilibrio extremo entre ejemplos positivos y negativos. En este caso la version original de MONAI adapta el detector a volumenes 3D de TAC de torax, de modo que las cajas predichas son candidatos a nodulo en el espacio volumetrico del estudio.

No se dispone de datos sobre el entrenamiento (numero de tokens o volumenes, composicion del dataset, regimen de aumento de datos, o si hubo ajuste fino adicional) porque este repositorio no entrena: solo reempaqueta el checkpoint `MONAI/lung_nodule_ct_detection` en formato MLX para su ejecucion en Apple Silicon. La innovacion tecnica aqui no esta en el modelo sino en el port a MLX con Metal, que habilita inferencia nativa en hardware de Apple. El README indica que las salidas son candidatos que requieren revision.

## Capacidades

- Deteccion de candidatos a nodulos pulmonares en TAC de torax 3D en NIfTI.
- Salida de cajas delimitadoras con puntuaciones de confianza (pipeline `object-detection`).
- Ejecucion nativa en Apple Silicon mediante MLX y Metal, sin CUDA.
- Integracion con el CLI de MedMLX y con un servidor MCP, segun el README.
- Uso como libreria Python (`from lung_nodule_mlx import run`).
- Idiomas: etiqueta `en`; no hay capacidades linguisticas ni de generacion de texto.
- No hay tool calling, no hay agentes, no hay modo multimodal texto-imagen ni audio: es un detector de vision puro.

## Casos de uso

- Prototipado de investigacion en Mac: investigadores que desarrollan pipelines de deteccion de nodulos pueden ejecutar el checkpoint sin GPU NVIDIA, gracias al port a MLX y al peso reducido (0,1 GB) del repositorio.
- Preprocesado de cohortes locales: generar candidatos preliminares sobre un conjunto de TAC almacenados en un equipo Apple antes de un analisis mas cuantitativo o de una revision por un radiologo.
- Integracion en herramientas de escritorio medicas: paquetes como `lung-nodule-mlx` permiten llamar a `run(image_path=..., output_dir=...)` desde una aplicacion local, lo que es practico cuando los datos no deben salir del entorno.
- Automatizacion de estudios con servidor MCP: el CLI de MedMLX y su MCP server permiten conectar el detector a un asistente que orqueste tareas sobre una carpeta de NIfTI.
- Docencia y formacion en imagen medica: sirve para ilustrar deteccion en 3D, Focal Loss y el flujo MONAI-to-MLX con un modelo pequeno y ejecutable en portatil.
- Evaluacion comparativa de despliegue: util para medir latencia y calidad del port MLX frente al bundle original de MONAI en CUDA como experiencia de migracion de modelos medicos.
- Generacion de etiquetas candidatas para anotacion: producir propuestas de caja que un anotador revise en lugar de dibujar desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio y la model card no incluyen metricas como sensibilidad a 1/FP, mAP o evaluaciones LUNA16 en el material proporcionado.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon (Metal). El README especifica Python 3.13 y spawn con Apple Silicon + Metal.
- VRAM: no disponible. Al ser un detector volumetrico 3D, el consumo de memoria depende del tamano del TAC de entrada y de la ventana de sliding window, no solo de los pesos (0,1 GB en el repo).
- GPU recomendadas: chips Apple M-series con Metal; no se documenta compatibilidad con CUDA.
- Cabe en GPU de consumo: si, en GPU integradas de Apple Silicon, segun el diseno del proyecto.
- Despliegue: paquete `lung-nodule-mlx` (Python), CLI `medmlx run`, servidor MCP de MedMLX. No se citan vLLM, llama.cpp, Ollama ni TGI (no aplica a un detector de vision).
- Latencia y throughput: no disponibles. La inferencia usa sliding window sobre volumenes 3D, por lo que el tiempo depende del estudio y de la ventana.

## Comparativa con modelos similares

No hay comparativa cuantitativa publicada en la informacion disponible. Como referencia cualitativa:

| Modelo | Tipo de tarea | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|
| MedMLX/retinanet-lung-nodule-mlx | Deteccion 3D de nodulos en TAC | MLX (Apple Silicon) | Apache-2.0 | Port de MONAI; sin validacion clinica |
| MONAI/lung_nodule_ct_detection | Deteccion 3D de nodulos en TAC | PyTorch / MONAI | Apache-2.0 (segun modelo base, no detallado en la card sim) | Modelo original; requiere CUDA o CPU |
| Otros detectores 3D (p. ej. nnDetection) | Deteccion 3D en imagen medica | no disponible | no disponible | No se aportan datos en esta busqueda |

## Limitaciones y advertencias

- No validado para uso clinico: la model card indica explicitamente "For research and education. Not validated for clinical use" y que las salidas son candidatos que requieren revision.
- Riesgo de falsos positivos y falsos negativos en un detector de una etapa; cualquier uso debe pasar por revision experta.
- Sesgos desconocidos: no se documenta composicion del dataset de entrenamiento ni poblacion objetivo, por lo que no se puede evaluar el sesgo.
- El idioma declarado es `en` y la tarea es de imagen; no hay capacidades linguisticas.
- Restriccion de plataforma: la ejecucion documentada es en Apple Silicon con MLX y Python 3.13; fuera de ese entorno el port no esta soportado.
- Uso comercial: licencia Apache-2.0 permisiva, pero la finalidad declarada es investigacion y educacion; un uso en producto clinico requeriria validacion regulatoria independiente.
- Requiere descargar pesos por revision fijada (`ea44bf53244fb23b90495e9cba63e8dc5d1a4387`); no usar revisiones no fijadas si se necesita reproducibilidad.
- El modelo no es un sistema de diagnostico: predice cajas, no informes ni clasificaciones histologicas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MedMLX/retinanet-lung-nodule-mlx
- Modelo base (MONAI): https://huggingface.co/MONAI/lung_nodule_ct_detection/tree/9d6622fda0e52be0a4155fed2e0afb9c17bcd80b
- Repositorio original MONAI model zoo: https://github.com/Project-MONAI/model-zoo
- Articulo de RetinaNet (arXiv:1708.02002): https://arxiv.org/abs/1708.02002
- Pagina del modelo en MedMLX: https://medmlx.org/models/lung-nodule-mlx/
- Guia de inicio de MedMLX: https://medmlx.org/get-started/
- Repositorio GitHub del proyecto: https://github.com/MedMLX/lung-nodule-mlx
- Repositorio del CLI y paquete: https://github.com/MedMLX/medmlx
- Documentacion de ejecucion: https://github.com/MedMLX/lung-nodule-mlx/blob/main/README.md#run
- Articulo de MedMLX (medRxiv): https://doi.org/10.64898/2026.10.28.26366762
- Notices / licencia: https://huggingface.co/MedMLX/retinanet-lung-nodule-mlx/blob/main/NOTICE
- Archivos del repositorio: https://huggingface.co/MedMLX/retinanet-lung-nodule-mlx/tree/main
