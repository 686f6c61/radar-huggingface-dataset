# Chenyixin/PCNet

## Resumen

PCNet (Prior Category Network) es un modelo de segmentación universal de tomografías computarizadas (CT) en 3D, presentado en el articulo "PCNet: Prior Category Network for CT Universal Segmentation Model" publicado en *IEEE Transactions on Medical Imaging* (vol. 43, no. 9, pp. 3319–3330, septiembre de 2024). Lo desarrolla un equipo de investigacion vinculado a la Universidad de Pekin (repositorio ANMMILab-PKU) y los pesos oficiales se distribuyen en Hugging Face bajo el identificador `Chenyixin/PCNet`.

El modelo resuelve el problema de la segmentacion anatomica universal en CT: en lugar de entrenar un modelo distinto por cada estructura u organo, PCNet incorpora "prior category embeddings" congelados extraidos de un CLIP-ResNet101 (matriz de 137 × 512) que condicionan la red para segmentar multiples categorias anatomicas con un unico checkpoint. La red se construye sobre la arquitectura STU-Net (un transformer 3D tipo nnU-Net con autoentrenamiento), en dos variantes: STU-Net-Large y STU-Net-Huge.

Es relevante porque ofrece una alternativa open source (licencia Apache 2.0) a soluciones propietarias o de uso restringido como TotalSegmentator, con pesos entrenados y codigo publico, y porque demuestra que el condicionamiento por embeddings de categoria permite un modelo universal de segmentacion CT con un coste de almacenamiento reducido (repo de 1,8 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | STU-Net 3D (transformer tipo nnU-Net con autoentrenamiento) condicionado por prior category embeddings de CLIP-ResNet101 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision 3D; patch de entrada 128³ para STU-Net-L y 192³ para STU-Net-H) |
| Tipos de cuantizacion | no disponible (pesos en precision completa `.pth` de PyTorch) |
| Idiomas soportados | no disponible (modelo de imagen medica, sin componente textual) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pth` (checkpoints `STUNetLwPC.pth`, `STUNetHwPC.pth`, `clip_RN101_norm_137x512_HCS_large.pth`) |

## Arquitectura y entrenamiento

PCNet combina un backbone STU-Net 3D (una variante de nnU-Net que incorpora bloques transformer y preentrenamiento auto-supervisado a gran escala) con un modulo de "prior category" que inyecta embeddings anatomicos congelados obtenidos de CLIP-ResNet101. El vector de embedding tiene dimension 137 × 512, correspondiente a 137 categorias anatomicas, y actua como condicionamiento para que la red genere la segmentacion de la categoria solicitada. Se ofrecen dos variantes: STU-Net-Large (patch de inferencia 128 × 128 × 128 con solapamiento 0,5) y STU-Net-Huge (patch 192 × 192 × 192 con solapamiento 0,5).

El preprocesado de entrada especificado en la model card consiste en remuestrear el volumen CT a `1,5 × 1,5 × 1,5 mm` isotropico en orientacion RAS, recortar las intensidades a `[-1000, 1000]` HU y normalizar linealmente a `[0, 1]`. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF/DPO (no aplicables a un modelo de segmentacion). La innovacion tecnica principal es el uso de embeddings de categoria congelados como prior para unificar la segmentacion de multiples estructuras anatomicas en un solo modelo universal.

## Capacidades

- Segmentacion 3D de estructuras anatomicas en volumenes CT, con 137 categorias anatomicas definidas en el espacio de embeddings de CLIP-ResNet101.
- Segmentacion universal: un unico checkpoint cubre multiples organos y estructuras, condicionado por el embedding de la categoria objetivo.
- Procesamiento de volumenes CT con remuestreo isotropico a 1,5 mm y normalizacion de intensidades HU.
- Dos variantes de capacidad: STU-Net-Large (menor coste computacional) y STU-Net-Huge (mayor capacidad y patch de inferencia 192³).
- Inferencia por parches con solapamiento 0,5 para volumenes de gran tamano.
- Integracion con PyTorch mediante las clases `PCNetSTUNetLarge` y `PCNetSTUNetHuge` del modulo `stunet_model`.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni multilingues, al ser un modelo exclusivamente de vision medica.

## Casos de uso

- Segmentacion anatomica automatica en radiologia clinica: dado un volumen CT de cuerpo completo, PCNet segmenta las 137 estructuras anatomicas condicionando cada pasada por su embedding de categoria, lo que permite generar mascaras multiplorgano con un unico modelo desplegado.
- Planificacion de radioterapia: la delimitacion automatica de organos de riesgo (OAR) y volumen tumoral se beneficia del patch de 128³ o 192³ y del solapamiento 0,5 para cubrir volumenes toracicos y abdominales completos.
- Investigacion en imagen medica: el modelo sirve como baseline reproducible (licencia Apache 2.0, codigo y pesos publicos) para comparar tecnicas de segmentacion universal frente a TotalSegmentator u otras propuestas.
- Analisis volumetrico y cuantificacion: al segmentar estructuras de forma consistente, se pueden calcular volumenes de organos para estudios longitudinales (seguimiento de hepatomegalia, esplenomegalia, etc.).
- Preprocesado para pipelines de IA medica: las mascaras generadas pueden alimentar modelos posteriores de deteccion de lesiones, clasificacion o registro de imagenes, actuando como etapa de segmentacion previa.
- Anonimizacion y control de calidad de datasets: la segmentacion de estructuras permite verificar la integridad de volumenes CT y detectar artefactos o recortes antes de incorporar estudios a un dataset de entrenamiento.
- Docencia y prototipado: al ser un modelo abierto con dos variantes de tamano, permite experimentar en entornos academicos con GPU de gama media (STU-Net-L) o alta (STU-Net-H) sin depender de licencias comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al articulo de *IEEE Transactions on Medical Imaging* (DOI: 10.1109/TMI.2024.3395349) para los resultados experimentales, pero no se incluyen tablas de metricas (Dice, etc.) en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 1,8 GB, lo que da una cota inferior del peso de los checkpoints, pero el consumo en inferencia depende del patch (128³ o 192³) y del solapamiento 0,5.
- GPU recomendadas: no disponibles en la informacion proporcionada; por el tamano de los checkpoints (STU-Net-L y STU-Net-H) y el patch 3D, se requiere una GPU con memoria suficiente para procesar volumenes de 128³ o 192³, tipicamente GPUs de datacenter (A100, H100) o GPUs consumer de gama alta con suficiente VRAM, aunque no se especifica.
- Cabe en GPU consumer: no disponible (no se indica VRAM minima ni GPU concretas).
- Opciones de despliegue: PyTorch nativo mediante las clases `PCNetSTUNetLarge` y `PCNetSTUNetHuge` del modulo `stunet_model`; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de segmentacion 3D).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Categorias | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PCNet (STU-Net-L / H) | Segmentacion CT 3D universal | 137 categorias anatomicas | Patch 128³ / 192³, solapamiento 0,5 | Apache 2.0 | Pesos y codigo publicos en Hugging Face y GitHub |
| TotalSegmentator | Segmentacion CT 3D universal | Multiples estructuras (referenciado en tags) | Volumenes CT completos | No disponible en la informacion | Referenciado en los tags del modelo |
| STU-Net (base) | Segmentacion 3D | Depende del entrenamiento | Patch 3D | No disponible en la informacion | Backbone sobre el que se construye PCNet |

No se dispone de datos comparativos de rendimiento (Dice, etc.) entre PCNet y TotalSegmentator en la informacion proporcionada; la comparativa se limita a aspectos estructurales y de licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al entrenarse con datasets clinicos concretos, el rendimiento puede degradarse en poblaciones o equipos CT distintos a los del entrenamiento.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de falsos positivos o negativos en la segmentacion de estructuras anatomicas, especialmente en categorias poco representadas.
- Limitaciones de contexto o idioma: no aplica idioma (modelo de imagen); la entrada debe remuestrearse a 1,5 mm isotropico en orientacion RAS y normalizarse a `[-1000, 1000]` HU, por lo que volumenes con otras caracteristicas requieren preprocesado especifico.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el articulo y el codigo asociados pueden tener condiciones adicionales no detalladas en la model card.
- Caveats para produccion: no se documentan metricas de rendimiento ni requisitos de VRAM en la informacion disponible; la inferencia por parches con solapamiento 0,5 implica coste computacional elevado en volumenes grandes; los checkpoints son `.pth` en precision completa, sin versiones cuantizadas oficiales.
- El modelo no incluye componente textual ni capacidades de razonamiento; cualquier uso fuera de segmentacion de CT 3D no esta soportado.

## Enlaces

- Hugging Face: https://huggingface.co/Chenyixin/PCNet
- Repositorio de codigo: https://github.com/ANMMILab-PKU/PCNet-Prior-Category-Network-for-CT-Universal-Segmentation-Model
- Articulo (DOI): https://doi.org/10.1109/TMI.2024.3395349
