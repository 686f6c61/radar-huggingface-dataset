# mlboydaisuke/pyannote-segmentation-3.0-CoreML

## Resumen

Pyannote segmentation 3.0 Core ML es una conversion a formato Core ML del modelo `pyannote/segmentation-3.0`, desarrollado originalmente por el equipo de pyannote y convertido por Daisuke Majima (mlboydaisuke) para su ejecucion en dispositivo en iPhone, iPad y Mac. El modelo resuelve el problema de la segmentacion de voz y la identificacion de hablante (speaker diarization, es decir, "quien habla y cuando") sobre audio de 16 kHz mono procesado en segmentos de 10 segundos.

La relevancia de esta conversion radica en que lleva un modelo de diarizacion de referencia al ecosistema Apple sin dependencias de servidor: el paquete resultante ocupa 5 MB y tiene un pico de memoria de aproximadamente 200 MB, con soporte desde iOS 17.0. Al ser una conversion sin estado, toda la gestion de secuencias y buffers queda en manos del codigo Swift del integrador. Por su tamano y requisitos, esta pensado para aplicaciones moviles que necesitan procesamiento local de audio sin enviar datos a la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (arquitectura del modelo base `pyannote/segmentation-3.0`; conversion a Core ML) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | cuantizacion heredada del paquete Core ML (relacion `quantized` con el modelo base); precision concreta no disponible |
| Idiomas soportados | no disponible (el modelo opera sobre senal de audio, no sobre texto) |
| Licencia | MIT |
| Formato de pesos | Core ML (`.mlpackage` empaquetado en `.mlpackage.zip`, 5 MB) |

## Arquitectura y entrenamiento

No hay informacion detallada en la model card sobre la arquitectura interna del modelo base `pyannote/segmentation-3.0`, salvo la referencia al articulo arXiv:2310.13025. La conversion a Core ML se realizo con `coremltools` a partir de pyannote-audio, y la model card advierte de que el paquete se verifico con la configuracion `cpuAndGPU`: cambiar de unidad de computo puede alterar la numerica (desbordamiento en atencion FP16) o provocar fallos en la GPU. Durante la conversion se documentaron problemas de desbordamiento FP16, limites de buffer de la Neural Engine (ANE) y gestion de strides.

El modelo procesa audio de 16 kHz en estado mono y segmentos de 10 segundos. Los paquetes son stateless: el secuenciamiento y el almacenamiento en buffer deben implementarse en el codigo del cliente. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Deteccion de actividad de voz (voice activity detection, VAD) sobre audio de 16 kHz mono.
- Segmentacion de hablantes (quien habla y cuando) en segmentos de 10 segundos.
- Ejecucion en dispositivo (on-device) en iPhone, iPad y Mac con Core ML.
- Integracion directa en proyectos Swift/SwiftUI: el `.mlpackage` se compila en tiempo de build en Xcode o en tiempo de ejecucion con `MLModel.compileModel`.
- Configuracion de unidades de computo `cpuAndGPU` verificada para el paquete.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni procesamiento multilingue textual.

## Casos de uso

- Transcripcion de reuniones en el dispositivo: dividir el audio en segmentos de 10 segundos y anotar que hablante participa en cada tramo, de modo que la transcripcion resultante incluya etiquetas de hablante sin salir del dispositivo.
- Grabacion de entrevistas o podcasts en movil: el modelo permite generar marcas temporales de participacion de hablantes mientras se graba o al finalizar, con un pico de memoria de ~200 MB compatible con aplicaciones en segundo plano.
- Notas de voz y dictado en apps iOS: filtrar segmentos sin voz mediante la tarea VAD antes de enviar el audio a un motor de reconocimiento de voz, reduciendo el audio procesado.
- Deteccion de actividad vocal para ahorro de bateria: activar un pipeline de reconocimiento solo cuando el modelo detecta voz en un segmento de 10 segundos, evitando procesar silencio.
- Aplicaciones de accesibilidad para personas con problemas de audicion: resaltar visualmente en tiempo real que participante esta hablando en una conversacion capturada con el microfono del dispositivo.
- Analisis de llamadas y reuniones en Mac: integrar el paquete en una app nativa de escritorio para segmentar y etiquetar hablantes en grabaciones locales, con la ventaja de que los datos no se envian a servidores.
- Validacion en pipelines de desarrollo: usar el `sample_apps/DiarizationDemo` como referencia para verificar el comportamiento del modelo en un target SwiftUI antes de integrarlo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Pico de memoria de aproximadamente 200 MB durante la inferencia (dato de la model card).
- Tamano del paquete: 5 MB (`SpeakerSegmentation.mlpackage.zip`).
- Entorno minimo: iOS 17.0 o superior en iPhone/iPad; macOS compatible con Core ML.
- Unidades de computo: `cpuAndGPU` es la configuracion verificada; la model card advierte de que otras configuraciones pueden cambiar la numerica o fallar en GPU.
- No se especifican GPU, latencia ni throughput concretos en la informacion disponible.
- Despliegue: Core ML nativo en Apple (integracion en Xcode o compilacion en tiempo de ejecucion con `MLModel.compileModel`). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo de texto con pesos en GGUF/safetensors.

## Comparativa con modelos similares

| Modelo | Tarea | Formato | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pyannote/segmentation-3.0 | Segmentacion VAD / diarizacion | Pesos originales de pyannote | no disponible | no disponible | Hugging Face / pyannote-audio |
| mlboydaisuke/pyannote-segmentation-3.0-CoreML | Segmentacion VAD / diarizacion en dispositivo | Core ML (`.mlpackage`) | 5 MB | MIT | Hugging Face |
| Otros modelos comparables de diarizacion on-device | Diarizacion VAD | no disponible | no disponible | no disponible | no disponible |

Nota: la informacion disponible no permite comparar parametros, contexto ni rendimiento numerico con alternativas, por lo que no se incluyen cifras. La comparativa se limita a formato, tamano y licencia del modelo base y de la conversion.

## Limitaciones y advertencias

- La conversion es sin estado: el modelo no gestiona secuencias ni buffers; quien lo integra debe implementar el secuenciamiento y el buffering en Swift.
- La configuracion `cpuAndGPU` es la verificada; cambiar las unidades de computo puede producir diferencias numericas (desbordamiento en atencion FP16) o fallos en la GPU.
- Requiere iOS 17.0 o superior; no funciona en versiones anteriores del sistema operativo.
- No hay informacion sobre sesgos del modelo base ni sobre su comportamiento con distintos idiomas de audio, acentos o condiciones de ruido.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero no se documenta la precision de las predicciones de hablantes ni sus tasas de error.
- La licencia heredada es MIT, sin restricciones adicionales conocidas para uso comercial segun la informacion disponible; conviene verificar las condiciones de la licencia del modelo base `pyannote/segmentation-3.0`.
- No se dispone de datos sobre resolucion temporal de las predicciones, latencia por segmento ni numero maximo de hablantes detectables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/pyannote-segmentation-3.0-CoreML
- Modelo base: https://huggingface.co/pyannote/segmentation-3.0
- Articulo arXiv referenciado: https://arxiv.org/abs/2310.13025
- Repositorio pyannote-audio: https://github.com/pyannote/pyannote-audio
- Repositorio CoreML-Models: https://github.com/john-rocky/CoreML-Models
- Script de conversion: https://github.com/john-rocky/CoreML-Models/blob/master/conversion_scripts/convert_diarization.py
- Notas de conversion a Core ML: https://github.com/john-rocky/CoreML-Models/blob/master/docs/coreml_conversion_notes.md
- App de demostracion SwiftUI: https://github.com/john-rocky/CoreML-Models/tree/master/sample_apps/DiarizationDemo
- Models Zoo en App Store: https://apps.apple.com/app/id6762083207
- Coleccion Core ML Model Zoo: https://huggingface.co/collections/mlboydaisuke/core-ml-model-zoo-6a7078dc888e7b13efd35631
- Repositorio de peticiones on-device: https://github.com/john-rocky/on-device-requests
