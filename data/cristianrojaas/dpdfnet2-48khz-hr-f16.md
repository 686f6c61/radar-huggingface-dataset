# CristianRojaas/dpdfnet2-48khz-hr-f16

## Resumen

`dpdfnet2-48khz-hr-f16` es una conversion a safetensors en precision de 16 bits de los pesos del modelo `dpdfnet2_48khz_hr` de [Ceva-IP/DPDFNet](https://huggingface.co/Ceva-IP/DPDFNet), una red de mejora de voz que elimina el ruido de fondo en grabaciones fullband de 48 kHz. El modelo original lo desarrolla Ceva-IP y esta descrito en el articulo arXiv 2512.16420; el repositorio aqui presentado, mantenido por CristianRojaas, es una obra derivada que solo cambia el formato y la precision de los pesos, sin reentrenar ni modificar la red.

Resuelve un problema concreto de procesado de audio: la supresion de ruido en senales de voz de banda completa (48 kHz), un escenario habitual en telefonia VoIP de alta calidad, grabacion de podcast, conferencias y pipelines de voz para asistentes. Con aproximadamente 2,58 millones de parametros, es un modelo muy ligero, disenado para ejecutarse en tiempo real y en hardware modesto, incluidos procesadores moviles o integrados.

Es relevante ahora porque el original solo se distribuye como grafo ONNX, mientras que esta version expone los pesos en safetensors con nombres y formas de PyTorch, lo que permite integrar la red en codigo propio, como hace [AI-Voice-InterConnector](https://github.com/CristianRojas-SoftwareEngineer/AI-Voice-InterConnector). La conversion es reproducible y verificable mediante SHA-256, y las diferencias de audio respecto al ONNX original quedan por debajo de -70 dB respecto a la senal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de mejora de voz especifica de dominio (DPDFNet), con capas densas por grupos, celdas recurrentes tipo GRU, convoluciones y normalizacion en frecuencia (dominio ERB); detalles completos en el articulo arXiv 2512.16420 |
| Parametros totales | 2.582.609 (2.556.032 en F16 + 26.577 en F32) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de audio); ventana y salto de procesamiento en metadatos del archivo |
| Tipos de cuantizacion | F16 para matrices de capas densas, recurrentes y convoluciones de mezcla de canales; F32 para sesgos, normalizaciones, escalas por canal y convoluciones restantes |
| Idiomas soportados | no disponible (procesado de audio independiente del idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (63 tensores F16, 105 tensores F32) |

## Arquitectura y entrenamiento

DPDFNet es una arquitectura de supresion de ruido orientada a voz fullband a 48 kHz. La red combina capas densas por grupos, celdas recurrentes (GRU con puertas ordenadas como en `torch.nn.GRU`: olvido, actualizacion y candidato), convoluciones y modulos de normalizacion en el dominio de bandas ERB (`erb_norm`, `erb_dec`, `spec_norm`). Las convoluciones llevan incorporada su normalizacion por lotes, tal como aparecian en el grafo ONNX original. La frecuencia de muestreo, la ventana y el salto de procesamiento se almacenan como metadatos del archivo safetensors.

No se dispone de informacion sobre el corpus de entrenamiento, el numero de tokens o muestras, ni sobre el uso de tecnicas de ajuste por refuerzo o preferencias. El repositorio no reentrena el modelo: es una conversion directa del archivo `onnx/dpdfnet2_48khz_hr.onnx` (revision `dd6818d00f50c836fed43a6243ebe49116de5964`, SHA-256 `7f0575a5cec0ba4ffd8f8bd657e06d007e4ccdd955d76faab922b9d3291dc14b`) a pesos en PyTorch safetensors. La fidelidad de la conversion se valido comparando el audio resultante con el del ONNX Runtime original: la diferencia queda mas de 70 dB por debajo de la senal en dos grabaciones con ruido.

## Capacidades

- Supresion de ruido de fondo en voz grabada a 48 kHz (fullband), con salida audio-a-audio.
- Eliminacion de ruido en tiempo real con un modelo de solo ~2,58 M de parametros.
- Procesado independiente del idioma: actua sobre la senal, no sobre transcripcion o semantica.
- Ejecucion en codigo propio: los pesos estan en safetensors con nombres y formas de PyTorch, listos para cargar en un grafo definido por el usuario.
- Metadatos de audio embebidos (frecuencia de muestreo, ventana y salto) para configurar el pipeline de inferencia.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: sus capacidades se limitan al procesado de audio.

## Casos de uso

- Telefonia VoIP y videoconferencia en alta calidad: aplicar el modelo como etapa de preprocesado sobre la senal de 48 kHz antes de codificarla, reduciendo ruido de fondo ambiental sin penalizar la inteligibilidad.
- Limpieza de grabaciones para podcast y cursos: procesar por lotes archivos WAV de 48 kHz para eliminar zumbidos, ventilacion o trafico antes de la edicion final.
- Pipelines de reconocimiento automatico del habla (ASR) y biometria de voz: usar la salida limpia como entrada de un motor ASR o de verificacion de hablante para mejorar la tasa de error en entornos ruidosos.
- Aplicaciones de escritorio y moviles autoalojadas: al tener 2,58 M de parametros y pesos en F16, el modelo puede integrarse en clientes nativos que ejecutan la red en CPU sin depender de servicios en la nube.
- Captura de voz en entornos industriales o de campo: grabaciones en entornos con maquinaria o viento se limpian antes de almacenarse, con una diferencia de audio inferior a -70 dB respecto a la referencia ONNX.
- Integracion en asistentes de voz locales con captura de microfono: el modelo se aplica en la ruta de audio antes de pasar la senal a un sistema de transcripcion o sintesis, como demuestra el proyecto AI-Voice-InterConnector.
- Procesado embebido en tiempo real: por su tamano reducido, es adecuado para dispositivos con recursos limitados donde no cabe un modelo de mejora de voz de mayor escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la fidelidad de la conversion: en dos grabaciones con ruido, la diferencia de audio respecto al modelo ONNX original queda mas de 70 dB por debajo de la senal.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra oficial; con 2,58 M de parametros y pesos F16 + F32 el consumo de memoria es del orden de decenas de MB, por lo que cabe practicamente en cualquier dispositivo.
- GPU recomendadas: no disponible; el modelo es lo bastante pequeno para ejecutarse en CPU, GPU consumer o aceleradores integrados.
- Cabe en GPU consumer: si, en cualquier GPU consumer actual e incluso en hardware sin GPU dedicada (CPU de escritorio, movil o DSP).
- Opciones de despliegue: el repositorio contiene solo pesos y no el grafo. Para ONNX Runtime, TensorFlow Lite o PyTorch hay que acudir al repositorio original `Ceva-IP/DPDFNet`; para ejecucion con codigo propio se carga `model.safetensors` (ver AI-Voice-InterConnector).
- Latencia y throughput estimados: no disponible. El modelo original esta disenado para procesado en tiempo real de audio a 48 kHz.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `dpdfnet2-48khz-hr-f16` (este) | 2,58 M | no aplica (audio) | Apache-2.0 | safetensors, solo pesos | Conversion F16/F32 del ONNX; requiere grafo propio o del original |
| `Ceva-IP/DPDFNet` (original) | 2,58 M (mismo modelo) | no aplica (audio) | Apache-2.0 | ONNX y repositorio GitHub | Modelo fuente, con grafo y codigo |
| Otros modelos de supresion de ruido de codigo abierto (p. ej. DeepFilterNet, RNNoise) | no disponible en la informacion proporcionada | no aplica (audio) | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | No se dispone de datos comparativos verificados en la informacion proporcionada |

La comparativa con alternativas externas no puede completarse con datos verificados a partir de la informacion disponible; se indican como "no disponible" en lugar de estimar cifras.

## Limitaciones y advertencias

- Solo contiene pesos, no el grafo de inferencia: para usarlo con ONNX Runtime, TensorFlow Lite o PyTorch hay que acudir al repositorio original `Ceva-IP/DPDFNet`o reconstruir la arquitectura.
- La conversion es derivada y no oficial: cualquier problema de integracion debe contrastarse con el modelo original.
- Licencia Apache-2.0: permite uso comercial, siempre que se conserve el aviso de atribucion a Ceva-IP y la licencia.
- No hay informe de sesgos, alucinacion ni comportamiento en dominios especificos; para audio, el riesgo es de artefactos o distorsion residual en escenarios distintos a los de entrenamiento.
- El rendimiento del modelo no ha sido validado con benchmarks publicados en esta informacion; la unica garantia es la fidelidad a -70 dB respecto al ONNX original.
- No se han publicado datos sobre idiomas, condiciones acusticas de entrenamiento ni limites de frecuencia o nivel de senal.

## Enlaces

- Hugging Face: https://huggingface.co/CristianRojaas/dpdfnet2-48khz-hr-f16
- Modelo original: https://huggingface.co/Ceva-IP/DPDFNet
- Codigo original: https://github.com/ceva-ip/DPDFNet
- Articulo: https://arxiv.org/abs/2512.16420
- Proyecto que consume estos pesos: https://github.com/CristianRojas-SoftwareEngineer/AI-Voice-InterConnector
- Formato safetensors: https://github.com/huggingface/safetensors
