# KTibow/Voc_FT_3x

## Resumen

Voc_FT_3x es un modelo de separación de voces (vocal separation) derivado de UVR-MDX-NET-Voc_FT, desarrollado por KTibow dentro del proyecto Dichroic. Su objetivo es extraer la pista vocal de una mezcla musical estéreo a 44,1 kHz, ofreciendo un punto en la frontera de Pareto entre calidad y velocidad: según la model card, supera a HTDemucs (11,41 dB de uSDR público) desde 1,3× hasta 5,0× de velocidad, con una media pública de 12,700 dB en 100 clips.

Técnicamente es una red TFC-TDF U-Net (la arquitectura base de MDX-Net) con una variante de layout denominada `G2_K2048_h48`, que elimina las capas de anchura 40 y usa anchuras de 48 en L0 y el decodificador, con `h0=48` en el bloque TDF. Trabaja sobre un tensor de entrada `[1, 4, 2048, 512]` (estéreo × parte real/imaginaria) con un corte de banda a 11,8 kHz y fragmentos de 11,865 s.

El modelo se distribuye en formatos LiteRT (TFLite) y ONNX fp16, pensados para ejecución en WebGPU y NPU (por ejemplo, Adreno) y en runtimes como ONNX Runtime, OpenVINO, DirectML o CoreML. La licencia es MIT. No es un modelo de lenguaje: no genera texto ni soporta instrucciones, sino que realiza una tarea de procesamiento de audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TFC-TDF U-Net (MDX-Net), layout `G2_K2048_h48` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; fragmentos de audio de 11,865 s |
| Tipos de cuantizacion | fp16 (ONNX); LiteRT con precision fp16 en WebGPU |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | `model.tflite` (LiteRT), `model_fp16.onnx` (ONNX fp16 con E/S fp32), `config.json` |

## Arquitectura y entrenamiento

La base es UVR-MDX-NET-Voc_FT, una U-Net con bloques TFC-TDF que opera en el dominio tiempo-frecuencia. La configuración de STFT es `n_fft = 7680`, `hop = 1024`, ventana Hann periódica y `center = True`, sobre audio estéreo a 44.100 Hz. La entrada y salida es un tensor `[1, 4, 2048, 512]` que codifica estéreo × parte real e imaginaria, con corte de banda a 11,8 kHz, lo que limita el procesamiento a esa banda superior.

El layout `G2_K2048_h48` usa anchuras L0 de 32/48/48/32, L1 de 96/96, un tramo profundo p70 de 104/96/120/144 y un TDF con `h0=48`, eliminando por completo las capas de anchura 40. Según el autor, esta elección favorece la ejecución en WebGPU de Adreno y en NPU. El modelo fue auto-destilado durante 47.600 pasos. No se detallan en la información disponible la composición del dataset de entrenamiento, el número de tokens (no aplica) ni si hubo etapas de RLHF o DPO (no aplica a esta tarea).

## Capacidades

- Separación de pista vocal a partir de mezclas musicales estéreo a 44,1 kHz.
- Procesamiento por fragmentos de 11,865 s con compensación de salida de 1,021.
- Funcionamiento recomendado con `overlap = 1.0` (sin solapamiento), lo que reduce coste computacional.
- Ejecución en WebGPU mediante LiteRT.js con precisión fp16.
- Ejecución en NPU (layout TDF `ntc` orientado a Adreno y aceleradores similares).
- Ejecución en ONNX Runtime, OpenVINO, DirectML y CoreML mediante el ONNX fp16.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de audio.

## Casos de uso

- Karaoke y pistas de acompañamiento: el modelo aísla la voz para generar una versión instrumental o una pista vocal separada, adecuado por su calidad de 12,700 dB de uSDR medio público y su bajo consumo de memoria (~682 MB en WebGPU).
- Edición y remezcla musical en el navegador: al ejecutarse con LiteRT.js y WebGPU, permite separar voces en una aplicación web sin servidor, con un rendimiento de 2,81× HTDemucs en una Vega 8.
- Preprocesado para transcripción y análisis: separar la voz antes de enviarla a un sistema de reconocimiento de habla o de análisis de letras mejora la relación señal-ruido del material de entrada.
- Producción musical y muestreo: extraer vocales limpias para remuestreo, mashups o creación de samples, aprovechando el corte de banda a 11,8 kHz y la compensación de salida ajustada.
- Procesamiento por lotes en servidores con ONNX Runtime: el ONNX fp16 con E/S fp32 permite integrarse en pipelines existentes de separación de fuentes con OpenVINO o DirectML.
- Aplicaciones móviles y de borde: el TFLite con layout TDF está pensado para NPU, lo que facilita la separación de voces en dispositivos con aceleradores de bajo consumo.
- Evaluación comparativa de separadores: al estar en la frontera de Pareto de Dichroic, sirve como referencia de velocidad/calidad frente a HTDemucs en experimentos de investigación.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| `musdb30` vocal uSDR (50 clips) | 10,561 dB |
| `cc30` vocal uSDR (50 clips) | 14,839 dB |
| `splice30` vocal uSDR | 10,946 dB |
| Media publica (`musdb30 + cc30`, 100 clips) | 12,700 dB (HTDemucs: 11,41 dB) |
| Media de 3 conjuntos (`Q3`, 150 clips) | 12,115 dB |
| Velocidad LiteRT.js WebGPU fp16 (Vega 8) | 2,81× HTDemucs (11,45× en tiempo real, 1036 ms/fragmento, 45,32 dB SNR fp16) |
| Memoria pico de proceso WebGPU | ~682 MB (HTDemucs: ~1614 MB) |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; la memoria pico de proceso medida en WebGPU es de ~682 MB, muy por debajo de los ~1614 MB de HTDemucs.
- GPU recomendadas: el autor cita ejecución en WebGPU de Adreno y en NPU; también es válido cualquier acelerador compatible con ONNX Runtime, OpenVINO, DirectML o CoreML. No se especifican modelos concretos como A100, H100 o RTX 4090.
- GPU de consumo: cabe en iGPU como la Vega 8 (medida de referencia) y, por el tamaño de memoria, en GPUs de consumo con WebGPU; no se detallan requisitos mínimos.
- Opciones de despliegue: LiteRT.js (WebGPU, fp16), LiteRT/TFLite para NPU, ONNX Runtime, OpenVINO, DirectML y CoreML.
- Latencia y throughput: 1036 ms por fragmento de 11,865 s en Vega 8 con LiteRT.js WebGPU fp16, equivalente a 11,45× tiempo real y 2,81× HTDemucs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / fragmento | Calidad (uSDR publico) | Velocidad relativa | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Voc_FT_3x | no disponible | 11,865 s por fragmento | 12,700 dB | 2,81× HTDemucs (Vega 8) | MIT | Hugging Face (LiteRT, ONNX) |
| HTDemucs | no disponible | no disponible | 11,41 dB | 1,00× (referencia) | no disponible en la informacion | Referencia citada por el autor |
| UVR-MDX-NET-Voc_FT | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion | Modelo base del que deriva |

## Limitaciones y advertencias

- Solo procesa la banda hasta 11,8 kHz; los agudos por encima de ese corte no se reconstruyen.
- El modelo está especializado en voces; no separa batería, bajo u otros instrumentos.
- El rendimiento medido corresponde a los conjuntos `musdb30`, `cc30` y `splice30`; no hay datos sobre otros dominios musicales.
- La ejecución recomendada es con `overlap = 1.0` (sin solapamiento), lo que puede producir artefactos en las fronteras entre fragmentos si no se gestiona el chunking.
- La compensación de salida es 1,021; ignorarla altera el nivel de la señal separada.
- No se han publicado datos de sesgos, alucinación (no aplica) ni limitaciones idiomáticas en la información disponible.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones de los datos de entrenamiento originales de UVR-MDX-NET-Voc_FT, no detalladas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/KTibow/Voc_FT_3x
- Repositorio del proyecto Dichroic: https://github.com/KTibow/dichroic
