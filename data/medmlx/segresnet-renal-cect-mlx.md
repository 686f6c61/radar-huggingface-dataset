# MedMLX/segresnet-renal-cect-mlx

## Resumen

SegResNet renal CECT MLX es un checkpoint de segmentación de imágenes médicas que reproduce en MLX nativo el bundle `renalStructures_CECT_segmentation` del consorcio MONAI. El modelo toma tres fases de tomografía computarizada con contraste (arterial, venosa y excretora) y produce una segmentación volumétrica de cinco estructuras renales. La arquitectura es SegResNet, una red convolucional 3D con regularización por autoencoder propuesta originalmente por Andriy Myronenko en 2018 para segmentación de tumores cerebrales en resonancia magnética.

El valor diferencial de esta ficha no está en el algoritmo, sino en el empaquetado: MedMLX ha portado los pesos originales de MONAI a MLX para ejecutarlos en Apple Silicon con Metal, sin necesidad de GPU NVIDIA ni de PyTorch. El repositorio ocupa 0,1 GB, lo que indica un modelo compacto y desplegable en equipos de escritorio. Es relevante para investigadores que trabajan con imagen médica en Mac y quieren un pipeline de segmentación reproducible y local, aunque el propio autor advierte de que no está validado para uso clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SegResNet (CNN 3D con regularización por autoencoder) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de segmentación, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | pesos MLX nativos (repositorio de 0,1 GB) |

## Arquitectura y entrenamiento

SegResNet es una red neuronal convolucional 3D con una columna vertebral encoder-decoder y conexiones residuales, más una rama auxiliar de autoencoder que regulariza el entrenamiento. El método original se publicó en arXiv:1810.11654 para segmentación de tumores cerebrales en MRI, y MONAI lo reutilizó en su model zoo para distintas tareas de imagen médica, incluida la segmentación de estructuras renales en CT con contraste. Este repositorio no reentrena el modelo: repaqueta el bundle `MONAI/renalStructures_CECT_segmentation` para su ejecución en MLX.

La entrada son tres volúmenes CT (fases arterial, venosa y excretora) que deben compartir la misma rejilla de vóxeles. La salida son cinco etiquetas de estructura renal. No se dispone de información sobre el número de tokens, la composición del dataset de entrenamiento ni si hubo etapas de ajuste fino o regularización adicional más allá de lo descrito en el paper original y en la documentación de MONAI.

## Capacidades

- Segmentación volumétrica 3D de cinco estructuras renales a partir de CT con contraste multifase.
- Procesamiento conjunto de las fases arterial, venosa y excretora como canales de entrada.
- Ejecución nativa en Apple Silicon mediante MLX y Metal, sin dependencia de CUDA.
- Integración con la CLI de MedMLX y con un servidor MCP para flujos automatizados.
- Uso como librería Python (`segresnet_mlx.run`) para pipelines propios.
- No es un modelo de lenguaje: no genera texto, no hace razonamiento ni tool calling.

## Casos de uso

- Investigación en imagen médica renal: segmentar cohortes de CT multifase para estudios de volumetría renal en entornos con Mac, aprovechando la ejecución local en MLX.
- Prototipado de pipelines de radiología: usar la CLI de MedMLX para generar máscaras de estructuras renales y validar hipótesis antes de escalar a infraestructura con GPU.
- Docencia y formación: ejecutar el modelo en un portátil Apple Silicon para ilustrar segmentación 3D y comparar fases de contraste en un entorno reproducible.
- Integración en herramientas MCP: exponer la segmentación como herramienta invocable desde un agente o asistente que orqueste tareas de análisis de imagen.
- Pretratamiento para modelos posteriores: generar máscaras renales que sirvan de entrada a clasificadores de lesiones o a pipelines de cuantificación.
- Evaluación comparativa de arquitecturas: usar SegResNet MLX como línea base frente a otros métodos de segmentación en estudios reproducibles sobre datasets públicos como CPTAC-CCRCC.
- Desarrollo de software médico: incorporar `segresnet_mlx` como dependencia en aplicaciones de escritorio que necesiten segmentación renal sin conexión a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio pesa 0,1 GB, lo que sugiere un modelo pequeño que cabe holgadamente en memoria unificada de Apple Silicon.
- GPU recomendadas: Apple Silicon con Metal (requisito del port). No se indica compatibilidad con GPU NVIDIA.
- Cabe en consumer GPU: sí, en equipos Apple Silicon; no se documenta soporte para GPU de consumo NVIDIA.
- Opciones de despliegue: MLX nativo, CLI de MedMLX (`medmlx run segresnet-renal-cect`), paquete `segresnet-mlx>=0.7.0`, servidor MCP de MedMLX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| MedMLX/segresnet-renal-cect-mlx | SegResNet 3D (MLX) | CT multifase | Apache-2.0 | Hugging Face, MLX |
| MONAI/renalStructures_CECT_segmentation | SegResNet 3D (PyTorch/MONAI) | CT multifase | Apache-2.0 | Hugging Face, MONAI model zoo |
| Otros modelos de segmentación renal en MONAI model zoo | no disponible | no disponible | no disponible | no disponible |

La comparativa directa más relevante es con el bundle original de MONAI, del que este repositorio es un port. La diferencia es el runtime: MLX frente a PyTorch/MONAI, con las implicaciones de hardware que eso conlleva. No se dispone de datos de rendimiento comparado entre ambos.

## Limitaciones y advertencias

- No validado para uso clínico: el autor indica explícitamente que es para investigación y educación.
- Requiere que las tres fases CT compartan la misma rejilla de vóxeles; entradas desalineadas no son válidas.
- Solo soporta inglés como idioma declarado y está orientado a un dominio muy específico (estructuras renales en CT con contraste).
- Riesgo de alucinación no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de segmentaciones incorrectas en casos fuera de distribución.
- Licencia Apache-2.0 permite uso comercial, pero la advertencia de no validación clínica debe respetarse en cualquier despliegue en producción sanitaria.
- Dependencia de Apple Silicon y Metal: no es desplegable en infraestructura NVIDIA sin recurrir al bundle original de MONAI.
- El repositorio es un repaqueteado; los méritos del modelo corresponden a MONAI y a los autores del paper original.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/segresnet-renal-cect-mlx
- Página del modelo en MedMLX: https://medmlx.org/models/segresnet-mlx/
- GitHub del port: https://github.com/MedMLX/segresnet-mlx
- GitHub de MedMLX: https://github.com/MedMLX/medmlx
- Repositorio original MONAI model zoo: https://github.com/Project-MONAI/model-zoo/tree/dev/models/renalStructures_CECT_segmentation
- Pesos originales: https://huggingface.co/MONAI/renalStructures_CECT_segmentation
- Paper original SegResNet: https://arxiv.org/abs/1810.11654
- Paper MedMLX: https://doi.org/10.64898/2026.10.28.26366762
- Dataset CPTAC-CCRCC: https://doi.org/10.7937/k9/tcia.2018.oblamn27
