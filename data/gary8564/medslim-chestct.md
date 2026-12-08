# gary8564/MedSliM-chestCT

## Resumen

MedSliM (Medical Slice-level Representation Learning with Mamba) es un modelo de extraccion de caracteristicas para imagen medica volumetrica, desarrollado por Chia-Hao Chang, Patrick Wienholt, Daniel Truhn y Dennis Eschweiler. El checkpoint publicado en este repositorio, `MedSliM-chestCT`, esta especializado en tomografia computarizada (CT) de torax y produce representaciones a nivel de volumen a partir de embeddings de cortes (slices) generados por modelos fundacionales 2D medicos congelados. Resuelve el problema de agregar senales heterogeneas de varios modelos fundacionales en una unica representacion volumetrica utilizable en tareas posteriores (clasificacion, recuperacion, segmentacion ligera, etc.) sin necesidad de reentrenar los codificadores 2D.

La arquitectura combina un proyector de caracteristicas heterogeneas a un espacio compartido, un enrutador suave (soft router) que combina adaptativamente subconjuntos de modelos fundacionales, un modelado secuencial de los cortes con Mamba-2 y una agregacion final mediante pooling de atencion multi-cabeza con compuertas. El preentrenamiento es auto-supervisado con MoCo-v3 en espacio de caracteristicas, usando pares contrastivos que contienen los mismos cortes pero distintos subconjuntos de modelos fundacionales.

El modelo es relevante porque permite reutilizar codificadores 2D medicos ya existentes (RAD-DINO, MedSigLIP, BiomedCLIP, Ark, MedImageInsight, Curia, MedDINOv3, FlexiCT-2D) para construir representaciones 3D con un coste computacional muy inferior al de entrenar un transformer volumetrico desde cero. El repositorio ocupa 0,6 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: proyector de caracteristicas + soft router + Mamba-2 (modelado secuencial de cortes) + pooling de atencion multi-cabeza con compuertas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 128 cortes por volumen (muestreo maximo del eje axial) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de imagen medica, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pth.tar` (PyTorch) + `config.yaml` |
| Dimension de caracteristicas de entrada | 512, 768, 864, 1024, 1152, 1376 segun modelo fundacional |
| Dataset de preentrenamiento | CT-RATE (subconjunto de entrenamiento) |
| Tamano del repositorio | 0,6 GB |
| Framework | PyTorch, `mamba-ssm`, CUDA |

## Arquitectura y entrenamiento

MedSliM opera sobre un cache de caracteristicas: para cada volumen se precalculan embeddings de corte con uno o varios modelos fundacionales 2D congelados (RAD-DINO, MedSigLIP, BiomedCLIP, Ark, MedImageInsight, Curia, MedDINOv3, FlexiCT-2D), cada uno con su dimension de salida (768, 1152, 512, 1376, 1024, 768, 768 y 864 respectivamente). El modelo proyecta esas caracteristicas heterogeneas a un espacio compartido, aplica un soft router que pondera subconjuntos de modelos fundacionales de forma adaptativa, modela la secuencia ordenada de cortes con Mamba-2 (state space model) y agrega la secuencia con pooling de atencion multi-cabeza con compuertas para producir un unico vector de volumen.

El preentrenamiento es auto-supervisado con MoCo-v3 en el espacio de caracteristicas: cada par contrastivo contiene los mismos cortes pero dos subconjuntos disjuntos de tres modelos fundacionales, lo que fuerza al modelo a aprender invariancia a la eleccion del codificador 2D. Se entrenó sobre el subconjunto de entrenamiento de CT-RATE, muestreando hasta 128 cortes del eje axial completo por volumen. Una propiedad destacable es que la atencion de cortes aprendida puede agregar caracteristicas de un modelo fundacional no visto durante el preentrenamiento, habilitando inferencia con un solo modelo fundacional, con varios o en modo hibrido. El checkpoint publicado contiene el codificador de momento (momentum encoder) que se usa en evaluacion posterior.

## Capacidades

- Extraccion de caracteristicas a nivel de volumen para CT de torax (pipeline `feature-extraction`).
- Agregacion de embeddings de corte de multiples modelos fundacionales 2D medicos en una representacion 3D unica.
- Inferencia con un solo modelo fundacional (single-FM), con varios (multi-FM) o hibrida (hybrid-FM).
- Generalizacion a codificadores 2D no vistos durante el preentrenamiento mediante la atencion de cortes aprendida.
- Manejo de secuencias axiales de hasta 128 cortes con modelado secuencial Mamba-2.
- Produccion de pesos de atencion por corte interpretables (utilizables para analisis de relevancia).
- No genera texto, no hace tool calling, no soporta agentes ni razonamiento multi-paso: es exclusivamente un extractor de representaciones visuales.
- No soporta vision general ni audio: el dominio es imagen medica CT.

## Casos de uso

- Recuperacion de casos similares (content-based retrieval): usar el vector de volumen para buscar estudios de CT de torax con patrones radiologicos parecidos en una base de datos hospitalaria, aprovechando que el modelo agrega senales de varios codificadores 2D en un espacio comun.
- Clasificacion debilmente supervisada de patologias: entrenar un clasificador lineal o MLP ligero sobre los embeddings de volumen para tareas como deteccion de nodulos, derrame pleural o fibrosis, sin reentrenar el backbone.
- Preentrenamiento de modelos 3D con recursos limitados: reutilizar los codificadores 2D existentes y el cache de caracteristicas para obtener representaciones 3D sin coste de entrenamiento de un transformer volumetrico completo.
- Analisis de relevancia por corte: explotar los pesos de atencion por corte para identificar que slices contribuyen mas a la representacion, util para inspeccion radiologica o para reducir el numero de cortes procesados en produccion.
- Aumento de robustez frente a cambios de codificador: si un hospital migra de un modelo fundacional 2D a otro, MedSliM puede agregar caracteristicas del nuevo codificador en modo hibrido sin reentrenar el backbone.
- Investigacion en representaciones medicas multimodelo: comparar experimentalmente el efecto de distintos codificadores 2D (RAD-DINO, BiomedCLIP, MedSigLIP, etc.) sobre tareas posteriores usando el mismo agregador congelado.
- Segmentacion o deteccion ligera downstream: usar los embeddings de volumen como entrada a cabezas ligeras para tareas de segmentacion gruesa o localizacion de hallazgos, con menos datos anotados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el checkpoint pesa aproximadamente 0,6 GB, por lo que el modelo en si cabe en GPUs consumer, pero el coste dominante es el precalculo de embeddings de corte con los modelos fundacionales 2D (RAD-DINO, MedSigLIP, BiomedCLIP, Ark, MedImageInsight, Curia, MedDINOv3, FlexiCT-2D).
- GPU recomendadas: no especificadas por el autor. Por el tamano del checkpoint y el uso de Mamba-2 (`mamba-ssm`), se requiere una GPU CUDA; el precalculo de caracteristicas de los codificadores 2D es el paso mas costoso en memoria.
- Cabe en GPU consumer: probablemente si para el agregador MedSliM, pero el pipeline completo depende de los codificadores 2D y del tamano de lote de cortes.
- Opciones de despliegue: PyTorch con `mamba-ssm` y CUDA; el repositorio oficial usa `uv` con Python 3.12. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.
- Requisito de almacenamiento: cache de caracteristicas por volumen en `.safetensors` con forma `[num_slices, feature_dim]`, lo que puede ocupar varios MB por estudio segun el codificador usado.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedSliM-chestCT | Agregador de caracteristicas 2D a volumen (Mamba-2 + atencion) | no disponible | Cache de slices de CT | Apache 2.0 | Hugging Face (gary8564/MedSliM-chestCT) |
| RAD-DINO | Codificador 2D de radiologia (ViT) | no disponible en la informacion | Imagen 2D | no disponible en la informacion | Usado como codificador base por MedSliM |
| BiomedCLIP | Codificador vision-lenguaje biomedico | no disponible en la informacion | Imagen 2D + texto | no disponible en la informacion | Usado como codificador base por MedSliM |
| MedSigLIP | Codificador vision-lenguaje medico | no disponible en la informacion | Imagen 2D + texto | no disponible en la informacion | Usado como codificador base por MedSliM |

No se dispone de datos de rendimiento comparativo entre MedSliM y alternativas volumetricas (por ejemplo, CT-ViT o modelos 3D auto-supervisados) en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio restringido a CT de torax; el comportamiento fuera de ese tipo de estudio no esta garantizado.
- Depende criticamente del cohorte, la adquisicion y el codificador 2D congelado usado para construir el cache; cambios en el protocolo de imagen pueden degradar las representaciones.
- Requiere precalcular los embeddings de corte con modelos fundacionales 2D, lo que anade complejidad de pipeline y coste computacional.
- Exige que los embeddings de varios codificadores describan los mismos cortes en el mismo orden anatomico; un desalineamiento invalida la agregacion.
- El checkpoint publicado es el codificador de momento (momentum encoder); usar el codificador online puede dar resultados distintos.
- Los terminos de uso de CT-RATE y de cada modelo fundacional (RAD-DINO, MedSigLIP, BiomedCLIP, Ark, MedImageInsight, Curia, MedDINOv3, FlexiCT-2D) siguen aplicando y pueden ser mas restrictivos que la licencia Apache 2.0 del checkpoint.
- No es un modelo generativo ni linguistico: no produce texto, diagnosticos ni informes; cualquier uso clinico requiere validacion externa y supervision profesional.
- Riesgo de sesgo derivado del dataset CT-RATE y de los codificadores 2D subyacentes (poblacion, equipos, protocolos de adquisicion).
- No se han publicado benchmarks ni metricas de rendimiento en la informacion disponible, por lo que la evaluacion comparativa queda pendiente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto de investigacion reciente (creado en diciembre de 2026) sin validacion comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/gary8564/MedSliM-chestCT
- Codigo fuente: https://github.com/gary8564/MedSliM
- Dataset de preentrenamiento: https://huggingface.co/datasets/ibrahimhamamci/CT-RATE
- Paper (preprint citado, sin URL directa en la model card): Chang, Wienholt, Truhn, Eschweiler, "MedSliM: Adaptive Routing of Heterogeneous 2D Foundation Model Features for Volumetric Representation Learning in Medicine", 2026.
