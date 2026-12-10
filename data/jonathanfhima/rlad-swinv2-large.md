# JonathanFhima/RLAD-SwinV2-Large

## Resumen

RLAD-SwinV2-Large (también conocido internamente como LUNetV2) es un modelo de segmentación semántica de vasos retinianos especializado en la separación de arterias y venas (AV segmentation) en imágenes de fondo de ojo. Lo desarrolla Jonathan Fhima y un equipo del AIM Lab, con colaboración de investigadores de KU Leuven y otros centros, y se apoya en el backbone SwinV2-Large de Microsoft preentrenado en ImageNet-22k.

El modelo aborda un problema clásico en oftalmología computacional: la generalización de la segmentación arteria/vena a dominios distintos del de entrenamiento. Para ello se entrena con imágenes sintéticas generadas por RLAD (un modelo generativo condicionado por layout) y con el dataset REYIA, lo que permite mejorar el rendimiento en conjuntos locales, externos y fuera de distribución (OOD).

Con 201,5 millones de parámetros, entrada nativa de alta resolución (hasta 2560×2560 píxeles) y pesos en safetensors/ONNX, es relevante ahora porque ofrece pesos abiertos (aunque con restricción no comercial) para una tarea donde la mayoría de los modelos comparables son propietarios o requieren reentrenamiento. El repositorio ocupa 0,9 GB y se integra en el ecosistema transformers mediante código remoto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SwinV2-Large (transformer jerárquico con ventanas desplazadas) + cabecera de segmentación (swinv2_segmenter) |
| Parametros totales | 201.498.484 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen hasta 2560×2560 px en ruta `pad`) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors y ONNX; el autor recomienda bfloat16) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | other: Apache 2.0 para el código, pesos solo para uso no comercial |
| Formato de pesos | safetensors, ONNX |
| Modelo base | microsoft/swinv2-large-patch4-window12-192-22k |
| Pipeline | image-segmentation |
| Resolución de entrada | nativa con padding a múltiplo de 32, o resize a 1472×1472 |
| Precisión recomendada | bfloat16 |

## Arquitectura y entrenamiento

El modelo parte del backbone SwinV2-Large de Microsoft, un transformer jerárquico con atención por ventanas desplazadas y normalización residual post-LN, preentrenado en ImageNet-22k. Sobre ese backbone se añade una cabecera de segmentación (`swinv2_segmenter`) que produce dos mapas de probabilidad: uno para arterias y otro para venas. La salida se posprocesa con sigmoide y umbral 0,5, y se remapea al tamaño original de la imagen mediante recorte o redimensionado según la ruta de preprocesado (`pad` o `resize`).

El entrenamiento combina el dataset REYIA con imágenes sintéticas generadas por RLAD, un modelo generativo condicionado por layout que produce fondos de ojo realistas con vasos etiquetados. Esta estrategia de aumento de datos busca mejorar la generalización a dominios no vistos (OOD). El preprocesado de entrenamiento usa siempre la ruta `pad` a resolución nativa. No se detalla en la información disponible el número exacto de tokens de entrenamiento, la composición completa del dataset ni si hubo etapas de RLHF/DPO (no aplicables a segmentación). La innovación principal es el uso de datos sintéticos condicionados por layout para reducir la brecha de dominio en segmentación AV.

## Capacidades

- Segmentación semántica de arterias y venas en imágenes de fondo de ojo (retinal fundus), con salida de dos canales de probabilidad.
- Separación explícita arteria/vena: el posprocesado del autor asigna arterias a rojo y venas a azul, resolviendo solapamientos con una regla de prioridad.
- Procesamiento a resolución nativa alta (hasta 2560×2560 px) mediante la ruta `pad`, o a resolución fija 1472×1472 mediante `resize`.
- Generalización a múltiples dominios: los ejemplos del autor cubren UZLF, LES-AV, INSPIRE, FIVES, DRIVE, TREND, MBRSET y AV-WIDE.
- Integración con el ecosistema transformers vía `AutoModel` y `AutoImageProcessor` con `trust_remote_code=True`.
- Ejecución en bfloat16, la precisión de entrenamiento.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual de segmentación.

## Casos de uso

- Cribado de retinopatía diabética y enfermedades vasculares: el modelo segmenta arterias y venas para calcular índices como el cociente arteria/vena (AVR), útil en la evaluación del riesgo cardiovascular a partir de fondos de ojo.
- Análisis de biomarcadores vasculares (PVBM): el tutorial del autor combina RLAD con PVBM para extraer métricas de tortuosidad, calibre y densidad vascular, lo que permite estudios poblacionales automatizados.
- Investigación clínica multicéntrica: gracias a su entrenamiento con datos sintéticos y a la evaluación en conjuntos OOD, es adecuado para cohortes con cámaras y protocolos distintos de los del entrenamiento.
- Preprocesado en pipelines de imagen médica: la salida de máscaras arteria/vena puede alimentar modelos posteriores de clasificación de glaucoma o hipertensión.
- Docencia y validación de anotaciones: el modelo genera máscaras superpuestas (`overlay.png`) que sirven como referencia para revisar segmentaciones manuales de oftalmólogos.
- Despliegue en entornos de investigación con GPU consumer: al ocupar 0,9 GB el repositorio y 201 M de parámetros, cabe en tarjetas de gama media para inferencia por lotes en laboratorio.
- Integración en herramientas de anotación asistida: la API de transformers con código remoto permite incorporarlo a plataformas de etiquetado para preanotar vasos y reducir el tiempo de revisión.

## Benchmarks y rendimiento

Los resultados publicados por el autor se presentan como tablas de imágenes en la model card (Dice de arteria/vena promediado en conjuntos local, externo y OOD), no como cifras textuales. En la información disponible no se incluyen los valores numéricos extraíbles de esas tablas, por lo que no se reproducen aquí.

El autor indica que la puntuación de referencia debe hacerse con el scorer del repositorio REYIA (`scripts/eval/dice_score.py`) y que la fila correspondiente a esta release es la de SwinV2-large. No se han publicado resultados de benchmarks en formato numérico en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; con 201 M de parámetros en bfloat16 los pesos ocupan aproximadamente 0,4 GB, pero la memoria de activaciones depende de la resolución de entrada (una imagen de 2560×2560 en ruta `pad` consume bastante más que una de 1472×1472 en `resize`).
- GPU recomendadas: no especificadas por el autor; por tamaño, una GPU con 8-16 GB (RTX 3060/4070, RTX 4090) debería bastar para inferencia en `resize`, y se recomienda A100/H100 para lotes grandes a resolución nativa.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas con 8 GB o más para la ruta `resize`; la ruta `pad` a resoluciones altas puede requerir más memoria.
- Opciones de despliegue: transformers con `trust_remote_code=True`, script CLI `infer.py` incluido en el repo, y pesos ONNX para despliegue sin PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RLAD-SwinV2-Large | 201,5 M | imagen hasta 2560×2560 px | Segmentación arteria/vena | Código Apache 2.0, pesos no comerciales | Hugging Face, ONNX |
| DinoV2 (variantes evaluadas por el autor) | no disponible en la información | no disponible | Segmentación AV con RLAD | no disponible | no disponible |
| RETFound (evaluado por el autor) | no disponible en la información | no disponible | Segmentación AV con RLAD | no disponible | no disponible |
| SwinV2 de otros tamaños (tiny, etc.) | no disponible en la información | no disponible | Segmentación AV con RLAD | no disponible | no disponible |

El autor compara RLAD integrado en DinoV2, RETFound y SwinV2 de varios tamaños en las tablas de resultados, pero los valores numéricos no están disponibles en formato textual en la información proporcionada. No se dispone de una comparativa detallada con modelos AV de terceros.

## Limitaciones y advertencias

- Licencia de pesos no comercial: aunque el código es Apache 2.0, los pesos están restringidos a uso no comercial, lo que impide su despliegue en productos o servicios de pago sin autorización.
- Modelo de dominio específico: solo procesa imágenes de fondo de ojo; no es un modelo de propósito general ni admite texto, audio o vídeo.
- Riesgo de error en imágenes de baja calidad: fondos de ojo con mala iluminación, desenfoque o patología severa pueden degradar la segmentación; no se documentan métricas de robustez ante artefactos.
- Dependencia de la ruta de preprocesado: los resultados reportados usan la regla `auto` (pad si el lado mayor es ≥ 1444 px, resize en caso contrario); usar otra ruta puede alterar las métricas.
- Memoria en resoluciones altas: la ruta `pad` a resolución nativa puede agotar la VRAM en imágenes grandes, especialmente en GPU consumer.
- Sesgos demográficos: no se documenta la composición demográfica de REYIA ni de los conjuntos de evaluación, por lo que se desconoce el sesgo por etnia, edad o tipo de cámara.
- Alucinación en segmentación: como todo modelo de segmentación, puede generar vasos espurios o fusionar arterias y venas en zonas de cruce; requiere validación clínica antes de uso diagnóstico.
- Código remoto: el uso de `trust_remote_code=True` implica ejecutar código del autor; conviene revisarlo en entornos de producción.
- No es un dispositivo médico: no se indica certificación regulatoria ni validación clínica prospectiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JonathanFhima/RLAD-SwinV2-Large
- Paper (arXiv): https://arxiv.org/abs/2503.01190
- Repositorio RLAD: https://github.com/aim-lab/RLAD
- Dataset REYIA: https://huggingface.co/datasets/JonathanFhima/REYIA
- Tutorial RLAD + PVBM (Colab): https://colab.research.google.com/github/aim-lab/PVBM/blob/main/rlad_pvbm_tutorial.ipynb
- Repositorio PVBM: https://github.com/aim-lab/PVBM
- Modelo base: https://huggingface.co/microsoft/swinv2-large-patch4-window12-192-22k
