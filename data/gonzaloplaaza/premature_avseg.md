# GonzaloPlaaza/Premature_AVSeg

## Resumen

Premature_AVSeg es un modelo de segmentación de vasos retinianos (arteria, vena y cruces arteriovenosos) diseñado específicamente para imágenes de retinopatía del prematuro (ROP) capturadas con cámara RetCam. Lo desarrolla GonzaloPlaaza y se publica como pesos PyTorch en Hugging Face bajo licencia MIT, acompañado de un repositorio GitHub con el código de entrenamiento e inferencia y las anotaciones manuales.

El modelo resuelve un problema concreto: la mayoría de los segmentadores de vasos retinianos están entrenados con imágenes de fondo de ojo de adultos y rinden mal en imágenes pediátricas de polo posterior, de menor resolución y con características distintas. Premature_AVSeg se entrena sobre 100 imágenes RetCam del dataset público i-ROP con anotaciones propias de arteria/vena/cruce, y se distribuye como un ensemble de 5 folds con promediado de softmax sobre cuatro volteos.

Técnicamente es una U-Net con encoder RepVGG-B3 inicializado con ImageNet, 4 clases de salida y entrada a resolución nativa (640 × 480 para RetCam). El repositorio pesa 2,1 GB e incluye los cinco checkpoints. Es relevante para investigación en oftalmología pediátrica y para quienes necesiten un baseline especializado en ROP, no para uso clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net con encoder RepVGG-B3 (`base_unet_repvgg_b3`, vía `segmentation_models_pytorch` / `timm`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible (pesos en precisión original; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | PyTorch `state_dict` (`.pth`), ensemble de 5 folds |
| Entrada | Imagen RGB de fondo de ojo, normalización ImageNet, resolución nativa (640 × 480 RetCam), padding a múltiplo de 32 |
| Salida | Probabilidades por píxel para 4 clases: fondo, arteria, vena, cruce |
| Tamaño del repositorio | 2,1 GB |

## Arquitectura y entrenamiento

El modelo es una U-Net clásica cuyo encoder es un RepVGG-B3 inicializado con pesos de ImageNet. El decoder produce cuatro mapas de clase (fondo, arteria, vena y cruce arteriovenoso). La versión publicada es un ensemble de 5 folds: se promedia la softmax de los cinco modelos y de cuatro volteos (ninguno, horizontal, vertical y ambos), lo que suaviza predicciones y reduce varianza en bordes de vaso.

El entrenamiento usa 100 imágenes RetCam del dataset i-ROP (Kalpathy-Cramer, Hoebel y Campbell, 2025, Zenodo, CC BY 4.0) con anotaciones manuales de arteria/vena/cruce del autor (CC BY 4.0). Los folds están agrupados por paciente (`splits/irop_5fold.csv`); cada modelo se entrena con 80 imágenes y se selecciona con las 20 restantes. La función de pérdida combina cross-entropy y Dice, el optimizador es NAdam con learning rate 1e-4 y cosine warm restarts cada 5 épocas, batch size 4, precisión mixta, 200 épocas y aumentación (afín, color jitter, contraste, bias field, blur y ruido). El checkpoint publicado es el de mejor macro-Dice de validación.

## Capacidades

- Segmentación semántica por píxel de vasos retinianos en cuatro clases: fondo, arteria, vena y cruce.
- Distinción arteria/vena, no solo segmentación binaria de vaso.
- Detección de cruces arteriovenosos como clase propia.
- Inferencia sobre imágenes de fondo de ojo RetCam a resolución nativa con padding automático a múltiplo de 32.
- Ensemble de 5 folds con test-time augmentation por cuatro volteos, integrado en el script de inferencia.
- Salida de máscaras RGB opcional (`--save_rgb`) además de las probabilidades.
- No soporta tool calling, agentes, texto, visión general ni audio.

## Casos de uso

- Investigación en ROP: cuantificar el calibre y la tortuosidad de arterias y venas en imágenes RetCam de prematuros para estudiar correlaciones con el estadio de la enfermedad, aprovechando que el modelo está entrenado específicamente en esa modalidad.
- Extracción de features vasculares para modelos predictivos: usar las máscaras de arteria/vena/cruce como entrada a pipelines que estimen riesgo de ROP plus o necesidad de tratamiento.
- Comparación de métodos de segmentación: el modelo sirve como baseline fuerte frente a OCULAR-Net, RetSAM o AutoMorph en el dominio pediátrico, con métricas Dice y clDice reportadas.
- Análisis de cruces arteriovenosos: la clase "crossing" permite estudiar el patrón de cruces, un indicador morfológico relevante en retinopatías.
- Docencia y validación de anotaciones: generar propuestas de segmentación que un experto revise, reduciendo el tiempo de etiquetado manual en nuevos datasets RetCam.
- Reproducibilidad de experimentos: el repositorio GitHub incluye `train.py`, splits y comandos exactos, lo que permite reentrenar o adaptar el modelo a otras cohortes.
- Prototipado en investigación oftalmológica: al ser MIT y pesar 2,1 GB, se puede desplegar en una GPU de investigación sin infraestructura pesada.

## Benchmarks y rendimiento

Evaluación sobre 439 imágenes RetCam (214 infantes) del Hospital Sant Joan de Déu (HSJD), datos privados no vistos en entrenamiento. Media ± desviación estándar por imagen.

| Método | Dice arteria | Dice vena | Dice vaso | clDice arteria | clDice vena | clDice vaso |
|:--|:-:|:-:|:-:|:-:|:-:|:-:|
| Este modelo (ensemble 5 folds) | 0,719 ± 0,100 | 0,867 ± 0,062 | 0,872 ± 0,051 | 0,760 ± 0,100 | 0,901 ± 0,053 | 0,918 ± 0,032 |
| OCULAR-Net | 0,642 ± 0,118 | 0,791 ± 0,063 | 0,793 ± 0,042 | 0,726 ± 0,124 | 0,855 ± 0,070 | 0,871 ± 0,040 |
| RetSAM | 0,547 ± 0,113 | 0,741 ± 0,058 | 0,740 ± 0,042 | 0,619 ± 0,127 | 0,831 ± 0,064 | 0,830 ± 0,042 |
| AutoMorph | 0,341 ± 0,135 | 0,633 ± 0,100 | 0,671 ± 0,059 | 0,399 ± 0,149 | 0,689 ± 0,111 | 0,747 ± 0,066 |

No se han publicado resultados de benchmarks en la información disponible más allá de esta tabla de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del encoder RepVGG-B3 y la entrada 640 × 480, se espera un consumo moderado, pero el autor no lo documenta.
- GPU recomendadas: no disponible; cualquier GPU con soporte CUDA y suficiente memoria para RepVGG-B3 debería servir.
- Cabe en GPU consumer: probable, pero no confirmado por el autor.
- Opciones de despliegue: PyTorch nativo mediante el script `inference.py` del repositorio GitHub; no se documentan exportaciones a ONNX, TensorRT, vLLM ni integraciones con Ollama o llama.cpp.
- Latencia y throughput: no disponibles.
- Nota: el ensemble de 5 folds con 4 volteos multiplica por 20 el coste de una pasada simple; conviene tenerlo en cuenta en producción.

## Comparativa con modelos similares

| Modelo | Tipo | Dominio de entrenamiento | Dice vaso (HSJD) | Licencia | Disponibilidad |
|:--|:--|:--|:-:|:--|:--|
| Premature_AVSeg | U-Net + RepVGG-B3, ensemble 5 folds | ROP, RetCam | 0,872 | MIT | Pesos en HF + código en GitHub |
| OCULAR-Net | Segmentador de vasos | Fondo de ojo (general) | 0,793 | no disponible en esta información | no disponible |
| RetSAM | Segmentador basado en SAM adaptado | Fondo de ojo (general) | 0,740 | no disponible en esta información | no disponible |
| AutoMorph | Pipeline clásico de segmentación | Fondo de ojo adulto | 0,671 | no disponible en esta información | no disponible |

## Limitaciones y advertencias

- Uso exclusivamente de investigación: no es un dispositivo médico y no debe emplearse para diagnóstico ni decisiones de tratamiento.
- Entrenado con solo 100 imágenes de un único dataset público de RetCam de polo posterior; el rendimiento en otras cámaras, campos de visión o poblaciones no está establecido.
- Mayor tasa de error en arterias y cruces (Dice de arteria 0,719 frente a 0,867 en vena) y en vasos periféricos muy finos.
- Evaluación realizada sobre datos privados del HSJD, no reproducibles externamente con los mismos números.
- Riesgo de sobreajuste al dominio RetCam; no se garantiza transferencia a otras modalidades de fondo de ojo.
- Licencia MIT permite uso comercial del software, pero la naturaleza de investigación y la ausencia de validación clínica desaconsejan cualquier uso en producción sanitaria.
- No hay información sobre sesgos demográficos ni sobre comportamiento en distintas etnias o edades gestacionales.
- El ensemble de 5 folds con TTA cuadruplica el coste computacional; no se documentan alternativas ligeras.

## Enlaces

- Hugging Face: https://huggingface.co/GonzaloPlaaza/Premature_AVSeg
- Repositorio GitHub (código, anotaciones, instrucciones): https://github.com/GonzaloPlaaza/Premature_AVSeg
- Dataset i-ROP (Zenodo): https://doi.org/10.5281/zenodo.16586250
- Paper o abstract: no disponible (la model card indica un TODO pendiente de enlace)
- DOI de release en Zenodo: no disponible (pendiente según la model card)
