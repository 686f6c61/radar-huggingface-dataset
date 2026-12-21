# MedMLX/radimagenet-mlx

## Resumen

MedMLX/radimagenet-mlx es un repositorio de conversion de los cuatro codificadores de imagen preentrenados de RadImageNet a formato nativo MLX para Apple Silicon. RadImageNet es un trabajo original de Xueyan Mei y colaboradores del BioMedical Engineering and Imaging Institute (Icahn School of Medicine at Mount Sinai), publicado en Radiology: Artificial Intelligence en 2022, y esta disenado para extraccion de caracteristicas en imagenes radiologicas. El repositorio no entrena modelos nuevos: repaqueta los pesos Keras originales en safetensors float32 con configuracion de grafo declarativa, eliminando las cabezas de clasificacion para exponer caracteristicas espaciales y pooled.

La relevancia actual reside en que permite ejecutar extraccion de caracteristicas de imagenes medicas en hardware Apple Silicon sin depender de TensorFlow ni de GPU dedicadas, facilitando prototipado e investigacion en equipos locales. Incluye cuatro arquitecturas: ResNet50, DenseNet121, InceptionV3 e InceptionResNetV2. El tamano total del repositorio es de 0,4 GB y la licencia es MIT, heredada del proyecto upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (ResNet50, DenseNet121, InceptionV3, InceptionResNetV2) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | float32 (pesos en safetensors); no se documentan otras cuantizaciones |
| Idiomas soportados | no aplica (extraccion de caracteristicas de imagen) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX nativo) |
| Entrada | imagenes 224 x 224 (validado con entradas sinteticas 224 x 224) |
| Salidas | caracteristicas espaciales y pooled (sin cabezas de clasificacion) |
| Libreria | mlx |
| Pipeline | image-feature-extraction |

## Arquitectura y entrenamiento

El repositorio contiene cuatro codificadores convolucionales preentrenados en RadImageNet, un dataset radiologico abierto disenado para transfer learning. Las arquitecturas son ResNet50, DenseNet121, InceptionV3 e InceptionResNetV2, todas sin cabezas de clasificacion (sufijo `_notop`), de modo que la salida son mapas de caracteristicas espaciales y vectores pooled listos para tareas downstream. Los pesos se almacenan en float32 en formato safetensors con configuracion de grafo declarativa para MLX.

El entrenamiento original de RadImageNet fue realizado por el equipo de BMEII-AI en Mount Sinai y documentado en la publicacion de Radiology: Artificial Intelligence (2022). Este repositorio no aporta entrenamiento nuevo ni datos de entrenamiento adicionales: solo convierte los pesos Keras/HDF5 liberados por el proyecto oficial a MLX. La validacion reportada compara las salidas espaciales y pooled de los cuatro modelos convertidos frente a los modelos Keras originales sobre entradas sinteticas de 224 x 224, con tolerancias numericas registradas y salidas identicas respecto a la carga HDF5 en MLX.

## Capacidades

- Extraccion de caracteristicas de imagenes radiologicas (CT, RM, etc.) mediante CNN preentrenadas en dominio medico.
- Generacion de caracteristicas espaciales (mapas de activacion) y vectores pooled para tareas downstream como clasificacion, segmentacion o recuperacion.
- Ejecucion nativa en Apple Silicon mediante MLX, sin TensorFlow ni CUDA.
- Cuatro backbones intercambiables seleccionables por ID de modelo (`radimagenet-resnet50`, `radimagenet-densenet121`, `radimagenet-inceptionv3`, `radimagenet-inceptionresnetv2`).
- Integracion con CLI y servidor MCP de MedMLX (`medmlx run ...`) y con el paquete standalone `radimagenet-mlx`.
- No dispone de generacion de texto, razonamiento, codigo, tool calling ni capacidades multilingues.

## Casos de uso

- Prototipado de clasificacion de patologias en imagenes medicas: usar los vectores pooled como entrada a un clasificador ligero entrenado con datos propios, aprovechando que el backbone ya esta preentrenado en dominio radiologico.
- Recuperacion de imagenes similares (image retrieval): indexar caracteristicas pooled de estudios y buscar casos parecidos por similitud coseno en un corpus local.
- Segmentacion asistida: emplear los mapas de caracteristicas espaciales como entrada a cabezas de segmentacion (U-Net, decoders ligeros) en pipelines de investigacion.
- Analisis exploratorio en portatiles Mac: ejecutar extraccion de caracteristicas en un MacBook con Apple Silicon sin GPU dedicada, para experimentos de investigacion o docencia.
- Integracion en pipelines MCP: exponer la extraccion de caracteristicas como herramienta dentro de un servidor MCP de MedMLX para flujos automatizados de analisis de imagen.
- Validacion de modelos downstream: comparar el rendimiento de los cuatro backbones (ResNet50, DenseNet121, InceptionV3, InceptionResNetV2) sobre el mismo dataset para elegir el mejor compromiso precision/coste.
- Educacion y reproduccion de resultados: reproducir los experimentos de transfer learning del paper original de RadImageNet en un entorno local con MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion reportada es numerica frente a los modelos Keras originales sobre entradas sinteticas de 224 x 224, sin metricas de precision clinica ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM/ memoria unificada: el repositorio completo ocupa 0,4 GB; cada backbone individual es aun menor, por lo que cabe holgadamente en cualquier Mac con Apple Silicon (8 GB o mas de memoria unificada).
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No requiere GPU NVIDIA.
- Cabe en consumer GPU: si, en cualquier Mac con chip de la serie M; no esta pensado para GPU NVIDIA (formato MLX).
- Opciones de despliegue: libreria MLX, paquete `radimagenet-mlx`, CLI `medmlx` y servidor MCP de MedMLX. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedMLX/radimagenet-mlx | CNN de vision medica (4 backbones) | no disponible | imagen 224 x 224 | MIT | Hugging Face, MLX |
| RadImageNet original (BMEII-AI) | CNN de vision medica (Keras) | no disponible | imagen 224 x 224 | MIT | GitHub + archivo de modelos |
| Modelos ImageNet genericos (ResNet50, etc.) | CNN de vision general | no disponible | imagen 224 x 224 | variable | Amplia |

La diferencia principal frente a los backbones genericos de ImageNet es el dominio de preentrenamiento (radiologia frente a fotografia natural), lo que suele mejorar el transfer learning en tareas medicas. Frente al proyecto original de RadImageNet, este repositorio solo cambia el formato (MLX safetensors) y elimina las cabezas de clasificacion.

## Limitaciones y advertencias

- Los propios autores advierten que las comprobaciones de validacion no establecen precision clinica ni aptitud para uso clinico; el modelo esta destinado a investigacion y educacion.
- No se han publicado benchmarks de precision en la informacion disponible, por lo que no hay evidencia cuantitativa de rendimiento downstream en este repositorio.
- Los pesos son float32; no se documentan versiones cuantizadas (int8, fp16, etc.), lo que limita optimizaciones de memoria y latencia.
- Depende del ecosistema MLX y de Apple Silicon; no es portable directamente a CUDA ni a entornos x86 sin conversion.
- Al redistribuir los pesos debe conservarse la licencia MIT y el aviso de copyright de BMEII-AI incluido en `SOURCE_LICENSE`.
- El repositorio no incluye cabezas de clasificacion ni etiquetas; cualquier tarea supervisada requiere entrenar cabezas propias.
- No hay informacion sobre sesgos del dataset RadImageNet ni sobre su composicion demografica en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/radimagenet-mlx
- Pagina del modelo en MedMLX: https://medmlx.org/models/radimagenet-mlx/
- Guia de inicio de MedMLX: https://medmlx.org/get-started/
- GitHub del repositorio MLX: https://github.com/MedMLX/radimagenet-mlx
- GitHub de MedMLX: https://github.com/MedMLX/medmlx
- Repositorio original RadImageNet: https://github.com/BMEII-AI/RadImageNet
- Archivo de pesos originales: https://drive.google.com/file/d/1UgYviv2K6QPM1SCexqqab5-yTgwoAFEc/view
- Paper RadImageNet (Radiology: Artificial Intelligence, 2022): https://doi.org/10.1148/ryai.210315
- Paper MedMLX (medRxiv, 2026): https://www.medrxiv.org/content/10.64898/2026.10.28.26366762v1
- Archivos del repositorio: https://huggingface.co/MedMLX/radimagenet-mlx/tree/main
