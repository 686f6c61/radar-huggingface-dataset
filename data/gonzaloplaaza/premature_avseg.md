# GonzaloPlaaza/Premature_AVSeg

## Resumen

Premature_AVSeg es un modelo de segmentación semántica de vasos retinianos (arterias, venas y cruces arteriovenosos) diseñado específicamente para imágenes de fondo de ojo de retinopatía del prematuro (ROP). Lo publica GonzaloPlaaza en Hugging Face junto a un repositorio GitHub con el código de entrenamiento, las anotaciones manuales y las instrucciones de reproducción. El modelo resuelve la separación arteria-vena en imágenes RetCam de polo posterior de lactantes prematuros, una tarea clave para el análisis cuantitativo de la vasculatura en ROP.

Técnicamente es una U-Net con encoder RepVGG-B3 inicializado con pesos de ImageNet, construida con `segmentation_models_pytorch` y `timm`, que produce cuatro clases por píxel (fondo, arteria, vena y cruce). El artefacto publicado no es un único modelo sino un ensamble de 5 folds (validación cruzada agrupada por paciente) con promediado de softmax sobre cinco modelos y cuatro volteos (identidad, horizontal, vertical y ambos).

Su relevancia radica en que ofrece pesos abiertos (licencia MIT) y una evaluación externa sobre 439 imágenes RetCam de 214 infantes de un hospital distinto al de entrenamiento, con métricas superiores a OCULAR-Net, RetSAM y AutoMorph. El repositorio ocupa 2,1 GB e incluye los cinco checkpoints en formato `state_dict` de PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net con encoder RepVGG-B3 (`base_unet_repvgg_b3`, `segmentation_models_pytorch` / `timm`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en `state_dict` de PyTorch, sin versiones GGUF/ONNX publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch `state_dict` (`.pth`), cinco folds en `ensemble_200e/fold_1.pth` … `fold_5.pth` |
| Entrada | Imagen RGB de fondo de ojo, normalización ImageNet, resolución nativa (640 × 480 en RetCam), rellenada a múltiplo de 32 |
| Salida | Probabilidades por píxel para 4 clases: fondo, arteria, vena, cruce |
| Inferencia publicada | Ensamble 5-fold con promediado de softmax sobre 4 volteos (ninguno, horizontal, vertical, ambos) |
| Tamaño del repositorio | 2,1 GB |

## Arquitectura y entrenamiento

El modelo es una U-Net cuyo encoder es un RepVGG-B3 inicializado con pesos de ImageNet, con decoder U-Net estándar y cabeza de clasificación por píxel para cuatro clases (fondo, arteria, vena y cruce arteriovenoso). La entrada se procesa a resolución nativa de RetCam (640 × 480) con normalización ImageNet y padding a múltiplo de 32. La salida son probabilidades por clase y píxel; en inferencia se usa un ensamble de los cinco folds con promediado de softmax tras aplicar cuatro transformaciones de volteo.

El entrenamiento se realizó sobre 100 imágenes RetCam del dataset público i-ROP (Kalpathy-Cramer, Hoebel y Campbell, 2025, doi:10.5281/zenodo.16586250, CC BY 4.0) con anotaciones manuales propias de arteria/vena/cruce (CC BY 4.0, publicadas en el repositorio GitHub). La validación cruzada es de 5 folds agrupada por paciente (`splits/irop_5fold.csv`): cada fold entrena con 80 imágenes y valida con las 20 restantes. La función de pérdida combina entropía cruzada y Dice; el optimizador es NAdam con learning rate 1e-4 y reinicios cosenos cada 5 épocas; batch size 4, precisión mixta, 200 épocas y aumentación de datos (afín, color jitter, contraste, campo de sesgo, desenfoque y ruido). El checkpoint seleccionado por fold es el de mejor macro-Dice de validación.

## Capacidades

- Segmentación semántica densa por píxel en cuatro clases: fondo, arteria, vena y cruce arteriovenoso.
- Separación explícita arteria/vena, no solo segmentación vascular binaria.
- Detección de cruces arteriovenosos como clase propia.
- Funciona sobre imágenes RGB de fondo de ojo RetCam de polo posterior de lactantes prematuros.
- Inferencia por ensamble 5-fold con test-time augmentation (cuatro volteos), que reduce la varianza de las predicciones.
- No dispone de capacidades de lenguaje, tool calling, agentes ni multimodalidad texto-imagen; es exclusivamente un modelo de visión.

## Casos de uso

- Investigación en retinopatía del prematuro: cuantificar el calibre y la tortuosidad de arterias y venas en imágenes RetCam para estudiar su relación con la progresión de la ROP. El modelo ofrece la separación arteria/vena necesaria para calcular el ratio arteria-vena (AVR) y métricas de tortuosidad por tipo de vaso.
- Análisis retrospectivo de cohortes: procesar lotes de imágenes de fondo de ojo de estudios clínicos para extraer máscaras de arteria, vena y cruces y alimentar análisis estadísticos posteriores. La licencia MIT y los pesos abiertos permiten integrarlo en pipelines de investigación sin restricciones comerciales.
- Validación de pipelines de segmentación vascular: usar el ensamble 5-fold como referencia o línea base frente a otros métodos (OCULAR-Net, RetSAM, AutoMorph) en experimentos comparativos, con métricas Dice y clDice reproducibles desde el repositorio.
- Anotación asistida: generar máscaras preliminares de arteria/vena/cruce que un especialista revise y corrija, reduciendo el coste de crear nuevas anotaciones en datasets propios.
- Estudio de cruces arteriovenosos: cuantificar la frecuencia y localización de cruces como marcador morfológico en imágenes de prematuros, gracias a la clase específica de cruce del modelo.
- Educación y formación: visualizar la segmentación de vasos en imágenes RetCam para ilustrar anatomía vascular retiniana en contextos docentes, siempre con fines de investigación y no clínicos.

## Benchmarks y rendimiento

Evaluación publicada sobre 439 imágenes RetCam de 214 infantes del Hospital Sant Joan de Déu (HSJD), datos privados nunca vistos en entrenamiento. Media ± desviación estándar por imagen.

| Método | Dice arteria | Dice vena | Dice vaso | clDice arteria | clDice vena | clDice vaso |
|:--|:-:|:-:|:-:|:-:|:-:|:-:|
| Este modelo (ensamble 5-fold) | 0,719 ± 0,100 | 0,867 ± 0,062 | 0,872 ± 0,051 | 0,760 ± 0,100 | 0,901 ± 0,053 | 0,918 ± 0,032 |
| OCULAR-Net | 0,642 ± 0,118 | 0,791 ± 0,063 | 0,793 ± 0,042 | 0,726 ± 0,124 | 0,855 ± 0,070 | 0,871 ± 0,040 |
| RetSAM | 0,547 ± 0,113 | 0,741 ± 0,058 | 0,740 ± 0,042 | 0,619 ± 0,127 | 0,831 ± 0,064 | 0,830 ± 0,042 |
| AutoMorph | 0,341 ± 0,135 | 0,633 ± 0,100 | 0,671 ± 0,059 | 0,399 ± 0,149 | 0,689 ± 0,111 | 0,747 ± 0,066 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la model card. Con encoder RepVGG-B3 y entrada 640 × 480 en precisión mixta, el consumo esperado por fold es de pocos GB; el ensamble de 5 folds con 4 volteos multiplica el coste por 20 pasadas si se ejecuta secuencialmente.
- GPU recomendadas: no especificadas por el autor. El entrenamiento usó precisión mixta con batch size 4, lo que sugiere GPU con soporte de fp16 (por ejemplo, gama RTX con tensor cores o GPUs de datacenter tipo A100/H100 para lotes grandes).
- Cabe en GPU de consumo: probablemente sí en GPUs consumer con suficiente VRAM para una imagen a 640 × 480 y el encoder RepVGG-B3; no hay cifras publicadas que lo confirmen.
- Opciones de despliegue: el repositorio proporciona `inference.py` con PyTorch y `scripts/download_weights.py` para descargar los pesos. No se publican integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo). Tampoco hay exportaciones a ONNX o TensorRT documentadas.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Dice arteria | Dice vena | Dice vaso | Licencia | Disponibilidad |
|:--|:--|:-:|:-:|:-:|:--|:--|
| Premature_AVSeg (este) | U-Net + RepVGG-B3, ensamble 5-fold | 0,719 | 0,867 | 0,872 | MIT | Pesos en HF, código en GitHub |
| OCULAR-Net | Segmentación vascular ocular | 0,642 | 0,791 | 0,793 | no disponible | no disponible |
| RetSAM | Segmentación vascular retiniana basada en SAM | 0,547 | 0,741 | 0,740 | no disponible | no disponible |
| AutoMorph | Pipeline de análisis vascular retiniano | 0,341 | 0,633 | 0,671 | no disponible | no disponible |

Los tres comparadores se evalúan en el mismo conjunto de 439 imágenes RetCam del HSJD según la model card; sus licencias y disponibilidad de pesos no se detallan en la información proporcionada.

## Limitaciones y advertencias

- Uso exclusivamente de investigación: el autor declara explícitamente que no es un dispositivo médico y que no debe usarse para diagnóstico ni para decisiones de tratamiento.
- Entrenado con solo 100 imágenes de un único dataset público (i-ROP) de imágenes RetCam de polo posterior de prematuros; el rendimiento en otras cámaras, campos de visión o poblaciones no está establecido por esta publicación.
- Los errores de segmentación son más frecuentes en arterias y cruces (Dice más bajo) y en vasos periféricos muy finos.
- La evaluación externa se hizo sobre datos privados del HSJD no disponibles públicamente, lo que limita la reproducibilidad exacta de las cifras.
- El ensamble de 5 folds con 4 volteos implica 20 pasadas por imagen, con el coste computacional asociado; no se documentan alternativas más ligeras (un solo fold, sin TTA).
- No se publican parámetros totales, requisitos de VRAM ni latencias; quien integre el modelo deberá medirlos en su propio hardware.
- Licencia MIT: permite uso comercial del código y los pesos, pero la advertencia de "no dispositivo médico" y las limitaciones de generalización siguen aplicando en cualquier despliegue.
- No hay paper ni DOI de release asociados todavía (la model card contiene marcadores TODO para la cita final).

## Enlaces

- Hugging Face: https://huggingface.co/GonzaloPlaaza/Premature_AVSeg
- Repositorio GitHub (código, anotaciones e instrucciones): https://github.com/GonzaloPlaaza/Premature_AVSeg
- Dataset i-ROP (Zenodo): https://doi.org/10.5281/zenodo.16586250
