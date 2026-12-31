# MedMLX/nnunet-pancreas-mlx

## Resumen

nnunet-pancreas-mlx es un checkpoint de segmentación de imagen médica que segmenta el páncreas y el cáncer pancreático en tomografías computarizadas (CT) 3D. Lo publica MedMLX, un proyecto independiente que repaqueta pesos de terceros para ejecutarlos en Apple Silicon mediante MLX, el framework de cómputo de Apple. El modelo original es el checkpoint PancCTMultiTalentV2 ResEncUNet-L, obra de Omer Durugol, Maximilian Rokuss y coautores en el ecosistema nnU-Net (MIC-DKFZ).

El modelo resuelve una tarea concreta y de alto impacto clínico: la delineación automática de una glándula de forma y tamaño muy variables, así como de posibles tumores, sobre volúmenes CT. Su relevancia práctica radica en que permite ejecutar inferencia de imagen médica 3D en local sobre hardware Apple Silicon (Metal), sin depender de GPUs NVIDIA ni de servicios en la nube, lo que facilita la investigación reproducible y el prototipado con datos sensibles.

La arquitectura es una U-Net residual con encoder mejorado (ResEncUNet-L) propia de nnU-Net, derivada de un preentrenamiento multi-dataset (MultiTalent) y afinada siguiendo la estrategia PANTHER. El repositorio pesa 0,4 GB y se distribuye en formato safetensors de MLX; el README no especifica el número de parámetros ni la ventana de contexto, ya que se trata de un modelo de segmentación y no de un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net residual con encoder mejorado (ResEncUNet-L), pipeline nnU-Net de segmentación 3D |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de segmentación de imagen, no de lenguaje) |
| Tipos de cuantizacion | no disponible; pesos en safetensors para MLX |
| Idiomas soportados | en (según la model card) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (MLX), convertidos sin reentrenamiento desde el checkpoint PancCTMultiTalentV2 |

## Arquitectura y entrenamiento

El modelo es un ResEncUNet-L, la variante de U-Net con conexiones residuales y encoder mejorado que utiliza nnU-Net dentro de su marco de configuración automática. La segmentación se aplica sobre volúmenes CT 3D, con una salida que distingue páncreas y cáncer pancreático. El entrenamiento no lo ha realizado MedMLX: el checkpoint upstream PancCTMultiTalentV2 proviene del trabajo del equipo de nnU-Net y del método PANTHER, que combina una estrategia de ajuste fino en varias etapas y ensembling de folds.

El origen del entrenamiento incluye el enfoque MultiTalent (preentrenamiento sobre múltiples datasets de segmentación médica, arXiv:2303.14444) y el procedimiento PANTHER para segmentación de tumores pancreáticos en RMN diagnóstica y terapéutica (arXiv:2508.21775). El número de tokens o volúmenes de entrenamiento no está disponible en la información proporcionada. La conversión realizada por MedMLX consistió en transformar el checkpoint publicado en Zenodo (registro 17212158) a safetensors de MLX y adaptar los metadatos de folds y trainer, sin reentrenamiento. El README advierte de que los ensamblados upstream incluyen PANORAMA, cuyos datos tienen licencia CC-BY-NC-4.0, y de que el dataset.json original incluye un campo de licencia CC-BY-SA-4.0, por lo que las implicaciones para el uso posterior no están resueltas de forma independiente.

## Capacidades

- Segmentación 3D de páncreas en volúmenes CT en formato NIfTI.
- Segmentación de cáncer pancreático como etiqueta adicional.
- Inferencia local en Apple Silicon mediante MLX y Metal (requiere Python 3.13).
- Integración mediante CLI (`medmlx run nnunet-pancreas ...`) y servidor MCP.
- Uso programático mediante el paquete `nnunet-mlx` y la función `run()` del módulo `nnunet_mlx.named_models.pancreas`.
- Descarga de pesos bajo demanda desde Hugging Face con revisión fijada.
- No ofrece generación de texto, tool calling, agentes ni capacidades multilingües: es exclusivamente un modelo de segmentación de imagen.

## Casos de uso

- Prototipado de delineación pancreática en investigación clínica: el modelo toma un CT en NIfTI y devuelve una máscara de páncreas, lo que sirve para generar anotaciones preliminares que un radiólogo revise después.
- Segmentación de tumores pancreáticos en estudios retrospectivos: la salida incluye la etiqueta de cáncer, útil para medir volúmenes tumorales o extraer regiones de interés para análisis posteriores.
- Ejecución local de imagen médica sensible: al correr sobre Apple Silicon con MLX, permite procesar datos en la misma máquina sin enviar CTs a servicios en la nube, lo que ayuda con requisitos de privacidad en entornos de investigación.
- Integración en pipelines automatizados de preprocesado: el paquete `nnunet-mlx` y la función `run()` permiten encadenar la segmentación con otras etapas de análisis radiómico o de segmentación de órganos.
- Uso como herramienta auxiliar en formación y educación: la CLI y el servidor MCP facilitan demostraciones reproducibles de segmentación 3D para docencia en imagen médica.
- Validación de portabilidad de modelos nnU-Net: sirve para comparar resultados entre la implementación original y la conversión a MLX, verificando que el repaqueteado no altera las máscaras generadas.
- Investigación en detección asistida: como entrada de modelos posteriores que clasifiquen o gradúen cáncer pancreático a partir de la máscara y del volumen segmentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon con Metal (el README indica Apple Silicon · Metal).
- Tamaño del repositorio: 0,4 GB de pesos en safetensors; el checkpoint es de tipo ResEncUNet-L, por lo que la VRAM/unified memory necesaria para inferencia 3D es mayor que el tamaño de los pesos, aunque no se publican cifras concretas.
- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible para el formato MLX; el modelo no se distribuye para CUDA.
- Compatibilidad con GPU de consumo: no confirmada; el soporte se centra en Apple Silicon.
- Opciones de despliegue: CLI de MedMLX, servidor MCP y el paquete `nnunet-mlx>=0.13.1` en Python 3.13; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tarea | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|
| nnunet-pancreas-mlx (este) | Segmentación 3D de páncreas y cáncer en CT | safetensors MLX, Apple Silicon | cc-by-4.0 (con caveats de datasets upstream) | Conversión sin reentrenamiento del checkpoint PancCTMultiTalentV2 |
| Checkpoint original PancCTMultiTalentV2 (nnU-Net / Zenodo 17212158) | Segmentación de páncreas y cáncer | Pesos PyTorch nnU-Net, GPU NVIDIA | cc-by-4.0 según archivo Zenodo | Referencia upstream; misma arquitectura y entrenamiento |
| ResEncUNet-L genérico de nnU-Net | Segmentación médica 3D configurable | Pesos PyTorch nnU-Net | según el entrenamiento de cada caso | Familia arquitectónica base; no específico de páncreas |

No se dispone de datos comparativos de métricas (Dice, etc.) en la información proporcionada.

## Limitaciones y advertencias

- No está validado para uso clínico: el README indica explícitamente "For research and education. Not validated for clinical use."
- Riesgo de alucinación en el sentido de segmentaciones erróneas: como cualquier modelo de segmentación, puede producir máscaras incorrectas o incompletas, especialmente con tumores pequeños o casos fuera de distribución; se requiere revisión humana.
- Idiomas: etiquetado como `en`; no hay interfaz multilingüe ni generación de texto.
- Licencia y datos upstream: aunque el archivo Zenodo se etiqueta CC-BY-4.0, el entrenamiento usó datasets con licencias CC-BY-NC-4.0 (PANORAMA) y el dataset.json original tiene una licencia CC-BY-SA-4.0; las implicaciones para uso comercial y redistribución no están resueltas independientemente.
- Obligación de atribución: al redistribuir hay que citar a Omer Durugol y Maximilian Rokuss (Zenodo) e indicar los cambios realizados por MedMLX.
- Restricción de plataforma: el formato MLX limita el despliegue a Apple Silicon; no es directamente ejecutable en GPUs NVIDIA sin reconversión al checkpoint original.
- Requisitos de versión: Python 3.13 y `nnunet-mlx>=0.13.1` para el paquete independiente.
- Los pesos se descargan bajo demanda con una revisión fijada; conviene fijar esa revisión en entornos de producción para garantizar reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MedMLX/nnunet-pancreas-mlx
- Página del modelo en MedMLX: https://medmlx.org/models/nnunet-mlx/
- Guía de inicio de MedMLX: https://medmlx.org/get-started/
- Repositorio nnunet-mlx en GitHub: https://github.com/MedMLX/nnunet-mlx
- Repositorio MedMLX (CLI y MCP): https://github.com/MedMLX/medmlx
- Documentación de uso: https://github.com/MedMLX/nnunet-mlx/blob/main/README.md#run
- Archivos del repositorio: https://huggingface.co/MedMLX/nnunet-pancreas-mlx/tree/main
- Paper de MedMLX (medRxiv): https://doi.org/10.64898/2026.10.28.26366762
- Paper PANTHER (arXiv:2508.21775): https://arxiv.org/abs/2508.21775
- Paper MultiTalent (arXiv:2303.14444): https://arxiv.org/abs/2303.14444
- Repositorio original nnU-Net (MIC-DKFZ): https://github.com/MIC-DKFZ/nnUNet
- Pesos originales en Zenodo (registro 17212158): https://zenodo.org/records/17212158
- DOI del release en Zenodo: https://doi.org/10.5281/zenodo.17212158
- Licencia en el repositorio: https://huggingface.co/MedMLX/nnunet-pancreas-mlx/blob/main/LICENSE
- Aviso de fuentes: https://huggingface.co/MedMLX/nnunet-pancreas-mlx/blob/main/NOTICE
