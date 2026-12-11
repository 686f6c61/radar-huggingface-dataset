# gary8564/MedSliM-chestCT

## Resumen

MedSliM (Medical Slice-level Representation Learning with Mamba) es un modelo de extracción de características para volúmenes de TC torácica desarrollado por Chia-Hao Chang, Patrick Wienholt, Daniel Truhn y Dennis Eschweiler. En concreto, este repositorio (`gary8564/MedSliM-chestCT`) contiene el codificador de momento (*momentum encoder*) preentrenado sobre el subconjunto de entrenamiento de CT-RATE. A diferencia de un modelo generativo, MedSliM no produce texto: aprende representaciones vectoriales de volúmenes médicos 3D a partir de embeddings de cortes 2D ya calculados por modelos fundacionales médicos congelados.

La innovación principal reside en su enfoque de agregación: proyecta características heterogéneas de varias fundaciones 2D (RAD-DINO, MedSigLIP, BiomedCLIP, Ark, MedImageInsight, Curia, MedDINOv3, FlexiCT-2D) a un espacio compartido, las combina de forma adaptativa mediante un *soft router*, modela la secuencia de cortes con Mamba-2 y agrega el volumen con *gated multi-head attention pooling*. El preentrenamiento usa MoCo-v3 en espacio de características, con vistas positivas que comparten cortes pero usan subconjuntos disjuntos de modelos fundacionales.

Es relevante porque demuestra que se puede obtener una representación volumétrica potente sin entrenar un modelo 3D desde cero: reutiliza fundaciones 2D congeladas y solo entrena el agregador secuencial. Esto reduce drásticamente el coste computacional y permite combinar varios modelos en inferencia, incluso uno excluido del preentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agregador de características con Mamba-2 + soft router + gated multi-head attention pooling (sobre embeddings de fundaciones 2D congeladas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 128 cortes axiales por volumen (muestreo del stack completo) |
| Tipos de cuantizacion | no disponible (checkpoint en `pth.tar`, sin versiones GGUF/ONNX publicadas) |
| Idiomas soportados | no aplica (modelo de visión médica, sin capacidades lingüísticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | `medslim-chest-ct.pth.tar` (PyTorch) + `config.yaml` |
| Dimension de caracteristicas de entrada | 512, 768, 864, 1024, 1152, 1376 (segun fundacion 2D) |
| Tamano del repositorio | 0,6 GB |
| Dataset de preentrenamiento | ibrahimhamamci/CT-RATE (subconjunto de entrenamiento) |

## Arquitectura y entrenamiento

MedSliM opera en dos fases. Primero, un conjunto de modelos fundacionales 2D médicos congelados (RAD-DINO, MedSigLIP, BiomedCLIP, Ark, MedImageInsight, Curia, MedDINOv3, FlexiCT-2D) procesa cada corte axial y produce un tensor de características por corte, con dimensiones que van de 512 a 1376 según el modelo. Esos embeddings se cachean en ficheros `.safetensors` con forma `[num_slices, feature_dim]`. Después, MedSliM proyecta cada conjunto de características a un espacio compartido, aplica un *soft router* que combina adaptativamente subconjuntos de fundaciones, modela la secuencia ordenada de cortes con Mamba-2 y agrega el volumen completo mediante *gated multi-head attention pooling*.

El preentrenamiento es auto-supervisado con MoCo-v3 en espacio de características: cada par contrastivo contiene los mismos cortes pero emplea dos subconjuntos disjuntos de tres modelos fundacionales, de modo que el modelo aprende invariancia a la elección de fundación. Se muestrean hasta 128 cortes del stack axial completo. Una propiedad destacable es que, en inferencia, los pesos de atención de cortes aprendidos pueden agregar características de una fundación que no participó en el preentrenamiento, habilitando inferencia con una sola fundación, con varias o híbrida. El checkpoint liberado corresponde al codificador de momento, que es el que se usa en evaluación downstream.

## Capacidades

- Extracción de representaciones vectoriales a nivel de volumen para TC torácica.
- Agregación de características de múltiples modelos fundacionales 2D heterogéneos en un único embedding volumétrico.
- Enrutamiento adaptativo (*soft router*) para ponderar subconjuntos de fundaciones según el volumen de entrada.
- Modelado de secuencias largas de cortes (hasta 128) mediante Mamba-2, preservando el orden anatómico axial.
- Inferencia con una sola fundación, con varias o híbrida, incluyendo fundaciones no vistas en preentrenamiento.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües: es un extractor de características puro (pipeline `feature-extraction`).

## Casos de uso

- Búsqueda por similitud de estudios de TC torácica: usar el embedding volumétrico para indexar cohortes y recuperar casos anatómicamente o patológicamente similares, aprovechando que el modelo condensa hasta 128 cortes en un vector fijo.
- Clasificación downstream de patologías torácicas: entrenar una cabeza lineal o MLP sobre los embeddings congelados de MedSliM para tareas como detección de nódulos o enfermedad pulmonar intersticial, con coste de entrenamiento bajo.
- Preentrenamiento de modelos 3D ligeros: emplear los embeddings como inicialización o como destilación de un modelo 3D que luego se ajuste con datos propios.
- Aprendizaje auto-supervisado con múltiples fundaciones: reutilizar el esquema MoCo-v3 en espacio de características para alinear nuevas fundaciones 2D con las existentes sin reentrenar desde cero.
- Control de calidad y armonización de cohortes: comparar embeddings de volúmenes adquiridos con distintos protocolos para detectar outliers o derivas de dominio.
- Investigación en representación médica multimodal: usar la capacidad de agregar fundaciones heterogéneas (RAD-DINO, BiomedCLIP, MedSigLIP, etc.) para estudiar qué fundación aporta más información por tipo de hallazgo.
- Evaluación comparativa de fundaciones 2D: fijar MedSliM como agregador y medir el rendimiento downstream de cada fundación por separado, gracias al soporte de inferencia con una sola fundación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el checkpoint ocupa 0,6 GB, pero el coste real depende de la caché de características y del modelo fundacional 2D usado para generarla.
- GPU recomendadas: no disponibles de forma explícita. La instalación requiere CUDA y `mamba-ssm`, lo que implica una GPU NVIDIA compatible.
- Cabe en GPU de consumo: probablemente sí para el agregador MedSliM, pero el pipeline completo exige ejecutar además las fundaciones 2D (RAD-DINO, MedSigLIP, BiomedCLIP, Ark, MedImageInsight, Curia, MedDINOv3, FlexiCT-2D), cuyo coste agregado es mayor.
- Opciones de despliegue: PyTorch nativo con `mamba-ssm`; no hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI (no es un modelo generativo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| MedSliM-chestCT | Agregador Mamba-2 sobre fundaciones 2D | hasta 128 cortes axiales | Apache-2.0 | Hugging Face + GitHub |
| RAD-DINO | Fundación 2D de radiología | imagen 2D | no disponible en esta ficha | usada como componente |
| MedSigLIP | Fundación 2D multimodal médica | imagen 2D + texto | no disponible en esta ficha | usada como componente |
| BiomedCLIP | Fundación 2D biomédica | imagen 2D + texto | no disponible en esta ficha | usada como componente |

No se dispone de datos de rendimiento comparativo entre MedSliM y alternativas de representación volumétrica (por ejemplo, modelos 3D entrenados desde cero) en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: el autor indica que está liberado para investigación en TC torácica; su comportamiento depende de la cohorte, la adquisición y el codificador de cortes congelado empleado.
- No es un modelo generativo: no produce texto ni respuestas; solo extrae embeddings. No debe evaluarse con benchmarks de lenguaje.
- Dependencia de la caché de características: el rendimiento está condicionado por la calidad y la coherencia de los embeddings 2D precalculados; si varias fundaciones se usan para atención, sus embeddings deben describir los mismos cortes en el mismo orden anatómico.
- Sesgos potenciales: heredados de las fundaciones 2D y de CT-RATE, que puede no representar poblaciones, equipos o protocolos de adquisición diversos.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de representaciones poco fiables en volúmenes fuera de distribución.
- Restricciones de licencia: el checkpoint es Apache-2.0, pero los propietarios del dataset CT-RATE y de cada fundación 2D conservan sus propios términos de uso, que deben respetarse.
- Idiomas: no aplica; el modelo no procesa texto.
- Requisitos de instalación no triviales: CUDA y `mamba-ssm` deben instalarse correctamente; el repositorio documenta el proceso en su README.

## Enlaces

- Hugging Face: https://huggingface.co/gary8564/MedSliM-chestCT
- Repositorio de código: https://github.com/gary8564/MedSliM
- Dataset CT-RATE: https://huggingface.co/datasets/ibrahimhamamci/CT-RATE
- Documentación de modelos del repositorio: `docs/models.md`
- Documentación de datos del repositorio: `docs/data.md`
- Paper: preprint citado como Chang et al., 2026 (no se proporciona URL directa en la información disponible)
