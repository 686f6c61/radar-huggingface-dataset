# johannhartmann/stem-fission-onnx

## Resumen

stem-fission-onnx es un paquete de modelos ONNX en FP16 derivado de facebook/stem-fission, orientado a separacion de fuentes musicales (music source separation) mediante inferencia local multiplataforma. Lo publica johannhartmann y esta pensado para ejecutarse con ONNX Runtime y Windows ML 2.x sobre distintos proveedores de ejecucion (NvTensorRTRtx, OpenVINO, AMDGPU, DirectML, WebGpu y QNN como fallback).

El repositorio no contiene un modelo nuevo entrenado desde cero: es una conversion del modelo base de Meta a subgrafos ONNX estaticos con datos externos, manteniendo las reducciones de RMSNorm y LayerNorm en FP32 para preservar precision numerica. El modelo separa una mezcla musical estereo en cuatro stems: drums, bass, other y vocals.

Su relevancia practica radica en que permite integrar separacion de fuentes en aplicaciones de escritorio, plugins VST3 y pipelines locales sin depender de PyTorch, con un tamano de repositorio de 0,9 GB y verificacion numerica frente a la implementacion original en PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de separacion de fuentes (encoder + separator) exportada como subgrafos ONNX estaticos; arquitectura interna del modelo base no detallada en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de audio); ventana de procesado de 8 s (352800 muestras a 44.1 kHz) con hop de 6 s y fade de 2 s |
| Tipos de cuantizacion | FP16 con datos externos y reducciones RMSNorm/LayerNorm en FP32 |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | MIT |
| Formato de pesos | ONNX con datos externos (.onnx + .onnx.data), float16 para E/S y float32 en reducciones de normalizacion |

## Arquitectura y entrenamiento

El paquete se compone de dos subgrafos ONNX estaticos. El encoder (encoder.onnx + encoder.onnx.data, 770,2 MB) recibe un mel-espectrograma de forma [1, 1, 800, 128] y produce features de forma [1, 800, 25, 1024], incluyendo interpolacion lineal temporal de 200 a 800 y LayerNorm de dimension 1024. El separator (separator.onnx + separator.onnx.data, 77,9 MB) recibe spec_in [1, 4, 801, 1025] y features [1, 800, 25, 1024] y devuelve masks [1, 16, 801, 1025]. El orden de canales de los stems es drums, bass, other y vocals.

Los detalles de entrenamiento del modelo base (numero de tokens o horas de audio, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. El repositorio incluye notas de DSP: el remuestreo de 44,1 a 24 kHz del AudioEncoder usa los valores por defecto de torchaudio (sinc_interp_hann, lowpass_filter_width=6, rolloff=0,99), mientras que el remuestreo del host entre 48/96 y 44,1 kHz usa sinc_interp_kaiser (width=64, rolloff=0,95, beta=14,77). El paquete contiene unicamente subgrafos neuronales ONNX: no incluye STFT, iSTFT ni remuestreo dentro del grafo. Cada pack incluye un manifest.json (esquema v1) con formas exactas de tensores, dtypes, constantes DSP y sumas de verificacion SHA-256.

## Capacidades

- Separacion de audio musical estereo en cuatro stems: drums, bass, other y vocals.
- Procesado por fragmentos estaticos de 8 s a 44,1 kHz con solapamiento (hop de 6 s) y fundido (fade de 2 s).
- Inferencia local multiplataforma mediante ONNX Runtime con proveedores NvTensorRTRtx, OpenVINO, AMDGPU, DirectML, WebGpu y QNN.
- Integracion en plugins VST3 y aplicaciones de escritorio (etiqueta vst3 y clap en el repositorio).
- Uso de datos externos (External Data) para pesos ONNX de gran tamano.
- Verificacion numerica mediante vectores de referencia DSP en float32 (dsp_gold) con manifiesto SHA-256.
- No se documentan capacidades de texto, vision, tool calling ni agentes, por tratarse de un modelo de audio.

## Casos de uso

- Extraccion de pistas vocales para karaoke: el modelo separa el canal de vocals del resto de la mezcla en fragmentos de 8 s, lo que permite generar versiones instrumentales y acapellas en local sin servicios en la nube.
- Produccion musical y remezclas: obtener stems individuales (drums, bass, other, vocals) a partir de una mezcla estereo para reequilibrar niveles, aplicar efectos o sustituir una pista concreta en un DAW.
- Plugins VST3/CLAP de escritorio: el repositorio esta etiquetado con vst3 y clap y usa ONNX Runtime, lo que facilita incrustar la separacion dentro de un plugin de audio para DAWs sin arrastrar PyTorch.
- Aplicaciones de escritorio multiplataforma: con proveedores DirectML, OpenVINO o WebGpu, el modelo puede ejecutarse en Windows, Linux o navegador segun el backend, lo que permite distribuir una funcion de separacion sin GPU dedicada obligatoria.
- Muestreo y limpieza de bancos de sonido: procesar grabaciones historicas o mezclas mono/estereo para aislar voces o instrumentos concretos antes de catalogar o archivar.
- Evaluacion y benchmarking de pipelines de audio: los vectores dsp_gold en float32 y el manifest.json con SHA-256 permiten validar la integridad y la fidelidad numerica de la implementacion ONNX frente a PyTorch en entornos de CI.
- Investigacion reproducible: servir como referencia de conversion FP16 con reducciones FP32 para comparar el impacto de cuantizacion en calidad de separacion (medida en med-cSDR).

## Benchmarks y rendimiento

Los datos disponibles provienen de la verificacion del autor sobre MUSDB18-HQ/test con ONNX Runtime CPU en FP16:

| Comprobacion | Resultado |
|---|---|
| Caso extremo de silencio puro (0.0) | 0 NaN / Inf |
| Caso extremo de alta amplitud (10.0) | 0 NaN / Inf |
| Encoder frente a PyTorch fp32 | 30,12 dB SNR (cos = 0,999483) |
| Mascaras del separator frente a PyTorch fp32 | 35,23 dB SNR |
| med-cSDR de vocals (3 pistas) | PyTorch 16,46 dB frente a ONNX 16,45 dB (-0,005 dB) |

No se han publicado en la informacion disponible resultados comparativos de benchmarks como MMLU, HumanEval o GSM8K, dado que el modelo no es de texto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el pack ocupa 0,9 GB en disco y los subgrafos suman aproximadamente 848 MB (770,2 MB el encoder y 77,9 MB el separator), referencia util para estimar memoria.
- GPU recomendadas: no se especifican modelos concretos; el soporte de proveedores ONNX Runtime cubre NvTensorRTRtx (NVIDIA), OpenVINO (Intel), AMDGPU, DirectML (Windows), WebGpu y QNN (Qualcomm) como fallback.
- GPU de consumo: no disponible; la verificacion publicada se realizo en ONNX Runtime CPU en FP16, lo que indica que la ejecucion en CPU es viable aunque no se reporta latencia.
- Opciones de despliegue: ONNX Runtime con proveedores NvTensorRTRtx, OpenVINO, AMDGPU, DirectML, WebGpu y QNN; Windows ML 2.x; integracion en VST3/CLAP.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stem-fission-onnx | no disponible | 8 s por fragmento a 44.1 kHz | med-cSDR vocals 16,45 dB (ONNX, 3 pistas) | MIT | Hugging Face, paquetes ONNX FP16 |
| facebook/stem-fission | no disponible | no disponible | med-cSDR vocals 16,46 dB (PyTorch fp32) | MIT | Hugging Face, pesos PyTorch |
| Otras alternativas de separacion de fuentes | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es frente a su modelo base facebook/stem-fission, con una diferencia de -0,005 dB en med-cSDR de vocals, 30,12 dB SNR en el encoder y 35,23 dB SNR en el separator.

## Limitaciones y advertencias

- El repositorio contiene solo subgrafos neuronales ONNX: el STFT, el iSTFT y el remuestreo deben implementarse en el host; una implementacion incorrecta degrada la calidad.
- La ventana de procesado es fija de 8 s con hop de 6 s y fade de 2 s; fragmentos mas largos deben ensamblarse respetando estos parametros.
- No se documentan sesgos, datos de entrenamiento ni cobertura de generos musicales; el rendimiento fuera de MUSDB18-HQ/test no esta verificado.
- El case de verificacion de calidad (med-cSDR) se basa en solo 3 pistas, por lo que la evidencia estadistica es limitada.
- Los remuestreos usan parametros especificos (torchaudio por defecto en el encoder y sinc_interp_kaiser en el host); divergencias en estas constantes pueden introducir errores numericos.
- Licencia MIT, con un archivo adicional LICENSE_PupuM2D incluido en cada pack cuyas condiciones no se detallan en la informacion disponible.
- No se especifican requisitos de VRAM, latencia ni throughput, por lo que las estimaciones de despliegue en produccion deben validarse empíricamente.
- El modelo no procesa texto ni admite tool calling; no es adecuado para tareas fuera de separacion de audio.

## Enlaces

- Hugging Face: https://huggingface.co/johannhartmann/stem-fission-onnx
- Modelo base: https://huggingface.co/facebook/stem-fission
- Repositorio y herramientas de exportacion: https://github.com/johannhartmann/stem-fission
