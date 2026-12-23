# MedMLX/unigradicon-mlx

## Resumen

uniGradICON es un modelo fundacional para registro deformable de imagenes medicas 3D (TC y RM), desarrollado originalmente por Lin Tian, Basar Demir, Hastings Greer, Marc Niethammer y colaboradores en la University of North Carolina at Chapel Hill. Resuelve el problema de alinear dos volumenes 3D —de la misma modalidad o de modalidades distintas (TC a RM)— estimando un campo de desplazamiento denso y deformable. La variante multiGradICON extiende el modelo al registro multimodal.

Este repositorio, MedMLX/unigradicon-mlx, no es el modelo original: es una conversion de los checkpoints liberados por el equipo de UNC a SafeTensors para su ejecucion nativa con MLX sobre Apple Silicon (Metal). El paquete asociado expone una API en Python (`run_unigradicon`, `run_multigradicon`) y se integra con la CLI y el servidor MCP de MedMLX. El repositorio ocupa 0,6 GB y se distribuye bajo licencia Apache-2.0.

Su relevancia actual radica en que permite ejecutar registro deformable 3D de imagenes medicas de forma local en hardware Apple, sin GPU dedicada, lo que facilita prototipado e investigacion en imagen medica. No obstante, el propio autor advierte que no esta validado para uso clinico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de registro deformable 3D (modelo fundacional uniGradICON/multiGradICON; detalles internos de capas no disponibles en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no aplica (modelo de vision 3D, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiqueta de idioma del repositorio; el modelo procesa imagenes, no texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | SafeTensors (convertidos para MLX) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna (numero de capas, tipo de red, mecanismo de estimacion del campo de desplazamiento) ni los datos de entrenamiento (numero de volumenes, composicion del dataset, uso de RLHF/DPO, que no aplica a este tipo de modelo). Se sabe que uniGradICON es un modelo fundacional para registro de imagenes medicas y que multiGradICON extiende la propuesta al registro multimodal (TC a RM). Las referencias tecnicas son los articulos arXiv:2403.05780 (uniGradICON, MICCAI 2024) y arXiv:2408.00221 (multiGradICON).

La innovacion destacable de esta distribucion concreta es la conversion de los checkpoints originales a SafeTensors para ejecucion nativa con MLX en Apple Silicon. La salida es un campo de desplazamiento en formato ITK vector image, en milimetros y sistema LPS sobre la rejilla de la imagen fija, legible por SimpleITK y ANTs como `DisplacementFieldTransform`. La optimizacion por instancia del modelo original no se ejecuta: los resultados equivalen a `unigradicon-register --io_iterations None`.

## Capacidades

- Registro deformable de volumenes 3D de TC y RM dentro de una misma modalidad.
- Registro multimodal TC a RM mediante la variante multiGradICON (`run_multigradicon`).
- Entrada: imagen en movimiento (moving) e imagen fija (fixed) en formato NIfTI (`.nii.gz`), mas etiquetas opcionales de la imagen en movimiento.
- Salida: imagen registrada, campo de desplazamiento y etiquetas registradas.
- Ejecucion nativa en Apple Silicon con MLX y Metal, en Python 3.13.
- Integracion con la CLI de MedMLX y con un servidor MCP.
- API programatica en Python (`run_unigradicon`, `run_multigradicon`).
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso en el sentido de un LLM.

## Casos de uso

- Investigacion en imagen medica: alinear volumenes de TC o RM de distintos pacientes para estudios de morfometria o atlas, usando la API de Python con rutas NIfTI y obteniendo el campo de desplazamiento en milimetros.
- Registro multimodal TC-RM en prototipos de investigacion: emplear `run_multigradicon` para alinear un TC con una RM del mismo sujeto o de sujetos distintos, aprovechando que el modelo esta disenado para el cambio de modalidad.
- Propagacion de etiquetas o segmentaciones: pasar etiquetas de la imagen en movimiento y obtener las etiquetas registradas sobre la imagen fija, util para construir atlas o comparar segmentaciones entre casos.
- Integracion en pipelines de investigacion con SimpleITK o ANTs: el campo de desplazamiento se exporta como `DisplacementFieldTransform` en LPS milimetros, por lo que puede encadenarse con herramientas de registro clasicas.
- Prototipado local en portatiles Apple Silicon: ejecutar el registro sin GPU dedicada gracias a la implementacion MLX/Metal, adecuado para pruebas de concepto y docencia.
- Automatizacion via MCP: exponer el registro como herramienta en un flujo asistido por agentes usando el servidor MCP de MedMLX, por ejemplo para preprocesar lotes de estudios en un entorno de investigacion.
- Evaluacion comparativa de metodos de registro: usar la salida del modelo como linea base frente a metodos clasicos (ANTs, SimpleITK) en experimentos reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de metricas (Dice, TRE, etc.) para esta conversion MLX; los articulos originales (arXiv:2403.05780 y arXiv:2408.00221) contienen las evaluaciones del modelo de referencia, pero sus cifras no se reproducen aqui.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon con Metal (la model card indica explicitamente "Apple Silicon · Metal · Python 3.13").
- VRAM estimada: no disponible de forma explicita; el repositorio de pesos ocupa 0,6 GB, por lo que la huella en memoria unificada sera del orden de ese tamano mas las imagenes 3D de entrada, que dependen de la resolucion de los volumenes.
- GPU recomendadas: no aplica GPU NVIDIA; el modelo esta pensado para chips Apple Silicon (M-series). No hay datos de compatibilidad con CUDA.
- Cabe en hardware consumer: si, en equipos Apple Silicon con memoria unificada suficiente para los volumenes 3D de entrada.
- Opciones de despliegue: paquete `unigradicon-mlx` (instalable con `uv pip install "unigradicon-mlx>=0.1.0"`), CLI de MedMLX (`medmlx run unigradicon ...`) y servidor MCP de MedMLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Modalidades | Entorno de ejecucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| uniGradICON / multiGradICON (original, uncbiag) | Registro deformable 3D fundacional | TC, RM, multimodal | PyTorch (referencia) | no disponible en la informacion proporcionada | Repositorio GitHub uncbiag/uniGradICON |
| MedMLX/unigradicon-mlx (este) | Conversion del anterior | TC, RM, multimodal via multiGradICON | MLX nativo en Apple Silicon | Apache-2.0 | Hugging Face, MedMLX |
| Metodos clasicos (ANTs, SimpleITK) | Registro por optimizacion | TC, RM | CPU/GPU generico | Licencias propias (no disponibles aqui) | Herramientas estandar |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Uso previsto exclusivamente para investigacion y educacion; la model card indica explicitamente que no esta validado para uso clinico.
- La conversion solo cubre la inferencia con MLX en Apple Silicon; no hay soporte declarado para CUDA ni para otros aceleradores.
- No se ejecuta la optimizacion por instancia del modelo original (`--io_iterations None`), por lo que los resultados pueden diferir de la configuracion por defecto del repositorio de UNC.
- La salida del campo de desplazamiento esta en LPS milimetros sobre la rejilla fija; un uso incorrecto del sistema de coordenadas o de las unidades puede invalidar el registro.
- Riesgo de alucinacion: no aplica en el sentido de un LLM, pero si existe riesgo de registros anatomicamente implausibles en casos fuera de distribucion; no se documentan metricas de fallo en la informacion disponible.
- Sesgos conocidos: no disponibles.
- El modelo procesa imagenes, no texto; la etiqueta de idioma "en" del repositorio no implica capacidades linguisticas.
- Restricciones de licencia: Apache-2.0 para los pesos convertidos; deben respetarse tambien los avisos del repositorio (NOTICE) y citarse los articulos originales y el articulo de MedMLX.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MedMLX/unigradicon-mlx
- Pagina del modelo en MedMLX: https://medmlx.org/models/unigradicon-mlx/
- Guia de inicio de MedMLX: https://medmlx.org/get-started/
- Repositorio GitHub de la conversion: https://github.com/MedMLX/unigradicon-mlx
- Repositorio GitHub de MedMLX: https://github.com/MedMLX/medmlx
- Repositorio original uniGradICON: https://github.com/uncbiag/uniGradICON
- Articulo uniGradICON: https://arxiv.org/abs/2403.05780
- Articulo multiGradICON: https://arxiv.org/abs/2408.00221
- Articulo de MedMLX: https://doi.org/10.64898/2026.10.28.26366762
- Dataset HCC-TACE-Seg: https://doi.org/10.7937/TCIA.5FNA-0924
- Licencia: https://huggingface.co/MedMLX/unigradicon-mlx/blob/main/LICENSE
- Avisos: https://huggingface.co/MedMLX/unigradicon-mlx/blob/main/NOTICE
