# anguoyang/deeplabv3-plus-mobilenet-qcs6490

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino una ficha de medicion independiente del modelo de segmentacion semantica DeepLabV3+ con backbone MobileNet, ejecutado sobre el SoC Qualcomm QCS6490 en la placa Dragonwing RB3 Gen 2 Vision Kit. Lo publica el usuario anguoyang como parte de una coleccion de benchmarks propios (qcs-model-zoo / qcs-bench) que mide 28 modelos de 14 categorias bajo un protocolo uniforme.

El aporte concreto es un punto de referencia en precision fp32 (ONNX exportado desde qai-hub-models 0.66.0, con opciones de compilacion por defecto de AI Hub y sin cuantizacion explicita), que complementa las cifras ya publicadas en el perf.yaml upstream para variantes cuantizadas (por ejemplo, w8a8 TFLite a 16,8 ms). La medicion obtenida es de 154,7 ms de tiempo de inferencia estimado para una entrada de 1 x 3 x 520 x 520 pixeles, con salida de mascara de clases por pixel de tamano espacial dinamico.

Es relevante para desarrolladores que despliegan vision por computador en edge: permite comparar el coste real de fp32 frente a cuantizacion en el mismo hardware y runtime (QNN), y documenta un fallo de exportacion reproducible (entrada canal-ultimo NHWC frente a canal-primero NCHW) que afecta a la exportacion de este modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepLabV3+ con backbone MobileNet (segmentacion semantica) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 1 x 3 x 520 x 520) |
| Tipos de cuantizacion | fp32 ONNX medido en esta ficha; upstream reporta variantes cuantizadas (w8a8 TFLite) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT (licencia del modelo upstream); la ficha publica solo numeros y metodo, sin pesos ni artefactos compilados |
| Formato de pesos | ONNX (23.315.344 bytes) exportado desde qai-hub-models 0.66.0; no se distribuyen pesos en el repositorio |

## Arquitectura y entrenamiento

DeepLabV3+ es una arquitectura de segmentacion semantica que combina un encoder con modulos ASPP (Atrous Spatial Pyramid Pooling) para capturar contexto a multiples escalas y un decoder ligero que refina los bordes fusionando caracteristicas de bajo nivel. En esta variante el backbone es MobileNet, orientado a eficiencia computacional en dispositivos moviles y edge.

La ficha no documenta datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de ajuste como RLHF o DPO, porque no se trata de un modelo generativo. La innovacion tecnica destacable de esta publicacion es metodologica: perfilado de un solo grafo mediante la API de Qualcomm AI Hub (submit_inference_job con profile=True), tomando execution_summary.estimated_inference_time como metrica. Se documenta tambien que la exportacion fallo inicialmente al alimentar entradas en formato NHWC y se corrigio solicitando NCHW.

## Capacidades

- Segmentacion semantica densa: genera una mascara de clase por pixel con tamano espacial dinamico.
- Entrada de imagen RGB de 520 x 520 pixeles (tensor 1 x 3 x 520 x 520).
- Ejecucion en runtime QNN sobre el SoC Qualcomm QCS6490 (Dragonwing RB3 Gen 2).
- Perfilado de inferencia por grafo mediante Qualcomm AI Hub.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, soporte de agentes ni capacidades multilingues.
- No dispone de modo de razonamiento ni de entradas de audio.

## Casos de uso

- Segmentacion de escenas en camaras edge: el modelo clasifica cada pixel de una imagen de 520 x 520 en el propio dispositivo QCS6490, lo que permite separar cielo, vegetacion, carretera o personas sin enviar video a la nube.
- Robotica movil y navegacion: la mascara por pixel alimenta modulos de evitacion de obstaculos o de identificacion de superficie transitable en robots con SoC QCS6490, con una estimacion de 154,7 ms por fotograma en fp32.
- Vision industrial en linea de produccion: inspeccion de defectos o segmentacion de piezas en camaras conectadas a una RB3 Gen 2, usando la salida de mascara para medir areas o detectar anomalias.
- Agricultura de precision: segmentacion de cultivos frente a suelo y malas hierbas en dispositivos de campo alimentados por bateria, donde el coste de fp32 frente a w8a8 (16,8 ms) determina si se cumple el presupuesto de fotogramas.
- Seleccion de precision en despliegues edge: la ficha sirve para decidir entre fp32 (154,7 ms) y variantes cuantizadas w8a8 TFLite (16,8 ms segun el perf.yaml upstream) en funcion de la tolerancia a perdida de precision.
- Reproduccion de benchmarks de terceros: el metodo documentado (exportacion ONNX desde qai-hub-models 0.66.0, compilacion por defecto de AI Hub, perfil de un solo grafo) permite replicar la medicion en otro hardware o con otras opciones de compilacion.
- Integracion en pipelines de vision con preprocesado NCHW: el aviso sobre el fallo de exportacion con NHWC evita errores de integracion al convertir modelos de segmentacion a ONNX para AI Hub.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tiempo de inferencia estimado | 154,7 ms (154.726 us) |
| Entrada | 1 x 3 x 520 x 520 imagen |
| Salida | mascara de clases por pixel (tamano espacial dinamico) |
| Dispositivo | Dragonwing RB3 Gen 2 Vision Kit (QCS6490) |
| Runtime | QNN |
| Precision | fp32 ONNX, opciones de compilacion por defecto de AI Hub (sin cuantizacion explicita) |
| Fecha de medicion | 2026-11-19 |
| Referencia upstream cuantizada | w8a8 TFLite a 16,8 ms (perf.yaml 0.66.0) |

La cifra es una estimacion de perfil por grafo (execution_summary.estimated_inference_time), no una latencia de aplicacion de extremo a extremo. No es directamente comparable con las entradas cuantizadas del perf.yaml upstream. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo se ejecuta en el SoC QCS6490 con runtime QNN, no en GPU de escritorio.
- GPU recomendadas: no aplica; hardware objetivo es Qualcomm QCS6490 (Dragonwing RB3 Gen 2 Vision Kit).
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: runtime QNN mediante Qualcomm AI Hub (compilacion y perfilado con submit_inference_job); exportacion a ONNX desde qai-hub-models 0.66.0; variantes cuantizadas w8a8 en TFLite segun el perf.yaml upstream.
- Latencia y throughput estimados: 154,7 ms por inferencia en fp32 ONNX sobre QCS6490; 16,8 ms para la variante w8a8 TFLite reportada upstream. No se especifica throughput agregado ni latencia de extremo a extremo.
- Artefactos de compilacion: IDs de job de compilacion jpr7rdm0g y de perfilado jp2z1dqrp.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepLabV3+ MobileNet (esta ficha, fp32 ONNX) | no disponible | 1 x 3 x 520 x 520 | 154,7 ms en QCS6490 (QNN) | MIT (upstream) | Numeros y metodo publicados; sin pesos |
| DeepLabV3+ MobileNet (w8a8 TFLite, upstream) | no disponible | no disponible | 16,8 ms en RB3 (perf.yaml 0.66.0) | MIT (upstream) | Referencia en perf.yaml de qai-hub-models |
| Otras variantes de la barrida qcs-model-zoo | no disponible | no disponible | no disponible | no disponible | 28 modelos, 14 categorias, protocolo uniforme |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas de segmentacion como DeepLabV3+ con backbone ResNet, SegFormer o MobileSAM.

## Limitaciones y advertencias

- La ficha no publica pesos ni artefactos compilados; solo numeros medidos y metodo, por lo que no es un repositorio desplegable directamente.
- La medicion es una estimacion de perfil por grafo, no una latencia de aplicacion de extremo a extremo; el rendimiento real en produccion puede diferir.
- La cifra fp32 no es comparable con las entradas cuantizadas del perf.yaml upstream (w8a8 TFLite a 16,8 ms), ya que el protocolo y la precision difieren.
- La exportacion a ONNX falla si se alimentan entradas en formato NHWC; es necesario solicitar NCHW.
- No se documentan sesgos, riesgo de alucinacion ni limitaciones de idioma porque no es un modelo de lenguaje.
- La licencia MIT corresponde al modelo upstream; la ficha en si solo publica mediciones y metodo.
- No se especifican requisitos de memoria, consumo energetico ni temperaturas de operacion para el QCS6490.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no declara pipeline ni idiomas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anguoyang/deeplabv3-plus-mobilenet-qcs6490
- Coleccion de modelos medidos: https://github.com/anguoyang/qcs-model-zoo
- Seguimiento de la barrida de benchmarks: https://github.com/anguoyang/qcs-bench
- Solicitudes de evaluacion: https://forwarddeployedge.com/solutions/evaluation/
