# mlboydaisuke/DAC-16kHz-OpenVINO

## Resumen

DAC-16kHz-OpenVINO es una conversión del códec neuronal de audio DAC (Descript Audio Codec) a 16 kHz, empaquetada en formato OpenVINO IR y ONNX por el usuario mlboydaisuke. No se trata de un modelo de lenguaje, sino de un códec de audio neuronal: un encoder que comprime audio PCM de 16 kHz en un espacio latente discreto y un decoder que lo reconstruye. El paquete incluye además blobs precompilados para la NPU de Intel (Intel AI Boost), lo que permite ejecutar el códec en aceleradores de bajo consumo integrados en portátiles y mini-PC con procesadores Core Ultra.

El modelo base es DAC-16kHz-LiteRT, del mismo autor, del que hereda los pesos. La conversión se realizó con tf2onnx 1.17.0 (opset 17) a partir de los ficheros .tflite originales, y los blobs de NPU se compilaron con OpenVINO 2026.4.1 y el driver de NPU de Intel 32.0.100.4841. El encoder transforma 1 segundo de audio a 16 kHz en un latente de forma [1, 1024, 50], y el decoder convierte ese latente en 15.992 muestras de audio.

La relevancia de este paquete es de ingeniería de despliegue: ofrece tiempos de inferencia medidos de forma reproducible en NPU, iGPU, GPU discreta y CPU, con verificación numérica frente a la referencia en CPU. En una NPU de Core Ultra 9 386H el encoder tarda 23,91 ms y el decoder 59,10 ms por segundo de audio, lo que lo hace viable para aplicaciones de compresión y reconstrucción de voz en tiempo real en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Códec de audio neuronal DAC (encoder convolucional y decoder con RVQ); dos grafos separados: encoder y decoder (deconly_zs) |
| Parametros totales | no disponible (tamaño de pesos: encoder 86.354.740 bytes ONNX, decoder 209.727.641 bytes ONNX) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de 1 s de audio a 16 kHz, latente de salida [1, 1024, 50] |
| Tipos de cuantizacion | fp32 (pesos de OpenVINO IR), fp16 (grafos ONNX y blobs de NPU), blobs precompilados para NPU Intel |
| Idiomas soportados | no disponible (códec de audio, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17), OpenVINO IR (.xml + .bin), blobs de NPU Intel (.blob) |

## Arquitectura y entrenamiento

La arquitectura corresponde a DAC (Descript Audio Codec), un códec neuronal de audio con encoder convolucional que proyecta la señal PCM en un latente continuo y un cuantizador residual vectorial (RVQ) que discretiza ese latente en códigos. En este paquete el RVQ no forma parte de los grafos exportados: se ejecuta en CPU con el fichero `dac_rvq.bin` del repositorio base DAC-16kHz-LiteRT. El decoder recibe el latente y reconstruye la forma de onda de 15.992 muestras por segundo de audio.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens o muestras de audio, ni sobre si se aplicaron técnicas de refinamiento posteriores. La model card se centra exclusivamente en el proceso de conversión y en la metodología de medición: conversión de .tflite a ONNX con tf2onnx 1.17.0 (opset 17), generación de IR de OpenVINO con pesos fp32 y compilación de blobs para la NPU Intel con OpenVINO 2026.4.1 y driver 32.0.100.4841. La innovación técnica destacable es el empaquetado multi-backend con blobs precompilados y verificación de fidelidad numérica frente a la referencia en CPU.

## Capacidades

- Compresión de audio: convierte 1 segundo de audio PCM a 16 kHz en un latente de forma [1, 1024, 50].
- Reconstrucción de audio: el decoder genera 15.992 muestras por segundo de audio a partir del latente.
- Tokenización discreta mediante RVQ ejecutado en CPU con `dac_rvq.bin` (fuera de los grafos exportados).
- Ejecución en NPU Intel (Intel AI Boost), iGPU Intel, GPU NVIDIA (CUDA EP) y CPU.
- Exportación a ONNX y OpenVINO IR, con blobs de NPU precompilados para importación directa.
- Verificación numérica documentada: comparación por coseno frente a la salida de referencia en CPU.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües de texto: es un códec de audio, no un modelo generativo de lenguaje.

## Casos de uso

- Compresión de voz para transmisión en tiempo real: el encoder tarda 23,91 ms por segundo de audio en la NPU de un Core Ultra 9 386H, lo que permite codificar flujos de voz en aplicaciones de VoIP o videoconferencia sin ocupar la CPU.
- Preprocesado para pipelines de modelos de audio: el latente [1, 1024, 50] y los códigos RVQ sirven como representación intermedia para modelos de síntesis, reconocimiento o generación de audio que operen sobre tokens discretos.
- Reconstrucción de audio en el dispositivo: el decoder en NPU (59,10 ms por segundo de audio) permite reproducir audio decodificado en portátiles y equipos con Core Ultra sin GPU dedicada.
- Procesamiento por lotes en servidores sin GPU: la ejecución en CPU con ONNX Runtime (79,90 ms encoder, 578,78 ms decoder por segundo de audio) es adecuada para tareas offline donde la latencia no es crítica.
- Integración en aplicaciones de escritorio Windows: los blobs de NPU y el IR de OpenVINO simplifican el despliegue en equipos con Intel AI Boost, con carga del blob en 0,03 s (encoder) y 0,07 s (decoder).
- Evaluación comparativa de backends de inferencia: las tablas de latencia y verificación numérica del repositorio permiten decidir entre NPU, iGPU, GPU CUDA y CPU para un mismo modelo de audio.
- Prototipado en dispositivos móviles: los mismos ficheros ONNX se han perfilado en la NPU de Snapdragon X2 Elite y Galaxy S26 mediante Qualcomm AI Hub, con tiempos de 69,64 ms y 70,31 ms para el encoder.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de audio (como PESQ, STOI o MUSHRA) en la informacion disponible. Los datos publicados son medidas de latencia por segundo de audio y comprobaciones de fidelidad numérica:

| Grafo | Procesador | Runtime | ms por 1 s de audio | Carga (s) | Verificación |
|---|---|---|---|---|---|
| Encoder | Intel AI Boost NPU | OpenVINO 2026.4.1 (blob) | 23,91 | 0,03 | PASS (cos ≥ 0,9927) |
| Encoder | Intel AI Boost NPU | ONNX Runtime 1.31.1 + OpenVINO EP | 24,37 | 11,22 | PASS (cos ≥ 0,9927) |
| Encoder | Intel iGPU | ONNX Runtime + OpenVINO EP | 8,24 | 1,10 | PASS (cos ≥ 0,9930) |
| Encoder | RTX 5080 Laptop (95 W) | ONNX Runtime, CUDA EP (fp16) | 4,04 | 1,12 | PASS (cos ≥ 0,9929) |
| Encoder | Core Ultra 9 386H CPU | ONNX Runtime, CPU EP | 79,90 | 0,17 | referencia |
| Encoder | Snapdragon X2 Elite NPU | Qualcomm AI Hub (QNN) | 69,64 | 0,45 | no comparado |
| Decoder | Intel AI Boost NPU | OpenVINO 2026.4.1 (blob) | 59,10 | 0,07 | PASS (cos ≥ 0,9999) |
| Decoder | Intel AI Boost NPU | ONNX Runtime + OpenVINO EP | 59,49 | 26,72 | PASS (cos ≥ 0,9999) |
| Decoder | Intel iGPU | ONNX Runtime + OpenVINO EP | 29,22 | 1,71 | FAIL (cos 0,5917) |
| Decoder | RTX 5080 Laptop (95 W) | ONNX Runtime, CUDA EP (fp16) | 6,20 | 1,31 | PASS (cos ≥ 0,9999) |
| Decoder | Core Ultra 9 386H CPU | ONNX Runtime, CPU EP | 578,78 | 0,61 | referencia |
| Decoder | Snapdragon X2 Elite NPU | Qualcomm AI Hub (QNN) | 155,58 | 0,52 | no comparado |

## Requisitos de hardware

- Encoder: 86,35 MB en ONNX, 86,09 MB en IR de OpenVINO y 47,62 MB en blob de NPU.
- Decoder: 209,73 MB en ONNX, 209,45 MB en IR de OpenVINO y 118,11 MB en blob de NPU.
- Repositorio completo: 0,8 GB.
- VRAM/RAM estimada: inferior a 1 GB para cualquiera de los dos grafos; cabe en cualquier GPU de consumo y en equipos con memoria unificada.
- GPU recomendadas: RTX 5080 Laptop (medido: 4,04 ms encoder y 6,20 ms decoder por segundo de audio en fp16 con CUDA EP); cualquier GPU NVIDIA compatible con CUDA EP de ONNX Runtime.
- Aceleradores integrados: NPU Intel AI Boost (Core Ultra) e iGPU Intel mediante OpenVINO EP; NPU Snapdragon X2 Elite y Galaxy S26 mediante QNN.
- CPU: Core Ultra 9 386H como referencia (79,90 ms encoder y 578,78 ms decoder por segundo de audio).
- Cabe en GPU de consumo: sí, con menos de 1 GB de pesos.
- Opciones de despliegue: OpenVINO Runtime con importación de blobs de NPU, ONNX Runtime con execution providers CPU, CUDA, OpenVINO y QNN, y Qualcomm AI Hub para perfiles en dispositivos móviles.
- Latencia y throughput: según la tabla anterior; el cuello de botella en NPU es el decoder (59,10 ms por segundo de audio), y el RVQ se ejecuta aparte en CPU.
- Nota de compatibilidad: los blobs de NPU se compilaron con OpenVINO 2026.4.1 y driver 32.0.100.4841; si `import_model` rechaza el blob en otra versión, hay que compilar el IR en su lugar.

## Comparativa con modelos similares

| Modelo | Formato | Acelerador objetivo | Latencia encoder (1 s audio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DAC-16kHz-OpenVINO | ONNX, OpenVINO IR, blobs NPU | NPU Intel, iGPU, CUDA, CPU | 23,91 ms (NPU Intel) | MIT | Hugging Face |
| DAC-16kHz-LiteRT (modelo base) | .tflite (LiteRT) | CPU y aceleradores LiteRT | no disponible en la información | MIT (heredada) | Hugging Face |
| DAC original (Descript) | PyTorch | GPU CUDA | no disponible en la información | no disponible en la información | Repositorio original |

No se dispone de datos de latencia ni de calidad de audio de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa se limita al formato de exportación y al acelerador soportado.

## Limitaciones y advertencias

- Es un códec de audio, no un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- El RVQ no está incluido en los grafos exportados; requiere `dac_rvq.bin` del repositorio base y se ejecuta en CPU, lo que añade latencia no medida en las tablas.
- El decoder en la iGPU Intel falló la verificación numérica (coseno 0,5917 frente a la referencia), por lo que no es fiable en ese backend con la configuración medida.
- Los blobs de NPU dependen de la versión de OpenVINO (2026.4.1) y del driver de NPU (32.0.100.4841); en otros entornos puede ser necesario recompilar el IR.
- Las mediciones se realizaron en un único equipo (MSI Stealth 16 AI+, Core Ultra 9 386H, RTX 5080 Laptop a 95 W, Windows 11) y pueden no extrapolarse a otro hardware.
- Los resultados en Snapdragon X2 Elite y Galaxy S26 provienen de trabajos de perfilado de Qualcomm AI Hub y no se compararon numéricamente con la referencia en CPU.
- No hay datos publicados sobre sesgos, calidad perceptual del audio reconstruido ni comportamiento en dominios distintos al entrenamiento.
- Licencia MIT: permite uso comercial, pero se recomienda conservar el aviso de copyright y verificar las condiciones del modelo base DAC-16kHz-LiteRT.
- No se especifican los idiomas ni la cobertura lingüística; al ser un códec de audio, el rendimiento puede variar según el tipo de señal (voz, música, ruido).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/DAC-16kHz-OpenVINO
- Modelo base DAC-16kHz-LiteRT: https://huggingface.co/mlboydaisuke/DAC-16kHz-LiteRT
- Repositorio de scripts y mediciones (windows-zoo): https://github.com/john-rocky/windows-zoo
