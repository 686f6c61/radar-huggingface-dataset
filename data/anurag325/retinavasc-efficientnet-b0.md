# anurag325/retinavasc-efficientnet-b0

## Resumen

RetinaVasc EfficientNet-B0 es un clasificador de imagenes de fondo de ojo (retinografia) desarrollado por el usuario anurag325, entrenado para puntuar la presencia de cambios visibles de retinopatia hipertensiva en fotografias de fondo ocular. Se basa en EfficientNet-B0 (pesos ImageNet de la libreria timm) afinado con una unica salida logit y exportado a ONNX con un tamano de fichero de aproximadamente 15 MB.

El modelo resuelve una tarea de cribado: asigna una puntuacion de ranking a cada imagen, acompanada de un mapa Grad-CAM generado de forma cerrada dentro del propio grafo ONNX, lo que permite visualizar las regiones de la retina que influyen en la prediccion. Se entrenó sobre ODIR-5K (6.304 fotografias de 3.330 pacientes), con una prevalencia muy baja de positivos (3 % de las imagenes, 103 pacientes positivos).

Es relevante como ejemplo de modelo de imagen medica ligero y desplegable en navegador, pero debe tratarse estrictamente como modelo de investigacion: no es un dispositivo medico, no mide presion arterial y su licencia depende de los terminos de ODIR-5K, que no estan declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-B0 (CNN, timm, pesos ImageNet) con una unica salida logit |
| Parametros totales | no disponible (EfficientNet-B0 estandar, ~5,3 M segun la arquitectura base; no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 1 x 3 x 224 x 224) |
| Tipos de cuantizacion | no disponible (exportacion ONNX; no se detallan cuantizaciones) |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | other / odir-5k-no-stated-licence (licencia de ODIR-5K no declarada) |
| Formato de pesos | ONNX (retinavasc_b0.onnx, ~15 MB) |

## Arquitectura y entrenamiento

El modelo es una red convolucional EfficientNet-B0 inicializada con pesos ImageNet de timm y afinada con una unica salida (un logit) para clasificacion binaria de retinopatia hipertensiva. La exportacion a ONNX devuelve dos tensores: `prob` (puntuacion cruda, sigmoide del logit, interpretada como score de ranking y no como probabilidad) y `cam` (Grad-CAM sobre la ultima capa convolucional, reescalado min-max a [0, 1]). El Grad-CAM se calcula en forma cerrada dentro del grafo y coincide con el Grad-CAM de PyTorch con un error de 6e-7.

El preprocesado consiste en recortar el borde negro (canal rojo por encima de 15, apertura 5 x 5, bounding box mas 4 px), redimensionar el lado corto a 224 con remuestreo bilineal de Pillow y aplicar un recorte central de 224. Se incluye un calibrador Platt ajustado solo sobre el split de validacion: `p = 1 / (1 + exp(-(0.5314 * logit(score) - 2.8250)))`.

Los datos de entrenamiento provienen de ODIR-5K (challenge ODIR-2019 de la Universidad de Pekin, via Kaggle): 6.304 fotografias de 3.330 pacientes tras un control de calidad, con particion por paciente. La etiqueta "H" corresponde a retinopatia hipertensiva diagnosticada a partir de la imagen; solo el 3 % de las fotografias son positivas (103 pacientes positivos).

## Capacidades

- Clasificacion binaria de imagenes de fondo de ojo para cambios visibles de retinopatia hipertensiva.
- Salida de score de ranking (`prob`) y mapa de atencion Grad-CAM (`cam`) en una sola pasada ONNX.
- Calibracion de probabilidades mediante funcion Platt ajustada en validacion.
- Inferencia en navegador mediante demo Space (las fotos no se suben a servidor).
- No soporta generacion de texto, codigo, matematicas, tool calling, agentes ni capacidades multilingues.
- No mide ni predice presion arterial: la etiqueta es el hallazgo visible en la foto.

## Casos de uso

- Cribado preliminar en investigacion oftalmologica: el modelo puede priorizar fotografias de fondo de ojo con posible retinopatia hipertensiva antes de la revision por un especialista, usando el score como ranking y el Grad-CAM para localizar las regiones relevantes.
- Herramientas de educacion y demostracion: la demo en navegador permite mostrar a estudiantes como un clasificador CNN detecta signos vasculares en retinografias sin infraestructura de servidor.
- Analisis retrospectivo de cohortes: sobre conjuntos ODIR-5K o similares, el modelo puede generar scores por imagen para estudiar asociaciones con variables clinicas, siempre con validacion externa.
- Integracion en pipelines de investigacion de imagen medica: al ser ONNX de 15 MB, se puede incrustar en scripts de Python o en aplicaciones web ligeras para procesar lotes de imagenes.
- Comparacion de tecnicas de interpretabilidad: el Grad-CAM embebido en el grafo permite evaluar tecnicas de explicabilidad en modelos medicos sin dependencias adicionales.
- Prototipado de sistemas de triaje en entornos con recursos limitados: el bajo coste computacional de EfficientNet-B0 a 224 x 224 permite ejecucion en CPU o en dispositivos modestos para experimentos de cribado.

## Benchmarks y rendimiento

| Test | Resultado |
|---|---|
| ODIR-5K held-out test (905 fotos, 476 pacientes, 15 positivos) | AUROC 0,843 [IC 95 % 0,727; 0,936]; baseline de edad y sexo 0,509 |
| Mismo test tras calibracion Platt | Brier score de 0,111 a 0,026; AUROC sin cambios |
| JSIEC (otro hospital, sin reentrenamiento; 15 fotos de retinopatia hipertensiva severa) | 0,816 frente a las otras 985; 0,993 frente a ojos normales; 0,689 frente a enfermedades de apariencia similar |

Los intervalos de confianza provienen de bootstrap a nivel de paciente (a nivel de imagen para JSIEC, que no tiene identificadores de paciente).

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el fichero ONNX ocupa ~15 MB y la entrada es 1 x 3 x 224 x 224, por lo que cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU, en GPUs integradas y en cualquier GPU consumer (RTX 3050, RTX 4090, etc.) sin restricciones practicas.
- Cabe en GPU consumer: si, en todas las actuales; tambien en navegador via ONNX Runtime Web segun la demo del autor.
- Opciones de despliegue: ONNX Runtime (Python, C++, web), la demo Space del autor; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia arquitectonica, EfficientNet-B0 es una CNN estandar de ~5,3 M de parametros ampliamente usada en clasificacion de imagen medica, pero no se dispone de comparativas publicadas en la model card frente a otros modelos de retinopatia hipertensiva.

## Limitaciones y advertencias

- La etiqueta es retinopatia hipertensiva visible en fotografias, no hipertension sistemica; el modelo no mide ni predice presion arterial.
- Muy pocos positivos: 15 pacientes positivos en cada uno de los splits de validacion y test.
- Falta de especificidad: en JSIEC, la oclusion de vena central de retina puntua tan alto como los casos verdaderos.
- Las probabilidades calibradas son bajas para todos los casos (tasa base del 3 %); deben compararse con esa tasa base.
- ODIR-5K no tiene licencia declarada; hay que revisar sus terminos antes de reutilizar los pesos.
- Modelo de investigacion, no dispositivo medico: no debe usarse en decisiones clinicas sin validacion regulatoria y externa.
- No se ha evaluado en poblaciones diversas ni en condiciones de adquisicion distintas a las de los conjuntos de entrenamiento y JSIEC.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anurag325/retinavasc-efficientnet-b0
- Demo Space: https://huggingface.co/spaces/anurag325/retinavasc-demo
- Repositorio GitHub (codigo, evaluacion y limitaciones): https://github.com/Anurag-YadavIIH/retinal-cardiovascular-risk
- Pesos ONNX en el repositorio: https://github.com/Anurag-YadavIIH/retinal-cardiovascular-risk/blob/main/docs/web/retinavasc_b0.onnx
