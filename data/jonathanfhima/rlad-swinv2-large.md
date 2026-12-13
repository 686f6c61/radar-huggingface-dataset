# JonathanFhima/RLAD-SwinV2-Large

## Resumen

RLAD-SwinV2-Large (también conocido internamente como LUNetV2) es un modelo de segmentación semántica de vasos retinianos especializado en la separación de arterias y venas en imágenes de fondo de ojo. Lo desarrolla Jonathan Fhima y un equipo multidisciplinar de investigadores del Technion, la Universidad de Lovaina y otros centros, y se construye sobre el backbone SwinV2-Large de Microsoft preentrenado en ImageNet-22k. Resuelve un problema clásico en oftalmología computacional: la generalización pobre de los segmentadores de vasos cuando se aplican a dominios distintos del de entrenamiento.

La innovación principal no está en la arquitectura, sino en el pipeline de datos: el modelo se entrena con imágenes sintéticas generadas por RLAD (Retinal Layout-Aware Diffusion), un modelo generativo que preserva la estructura anatómica del árbol vascular mientras varía el estilo de imagen. Esto permite aumentar la diversidad de dominios sin necesidad de anotaciones manuales adicionales, y se complementa con el dataset REYIA, liberado por los mismos autores.

El resultado es, según sus autores, el modelo de pesos abiertos más preciso para segmentación arteria/vena en fondo de ojo, evaluado sobre conjuntos locales, externos y fuera de distribución (UZLF, LES-AV, INSPIRE, FIVES, DRIVE, TREND, MBRSET, AV-WIDE). Con 201 millones de parámetros y un repositorio de 0,9 GB, es desplegable en una GPU de consumo, aunque su licencia restringe el uso comercial de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Swin Transformer V2 (swinv2_segmenter), backbone microsoft/swinv2-large-patch4-window12-192-22k con cabeza de segmentación densa |
| Parametros totales | 201.498.484 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada 1472×1472 px tras preprocesado) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; inferencia en bfloat16; exportación ONNX incluida) |
| Idiomas soportados | no disponible (modelo de imagen, sin componente textual) |
| Licencia | apache-2.0-code-plus-noncommercial-weights (código Apache 2.0, pesos solo uso no comercial) |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un segmentador denso construido sobre SwinV2-Large, un transformer jerárquico con atención por ventanas desplazadas y ventana de 12×12 sobre parches de 4×4, preentrenado en ImageNet-22k a resolución 192. La cabeza de segmentación produce dos canales (arteria y vena) que se umbralizan de forma independiente, con la vena excluyendo los píxeles ya asignados a arteria. La entrada se lleva a 1472×1472 mediante dos rutas de preprocesado: `pad` (resolución nativa con relleno negro hasta múltiplo de 32) y `resize` (relleno a cuadrado y redimensionado fijo). El entrenamiento usó siempre `pad`; la evaluación reportada usa `pad` si el lado mayor es ≥ 1444 px y `resize` en caso contrario.

El entrenamiento combina datos reales anotados con imágenes sintéticas generadas por RLAD, un modelo generativo layout-aware que respeta la topología vascular. Los detalles exactos de número de tokens, composición del dataset y uso de RLHF/DPO no están disponibles en la información proporcionada. La evaluación se realiza con el scorer oficial del repositorio REYIA (`scripts/eval/dice_score.py`), y el modelo se distribuye con código personalizado (`trust_remote_code=True`) que incluye corrección de un bug de alineación de máscaras detectado y corregido el 9 de diciembre de 2026 (los pesos y los Dice reportados no cambian).

## Capacidades

- Segmentación semántica densa de vasos retinianos en dos clases: arteria y vena.
- Generación de máscaras binarias alineadas con la imagen original mediante post-procesado que revierte el padding o el resize.
- Producción de imágenes de overlay mezcladas con la imagen de entrada a través del script `infer.py`.
- Manejo de imágenes de muy alta resolución (hasta 2560×2560 en ruta `pad`) y de imágenes pequeñas no cuadradas sin distorsión (relleno a cuadrado previo).
- Inferencia en bfloat16, la precisión de entrenamiento.
- Exportación ONNX para despliegue en runtimes no-PyTorch.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual de una sola tarea.

## Casos de uso

- Cribado de retinopatía diabética en pipelines clínicos: el modelo genera mapas arteria/vena que alimentan cálculos de calibre vascular (CRAE/CRVE) y ratios arteriovenosos, indicadores de riesgo cardiovascular.
- Análisis de biomarcadores vasculares (PVBM): el tutorial oficial RLAD + PVBM muestra cómo encadenar la segmentación con el cálculo de parámetros de bifurcación y tortuosidad para investigación en oftalmología.
- Evaluación de nuevos datasets de fondo de ojo: sirve como referencia fuerte y de pesos abiertos para comparar contra él en lugar de reentrenar cada baseline, usando el scorer oficial de REYIA.
- Preetiquetado para anotación humana: al ser un modelo de alto Dice, puede generar máscaras iniciales que los oftalmólogos revisan y corrigen, reduciendo el coste de anotación.
- Investigación en generalización de dominio: el modelo y el dataset REYIA permiten estudiar cómo el aumento de datos generativos (RLAD) mejora la transferencia a dominios OOD como DRIVE, TREND o AV-WIDE.
- Despliegue en entornos con GPU de consumo: con 201 M de parámetros y 0,9 GB de pesos, cabe en tarjetas de 8-12 GB para imágenes de tamaño moderado, facilitando prototipos en hospitales o laboratorios sin infraestructura de datacenter.
- Integración en herramientas de análisis retinal existentes vía ONNX o el pipeline de transformers, por ejemplo dentro de un servicio de lectura automática de retinografías.

## Benchmarks y rendimiento

La model card reporta una tabla comparativa de Dice arteria/vena promediado sobre conjuntos locales, externos y OOD (UZLF, LES-AV, INSPIRE, FIVES, DRIVE, TREND, MBRSET, AV-WIDE), con filas que muestran la mejora de RLAD sobre cada backbone (DinoV2, RETFound, SwinV2 en varios tamaños). Sin embargo, los valores numéricos concretos de esa tabla no están incluidos en la información proporcionada; solo se indica que esta release corresponde a la fila SwinV2-large y que las puntuaciones se obtuvieron con el scorer de REYIA. Por tanto:

No se han publicado resultados de benchmarks numéricos en la información disponible. Se recomienda consultar el paper (arXiv:2503.01190) y el repositorio REYIA para los valores exactos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; con 201 M de parámetros en bfloat16 los pesos ocupan ~0,4 GB, pero la activación a 1472×1472 o 2560×2560 domina el consumo. Se requiere una GPU con al menos ~8-12 GB para resolución moderada y más para la ruta `pad` a resolución nativa alta.
- GPU recomendadas: A100 o H100 para lotes grandes y alta resolución; RTX 4090, RTX 3090 o RTX A5000 para uso individual.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4070 o superiores para imágenes estándar; la ruta `resize` tiene coste fijo y es la más segura en VRAM limitada.
- Opciones de despliegue: transformers con `trust_remote_code=True`, script CLI `infer.py`, exportación ONNX para ONNX Runtime, y contenedores propios. No se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RLAD-SwinV2-Large | 201 M | 1472×1472 (hasta 2560 en pad) | Segmentación arteria/vena | Código Apache 2.0, pesos no comerciales | Hugging Face, ONNX |
| RETFound (referencia en la tabla) | no disponible | no disponible | Segmentación retinal / fundación | no disponible | Pesos abiertos |
| DinoV2 (backbone comparado) | no disponible | no disponible | Visión general, adaptado a segmentación | Apache 2.0 (código) | Hugging Face |
| SwinV2-Large base (microsoft) | ~197 M | 192×192 nativo | Clasificación ImageNet | MIT | Hugging Face |

La comparación cuantitativa de Dice entre estos modelos aparece en la tabla del paper, pero sus valores no están en la información disponible. Los tres backbones (DinoV2, RETFound, SwinV2) se evalúan con y sin datos RLAD, y esta release es la variante SwinV2-large con RLAD.

## Limitaciones y advertencias

- Licencia de pesos no comercial: aunque el código es Apache 2.0, los pesos solo permiten uso no comercial; cualquier despliegue en producto o servicio de pago requiere licencia adicional del autor.
- Modelo de una sola tarea y dominio: no es un modelo de propósito general; solo segmenta arterias y venas en fondo de ojo, y no acepta texto ni otras modalidades.
- Riesgo de sesgo por dominio de entrenamiento: aunque RLAD busca mejorar la generalización OOD, el rendimiento puede degradarse en poblaciones, cámaras o protocolos de captura poco representados; conviene validar localmente antes de uso clínico.
- No apto para diagnóstico autónomo: es una herramienta de investigación; no sustituye la lectura de un oftalmólogo ni está certificado como dispositivo médico.
- Bug de inferencia corregido: versiones descargadas antes del 9 de diciembre de 2026 escalaban y desalineaban las máscaras; hay que recargar el repositorio o usar `force_download=True`.
- Elección de ruta de preprocesado: usar `pad` con imágenes grandes dispara el consumo de VRAM; `resize` es más barato pero puede perder detalle fino en vasos pequeños.
- Umbral fijo de 0,5 en el ejemplo: no se documenta calibración por dominio; en producción conviene ajustar el umbral sobre un conjunto de validación local.
- Idiomas y contexto textual: no aplica; no hay información sobre sesgos demográficos más allá de los derivados de los datasets retinales usados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JonathanFhima/RLAD-SwinV2-Large
- Paper (arXiv): https://arxiv.org/abs/2503.01190
- Repositorio RLAD: https://github.com/aim-lab/RLAD
- Dataset REYIA: https://huggingface.co/datasets/JonathanFhima/REYIA
- Tutorial RLAD + PVBM (Colab): https://colab.research.google.com/github/aim-lab/PVBM/blob/main/rlad_pvbm_tutorial.ipynb
- Repositorio PVBM: https://github.com/aim-lab/PVBM
- Modelo base: https://huggingface.co/microsoft/swinv2-large-patch4-window12-192-22k
