# anguoyang/trocr-qcs6490

## Resumen

Esta ficha documenta un artefacto de medicion publicado por el usuario anguoyang bajo el identificador `anguoyang/trocr-qcs6490`. No se trata de un modelo entrenado desde cero ni de una variante con pesos propios, sino de un registro de rendimiento del modelo TrOCR (reconocimiento de texto manuscrito, arquitectura encoder-decoder) ejecutado sobre el SoC Qualcomm QCS6490 en el kit Dragonwing RB3 Gen 2 Vision Kit. El autor indica que el archivo `perf.yaml` de `qai-hub-models` 0.66.0 no contiene ninguna entrada para RB3 correspondiente a este modelo, por lo que esta publicacion cubre ese hueco.

La medicion reportada es un unico dato de perfil por grafo: 476,1 ms (476.150 microsegundos) de tiempo de inferencia estimado para una entrada de imagen de 1 x 3 x 384 x 384 píxeles (`pixel_values`), con salida de grafo encoder-decoder que incluye las salidas de KV-cache. El runtime empleado es QNN, con precision fp32 sobre ONNX y las opciones de compilacion por defecto de AI Hub, sin cuantizacion explicita.

La relevancia de la publicacion es metodologica y de despliegue en el borde: aporta una referencia reproducible de latencia para un modelo OCR en hardware Qualcomm de gama de borde, junto con el procedimiento de exportacion (incluido el detalle de que el primer intento fallo por alimentar las entradas en formato canal-ultimo NHWC y se corrigio solicitando formato canal-primero NCHW). No se publican pesos ni artefactos compilados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR: transformer encoder-decoder para reconocimiento de texto (manuscrito) en imagenes |
| Parametros totales | no disponible (el unico dato de tamano es el del ONNX exportado: 92.123.987 bytes) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible como opcion documentada; la medicion se realizo en fp32 ONNX sin cuantizacion explicita |
| Idiomas soportados | no disponible |
| Licencia | MIT (licencia del modelo upstream, segun la model card) |
| Formato de pesos | ONNX (exportado desde la definicion `trocr` de `qai-hub-models` 0.66.0); no se publican pesos en el repositorio |

## Arquitectura y entrenamiento

TrOCR es un modelo de reconocimiento optico de caracteres basado en una arquitectura transformer encoder-decoder: el encoder procesa la imagen de entrada y el decoder genera la secuencia de texto. La model card lo describe como "OCR (handwritten text recognition, encoder-decoder)" y especifica que el grafo de salida incluye las salidas de KV-cache, lo que es coherente con un decoder autoregresivo con cache de atencion.

No se proporciona informacion sobre el entrenamiento del modelo upstream: no hay datos de numero de tokens, composicion del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales. El unico detalle tecnico de proceso aportado es el de la exportacion a ONNX: el primer intento de la barrida fallo porque las entradas de muestra se alimentaron en formato NHWC (canal-ultimo), y se corrigio solicitando formato NCHW (canal-primero), tras lo cual la exportacion se completo sin cambios.

## Capacidades

- Reconocimiento de texto en imagenes, con enfasis en texto manuscrito, segun la descripcion del modelo upstream.
- Generacion de secuencias de texto a partir de una imagen de entrada de 384 x 384 píxeles (tensor `pixel_values` de forma 1 x 3 x 384 x 384).
- Decodificacion autoregresiva con KV-cache, dado que el grafo exportado expone las salidas de KV-cache.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): vision de entrada para OCR; no se documentan otras.

## Casos de uso

- Digitalizacion de formularios manuscritos en dispositivos de borde: el modelo puede ejecutarse sobre el QCS6490 con una latencia de perfil estimada de 476,1 ms por imagen de 384 x 384, lo que permite procesar documentos en local sin depender de la nube.
- Lectura de notas y registros de campo en equipos portatiles: al caber en un SoC de borde con runtime QNN, es adecuado para dispositivos con restricciones de conectividad donde se necesita reconocimiento de texto manuscrito offline.
- Automatizacion de archivo documental en kioscos o terminales industriales: la inferencia por grafo encoder-decoder con KV-cache permite integrar el reconocimiento en un pipeline de captura y transcripcion de etiquetas o albaranes.
- Benchmarking y seleccion de hardware para despliegue OCR: el dato publicado sirve como referencia para comparar el QCS6490 con otras plataformas antes de decidir donde desplegar un sistema de reconocimiento de texto.
- Validacion de pipelines de exportacion ONNX a QNN: el detalle documentado sobre el problema NHWC/NCHW y su correccion es directamente util para equipos que exporten modelos de vision a Qualcomm AI Hub.
- Prototipado de accesibilidad (lectura de documentos para personas con discapacidad visual) en dispositivos empotrados: la latencia subsegundo por imagen es compatible con un flujo de captura y lectura asistida.
- Control de calidad en lineas de produccion: lectura de marcajes manuscritos o impresos en piezas mediante una camara y el SoC, con procesamiento local y sin envio de imagenes a servidores externos.

## Benchmarks y rendimiento

La model card solo publica una medicion de rendimiento en hardware, no resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros). Los datos disponibles son:

| Metrica | Valor |
|---|---|
| Tiempo de inferencia estimado | 476,1 ms (476.150 us) |
| Entrada | 1 x 3 x 384 x 384 imagen (`pixel_values`) |
| Salida | grafo encoder-decoder con salidas de KV-cache |
| Dispositivo | Dragonwing RB3 Gen 2 Vision Kit (QCS6490) |
| Runtime | QNN |
| Precision | fp32 ONNX, opciones de compilacion por defecto de AI Hub (sin cuantizacion explicita) |
| Fecha de medicion | 2026-11-19 |
| IDs de trabajo | compilacion `jgkk1kqvg`, perfil `j5qdndreg` |

No se han publicado resultados de benchmarks de calidad (exactitud de reconocimiento, tasas de error de caracteres o palabras) en la informacion disponible. La propia model card advierte que el dato es una estimacion de perfil por grafo obtenida con `submit_inference_job(..., profile=True)` y `execution_summary.estimated_inference_time`, no una latencia de aplicacion de extremo a extremo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo se ejecuta sobre un SoC integrado (QCS6490) con runtime QNN, no sobre GPU discreta; no se detalla el consumo de memoria.
- GPU recomendadas: no aplica segun la informacion disponible; el dispositivo de referencia es el Dragonwing RB3 Gen 2 Vision Kit con QCS6490.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: Qualcomm AI Hub (exportacion y perfilado), runtime QNN sobre el QCS6490. No se documentan vLLM, llama.cpp, Ollama ni TGI, que ademas no son el objetivo de este artefacto.
- Latencia y throughput estimados: 476,1 ms por imagen de 384 x 384 en el perfil por grafo; no se reporta throughput ni latencia de extremo a extremo.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. La model card unicamente senala que el archivo `perf.yaml` de `qai-hub-models` 0.66.0 no contiene ninguna entrada para RB3 correspondiente a TrOCR, lo que convierte esta medicion en la primera publica para ese modelo en ese dispositivo. No hay datos de otros modelos OCR comparables en el material proporcionado.

## Limitaciones y advertencias

- La publicacion no incluye pesos ni artefactos compilados: solo numeros medidos y metodo. No es un modelo descargable para inferencia directa.
- El dato de 476,1 ms es una estimacion de perfil por grafo, no una latencia de aplicacion de extremo a extremo; no debe usarse como cifra de rendimiento en produccion sin validacion adicional.
- La medicion se hizo en fp32 sin cuantizacion explicita; los tiempos con cuantizacion (por ejemplo, int8) no estan documentados.
- No se dispone de datos de calidad de reconocimiento (CER/WER) ni de evaluacion en conjuntos de prueba, por lo que no se puede valorar la exactitud del modelo a partir de esta ficha.
- No se documentan sesgos conocidos, idiomas soportados ni limitaciones de contexto del modelo upstream.
- La licencia del modelo upstream es MIT segun la model card, pero la licencia del propio repositorio `anguoyang/trocr-qcs6490` figura como "no disponible" en los metadatos de Hugging Face; conviene verificar los terminos antes de un uso comercial.
- El procedimiento de exportacion requiere entradas en formato NCHW; alimentar en NHWC provoca fallo de exportacion, segun se documenta.
- La model card incluye un enlace de solicitud de evaluacion a un dominio externo (forwarddeployedge.com); es material del autor y no forma parte de la ficha tecnica.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anguoyang/trocr-qcs6490
- Coleccion de modelos medidos qcs-model-zoo: https://github.com/anguoyang/qcs-model-zoo
- Seguimiento de la barrida qcs-bench: https://github.com/anguoyang/qcs-bench
- Solicitudes de evaluacion (enlace del autor): https://forwarddeployedge.com/solutions/evaluation/
