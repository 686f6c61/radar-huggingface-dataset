# FarhadShabani/parakeet-tdt-0.6b-v3-onnx-w8

## Resumen

Parakeet TDT 0.6B v3 ONNX (8-bit weight-only) es una version cuantizada a 8 bits de los pesos del modelo de reconocimiento automatico del habla NVIDIA Parakeet TDT 0.6B v3, publicada por FarhadShabani. Se ha obtenido a partir de la exportacion ONNX en FP32 de istupakov y mantiene la interfaz original del modelo, con el objetivo de reducir el espacio en disco y el consumo de memoria sin degradar la precision.

El cambio principal es la sustitucion de 48 convoluciones 1x1 del encoder por operaciones MatMul y la cuantizacion simetrica de 265 matrices de pesos 2-D del encoder a 8 bits mediante `com.microsoft.MatMulNBits` (block_size=32, accuracy_level=4). El tamano total del modelo baja de aproximadamente 2,55 GB a unos 801 MB (el encoder ocupa 729 MB).

Es relevante porque permite ejecutar un modelo ASR de 0,6B parametros en entornos con memoria limitada, como portatiles con CPU o GPUs integradas, manteniendo una diferencia de WER de aproximadamente 0,01 puntos porcentuales respecto a la version FP32 en LibriSpeech `test-clean`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet TDT (Token-and-Duration Transducer), encoder convolucional + decoder_joint |
| Parametros totales | 0,6B (segun nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit weight-only (MatMulNBits, block_size=32, accuracy_level=4) |
| Idiomas soportados | no disponible |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (con ficheros externos `.onnx.data`) |

## Arquitectura y entrenamiento

El modelo base es NVIDIA Parakeet TDT 0.6B v3, un sistema de reconocimiento automatico del habla basado en arquitectura Token-and-Duration Transducer. Esta variante ONNX conserva el encoder, el decoder_joint y el vocabulario (`vocab.txt`) en FP32, y unicamente cuantiza a 8 bits los pesos constantes 2-D de tipo MatMul del encoder. Las 48 convoluciones 1x1 sin sesgo del encoder se reescriben como operaciones MatMul para poder aplicar `com.microsoft.MatMulNBits`. Las activaciones, las 29 convoluciones restantes, las layer norms y los pesos de `decoder_joint` permanecen en FP32, al igual que la tabla posicional del encoder y los pesos de `decoder_joint`, que se mueven a ficheros externos `.onnx.data`.

Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF o DPO) no estan disponibles en la informacion proporcionada. La unica innovacion tecnica documentada en esta ficha es la conversion a ONNX con cuantizacion weight-only de 8 bits y la reescritura de convoluciones 1x1 como MatMul.

## Capacidades

- Reconocimiento automatico del habla (ASR) a partir de audio, con salida de transcripcion de texto.
- Interfaz compatible con el modelo original NVIDIA Parakeet TDT 0.6B v3.
- Ejecucion con ONNX Runtime, incluyendo backend WebGPU y CPU.
- Requiere una build de ONNX Runtime que soporte `com.microsoft.MatMulNBits` (opset 1).
- Soporte de tool calling, agentes, razonamiento multi-paso y capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio adicional): no disponible.

## Casos de uso

- Transcripcion de audio en dispositivos con poca memoria: el modelo cuantizado ocupa unos 801 MB en disco y usa menos de la mitad de memoria que la version FP32 en WebGPU y CPU, lo que permite transcribir audio en portatiles o equipos sin GPU dedicada.
- Servicio de subtitulado en tiempo real en aplicaciones web: al ejecutarse con ONNX Runtime WebGPU en el navegador, puede integrarse en herramientas de transcripcion en vivo sin depender de un servidor externo.
- Procesado por lotes de grabaciones en CPU: la velocidad igual o superior a FP32 y el menor consumo de memoria facilitan el procesado de grandes volumenes de audio en servidores sin aceleracion.
- Integracion en pipelines de atencion al cliente: transcripcion de llamadas o mensajes de voz para su posterior analisis o almacenamiento.
- Generacion de actas y notas de reuniones: transcripcion de audio de reuniones en entornos de escritorio con recursos limitados.
- Prototipado e investigacion en ASR: el formato ONNX y la cuantizacion permiten experimentar con el modelo en entornos heterogeneos sin necesidad de GPUs de gran capacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks detallados en la informacion disponible. La model card indica que, en comprobaciones con LibriSpeech `test-clean` en Apple Silicon con ONNX Runtime, el modelo uso menos de la mitad de memoria que FP32 tanto en WebGPU como en CPU, igualo o supero la velocidad de FP32 y se mantuvo dentro de aproximadamente 0,01 puntos porcentuales del WER de FP32.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo ocupa unos 801 MB en disco (encoder: 729 MB) y la model card indica que usa menos de la mitad de memoria que la version FP32.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: si, segun la model card se ha probado en Apple Silicon; no se detallan modelos concretos de GPU.
- Opciones de despliegue: ONNX Runtime (CPU y WebGPU). Requiere una build con soporte de `com.microsoft.MatMulNBits` (opset 1).
- Latencia y throughput estimados: no disponible; la model card indica velocidad igual o superior a FP32 en las pruebas realizadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FarhadShabani/parakeet-tdt-0.6b-v3-onnx-w8 | 0,6B | no disponible | WER dentro de ~0,01 pp de FP32 en LibriSpeech test-clean | CC BY 4.0 | Hugging Face (ONNX) |
| istupakov/parakeet-tdt-0.6b-v3-onnx | 0,6B | no disponible | Exportacion FP32 de referencia | CC BY 4.0 | Hugging Face (ONNX) |
| nvidia/parakeet-tdt-0.6b-v3 | 0,6B | no disponible | Modelo base original | CC BY 4.0 | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no disponible; se trata de un modelo ASR, no generativo de texto libre.
- Limitaciones de contexto o idioma: los idiomas soportados no estan disponibles en la informacion proporcionada.
- Restricciones de licencia: CC BY 4.0 sin restricciones adicionales; permite uso comercial con atribucion.
- Requiere una build de ONNX Runtime con soporte de `com.microsoft.MatMulNBits` (opset 1); sin ella el modelo no se puede cargar.
- La cuantizacion es weight-only de 8 bits; las activaciones y parte de los pesos permanecen en FP32, por lo que el ahorro de memoria es parcial respecto a una cuantizacion completa.
- El modelo depende de ficheros externos `.onnx.data` para la tabla posicional del encoder y los pesos de `decoder_joint`, que deben descargarse junto al modelo.

## Enlaces

- Hugging Face: https://huggingface.co/FarhadShabani/parakeet-tdt-0.6b-v3-onnx-w8
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Exportacion FP32 ONNX: https://huggingface.co/istupakov/parakeet-tdt-0.6b-v3-onnx
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
