# MedMLX/flexible-unet-effnetb2-mlx

## Resumen

FlexibleUNet (EfficientNet-B2) en formato MLX es un checkpoint de segmentacion de imagen para imagenes endoscopicas RGB, empaquetado por MedMLX a partir del bundle `endoscopic_tool_segmentation` del MONAI Consortium. El modelo combina el decodificador U-Net de Ronneberger et al. (2015) con un codificador EfficientNet-B2 de Tan y Le (2019), y su tarea concreta es generar una mascara de segmentacion a resolucion completa que delimita los instrumentos quirurgicos presentes en el campo de vision de un endoscopio.

La relevancia de esta ficha radica en que el modelo no es una creacion nueva de MedMLX, sino una reempaquetado de pesos ya publicados por MONAI, convertidos para ejecutarse de forma nativa sobre Apple Silicon mediante el framework MLX y Metal. Esto permite inferencia local en equipos Mac sin depender de CUDA ni de servicios en la nube, algo especialmente util en entornos de investigacion clinica donde los datos de imagen no pueden salir del dispositivo.

El modelo se distribuye bajo licencia Apache-2.0, esta etiquetado para investigacion y educacion, y el propio autor advierte explicitamente de que no ha sido validado para uso clinico. El repositorio ocupa 0.0 GB segun los metadatos de Hugging Face y acumula 97 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FlexibleUNet (decodificador U-Net + codificador EfficientNet-B2) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (repositorio MLX, pesos nativos MLX) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura FlexibleUNet de MONAI, que empareja un codificador EfficientNet-B2 con un decodificador U-Net. El codificador EfficientNet-B2 extrae caracteristicas multiescala mediante bloques convolucionales con compound scaling; el decodificador U-Net reconstruye la resolucion espacial mediante conexiones de salto (skip connections) hasta producir una mascara de segmentacion del mismo tamano que la imagen de entrada. La entrada es un fotograma RGB de endoscopia y la salida es una mascara binaria de resolucion completa que marca la presencia de instrumentos quirurgicos.

No se dispone de informacion sobre el numero de tokens, la composicion del dataset de entrenamiento, ni sobre si se aplicaron tecnicas de ajuste fino como RLHF o DPO, que por otra parte no son habituales en modelos de segmentacion. Los pesos proceden del bundle `endoscopic_tool_segmentation` publicado por MONAI; MedMLX no ha reentrenado el modelo, solo ha convertido y reempaquetado los pesos para MLX. Las innovaciones tecnicas atribuibles a este repositorio se limitan a la conversion nativa a MLX y a la integracion con el CLI y el servidor MCP de MedMLX.

## Capacidades

- Segmentacion de imagen: genera mascaras de resolucion completa para instrumentos quirurgicos en fotogramas RGB de endoscopia.
- Procesamiento de imagen medica: orientado a video endoscopico y a la delimitacion de herramientas durante procedimientos.
- Inferencia local en Apple Silicon: ejecucion nativa mediante MLX y Metal, sin necesidad de GPU NVIDIA.
- Integracion con CLI y servidor MCP de MedMLX para flujos de trabajo automatizados.
- Soporte de carga de pesos desde revision fijada (pinned revision) para reproducibilidad.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes, al no ser un modelo de lenguaje.
- Capacidades multilingues: no aplica; el modelo procesa imagenes y la etiqueta de idioma es `en`.

## Casos de uso

- Investigacion en segmentacion endoscopica: el modelo permite reproducir y comparar resultados del bundle de MONAI sobre Apple Silicon sin necesidad de infraestructura CUDA, lo que facilita la experimentacion en laboratorios con equipos Mac.
- Prototipado de asistencia quirurgica: en un entorno de investigacion, la mascara generada puede superponerse al video endoscopico para estudiar la visibilidad y la posicion de los instrumentos durante procedimientos simulados.
- Analisis retrospectivo de video endoscopico: el modelo puede procesar fotogramas de archivos de video para cuantificar el tiempo de presencia de instrumentos en el campo de vision, util en estudios de eficiencia quirurgica.
- Validacion de pipelines de imagen medica: al ser un modelo pequeno y ejecutable localmente, sirve como referencia para validar conversiones a MLX y comparar la fidelidad numerica frente a la implementacion original en PyTorch.
- Educacion y formacion: permite a estudiantes de ingenieria biomedica ejecutar un modelo de segmentacion real en su propio portatil y observar el comportamiento de una arquitectura U-Net con codificador EfficientNet.
- Integracion en herramientas de anotacion: el modelo puede preanotar mascaras de instrumentos en conjuntos de datos endoscopicos, reduciendo el trabajo manual de etiquetado antes de una revision humana.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse en local, evita el envio de imagenes clinicas a servicios externos, lo que encaja con requisitos de confidencialidad en investigacion hospitalaria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al tratarse de un modelo de vision de tamano moderado (EfficientNet-B2 + U-Net), se espera un consumo de memoria reducido, pero no se aportan cifras.
- GPU recomendadas: el modelo esta disenado para Apple Silicon con Metal; no se indican GPU NVIDIA recomendadas.
- Compatibilidad con GPU de consumo: si, en equipos Apple Silicon (Mac con chip M1, M2, M3 o posteriores), segun la documentacion del repositorio.
- Opciones de despliegue: CLI de MedMLX (`medmlx run flexible-unet ...`), paquete standalone `flexible-unet-mlx>=0.4.2`, y servidor MCP de MedMLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.
- Requisitos de software: Python 3.13, `uv` para instalacion, y descarga de pesos desde Hugging Face en el primer uso (revision fijada `a0291cba83c0fec747beb5962731243aad921679`).

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedMLX/flexible-unet-effnetb2-mlx | FlexibleUNet (U-Net + EfficientNet-B2) en MLX | no disponible | no aplica (vision) | apache-2.0 | Hugging Face, MLX |
| MONAI/endoscopic_tool_segmentation | FlexibleUNet (U-Net + EfficientNet-B2) en PyTorch | no disponible | no aplica (vision) | no disponible en la informacion | Hugging Face, MONAI |
| Otros modelos de segmentacion endoscopica | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa mas directa es con el bundle original de MONAI, del que este repositorio es una conversion. La diferencia principal es el runtime: MLX/Metal en Apple Silicon frente a PyTorch/CUDA. No se dispone de datos de rendimiento comparativo entre ambas implementaciones.

## Limitaciones y advertencias

- No validado para uso clinico: el autor indica explicitamente que el modelo es para investigacion y educacion, y que no ha sido validado para uso clinico. No debe emplearse en decisiones diagnosticas o terapeuticas.
- Riesgo de alucinacion en segmentacion: como todo modelo de segmentacion, puede producir mascaras incorrectas en condiciones de iluminacion adversa, oclusion, sangrado, humo quirurgico o instrumentos poco representados en el entrenamiento.
- Sesgos del dataset: no se dispone de informacion sobre la composicion del dataset de entrenamiento, por lo que se desconocen sesgos potenciales respecto a tipos de endoscopio, procedimientos o poblaciones.
- Limitaciones de idioma: la etiqueta de idioma es `en`, aunque al ser un modelo de vision el idioma no afecta directamente a la inferencia; las anotaciones y documentacion estan en ingles.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion, pero la advertencia de "no validado para uso clinico" limita su aplicacion en productos sanitarios regulados.
- Dependencia de Apple Silicon: el modelo esta empaquetado para MLX y Metal, por lo que no se ejecuta de forma nativa en GPU NVIDIA ni en CPU sin adaptacion.
- Repositorio de 0.0 GB: el tamano reportado sugiere que los pesos pueden descargarse bajo demanda o que el repositorio no incluye todos los artefactos en el momento de la consulta; conviene verificar la integridad de los pesos antes de usarlos en produccion.
- Inferencia desactivada en la model card (`inference: false`): no se ofrece una API de inferencia gestionada en Hugging Face para este repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MedMLX/flexible-unet-effnetb2-mlx
- Archivos del repositorio: https://huggingface.co/MedMLX/flexible-unet-effnetb2-mlx/tree/main
- Modelo base (MONAI): https://huggingface.co/MONAI/endoscopic_tool_segmentation/tree/f0416a27d59516d9c1b6bec5181c9c33002c84fa
- Pagina del modelo en MedMLX: https://medmlx.org/models/flexible-unet-mlx/
- GitHub de MedMLX FlexibleUNet: https://github.com/MedMLX/flexible-unet-mlx
- GitHub del CLI MedMLX: https://github.com/MedMLX/medmlx
- Repositorio original MONAI model-zoo: https://github.com/Project-MONAI/model-zoo
- Paper U-Net: https://arxiv.org/abs/1505.04597
- Paper EfficientNet: https://arxiv.org/abs/1905.11946
- Paper MedMLX: https://doi.org/10.64898/2026.10.28.26366762
- Paper MedMLX en medRxiv: https://www.medrxiv.org/content/10.64898/2026.10.28.26366762v1
- Licencia: https://huggingface.co/MedMLX/flexible-unet-effnetb2-mlx/blob/main/LICENSE
- Notices: https://huggingface.co/MedMLX/flexible-unet-effnetb2-mlx/blob/main/NOTICE
