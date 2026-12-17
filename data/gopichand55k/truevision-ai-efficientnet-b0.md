# gopichand55k/truevision-ai-efficientnet-b0

## Resumen

TrueVision-AI es un clasificador de imagenes de dos clases (fotografia real frente a imagen generada por IA) desarrollado por el usuario gopichand55k y publicado en Hugging Face bajo licencia MIT. Se construye sobre backbones EfficientNet-B0 afinados, complementados con un checkpoint experimental SwinV2-Huge a 192 px, y se distribuye como un paquete de 440 MB que incluye pesos PyTorch, exportaciones ONNX y TorchScript, y una consola de analisis forense en Streamlit.

El modelo resuelve el problema de la deteccion de contenido sintetico en un contexto realista: las evaluaciones incluyen fotos comprimidas por WhatsApp, no solo imagenes de laboratorio. La propuesta combina inferencia neuronal con tecnicas clasicas de forense de imagen (analisis de nivel de error, espectro FFT 2D, residual de ruido de paso alto y priors de EXIF de camara verificados) y un calibrador MLP de 7 caracteristicas Laplacian/gradient.

Es relevante ahora porque la proliferacion de generadores de imagen hace necesario filtrar contenido sintetico en plataformas, medios y pipelines de datos, y este modelo ofrece un umbral de decision calibrado (0,60) con una tasa de falsos positivos baja sobre fotos reales (4,8 % en el checkpoint por defecto), un compromiso practico para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-B0 (checkpoints principales) y SwinV2-Huge a 192 px (checkpoint experimental) |
| Parametros totales | No disponible de forma explicita; EfficientNet-B0 tiene aproximadamente 5,3 M de parametros y SwinV2-Huge aproximadamente 877 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, entrada de imagen 224x224 en EfficientNet-B0 y 192x192 en SwinV2-Huge) |
| Tipos de cuantizacion | FP16 para el checkpoint SwinV2-Huge; no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible (modelo de vision, sin componente de texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt), ONNX (.onnx) y TorchScript (.torchscript.pt) |

## Arquitectura y entrenamiento

El modelo principal emplea un backbone EfficientNet-B0 con cabeza de clasificacion de 2 clases (0 = real, 1 = generada por IA), afinado sobre un conjunto de datos no detallado en la model card. La inferencia en produccion utiliza test-time augmentation multi-crop y un umbral de decision calibrado en 0,60. El checkpoint experimental `swinv2_huge_192_fp16` incorpora un calibrador MLP de 7 caracteristicas basado en senales Laplacian/gradient, con umbral de 0,50.

No se especifican en la informacion disponible el numero de tokens ni el volumen del dataset de entrenamiento, la composicion exacta del mismo ni si se aplicaron tecnicas de RLHF o DPO (no aplicables en un clasificador de vision). La innovacion tecnica destacable es la combinacion de inferencia neuronal con senales forenses clasicas (EXIF de camara verificados, Error Level Analysis, espectro FFT 2D y residual de ruido de paso alto) dentro de la consola Streamlit, asi como la exportacion a ONNX y TorchScript para despliegue sin dependencia de PyTorch.

## Capacidades

- Clasificacion binaria de imagenes: fotografia real (clase 0) frente a imagen generada por IA (clase 1).
- Inferencia con test-time augmentation multi-crop para mayor robustez.
- Umbral de decision configurable (0,60 por defecto en EfficientNet-B0, 0,50 en SwinV2-Huge).
- Exportacion a ONNX y TorchScript para despliegue en entornos sin PyTorch.
- Consola forense con analisis de EXIF, Error Level Analysis, espectro FFT 2D y visualizacion de residual de ruido de paso alto.
- Calibrador MLP de 7 caracteristicas Laplacian/gradient en el checkpoint experimental SwinV2-Huge.
- Capacidad de procesar imagenes comprimidas (por ejemplo, media de WhatsApp) segun la evaluacion declarada.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un clasificador de vision).

## Casos de uso

- Moderacion de contenido en plataformas: el modelo puede filtrar imagenes subidas por usuarios y marcar como sospechosas las que superen el umbral de 0,60, con una tasa de falsos positivos del 4,8 % sobre fotos reales que reduce las revisiones manuales innecesarias.
- Verificacion de autenticidad en medios de comunicacion: integrado en un pipeline de recepcion de imagenes, permite priorizar para revision humana las imagenes con probabilidad de IA elevada, usando la consola forense para inspeccionar EXIF, ELA y espectro FFT.
- Limpieza de datasets de entrenamiento: al entrenar modelos generativos o de vision, el clasificador puede descartar imagenes sinteticas no deseadas de un corpus antes del entrenamiento, gracias a la exportacion ONNX para procesamiento por lotes.
- Auditoria de cuentas en redes sociales: la exportacion a TorchScript permite desplegar el modelo en servicios backend sin PyTorch y analizar lotes de imagenes de una cuenta para detectar contenido generado.
- Deteccion de fraude en seguros o reclamaciones: las imagenes adjuntas a siniestros pueden pasar por el clasificador para marcar posibles imagenes sinteticas antes de la tramitacion, con umbral ajustable segun el coste de falsos positivos.
- Analisis forense pericial: la consola Streamlit combina la prediccion neuronal con EXIF verificado, ELA y residual de ruido, lo que permite a un analista documentar la evidencia visual de forma reproducible.
- Filtrado en pipelines de datos web: al raspar imagenes de Internet, el modelo ONNX puede etiquetar y separar contenido real de generado antes de almacenarlo, aprovechando el bajo coste de EfficientNet-B0.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados):

| Checkpoint | Umbral | Falsos positivos en real (FPR) | Recall en IA | Rol recomendado |
|---|---|---|---|---|
| `efficientnet_b0_robust_v3` | 0,60 | 4,8 % (14/290) | 32,7 % | Produccion por defecto |
| `efficientnet_b0_robust_v4` | 0,60 | 7,6 % (22/290) | 41,8 % | Sensibilidad equilibrada |
| `swinv2_huge_192_fp16` | 0,50 | 35,9 % (104/290) | 56,4 % | Alta recall experimental |

Evaluacion sobre 345 imagenes retenidas (290 fotos reales, incluidas comprimidas por WhatsApp, y 55 imagenes generadas por IA). El model-index declara ademas, para el conjunto "TrueVision Real vs AI-Generated Eval", un recall de 0,94 para la clase real (0) y un recall de 0,93 para la clase IA (1), ambos marcados como no verificados.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint EfficientNet-B0 en FP32 ocupa aproximadamente 20-30 MB de pesos y cabe en cualquier GPU consumer; el SwinV2-Huge en FP16 ronda los 1,7-2 GB de pesos y requiere del orden de 3-4 GB de VRAM considerando activaciones a 192x192.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para el checkpoint experimental SwinV2-Huge; para EfficientNet-B0 basta con CPU o GPU integrada.
- Cabe en GPU consumer: si, en cualquier RTX 30/40 o equivalente; tambien en CPU para EfficientNet-B0.
- Opciones de despliegue: PyTorch nativo, ONNX Runtime (exportacion `.onnx`), TorchScript (`.torchscript.pt`), y consola Streamlit incluida en el repositorio GitHub.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TrueVision-AI (EfficientNet-B0 v3) | ~5,3 M | Imagen 224x224 | FPR 4,8 %, recall IA 32,7 % | MIT | Hugging Face, ONNX, TorchScript |
| TrueVision-AI (SwinV2-Huge) | ~877 M | Imagen 192x192 | FPR 35,9 %, recall IA 56,4 % | MIT | Hugging Face, FP16 |
| Clasificadores genericos de deteccion de IA (por ejemplo, organizaciones como Hive o Illuminarty) | No disponible | No disponible | No disponible | Propietaria o no disponible | APIs comerciales |

No se dispone en la informacion proporcionada de resultados de modelos comparables de codigo abierto de la misma categoria; los datos de terceros no estan disponibles.

## Limitaciones y advertencias

- El recall sobre imagenes generadas por IA es bajo en los checkpoints EfficientNet-B0 (32,7 % y 41,8 %), lo que implica que una mayoria de imagenes sinteticas no se detecta con el umbral por defecto; el checkpoint SwinV2-Huge mejora el recall (56,4 %) a costa de un FPR del 35,9 %.
- Los benchmarks declarados no estan verificados (`verified: false` en el model-index) y se basan en un conjunto pequeno (345 imagenes, solo 55 generadas por IA), por lo que la generalizacion a otros generadores o dominios es incierta.
- Riesgo de alucinacion no aplica en sentido estricto (es un clasificador), pero si existe riesgo de falsos positivos y falsos negativos, especialmente en imagenes comprimidas, retocadas o de baja resolucion.
- No se documentan sesgos conocidos ni la composicion del dataset de entrenamiento; no se puede evaluar el sesgo demografico o de dominio.
- La licencia MIT permite uso comercial sin restricciones, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- El checkpoint experimental SwinV2-Huge requiere un calibrador MLP embebido (`calibrator_state_dict`) y un umbral distinto (0,50); usarlo sin el calibrador puede degradar los resultados.
- La consola Streamlit y las utilidades forenses (EXIF, ELA, FFT) se distribuyen en un repositorio GitHub separado y no forman parte del paquete de Hugging Face.
- No se especifican idiomas ni capacidades de texto; el modelo no es adecuado para tareas fuera de la clasificacion de imagenes.

## Enlaces

- Hugging Face: https://huggingface.co/gopichand55k/truevision-ai-efficientnet-b0
- Repositorio GitHub (consola Streamlit y codigo fuente): https://github.com/gopichandkuru/TrueVision-AI
