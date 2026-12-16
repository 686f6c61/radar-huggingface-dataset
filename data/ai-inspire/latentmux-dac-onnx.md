# ai-inspire/latentmux-dac-onnx

## Resumen

LatentMux DAC ONNX es un paquete de exportaciones ONNX del códec de audio neuronal Descript Audio Codec (DAC), preparado por ai-inspire dentro de su colección LatentMux Neural Codec ONNX Collection. El repositorio agrupa los grafos oficiales de onnx-community para tres frecuencias de muestreo (44,1 kHz, 24 kHz y 16 kHz) en dos precisiones (FP32 e INT8), con checksums SHA-256 verificados y un manifiesto legible por máquina. El objetivo es ofrecer una vía estandarizada y lista para streaming de comprimir y reconstruir audio mediante ONNX Runtime desde Rust, C++ o Python.

El códec subyacente es un autoencoder con cuantización vectorial residual (RVQ) de 10 bits y un hop de 512 muestras. Según las mediciones del propio autor con `latentmux bench` sobre CPU de ONNX Runtime con 2 hilos, la variante de 44,1 kHz en FP32 alcanza un SNR de 15,23 dB, un SegSNR de 17,06 dB y una correlación de Pearson de 0,9850, con un bitrate efectivo de 8,408 kbps y un tamaño de bitstream de 2.111 bytes para 2 segundos de audio. La variante INT8 mejora ligeramente la fidelidad medida (SNR 15,77 dB, Pearson 0,9868) pero es aproximadamente 3,3 veces más lenta en CPU sin VNNI.

Su relevancia práctica radica en que permite integrar un códec de audio de alta fidelidad en aplicaciones nativas multiplataforma sin depender de PyTorch, usando los execution providers de ONNX Runtime (CPU, CUDA, TensorRT, DirectML, CoreML, ROCm, OpenVINO, WebGPU). El repositorio ocupa 1,3 GB en total, repartidos en 12 ficheros binarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder neuronal con cuantizacion vectorial residual (RVQ) de 10 bits; exportado a grafos ONNX (encoder y decoder separados) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; hop de 512 muestras y ventana de audio arbitraria por frames |
| Tipos de cuantizacion | FP32 e INT8 (QDQ) para las tres frecuencias de muestreo |
| Idiomas soportados | No disponible (el modelo opera sobre senal de audio, no sobre texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (encoder y decoder por separado, en FP32 e INT8) |
| Frecuencias de muestreo | 44,1 kHz, 24 kHz y 16 kHz, mono |
| Bitrates | ~7,75 kbps (44k), ~15,0 kbps (24k), ~3,75 kbps (16k) |
| Tamano del repositorio | 1,3 GB (12 ficheros binarios, 1.348.173.030 bytes) |
| Pipeline | audio-to-audio |
| Libreria | onnx |

## Arquitectura y entrenamiento

El modelo base es el Descript Audio Codec (DAC) de descriptinc, un códec neuronal de audio que combina un encoder convolucional, una cuantización vectorial residual de 10 bits con un hop de 512 muestras y un decoder convolucional que reconstruye la señal PCM. El repositorio no entrena ningún modelo nuevo: redistribuye los grafos ONNX oficiales de `onnx-community/dac_44khz-ONNX`, `onnx-community/dac_24khz-ONNX` y `onnx-community/dac_16khz-ONNX`, derivados a su vez de `descript/dac_44khz`, y añade cuantización INT8, verificación de integridad y una capa de estandarización para su uso desde el CLI de LatentMux.

El contrato de tensores es explícito. El encoder de cada variante recibe `input_values [1, 1, N_samples]` en `float32` y devuelve índices de libro de códigos `int64`; el decoder recibe `audio_codes [1, n_q, T_frames]` en `int64` y devuelve audio PCM reconstruido. Esta separación encoder/decoder permite flujos de streaming (codificar y decodificar por tramos) y el uso del códec como representación latente discreta para modelos generativos o de compresión. No se documentan en la información disponible detalles sobre el dataset de entrenamiento original de DAC, el número de tokens de audio ni si hubo etapas de ajuste fino con pérdidas perceptuales adicionales.

## Capacidades

- Compresión y descompresión de audio mono a 44,1 kHz, 24 kHz y 16 kHz con bitrates de ~7,75, ~15,0 y ~3,75 kbps respectivamente.
- Codificación a representación latente discreta mediante RVQ de 10 bits, apta como entrada para modelos generativos de audio.
- Reconstrucción de audio PCM a partir de índices de libro de códigos, con fidelidad medida de SNR 15,23–15,77 dB y Pearson 0,985–0,987 en la variante de 44,1 kHz.
- Ejecución multiplataforma vía ONNX Runtime con soporte de CPU, CUDA, TensorRT, DirectML, CoreML, ROCm, OpenVINO y WebGPU.
- Ejecución en streaming: el contrato de tensores por frames permite procesar audio por tramos sin cargar la señal completa.
- Verificación de integridad mediante SHA-256 por fichero y manifiesto `manifest.json` legible por máquina.
- No dispone de capacidades de texto, visión, tool calling ni razonamiento; es exclusivamente un códec de audio.

## Casos de uso

- Compresión de audio en aplicaciones nativas de escritorio o móvil: el paquete ofrece grafos ONNX autónomos que se pueden cargar desde Rust, C++ o Python sin dependencia de PyTorch, con bitrates de 3,75 a 15 kbps adecuados para almacenamiento local o transmisión con ancho de banda limitado.
- Transmisión de voz en tiempo real: la variante de 16 kHz a ~3,75 kbps y el contrato de tensores por frames permiten codificar y decodificar tramos consecutivos en un pipeline de streaming, con la salvedad de que en CPU sin VNNI conviene usar FP32 por rendimiento.
- Preprocesado para modelos generativos de audio: la salida de índices RVQ del encoder sirve como representación discreta de entrada para modelos de síntesis, conversión de voz o generación musical que operen sobre tokens de códec.
- Archivado de grabaciones con control de tamaño: la variante de 44,1 kHz a ~7,75 kbps reduce el tamaño de un WAV de 44,1 kHz/16 bits en más de un orden de magnitud manteniendo un SNR medido de 15,23 dB y Pearson 0,9850.
- Integración en pipelines de servidor con aceleración GPU: los grafos ONNX se pueden desplegar sobre CUDA, TensorRT, ROCm u OpenVINO según el hardware disponible, lo que permite reutilizar el mismo artefacto en entornos heterogéneos.
- Verificación de integridad en cadena de suministro de modelos: el manifiesto `manifest.json` con SHA-256 por fichero facilita auditar los artefactos descargados antes de cargarlos en producción.
- Telefonía y voz sobre IP con ancho de banda restringido: la variante de 16 kHz a ~3,75 kbps es adecuada para canales de voz de banda estrecha donde el coste por minuto de transmisión es crítico.

## Benchmarks y rendimiento

Mediciones publicadas por el autor con `latentmux bench` sobre ONNX Runtime CPU con 2 hilos, para la variante de 44,1 kHz:

| Variante | Precision | `.nmc` (2,0 s) | kbps efectivos | Encode (ms) | Decode (ms) | SNR (dB) | SegSNR (dB) | Pearson | `warm_rtf` sintesis | RAM pico |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `dac` (44,1k) | FP32 | 2.111 B | 8,408 | 19.358,2 | 33.561,6 | 15,23 | 17,06 | 0,9850 | 11,926 | 347,76 MB |
| `dac` (44,1k) | INT8 | 2.111 B | 8,408 | 43.958,6 | 86.414,3 | 15,77 | 17,76 | 0,9868 | 39,486 | 306,75 MB |

No se han publicado en la información disponible resultados de benchmarks para las variantes de 24 kHz y 16 kHz, ni comparaciones con otros códecs en el mismo formato de tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los grafos FP32 del decoder rondan los 200–207 MiB y los del encoder los 84–87 MiB, por lo que el pico de memoria en CPU medido es de 347,76 MB (FP32) y 306,75 MB (INT8) para la variante de 44,1 kHz.
- GPU recomendadas: no se especifican modelos concretos; el paquete declara compatibilidad con los execution providers CUDA, TensorRT, DirectML, CoreML, ROCm, OpenVINO y WebGPU de ONNX Runtime, lo que cubre GPU NVIDIA, AMD, Apple Silicon e Intel.
- Cabe en GPU de consumo: sí, los grafos individuales (encoder o decoder) ocupan menos de 210 MiB en FP32, por lo que caben en cualquier GPU de consumo con al menos 1 GB de VRAM libre; no se han publicado mediciones de latencia en GPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, Rust, C#) con los execution providers anteriores; CLI de LatentMux (`latentmux -i audio.wav -c:a dac --precision fp32 audio_dac.nmc`).
- Latencia y throughput estimados: en CPU de 2 hilos, encode de 19,4 s y decode de 33,6 s para 2 s de audio en FP32 (warm_rtf 11,926); en INT8, encode de 44,0 s y decode de 86,4 s (warm_rtf 39,486). El autor advierte que en CPU x86_64 sin VNNI la emulación QDQ hace que INT8 sea ~3,3 veces más lenta que FP32.

## Comparativa con modelos similares

| Modelo | Tipo | Frecuencias | Bitrate | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| LatentMux DAC ONNX (este) | Codec neuronal RVQ | 16 / 24 / 44,1 kHz | 3,75–15 kbps | MIT | ONNX FP32/INT8 | Paquete estandarizado con SHA-256 y manifiesto |
| descript/dac_44khz | Codec neuronal RVQ | 44,1 kHz | ~7,75 kbps | MIT | PyTorch | Modelo base original; requiere PyTorch |
| onnx-community/dac_44khz-ONNX | Codec neuronal RVQ | 44,1 kHz | ~7,75 kbps | MIT | ONNX | Grafo upstream; sin empaquetado ni manifiesto |
| EnCodec (Meta) | Codec neuronal RVQ | 24 / 48 kHz | 1,5–24 kbps | No disponible en la información | PyTorch | Alternativa de la misma categoría; no comparado en los benchmarks disponibles |

No se han publicado en la información disponible comparaciones directas de SNR o latencia frente a EnCodec, SoundStream u otros códecs neuronales.

## Limitaciones y advertencias

- Solo audio mono: el contrato de tensores es `[1, 1, N_samples]`; no se documenta soporte estéreo ni multicanal.
- En CPU x86_64 sin VNNI, la variante INT8 es ~3,3 veces más lenta que FP32 por la emulación QDQ de ONNX Runtime; el autor recomienda FP32 para uso en CPU.
- El rendimiento medido en CPU es lento en términos absolutos: warm_rtf de 11,926 en FP32 y 39,486 en INT8 para la variante de 44,1 kHz, lo que limita su uso en tiempo real sin aceleración GPU.
- No se han publicado mediciones de latencia ni de fidelidad en GPU para este paquete.
- La fidelidad de reconstrucción es de códec con pérdida (SNR ~15 dB en 44,1 kHz); no es adecuado para aplicaciones que exijan reconstrucción sin pérdida.
- No se documentan sesgos, comportamiento multilingüe ni evaluación perceptual (MOS) en la información disponible.
- La licencia MIT del paquete remite a `NOTICE.txt` y `LICENSE` para avisos de copyright y patentes del modelo upstream; conviene revisarlos antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente de los artefactos.
- Los grafos provienen de `onnx-community` y del modelo base de `descriptinc`; cualquier cambio upstream no se refleja automáticamente en este paquete.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ai-inspire/latentmux-dac-onnx
- Modelo base original: https://huggingface.co/descript/dac_44khz
- Exportaciones ONNX upstream: https://huggingface.co/onnx-community/dac_44khz-ONNX, https://huggingface.co/onnx-community/dac_24khz-ONNX, https://huggingface.co/onnx-community/dac_16khz-ONNX
- Repositorio del códec Descript Audio Codec: https://github.com/descriptinc/descript-audio-codec
