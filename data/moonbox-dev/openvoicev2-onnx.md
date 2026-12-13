# moonbox-dev/OpenVoiceV2-ONNX

## Resumen

OpenVoiceV2-ONNX es una conversión a formato ONNX del convertidor de tono de voz (tone-color converter) del modelo OpenVoice V2, desarrollado originalmente por MyShell. La conversión la firma moonbox-dev y su objetivo es permitir la inferencia en dispositivo mediante ONNX Runtime, con soporte para CPU, CUDA y DirectML. No se trata de un modelo de texto generativo, sino de un componente de conversión de voz a voz: toma una grabación fuente y una grabación de referencia, y re-sintetiza la primera con el timbre de la segunda, conservando palabras y ritmo.

El repositorio incluye dos grafos ONNX (`ref_encoder.onnx` y `converter.onnx`) junto con un `pipeline.py` que reproduce en numpy el flujo oficial de `ToneColorConverter.extract_se` y `convert(tau=0.3)`. Se ofrecen dos precisiones: fp16 (66 MB en total) e int8 con cuantización solo de pesos (34 MB). La salida es audio a 22,05 kHz y el modelo es multilingüe por diseño, ya que el convertidor de timbre no depende del idioma del contenido.

La relevancia actual radica en que elimina la dependencia de PyTorch para desplegar OpenVoice V2, lo que facilita su integración en aplicaciones de escritorio, móviles o navegador con ONNX Runtime. El modelo base es `myshell-ai/OpenVoiceV2` y la licencia declarada es MIT. El repositorio ocupa 0,1 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Convertidor de voz basado en el posterior encoder y el generador de OpenVoice V2 (VITS modificado), exportado a grafos ONNX |
| Parametros totales | no disponible (el repo pesa 0,1 GB; los grafos suman 66 MB en fp16 y 34 MB en int8) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio; entrada espectral [1, T, 513] a 22,05 kHz) |
| Tipos de cuantizacion | fp16 (matematica fp16 con entradas/salidas fp32) e int8 weight-only para convoluciones, GRU y capas lineales; no hay bf16 ni int4 |
| Idiomas soportados | multilingue por diseno (el convertidor de timbre no depende del idioma); no se detalla lista |
| Licencia | MIT |
| Formato de pesos | ONNX (grafos `ref_encoder.onnx` y `converter.onnx`) mas `pipeline.py` en Python |

## Arquitectura y entrenamiento

El modelo es el convertidor de tono de color de OpenVoice V2, que internamente sigue el esquema de un VITS adaptado: un posterior encoder que extrae la representación latente del espectrograma fuente, un generador que re-sintetiza la onda a partir de esa representación y de un embedding de timbre, y un codificador de referencia (`ref_encoder`) que produce un vector de 256 dimensiones a partir del espectrograma lineal de la voz de referencia. La exportación separa el flujo en dos grafos: `ref_encoder.onnx` toma un espectrograma lineal `[1, T, 513]` (22,05 kHz, n_fft 1024, hop 256) y devuelve un embedding `se` de `[1, 256]`; `converter.onnx` toma el espectrograma fuente `[1, 513, T]`, el ruido de muestreo del posterior encoder `[1, 192, T]` y los embeddings de origen y destino `src_se`, `tgt_se` de `[1, 256, 1]`, y devuelve audio `[1, 1, 256·T]`.

La innovación principal de esta conversión es que el ruido se expone como entrada, de modo que una semilla produce siempre la misma salida (reproducibilidad). El `pipeline.py` calcula el espectrograma en numpy (equivalente a `spectrogram_torch(center=False)`), remuestrea con soxr y embebe la voz fuente y la destino en un solo bloque; para referencias largas se puede promediar embeddings con `embed`. No se incluye la marca de agua que el código oficial puede añadir. No se dispone de información sobre el dataset de entrenamiento original ni sobre si hubo RLHF/DPO, ya que esta ficha se limita a la conversión ONNX y no a la model card del modelo base.

## Capacidades

- Conversión de voz a voz (voice conversion): re-sintetiza una grabación fuente con el timbre de una grabación de referencia, conservando el contenido lingüístico y el ritmo.
- Salida de audio a 22,05 kHz.
- Multilingüe por diseño: el convertidor de timbre no está atado a un idioma concreto; los benchmarks cubren inglés (LibriSpeech) y chino (AISHELL-1).
- Reproducibilidad determinista: al recibir el ruido como entrada, una misma semilla produce la misma salida.
- Ejecución en CPU, CUDA y DirectML mediante ONNX Runtime.
- Dos precisiones disponibles (fp16 e int8) para ajustar calidad y tamaño.
- No incluye síntesis de texto a voz (TTS): los hablantes base de MeloTTS no forman parte del repositorio; se debe aportar cualquier grabación como fuente.
- No incluye la marca de agua opcional del código oficial.

## Casos de uso

- Anonimización de voz en producción: convertir grabaciones de clientes a un timbre genérico antes de almacenarlas, usando el pipeline ONNX en CPU para cumplir requisitos de privacidad sin depender de GPU.
- Doblaje y localización de contenido: re-vocear un audio en otro idioma manteniendo el timbre del hablante original, aprovechando que el convertidor no depende del idioma del contenido.
- Prototipado en escritorio y móvil: integrar el modelo en aplicaciones on-device con ONNX Runtime (DirectML en Windows, CPU en portátiles) gracias a los 34-66 MB de los grafos.
- Edición de podcasts y audiolibros: sustituir la voz de un fragmento por la de un narrador de referencia sin re-grabar el texto, con salida determinista gracias a la semilla.
- Investigación en conversión de voz: usar los grafos como referencia reproducible para comparar técnicas de cuantización (fp16 frente a int8) con métricas WER/CER, similitud de hablante y DNSMOS.
- Generación de datos sintéticos para entrenamiento de ASR: re-vocear corpus existentes con múltiples timbres de referencia para aumentar la diversidad de hablantes en inglés y chino.
- Integración en pipelines de CI/CD de audio: el `pipeline.py` basado en numpy y onnxruntime facilita pruebas automatizadas de conversión sin instalar PyTorch.

## Benchmarks y rendimiento

Los datos provienen del conjunto de conversión de voz del autor: 4 grabaciones en inglés (LibriSpeech test-clean) y 2 en chino (AISHELL-1 test), cada una convertida a una voz objetivo inglesa y a una china (12 conversiones). Se compara con el código oficial en fp32 sobre CUDA, con el mismo ruido y los mismos espectrogramas.

| Metrica | fp16 | int8 | Original (fp32, CUDA) |
|---|---|---|---|
| WER (ingles) | 2,6 % | 2,6 % | 2,6 % |
| CER (chino) | 25,0 % | 25,0 % | 27,1 % |
| Similitud de hablante (ingles / chino) | 0,842 / 0,792 | 0,845 / 0,789 | 0,842 / 0,797 |
| DNSMOS P.835 (ingles / chino) | 3,31 / 2,90 | 3,30 / 2,89 | 3,30 / 2,89 |
| SNR frente al original | 23 dB | 5 dB | referencia |
| RTF (CUDA) | 0,06 | 0,04 | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible, ya que no se trata de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: muy baja; los grafos ocupan 66 MB (fp16) y 34 MB (int8), por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte CUDA (RTX 4090, A100, H100) o DirectML en Windows; también funciona en CPU.
- Cabe en GPU consumer: sí, en cualquier modelo actual e incluso en iGPU mediante DirectML.
- Opciones de despliegue: ONNX Runtime (CPU, `onnxruntime-gpu` para CUDA, DirectML), con el `pipeline.py` incluido; requiere numpy, onnxruntime, soundfile y soxr.
- Latencia y throughput: RTF de 0,06 en fp16 y 0,04 en int8 sobre CUDA, según el autor; en CPU no se proporcionan cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenVoiceV2-ONNX (este) | Conversión de voz ONNX | 66 MB fp16 / 34 MB int8 | no aplica | MIT | Hugging Face |
| OpenVoice V2 (original) | Conversión de voz PyTorch | no disponible | no aplica | MIT | Hugging Face |
| RVC (Retrieval-based Voice Conversion) | Conversión de voz | no disponible | no aplica | MIT | GitHub |
| So-VITS-SVC | Conversión de canto/voz | no disponible | no aplica | AGPL-3.0 (según versión) | GitHub |

La comparativa se limita a alternativas de la misma categoría (conversión de voz); no se dispone de datos de rendimiento comparables para RVC ni So-VITS-SVC en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de texto: no genera lenguaje, razona ni responde preguntas; cualquier uso en ese sentido es inválido.
- El CER en chino es alto (25,0 % en fp16 e int8, 27,1 % en el original), lo que indica que la inteligibilidad en chino puede degradarse en comparación con el inglés (WER 2,6 %).
- El SNR frente al original cae a 5 dB en int8, lo que implica una diferencia audible respecto a fp32; fp16 (23 dB) es más fiel.
- No incluye los hablantes base de MeloTTS ni la marca de agua opcional del código oficial; el usuario debe aportar sus propias grabaciones fuente y de referencia.
- El repositorio no registra descargas ni likes, por lo que no hay validación comunitaria del artefacto.
- Riesgo de uso indebido: la conversión de voz puede emplearse para suplantación; la licencia MIT no impone restricciones éticas, por lo que la responsabilidad recae en el integrador.
- No se dispone de información sobre sesgos del modelo base ni sobre su comportamiento con acentos o ruido fuera de los conjuntos de evaluación (LibriSpeech y AISHELL-1).
- Para referencias largas, el `pipeline.py` embebe la voz en un solo bloque; el autor sugiere promediar embeddings con `embed` para replicar el comportamiento del VAD oficial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/moonbox-dev/OpenVoiceV2-ONNX
- Modelo base: https://huggingface.co/myshell-ai/OpenVoiceV2
- Repositorio oficial de OpenVoice (MyShell): https://github.com/myshell-ai/OpenVoice
- Configuración fp16: https://huggingface.co/moonbox-dev/OpenVoiceV2-ONNX/blob/main/fp16/config.json
- Configuración int8: https://huggingface.co/moonbox-dev/OpenVoiceV2-ONNX/blob/main/int8/config.json
- Pipeline fp16: https://huggingface.co/moonbox-dev/OpenVoiceV2-ONNX/blob/main/fp16/pipeline.py
- Pipeline int8: https://huggingface.co/moonbox-dev/OpenVoiceV2-ONNX/blob/main/int8/pipeline.py
