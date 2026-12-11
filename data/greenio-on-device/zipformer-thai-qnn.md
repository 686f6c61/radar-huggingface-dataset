# GreenIO-On-Device/zipformer-thai-qnn

## Resumen

zipformer-thai-qnn es una version optimizada para el Hexagon NPU de Qualcomm del modelo de reconocimiento automatico del habla (ASR) en tailandes yfyeung/icefall-asr-gigaspeech2-th-zipformer-2024-06-20. Lo publica GreenIO-On-Device, un espacio de Hugging Face orientado a modelos preparados para ejecucion on-device, y esta pensado para desplegar ASR en castellano en plataformas Qualcomm concretas: QCS6490, QCS8275 y QCS9075.

El modelo parte de un zipformer entrenado sobre GigaSpeech2 en tailandes y se ha convertido al formato ONNX con cuantizacion A16W8 (activaciones de 16 bits, pesos de 8 bits) para aprovechar el acelerador Hexagon NPU mediante el runtime QNN. El objetivo es ofrecer transcripcion de voz local, sin conexion y con bajo consumo, en dispositivos embebidos y moviles.

Es relevante porque cubre un nicho poco habitual: ASR tailandes acelerado por NPU en hardware Qualcomm, con integracion pensada para sherpa-onnx. El repositorio ocupa 1,1 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer (transformer con atencion multi-escala), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ASR por segmentos; no se especifica ventana) |
| Tipos de cuantizacion | A16W8 (activaciones 16 bits, pesos 8 bits) para QNN |
| Idiomas soportados | tailandes (th) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (optimizado para QNN / Hexagon NPU) |

## Arquitectura y entrenamiento

El modelo base es un zipformer, una variante de transformer que aplica atencion y convolucion a multiples resoluciones temporales para reducir coste computacional en tareas de voz. El checkpoint original procede del proyecto icefall (k2-fsa) y se entreno sobre GigaSpeech2 en tailandes. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de ajuste fino adicionales.

La contribucion de esta version es la conversion a ONNX y la cuantizacion A16W8 para el Hexagon NPU de Qualcomm, con soporte para los SoC QCS6490, QCS8275 y QCS9075. Esta pensada para ejecutarse con sherpa-onnx sobre el runtime QNN. No se documentan innovaciones adicionales como decodificacion especulativa ni modos de razonamiento.

## Capacidades

- Reconocimiento automatico del habla en tailandes a partir de audio.
- Transcripcion on-device acelerada por NPU Qualcomm (Hexagon), con cuantizacion A16W8.
- Integracion con sherpa-onnx para pipelines de ASR en dispositivos embebidos.
- Ejecucion local sin conexion, orientada a bajo consumo en hardware QCS6490, QCS8275 y QCS9075.
- No se documentan capacidades de traduccion, diarizacion, tool calling, agentes ni vision.

## Casos de uso

- Transcripcion local en dispositivos embebidos: el modelo puede convertir audio tailandes a texto directamente en el dispositivo con NPU Qualcomm, sin enviar datos a la nube, lo que reduce latencia y mejora la privacidad.
- Asistentes de voz en movilidad: integrado via sherpa-onnx, permite dictado y comandos por voz en tailandes en equipos con QCS6490 o superiores.
- Subtitulado en tiempo real en kioscos o pantallas interactivas: al ejecutarse on-device con cuantizacion A16W8, encaja en escenarios de borde con recursos limitados.
- Atencion al cliente en dispositivos: transcripcion de conversaciones de voz en tailandes para su posterior procesamiento local o envio de texto a un backend.
- Logistica y field service: captura de notas de voz en tailandes en terminales rugged con SoC Qualcomm, sin dependencia de conectividad.
- Investigacion en ASR de bajos recursos: sirve como referencia de despliegue NPU para el modelo base yfyeung/icefall-asr-gigaspeech2-th-zipformer-2024-06-20.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma explicita; el repositorio ocupa 1,1 GB, lo que da una idea del orden de magnitud del modelo cuantizado.
- Hardware objetivo: SoC Qualcomm QCS6490, QCS8275 y QCS9075 con Hexagon NPU.
- GPU de escritorio: no es el objetivo del modelo; no se documenta soporte CUDA.
- Opciones de despliegue: sherpa-onnx con runtime QNN sobre Hexagon NPU.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Despliegue |
|---|---|---|---|---|---|
| zipformer-thai-qnn | no disponible | no disponible | th | Apache 2.0 | ONNX/QNN, Hexagon NPU |
| yfyeung/icefall-asr-gigaspeech2-th-zipformer-2024-06-20 | no disponible | no disponible | th | no disponible | PyTorch/icefall |
| Otros ASR tailandes on-device | no disponible | no disponible | th | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta tailandes; no esta entrenado para castellano ni otros idiomas.
- Al ser una conversion cuantizada, puede haber una perdida de precision respecto al modelo base en FP32, no cuantificada en la informacion disponible.
- Depende de hardware Qualcomm especifico (QCS6490, QCS8275, QCS9075); no es portable a otras plataformas sin reconversion.
- Riesgo de alucinacion y errores de transcripcion inherente a los modelos ASR, especialmente en audio ruidoso o con acentos no representados en GigaSpeech2.
- No se documentan sesgos especificos ni evaluaciones de robustez.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y de los datos de entrenamiento (GigaSpeech2) antes de produccion.
- No se publican benchmarks ni metricas de latencia, por lo que el rendimiento real en produccion debe validarse en el hardware objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/GreenIO-On-Device/zipformer-thai-qnn
- Modelo base: https://huggingface.co/yfyeung/icefall-asr-gigaspeech2-th-zipformer-2024-06-20
- Proyecto icefall (k2-fsa): https://github.com/k2-fsa/icefall
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
