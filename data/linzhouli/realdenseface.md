# LinzhouLi/RealDenseFace

## Resumen

RealDenseFace es un sistema de reconstruccion facial 3D monocular en tiempo real desarrollado por Linzhou Li, Tianjia Shao y Kun Zhou (State Key Lab of CAD&CG, Zhejiang University). Combina correspondencias densas en espacio UV y predicciones de profundidad relativa con un solver CUDA de Gauss-Newton adaptado al modelo parametrico FLAME, lo que permite ajustar mallas faciales 3D a partir de una sola imagen o de secuencias de video.

El repositorio en Hugging Face (1,2 GB) distribuye dos checkpoints de inferencia: ViT-S (encoder DINOv3 ViT-S+, entrada 512x512, orientado a tracking online) y ViT-B (encoder DINOv3 ViT-B, entrada 512x512, orientado a reconstruccion de imagen unica y offline). Tambien incluye pesos de deteccion facial (FaceBox) y activos FLAME, aunque `flame2023.pkl` debe obtenerse por separado desde el sitio oficial.

Es relevante porque soporta cuatro modos de uso (ajuste de imagen unica, reconstruccion offline de secuencias, tracking online y ajuste multivista calibrado) bajo un unico pipeline, y porque el codigo original se libera con licencia MIT, si bien los pesos heredan la licencia DINOv3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT (DINOv3 ViT-S+ / ViT-B) como encoder + solver CUDA Gauss-Newton sobre FLAME |
| Parametros totales | no disponible (checkpoints por variante: ViT-S y ViT-B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 512 x 512) |
| Tipos de cuantizacion | no disponible (checkpoints `.pth` en PyTorch; no se indica cuantizacion) |
| Idiomas soportados | no disponible (modelo de vision, no textual) |
| Licencia | Codigo MIT; pesos `vits.pth`/`vitb.pth` bajo DINOv3 License; `flame2023.pkl` bajo licencia FLAME |
| Formato de pesos | PyTorch (`.pth`) y assets en `.npz` |

## Arquitectura y entrenamiento

El pipeline se apoya en un encoder de vision DINOv3 (variantes ViT-S+ y ViT-B) fine-tuneado desde pesos preentrenados de DINOv3. El encoder predice correspondencias densas en espacio UV y profundidad relativa, que se combinan con un solver CUDA de Gauss-Newton disenado especificamente para ajustar la malla parametrica FLAME. Este enfoque huye de regresores directos de parametros y aprovecha las priors densas en UV para obtener reconstruccion mas estable.

El repositorio incluye dos checkpoints: uno con encoder ViT-S+, por defecto para tracking online, y otro con encoder ViT-B, por defecto para imagen unica y reconstruccion offline. Se proporcionan ademas pesos de deteccion facial (FaceBox, derivado de FaceBoxesV2) y activos FLAME (con datos UV de SMIRK). No se detallan en la model card el volumen de datos de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF/DPO, ya que no aplican a un modelo de vision de este tipo.

## Capacidades

- Reconstruccion facial 3D monocular a partir de una sola imagen RGB (ajuste FLAME).
- Tracking facial online en tiempo real (!= ViT-S+ por defecto).
- Reconstruccion offline de secuencias de video (!= ViT-B por defecto).
- Ajuste multivista calibrado para mejorar consistencia geometrica con varias camaras.
- Deteccion facial auxiliar mediante los pesos `face_box.pth` incluidos.
- Prediccion densa de correspondencias UV y profundidad relativa en 512 x 512.
- Exportacion de mallas/parametros FLAME compatibles con el modelo oficial.
- Flujo reproducible con configuraciones `configs/` para encoders ViT-S y ViT-B.

## Casos de uso

- **Captura facial en tiempo real para videollamadas o avatares**: el modo de tracking online con ViT-S+ procesa fotogramas en tiempo real y encaja parametros FLAME, adecuado para animar avatares con baja latencia en una sola GPU.
- **Reconstruccion de personajes 3D a partir de video**: a partir de una secuencia grabada, el modo offline con ViT-B reconstruye una malla facial por fotograma y permite post-procesar geometria para produccion en animacion o VFX.
- **Efectos AR y filtros de maquillaje facial**: la prediccion densa UV mas profundidad relativa permite mapear texturas o maquillaje virtual sobre la malla reconstruida sin necesitar datasets especificos por region.
- **Analisis facial en investigacion clinica o de expresiones**: la consistencia geometrica de FLAME y el ajuste denso permiten medir deformaciones y expresiones a lo largo de secuencias para estudios de comportamiento.
- **Captura multivista en estudios de escaneo facial baratos**: el modo multivista calibrado admite varias camaras para obtener mallas mas precisas sin escaner dedicado.
- **Generacion de datasets sinteticos etiquetados**: usar las correspondencias UV y profundidad relativa para anotar rostros en imagenes nuevas y alimentar modelos de vision posteriores.
- **Integracion en pipelines de vision con PyTorch**: los pesos en `.pth` y la dependencia directa del solver CUDA permiten incorporar la reconstruccion en aplicaciones Python existentes con CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible numericamente; el repo ocupa 1,2 GB incluyendo dos checkpoints y assets, y se requiere GPU CUDA por el solver Gauss-Newton.
- **GPU recomendadas**: GPU NVIDIA con soporte CUDA; no se especifican modelos concretos en la model card. Por tamano de ViT-S+/ViT-B (rango tipico de cientos de millones de parametros) cabrian en GPUs de gama media-alta, pero no hay datos confirmados.
- **¿Cabe en consumer GPU?**: previsiblemente en GPUs NVIDIA consumer con CUDA (por ejemplo, RTX 30/40), pero la model card no lo confirma.
- **Opciones de despliegue**: el repositorio PyTorch con configuraciones `configs/`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de vision con solver CUDA).
- **Latencia y throughput**: no disponible en la informacion proporcionada (se describe como tiempo real en tracking online con ViT-S+, sin cifras).

## Comparativa con modelos similares

| Modelo | Encoder | Enfoque | Reconstruccion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RealDenseFace | DINOv3 ViT-S+ / ViT-B | Correspondencias densas UV + profundidad + Gauss-Newton sobre FLAME | Imagen unica, secuencia, online, multivista | Codigo MIT; pesos DINOv3; FLAME | Hugging Face + GitHub + arXiv |
| SMIRK | no disponible | Regresion de malla (basado en FLAME) | Imagen unica | MIT | GitHub (georgeretsi/smirk) |
| FaceBoxesV2 | no disponible | Deteccion facial | Deteccion | MIT | GitHub (jhb86253817/FaceBoxesV2) |
| FLAME | no disponible | Modelo parametrico 3D facial | Base de reconstruccion | Licencia FLAME | Sitio oficial flame.is.tue.mpg.de |

La comparativa es limitada porque la model card solo referencia SMIRK, FaceBoxesV2 y FLAME como componentes/terceros, no como modelos comparables en rendimiento. No hay números de comparativa publicados en la informacion disponible.

## Limitaciones y advertencias

- **Licenciamiento de pesos**: los checkpoints `vits.pth` y `vitb.pth` estan bajo DINOv3 License, no MIT; revisar terminos antes de uso comercial y de redistribucion.
- **Dependencia de FLAME**: `flame2023.pkl` no se distribuye y debe solicitarse y descargarse desde flame.is.tue.mpg.de bajo su propia licencia.
- **Dependencia CUDA**: el solver Gauss-Newton requiere CUDA; no hay soporte CPU mencionado, lo que limita despliegue en entornos sin GPU NVIDIA.
- **Sesgos y alucinacion geometrica**: al ser un modelo de reconstruccion no hay "alucinacion" de texto, pero si riesgo de mallas implausibles en poses extremas, oclusiones o iluminacion adversa; no se documenta evaluacion de sesgos demograficos.
- **Ausencia de benchmarks**: no hay metricas publicas de precision o comparativas en la model card, por lo que la calidad debe validarse en propio dataset.
- **Versionado temporal**: el modelo se ha publicado en arXiv 2608.09238 y el repo se actualizo por ultima vez el 2026-12-24; confirmar compatibilidad con la version actual del codigo.
- **Uso comercial**: el repositorio tiene solo 0 descargas y 1 like, sin comunidad que valide casos en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/LinzhouLi/RealDenseFace
- Paper: https://arxiv.org/abs/2608.09238
- Proyecto: https://gapszju.github.io/RealDenseFace/
- Codigo (GitHub): https://github.com/LinzhouLi/RealDenseFace
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
- Licencia MIT del codigo: https://github.com/LinzhouLi/RealDenseFace/blob/main/LICENSE
- FLAME oficial: https://flame.is.tue.mpg.de/
- SMIRK: https://github.com/georgeretsi/smirk
- FaceBoxesV2: https://github.com/jhb86253817/FaceBoxesV2
- LICENSE-DINOv3 en el repo: https://huggingface.co/LinzhouLi/RealDenseFace/blob/main/LICENSE-DINOv3
