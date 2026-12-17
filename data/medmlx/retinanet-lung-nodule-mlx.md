# MedMLX/retinanet-lung-nodule-mlx

## Resumen

RetinaNet para deteccion de nodulos pulmonares en TC de torax en 3D es un checkpoint de deteccion de objetos que empaqueta el bundle `lung_nodule_ct_detection` de MONAI Consortium, construido sobre la arquitectura RetinaNet de Tsung-Yi Lin y coautores (arXiv:1708.02002). Este repositorio, publicado por MedMLX, no entrena un modelo nuevo: repaqueta los pesos originales de MONAI para su ejecucion nativa en MLX sobre Apple Silicon (Metal, Python 3.13).

El modelo resuelve un problema concreto de imagen medica: identificar candidatos a nodulo pulmonar en volumenes de TC de torax en formato NIfTI, devolviendo cajas delimitadoras y puntuaciones de confianza. Su relevancia actual radica en que permite ejecutar inferencia de imagen medica localmente en hardware de consumo de Apple, sin GPU dedicada ni servidores en la nube, lo que facilita prototipado, educacion e investigacion con datos clinicos sensibles.

El repositorio ocupa aproximadamente 0.1 GB, se distribuye bajo licencia Apache-2.0 y esta etiquetado como modelo de investigacion con idioma ingles. No es un modelo de lenguaje: no genera texto ni razona, sino que produce detecciones sobre volumenes de imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RetinaNet (detector de objetos denso con Focal Loss) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiqueta del repositorio) |
| Licencia | Apache-2.0 |
| Formato de pesos | pesos nativos MLX (revision fijada `ea44bf53244fb23b90495e9cba63e8dc5d1a4387`) |
| Entrada | TC de torax 3D en NIfTI |
| Salida | cajas candidatas y puntuaciones |
| Tamano del repositorio | ~0.1 GB |
| Libreria | mlx |
| Pipeline | object-detection |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura RetinaNet descrita en "Focal Loss for Dense Object Detection" (Lin et al., 2017). RetinaNet combina una red troncal de extraccion de caracteristicas con una feature pyramid network y dos subredes en cascada (clasificacion y regresion de cajas), entrenadas con la funcion de perdida Focal Loss para mitigar el fuerte desequilibrio entre ejemplos positivos y negativos propios de la deteccion densa.

Los pesos y el entrenamiento original pertenecen a MONAI Consortium, dentro de su bundle `lung_nodule_ct_detection` del model-zoo. MedMLX no aporta datos de entrenamiento nuevos ni detalla el numero de tokens, la composicion del dataset ni si hubo etapas de ajuste fino adicionales: simplemente repaqueta el bundle liberado para ejecutarlo en MLX. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal, al no tratarse de un modelo generativo.

## Capacidades

- Deteccion de nodulos pulmonares candidatos en TC de torax 3D en formato NIfTI.
- Salida de cajas delimitadoras con puntuaciones de confianza para revision posterior.
- Ejecucion nativa en Apple Silicon mediante MLX y Metal.
- Integracion con la CLI de MedMLX y su servidor MCP (`medmlx run lung-nodule`).
- Uso como libreria Python (`lung_nodule_mlx.run`) para pipelines propios.
- Descarga automatica de pesos desde el repositorio en la primera ejecucion, con revision fijada.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Prototipado de pipelines de deteccion en investigacion: el modelo permite procesar volumenes NIfTI de TC de torax y obtener cajas candidatas para analisis posterior, sin depender de infraestructura en la nube.
- Educacion y formacion en imagen medica: estudiantes pueden ejecutar el detector en un Mac con Apple Silicon para entender el flujo completo de deteccion 3D sobre datos publicos.
- Revision asistida de estudios en entornos de investigacion: las detecciones se presentan como candidatos que requieren revision, utiles para validar metodologias antes de un uso clinico formal.
- Integracion en pipelines MCP: mediante el servidor MCP de MedMLX, el modelo puede invocarse desde agentes o herramientas locales que orquesten tareas de analisis de imagen.
- Benchmarking de rendimiento en hardware de consumo: sirve para medir latencia y throughput de inferencia medica en chips Apple frente a alternativas basadas en CUDA.
- Desarrollo de herramientas de anotacion: las cajas y puntuaciones pueden precargarse en interfaces de etiquetado para acelerar la revision manual de nodulos.
- Evaluacion comparativa de arquitecturas: al ser un repaquete fiel de MONAI, permite contrastar resultados con la implementacion original en PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo esta pensado para memoria unificada de Apple Silicon, no para VRAM dedicada.
- GPU recomendadas: chips Apple Silicon con soporte Metal (M-series); no se especifican modelos concretos.
- Cabe en consumer GPU: si, en equipos Apple Silicon de consumo; no se documenta compatibilidad con GPU NVIDIA o AMD.
- Opciones de despliegue: MLX nativo, CLI de MedMLX, servidor MCP de MedMLX y libreria Python `lung-nodule-mlx>=0.4.0`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Entorno: Python 3.13, Metal, tamano de pesos ~0.1 GB.

## Comparativa con modelos similares

| Modelo | Arquitectura | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| MedMLX/retinanet-lung-nodule-mlx | RetinaNet (MLX) | TC 3D NIfTI | Apache-2.0 | Hugging Face, MLX |
| MONAI/lung_nodule_ct_detection | RetinaNet (PyTorch) | TC 3D NIfTI | Apache-2.0 | Hugging Face, MONAI model-zoo |
| Otros detectores de nodulos pulmonares | no disponible | no disponible | no disponible | no disponible |

La alternativa directa es el bundle original de MONAI, del que este repositorio deriva: mismos pesos y arquitectura, pero orientado a PyTorch y no a MLX. No se dispone de datos para comparar rendimiento numerico con otros detectores.

## Limitaciones y advertencias

- No validado para uso clinico: el propio autor indica que es para investigacion y educacion, y que las salidas son candidatos que requieren revision.
- Riesgo de falsos positivos y falsos negativos inherente a la deteccion densa; no se publican metricas de sensibilidad o especificidad en la informacion disponible.
- Sesgos desconocidos: no se documenta la composicion del dataset de entrenamiento original ni su representatividad poblacional.
- Limitacion de plataforma: requiere Apple Silicon con Metal y Python 3.13; no hay soporte documentado para otros aceleradores.
- Licencia Apache-2.0 permite uso comercial, pero la advertencia de no validacion clinica debe respetarse en cualquier despliegue en produccion sanitaria.
- El repositorio es un repaquete, no un modelo nuevo: los meritos y posibles defectos de los pesos corresponden a MONAI Consortium.
- No es un modelo de lenguaje: no admite prompts en lenguaje natural ni razonamiento textual.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/retinanet-lung-nodule-mlx
- Pagina del modelo: https://medmlx.org/models/lung-nodule-mlx/
- GitHub del proyecto: https://github.com/MedMLX/lung-nodule-mlx
- CLI y MCP de MedMLX: https://github.com/MedMLX/medmlx
- Repositorio original MONAI model-zoo: https://github.com/Project-MONAI/model-zoo
- Pesos originales: https://huggingface.co/MONAI/lung_nodule_ct_detection/tree/9d6622fda0e52be0a4155fed2e0afb9c17bcd80b
- Paper RetinaNet: https://arxiv.org/abs/1708.02002
- Paper MedMLX: https://doi.org/10.64898/2026.10.28.26366762
- Licencia: https://huggingface.co/MedMLX/retinanet-lung-nodule-mlx/blob/main/LICENSE
- Avisos legales: https://huggingface.co/MedMLX/retinanet-lung-nodule-mlx/blob/main/NOTICE
