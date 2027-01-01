# MedMLX/unigradicon-mlx

## Resumen

uniGradICON es un modelo fundacional para registro deformable de imágenes médicas 3D, desarrollado originalmente por Lin Tian, Basar Demir, Hastings Greer, Marc Niethammer y coautores en la University of North Carolina at Chapel Hill. Resuelve el problema de alinear volúmenes CT y MRI (dentro de una misma modalidad o entre CT y MRI) estimando un campo de desplazamiento denso a partir de un par de imágenes: una imagen móvil (moving) y una fija (fixed).

El repositorio MedMLX/unigradicon-mlx es una conversión de los checkpoints originales a SafeTensors para su ejecución nativa con MLX sobre Apple Silicon (Metal), con un tamaño de repositorio de 0,6 GB. Incluye tanto uniGradICON (registro unimodal) como multiGradICON (registro multimodal CT-MRI), distribuidos bajo licencia Apache-2.0 para investigación y educación.

Su relevancia actual radica en que permite ejecutar registro médico 3D en hardware de consumo Apple (Mac con chip M-series) sin GPU dedicada, mediante el stack MedMLX y su servidor MCP, manteniendo equivalencia con la ejecución upstream `unigradicon-register --io_iterations None`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de registro deformable 3D (no disponible el detalle arquitectonico en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | SafeTensors (MLX) |

## Arquitectura y entrenamiento

El modelo es uniGradICON / multiGradICON, presentado en los papers arXiv:2403.05780 (MICCAI 2024) y arXiv:2408.00221. Se trata de un modelo fundacional de registro de imágenes médicas que estima un campo de desplazamiento deformable a partir de un par de volúmenes 3D. La información proporcionada no detalla la arquitectura interna (capas, bloques, resolución), el número de parámetros ni los datos exactos de entrenamiento (número de tokens o volúmenes, composición del dataset, uso de RLHF/DPO, etc.).

La conversión de MedMLX no altera los pesos: únicamente transforma los checkpoints liberados por el equipo original a SafeTensors para MLX. La inferencia se ejecuta en Apple Silicon mediante Metal, y los resultados coinciden con la ejecución upstream sin optimización por instancia (`--io_iterations None`). La salida es un campo de desplazamiento en formato ITK vector image en milímetros LPS sobre la rejilla de la imagen fija, compatible con SimpleITK y ANTs como `DisplacementFieldTransform`.

## Capacidades

- Registro deformable de volúmenes 3D CT-CT y MRI-MRI (uniGradICON).
- Registro multimodal CT-MRI (multiGradICON, mediante `run_multigradicon`).
- Entrada: imagen móvil y fija en formato NIfTI (`.nii.gz`) más etiquetas opcionales de la imagen móvil.
- Salida: imagen registrada, campo de desplazamiento y etiquetas registradas.
- Integración con el CLI de MedMLX y con su servidor MCP.
- Ejecución nativa en Apple Silicon (Metal) mediante MLX.
- Compatibilidad de salida con herramientas estándar de imagen médica (SimpleITK, ANTs).
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Registro de seguimiento longitudinal en oncología: alinear CT de un paciente en dos momentos temporales para cuantificar cambios en lesiones hepáticas u otras estructuras, aprovechando que uniGradICON produce un campo de desplazamiento denso directamente utilizable en SimpleITK o ANTs.
- Propagación de segmentaciones entre estudios: dado un CT con segmentación hepática (por ejemplo, del dataset HCC-TACE-Seg), registrar otro CT del mismo paciente y transferir la máscara mediante las etiquetas registradas, evitando resegmentar manualmente.
- Registro multimodal CT-MRI: usar multiGradICON para alinear un CT con una MRI del mismo paciente y fusionar información anatómica y de tejidos blandos en un espacio común.
- Investigación en análisis de población: registrar volúmenes de distintos pacientes a una plantilla para estudios de morfometría y análisis estadístico de forma (por ejemplo, coronal CT de un paciente a la CT de otro, como se muestra en la model card).
- Prototipado en equipos con Mac: ejecutar pipelines de registro en portátiles o estaciones Apple Silicon sin depender de GPU NVIDIA, integrando el modelo en flujos de trabajo mediante el CLI de MedMLX o su servidor MCP.
- Validación y benchmarking de algoritmos de registro: usar los checkpoints como línea base reproducible frente a métodos clásicos (ANTs SyN, Elastix) gracias a la equivalencia documentada con `unigradicon-register --io_iterations None`.
- Docencia y formación: demostrar conceptos de registro deformable y campos de desplazamiento en entornos educativos con hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,6 GB, lo que da una cota aproximada del espacio de pesos en memoria (sujeto a overhead de activaciones no especificado).
- GPU recomendadas: no disponibles para el repositorio MLX; el modelo está pensado para Apple Silicon con Metal.
- Cabe en consumer GPU: sí, en equipos Apple Silicon (Mac con chip M-series); no se proporcionan requisitos para GPU NVIDIA o AMD.
- Opciones de despliegue: paquete Python `unigradicon-mlx>=0.2.1`, CLI de MedMLX (`medmlx run unigradicon ...`), servidor MCP de MedMLX, y ejecución directa en Python con `run_unigradicon` / `run_multigradicon`.
- Latencia y throughput estimados: no disponibles.
- Entorno recomendado: Python 3.13, Apple Silicon con Metal.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| uniGradICON (upstream, uncbiag) | Registro deformable 3D CT/MRI | Volúmenes 3D NIfTI | Apache-2.0 (según repositorio MedMLX) | Repositorio original en GitHub, checkpoints originales |
| multiGradICON (upstream, uncbiag) | Registro multimodal CT-MRI | Volúmenes 3D NIfTI | Apache-2.0 (según repositorio MedMLX) | Repositorio original en GitHub |
| MedMLX/unigradicon-mlx | Conversión MLX de uniGradICON y multiGradICON | Volúmenes 3D NIfTI | Apache-2.0 | Hugging Face (este repositorio) |

No se dispone de datos de rendimiento comparativo en la información proporcionada para contrastar frente a otros métodos de registro (ANTs SyN, Elastix, VoxelMorph u otros).

## Limitaciones y advertencias

- Uso previsto para investigación y educación; no está validado para uso clínico.
- Solo soporta inglés como idioma declarado en la model card; no es un modelo de texto.
- No se ejecuta la optimización por instancia del upstream: los resultados corresponden a `unigradicon-register --io_iterations None`, por lo que la precisión puede ser inferior a la del pipeline completo con optimización.
- El repositorio es una conversión de pesos ajenos; los autores originales son los de UNC y los pesos se distribuyen bajo Apache-2.0 según lo indicado en el repositorio.
- No se dispone de información sobre sesgos, tasas de alucinación (no aplica a un modelo de imagen) ni límites de tamaño de volumen más allá de la memoria disponible en el dispositivo.
- El modelo está optimizado para Apple Silicon y Metal; no se documentan rutas de despliegue para CUDA u otras plataformas en este repositorio.
- La salida del campo de desplazamiento debe interpretarse en coordenadas LPS y en milímetros sobre la rejilla fija; un uso incorrecto de unidades o ejes puede invalidar los resultados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MedMLX/unigradicon-mlx
- Página del modelo en MedMLX: https://medmlx.org/models/unigradicon-mlx/
- Guía de inicio de MedMLX: https://medmlx.org/get-started/
- Repositorio GitHub de la conversión: https://github.com/MedMLX/unigradicon-mlx
- Repositorio GitHub de MedMLX: https://github.com/MedMLX/medmlx
- Repositorio original uniGradICON: https://github.com/uncbiag/uniGradICON
- Paper uniGradICON (MICCAI 2024): https://arxiv.org/abs/2403.05780
- Paper multiGradICON: https://arxiv.org/abs/2408.00221
- Paper MedMLX (medRxiv): https://doi.org/10.64898/2026.10.28.26366762
- Dataset HCC-TACE-Seg (TCIA): https://doi.org/10.7937/TCIA.5FNA-0924
- Licencia: https://huggingface.co/MedMLX/unigradicon-mlx/blob/main/LICENSE
