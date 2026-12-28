# loscrossos/htdemucs-v4-coreml

## Resumen

HTDemucs v4 CoreML es la conversión a formato CoreML (`.mlpackage`, ML Program) del modelo oficial HTDemucs v4 de Meta (`facebook/htdemucs`, checkpoint `955717e8.safetensors`), un sistema de separación de fuentes musicales en cuatro stems (batería, bajo, otros y voz). La conversión la firma el usuario loscrossos y está pensada para ejecución local en dispositivos Apple: iPhone con iOS 18 o superior, iPad, macOS y Apple Silicon, además de proyectos de Xcode.

El modelo resuelve la separación de una mezcla estéreo de 44,1 kHz en sus cuatro componentes instrumentales, manteniendo las operaciones STFT/iSTFT en FP32 en el host para evitar el sobrecoste de trazar tensores complejos. Se distribuye en dos variantes: FP16 (unos 100 MB sin comprimir, 75 MB en zip), orientada a iPhone con 4 GB o más de RAM, y FP32 (unos 200 MB sin comprimir, 98 MB en zip), orientada a iPad, Mac o iPhone Pro con 6–8 GB de RAM.

Su relevancia actual reside en que permite ejecutar un modelo de separación de fuentes de referencia sin conexión y sin servicios en la nube, con una fidelidad numérica verificada frente a PyTorch en Apple Silicon: 43,05 dB de SNR en FP16 (52 dB en bajo, 35,6 dB en voz) y 77,86 dB en FP32 (91 dB en bajo, 70 dB en voz).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HTDemucs v4 (Dual-Branch Hybrid Transformer Demucs), convertida a CoreML ML Program |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica; segmento de audio de 39/5 s = 343.980 muestras por ventana |
| Tipos de cuantizacion | FP16 y FP32 en `.mlpackage` |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | MIT (pesos originales de Meta Platforms, Inc.) |
| Formato de pesos | CoreML `.mlpackage` (ML Program) empaquetado tambien en `.zip` |

## Arquitectura y entrenamiento

HTDemucs v4 es un modelo híbrido de dos ramas que combina una rama temporal (waveform) y una rama espectral (STFT) con bloques Transformer en la parte central del codificador-decodificador. La conversión a CoreML mantiene el contrato de tensores original: entrada `waveform` `Float32 [1, 2, 343980]` (estéreo a 44,1 kHz) y `spectrogram` `Float32 [1, 4, 2048, 336]` (parte real e imaginaria de ambos canales, 2048 binaciones de frecuencia y 336 frames). Las salidas son `stems_spec` `Float32 [1, 4, 4, 2048, 336]` y `stems_time` `Float32 [1, 4, 2, 343980]`, en el orden `[drums, bass, other, vocals]`.

La STFT y la iSTFT se calculan en `Float32` en el host (por ejemplo con `Accelerate`/`vDSP` en Swift o `torch.stft` en Python) usando los parámetros exactos de Meta: `samplerate = 44100`, `segment = 343980` muestras, `nfft = 4096`, `hop_length = 1024`, ventana Hann, `normalized = True`, `center = True`, relleno `reflect` y descarte del bin de Nyquist. La reconstrucción final de cada stem estéreo es `iSTFT(stems_spec) + stems_time`, con overlap-add de ventana triangular al 25 % entre fragmentos. No se dispone de datos sobre el número de tokens o composición del dataset de entrenamiento original, ni sobre si se aplicó RLHF o DPO, en la información proporcionada.

## Capacidades

- Separación de fuentes musicales en cuatro stems: batería, bajo, otros y voz.
- Procesamiento de audio estéreo a 44,1 kHz con ventanas de 6,8 s (343.980 muestras) y solapamiento del 25 %.
- Salida dual: espectrograma complejo por stem (`stems_spec`) y forma de onda temporal residual (`stems_time`).
- Ejecución totalmente local en dispositivo (on-device) en iPhone, iPad, macOS y Apple Silicon.
- Dos niveles de precisión (FP16 y FP32) con fidelidad numérica medida frente a PyTorch FP32 (43,05 dB y 77,86 dB de SNR globales).
- Integración directa como ML Program en Xcode y descarga en la app SingerTunor (iOS).
- No soporta tool calling, agentes, visión ni capacidades multilingües de texto.

## Casos de uso

- Edición musical en iPhone: separar una canción descargada en sus cuatro stems con la variante FP16 (75 MB), apta para iPhone con 4 GB de RAM, sin enviar el audio a servidores externos.
- Producción de karaoke o pistas de acompañamiento: extraer el stem de voz y reconstruir la mezcla sin ella usando `iSTFT(stems_spec) + stems_time` con overlap-add al 25 %.
- Aplicaciones de estudio en iPad o Mac: usar la variante FP32 (98 MB) como referencia casi equivalente a PyTorch FP32 (77,86 dB de SNR) para mezclas y remezclas de calidad de estudio.
- Acontecimientos en directo o fuera de línea: el modelo funciona sin conexión, lo que permite separar pistas en escenarios sin conectividad o con requisitos de privacidad del audio.
- Prácticas de extracción de batería o bajo para aprendizaje instrumental: exportar únicamente el stem de batería o bajo para estudiar la parte por separado.
- Investigación de audio con CoreML: usar el contrato de tensores documentado para integrar el modelo en benchmarks propios comparando SNR frente a la implementación de PyTorch en Apple Silicon.
- Pipelines de análisis musical: alimentar el stem de voz o de batería a etapas posteriores (transcripción, detección de tempo, anotación) en aplicaciones nativas de macOS.

## Benchmarks y rendimiento

| Metrica | FP16 | FP32 |
|---|---|---|
| SNR global vs PyTorch FP32 | 43,05 dB | 77,86 dB |
| SNR en bajo | 52 dB | 91 dB |
| SNR en voz | 35,6 dB | 70 dB |
| Tamano sin comprimir | ~100 MB | ~200 MB |
| Tamano en zip | 75 MB | 98 MB |

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el tamaño de los artefactos (100 MB FP16 y 200 MB FP32) indica requisitos de memoria moderados.
- Dispositivos recomendados según el autor: iPhone con 4 GB o más de RAM (por ejemplo, iPhone 13 mini) para FP16; iPad, Mac o iPhone Pro con 6–8 GB o más de RAM para FP32.
- Cabe en hardware de consumo: sí, en Apple Silicon y dispositivos iPhone/iPad compatibles con CoreML ML Program (iOS 18 o superior).
- Opciones de despliegue: Apple CoreML en Xcode (`.mlpackage`), ejecución directa en iOS/macOS, incluida la descarga integrada en la app SingerTunor; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo CoreML de separación de audio.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Stems | Contexto/segmento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HTDemucs v4 CoreML (este) | Conversión CoreML de HTDemucs v4 | 4 (drums, bass, other, vocals) | 343.980 muestras (39/5 s) | MIT | Hugging Face, `.mlpackage` FP16/FP32 |
| facebook/htdemucs | Modelo original PyTorch/safetensors | 4 | mismo segmento de 39/5 s | MIT | Hugging Face, PyTorch |
| Otras conversiones CoreML de Demucs | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de las alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no aplica en sentido textual, pero la separación puede introducir artefactos o contaminación entre stems, especialmente en voz (35,6 dB de SNR en FP16).
- Limitaciones de contexto o idioma: no es un modelo de texto; el procesamiento es por fragmentos de 343.980 muestras con solapamiento del 25 %.
- El contrato de tensores exige que la STFT/iSTFT se compute en el host en `Float32` con los parámetros exactos de Meta; desviarse de ellos degrada la fidelidad de la reconstrucción.
- Restricciones de licencia: MIT, con atribución a Meta Platforms, Inc. por los pesos y la arquitectura originales; el autor incluye además el script `convert_htdemucs.py` para reproducir la conversión.
- Advertencia para producción: la variante FP16 es la opción por defecto para iPhone, mientras que FP32 es la referencia de estudio; elegir mal la variante puede suponer pérdida de calidad o exceso de memoria.
- No se han publicado latencias ni throughput, por lo que la planificación de rendimiento en dispositivo debe medirse empíricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loscrossos/htdemucs-v4-coreml
- Descarga FP16 (zip): https://huggingface.co/loscrossos/htdemucs-v4-coreml/resolve/main/HTDemucs_v4_fp16.mlpackage.zip
- Descarga FP32 (zip): https://huggingface.co/loscrossos/htdemucs-v4-coreml/resolve/main/HTDemucs_v4_fp32.mlpackage.zip
- Modelo base: https://huggingface.co/facebook/htdemucs
- Repositorio original de Demucs (referencia del modelo card): facebookresearch/demucs
- Script de conversión incluido en el repo: `convert_htdemucs.py`
