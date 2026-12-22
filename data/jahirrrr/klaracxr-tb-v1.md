# Jahirrrr/KlaraCXR-TB-v1

## Resumen

KlaraCXR-TB-v1 (publicado como KlaraCXR-TB-v1.1) es un pipeline de cribado de tuberculosis en radiografias de torax desarrollado por el usuario Jahirrrr y distribuido en Hugging Face bajo licencia Apache 2.0. No es un modelo de lenguaje, sino un sistema de vision por computador compuesto por dos redes ONNX: un segmentador pulmonar destilado MobileNetV3-Small UNet de 6,00 MiB y un clasificador ConvNeXt de 106,22 MiB. El conjunto pesa 112,22 MiB y se ejecuta en CPU sin dependencia de PyTorch ni llamadas de red salientes.

El pipeline procesa imagenes PNG, JPG y DICOM nativos de 12/16 bits, aplica segmentacion del campo pulmonar, recorte con margen del 8 %, normalizacion CLAHE y clasificacion con test-time augmentation por volteo horizontal 2x. Segun la model card, la latencia extremo a extremo en CPU pura es de 833,5 ms por imagen, una mejora de 8,8x respecto a la version v1.0.

Es relevante porque propone un cribado offline de bajo coste para entornos con recursos limitados, con evaluacion zero-shot en cohortes externas de Estados Unidos, India, Pakistan y Bielorrusia. Se trata de una Research Preview sin registro como dispositivo medico (FDA, CE o Kemenkes RI NIE).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: segmentador MobileNetV3-Small UNet + clasificador ConvNeXt (variante no especificada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | FP32 (ambos modelos ONNX en fp32) |
| Idiomas soportados | no disponible (modelo de vision, sin entrada de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`klaracxr_lung_roi_lite_fp32.onnx`, `klaracxr_tb_v1_convnext_fp32.onnx`) |

## Arquitectura y entrenamiento

El sistema consta de dos modelos ONNX encadenados de forma determinista. La primera etapa, `klaracxr_lung_roi_lite_fp32.onnx` (6,00 MiB), es un UNet basado en MobileNetV3-Small destilado que segmenta el campo pulmonar a 256x256 y recorta la imagen a resolucion completa con un margen del 8 %. La segunda etapa, `klaracxr_tb_v1_convnext_fp32.onnx` (106,22 MiB), es un clasificador ConvNeXt que recibe la region pulmonar normalizada con CLAHE (`clipLimit=2.0`, `tileGridSize=8x8`), redimensionada a 384x384, y aplica test-time augmentation con volteo horizontal 2x.

La decodificacion DICOM nativa gestiona `RescaleSlope`/`RescaleIntercept`, inversion `MONOCHROME1` y ventana de intensidad `[0.5 %, 99.5 %]`. El dataset citado en las etiquetas es `raddar/tuberculosis-chest-xrays-shenzhen`. No se detallan en la informacion disponible el numero de tokens ni el regimen de entrenamiento (no aplica), ni el numero de imagenes de entrenamiento, la composicion exacta del dataset ni si hubo tecnicas de aumento especificas mas alla del TTA en inferencia. La metrica declarada es ROC-AUC.

## Capacidades

- Clasificacion binaria de tuberculosis en radiografias de torax.
- Segmentacion del campo pulmonar y recorte automatico con margen del 8 %.
- Lectura de DICOM nativo de 12/16 bits con gestion de `RescaleSlope`/`RescaleIntercept` e inversion `MONOCHROME1`.
- Entrada en formatos PNG, JPG y DICOM.
- Preprocesado integrado: ventana de intensidad `[0.5 %, 99.5 %]` y normalizacion CLAHE.
- Test-time augmentation con volteo horizontal 2x.
- Inferencia offline en CPU con ONNX Runtime, sin dependencia de PyTorch ni llamadas de red.
- No dispone de tool calling, generacion de texto, capacidades multilingues ni agentes multi-paso.

## Casos de uso

- Cribado offline en centros remotos: el pipeline se ejecuta en CPU en 833,5 ms por imagen sin conexion, lo que permite desplegarlo en equipos modestos de unidades de salud con conectividad intermitente.
- Triaje previo a lectura radiologica: el clasificador puede priorizar radiografias con mayor probabilidad de tuberculosis para que el radiologo las revise primero, reduciendo el tiempo hasta el diagnostico en cohortes grandes.
- Prototipado de software clinico: al distribuirse como ONNX Runtime sin PyTorch, se integra facilmente en aplicaciones de escritorio o servicios locales para validar flujos de cribado antes de un estudio prospectivo.
- Auditoria de rendimiento en cohortes locales: el pipeline permite reproducir la evaluacion zero-shot sobre datos propios y comparar AUC-ROC y especificidad a sensibilidad del 90 % frente a los umbrales WHO TPP.
- Investigacion en vision medica: sirve como linea base reproducible para estudiar generalizacion entre paises y dominios (DICOM nativo frente a JPG, resolucion degradada, controles normales hospitalarios).
- Formacion y docencia: el codigo y los pesos permiten ilustrar un pipeline completo de preprocesado DICOM, segmentacion y clasificacion en asignaturas de imagen medica.
- Integracion en sistemas de informacion hospitalaria: al aceptar DICOM nativo, puede conectarse a un PACS local para procesar estudios sin conversion previa.

## Benchmarks y rendimiento

Evaluacion zero-shot en 5.330 radiografias no vistas, con intervalos de confianza por bootstrap de 1.000 remuestreos. Cohorte de validacion externa con AUC-ROC (n=4.024):

| Cohorte | AUC-ROC (IC 95 %) | Especificidad @ 90 % sens (IC 95 %) | WHO TPP (>= 70 %) |
|---|---|---|---|
| DB India (n=122, DICOM nativo) | 0,9444 [0,9053; 0,9778] | 80,0 % [58,6 %; 93,2 %] | Cumple |
| Montgomery County, EE. UU. (n=138, PNG) | 0,9231 [0,8746; 0,9632] | 75,0 % [45,7 %; 89,7 %] | Cumple |
| DA India (n=156, JPG) | 0,8634 [0,8009; 0,9151] | 56,4 % [43,4 %; 74,0 %] | Por debajo del 70 % |
| India DA + DB combinado (n=278) | 0,8841 [0,8407; 0,9222] | 58,8 % [40,4 %; 76,5 %] | no disponible en el extracto |

La model card menciona ademas una auditoria estratificada de patologia pulmonar no tuberculosa en TBX11K, una prueba de estres con baja resolucion en Pakistan Hospital TB (Mendeley V2) y una prueba cruzada de dominio en Belarus TB y controles normales de RSNA, pero los resultados numericos de esas cohortes no aparecen en la informacion proporcionada.

Rendimiento de inferencia declarado: 833,5 ms por imagen extremo a extremo en CPU pura, frente a 7.349,5 ms en v1.0 (mejora de 8,8x). Huella total de 112,22 MiB, un 68,5 % menor que v1.0.

## Requisitos de hardware

- VRAM: no aplica; el pipeline esta disenado para ejecutarse en CPU con ONNX Runtime. La huella en disco es de 112,22 MiB.
- GPU recomendadas: no se especifican; al ser modelos ONNX, podrian ejecutarse en GPU mediante ONNX Runtime con proveedores CUDA o TensorRT, pero no hay datos publicados.
- Cabe en cualquier equipo de consumo: el requisito principal es CPU con soporte para ONNX Runtime; no se indica RAM minima.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), integracion en aplicaciones Python o servicios locales; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia: 833,5 ms por imagen en CPU pura segun el autor; no se publica throughput agregado ni latencia en GPU.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas directas con otros modelos de cribado de tuberculosis en radiografia de torax. Los unicos datos de referencia son los umbrales WHO TPP (especificidad >= 70 % a sensibilidad del 90 %), que el modelo cumple en las cohortes DB India y Montgomery County y no cumple en DA India. No se dispone de datos de parametros, contexto ni licencia de alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un dispositivo medico registrado (FDA, CE ni Kemenkes RI NIE); no debe usarse para diagnostico clinico autonomo ni gestion de pacientes sin validacion prospectiva local y aprobacion regulatoria.
- En la cohorte DA India (JPG) la especificidad a sensibilidad del 90 % es del 56,4 %, por debajo del umbral WHO TPP del 70 %, lo que indica degradacion en imagenes JPG de baja calidad.
- La evaluacion es zero-shot; no se informa de ajuste fino en las cohortes externas.
- El dataset de entrenamiento citado es Shenzhen; la generalizacion a otras poblaciones y equipos esta sujeta a variabilidad de dominio.
- Riesgo de sesgo por diferencias entre hospitales, marcas de escaner y protocolos de adquisicion; el pipeline intenta mitigarlo con segmentacion y recorte, pero no se cuantifica el sesgo residual.
- Licencia Apache 2.0: permite uso comercial, pero la propia model card restringe el uso a investigacion, educacion y prototipado de software.
- No se publican datos de calibracion de probabilidades ni de umbrales operativos recomendados.
- No se dispone de informacion sobre sesgos por edad, sexo u origen etnico de los pacientes.

## Enlaces

- Hugging Face: https://huggingface.co/Jahirrrr/KlaraCXR-TB-v1
- Dataset citado: https://huggingface.co/datasets/raddar/tuberculosis-chest-xrays-shenzhen
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados al modelo.
