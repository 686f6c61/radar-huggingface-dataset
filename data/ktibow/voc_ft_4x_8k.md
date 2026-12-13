# KTibow/Voc_FT_4x_8k

## Resumen

Voc_FT_4x_8k es un modelo de separación de fuentes de audio especializado en la extracción de voces (vocal separation), desarrollado por KTibow como parte del ecosistema Dichroic. Se trata de una variante optimizada del conocido UVR-MDX-NET-Voc_FT, una red TFC-TDF U-Net empleada habitualmente en tareas de karaoke y limpieza de pistas vocales. La innovación principal no reside en la arquitectura base, sino en el proceso de destilación y ajuste que permite ejecutar el modelo a una velocidad 4 veces superior a la del original, reduciendo el coste computacional de forma drástica.

El modelo está diseñado específicamente para pipelines de reconocimiento automático de voz (ASR) y alineación de letras, escenarios en los que las frecuencias superiores a 8 kHz se descartan de todos modos. Por ello, la representación interna trabaja con un corte a 8,8 kHz, lo que reduce el tamaño de los tensores y acelera la inferencia sin pérdida perceptible en la tarea objetivo. El resultado es un separador que supera a HTDemucs en calidad objetiva (11,965 dB de uSDR vocal frente a 11,41 dB) operando a mayor velocidad.

La relevancia actual del modelo radica en su orientación a despliegue en navegador y en dispositivos de borde: se distribuye en formatos LiteRT (TFLite) y ONNX fp16, con soporte explícito para WebGPU y NPUs, y un consumo de memoria muy contenido (~655 MB frente a ~1614 MB de HTDemucs). Esto lo hace adecuado para aplicaciones web de karaoke, herramientas de transcripción en cliente y procesamiento de audio en tiempo real sin infraestructura dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TFC-TDF U-Net (base UVR-MDX-NET-Voc_FT), variante G2_K1536 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; chunk de audio de 11,865 s por inferencia |
| Tipos de cuantizacion | fp16 (ONNX y LiteRT WebGPU); fp32 en I/O del ONNX |
| Idiomas soportados | no disponible (independiente del idioma; opera sobre señal de audio) |
| Licencia | MIT |
| Formato de pesos | TFLite (model.tflite, layout ntc para WebGPU/NPU) y ONNX fp16 (model_fp16.onnx) |

## Arquitectura y entrenamiento

El modelo parte de UVR-MDX-NET-Voc_FT, una red TFC-TDF U-Net (Time-Frequency Convolution con Time-Distributed Fully connected) ampliamente utilizada en la comunidad de separación de fuentes. Sobre esta base, KTibow aplica una configuración concreta denominada G2_K1536, que ajusta los canales por capa (L0 32/48/48/32, L1 96/96, bloque p70 profundo 104/96/120/144, TDF con h0=96) y elimina las capas de anchura 40 para favorecer la ejecución en WebGPU de Adreno y en NPUs. La representación es espectrograma STFT con n_fft = 7680, hop = 1024, ventana Hann periódica y center = True, con un tensor de entrada/salida de [1, 4, 1536, 512] (estéreo × parte real/imaginaria) y corte a 8,8 kHz.

El entrenamiento consiste en un proceso de autodestilación de 50.000 pasos, en el que el modelo aprende a reproducir la salida del separador original manteniendo la fidelidad vocal pero con una arquitectura más ligera y rápida. El modelo opera a 44,1 kHz estéreo en la interfaz, aunque internamente descarta las frecuencias superiores a 8 kHz, lo que es coherente con su uso previsto en ASR y alineación de letras a 16 kHz. Se recomienda desactivar el solapamiento (overlap = 1.0) y aplicar una compensación de salida de 1,021.

## Capacidades

- Separación de voces y acompañamiento instrumental en pistas musicales estéreo a 44,1 kHz.
- Extracción de la pista vocal limpia para alimentar sistemas de ASR o alineación de letras.
- Inferencia en navegador mediante LiteRT.js con WebGPU y precisión fp16.
- Ejecución en NPUs y aceleradores de borde gracias al layout ntc y a la eliminación de capas no amigables.
- Despliegue en ONNX Runtime, OpenVINO, DirectML y CoreML a través del modelo ONNX fp16.
- Procesamiento por chunks de 11,865 s con overlap configurable (recomendado 1.0).
- No soporta tool calling, agentes, visión ni generación de texto: es un modelo puramente de audio.

## Casos de uso

- Karaoke y eliminación de voz en web: el modelo puede ejecutarse en el navegador con WebGPU a 3,63× la velocidad de HTDemucs, permitiendo separar la voz de una canción subida por el usuario sin enviar el audio a un servidor y con ~655 MB de memoria pico.
- Preprocesado para ASR: al trabajar con corte a 8,8 kHz y chunks de 11,865 s, encaja directamente en pipelines de reconocimiento de voz a 16 kHz, donde las frecuencias altas se descartan; se usa para limpiar la señal antes de la transcripción.
- Alineación de letras y sincronización de subtítulos: la pista vocal aislada mejora la precisión de los alineadores forzados y de los sistemas de timestamps por palabra.
- Transcripción de música y podcasts con fondo musical: separar la voz permite reducir errores de ASR en grabaciones con música de fondo o ruido tonal.
- Herramientas de edición de audio en el cliente: integración en aplicaciones de escritorio o web (ONNX Runtime, CoreML, DirectML) para separar pistas sin depender de la nube.
- Procesamiento en dispositivos de borde y NPUs: el layout ntc y la ausencia de capas de anchura 40 permiten desplegarlo en aceleradores Adreno y NPUs de móvil para aplicaciones de audio en tiempo real.
- Investigación en separación de fuentes: sirve como punto de referencia rápido y ligero dentro de la frontera de Pareto Dichroic para comparar calidad uSDR frente a velocidad.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| musdb30 vocal uSDR (50 clips) | 10,045 dB |
| cc30 vocal uSDR (50 clips) | 13,885 dB |
| splice30 vocal uSDR | 10,608 dB |
| Media publica (musdb30 + cc30, 100 clips) | 11,965 dB (HTDemucs: 11,41 dB) |
| Media de 3 conjuntos (Q3, 150 clips) | 11,513 dB |
| Velocidad LiteRT.js WebGPU fp16 (minibot Vega 8) | 3,63× HTDemucs (14,78× en tiempo real, 803 ms/chunk, 45,90 dB fp16 SNR) |
| Memoria pico de proceso WebGPU | ~655 MB (HTDemucs: ~1614 MB) |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; la memoria pico de proceso WebGPU medida es de ~655 MB, lo que sugiere un consumo moderado también en GPU dedicada.
- GPU recomendadas: cualquier GPU con soporte WebGPU para el modelo LiteRT (probado en Vega 8 integrada); para ONNX, GPU con soporte DirectML, CoreML o CUDA a través de ONNX Runtime.
- Cabe en GPU de consumo: sí, incluso en gráficas integradas (Vega 8) y en navegador; el modelo está pensado para hardware modesto.
- Opciones de despliegue: LiteRT.js (WebGPU, fp16), ONNX Runtime, OpenVINO, DirectML, CoreML; no se mencionan vLLM, llama.cpp ni Ollama (no aplican a este tipo de modelo).
- Latencia y throughput: 803 ms por chunk de 11,865 s en Vega 8 con WebGPU fp16, equivalente a 14,78× tiempo real y 3,63× la velocidad de HTDemucs.

## Comparativa con modelos similares

| Modelo | Tipo | Calidad vocal (uSDR publico) | Velocidad relativa | Memoria pico | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Voc_FT_4x_8k (este) | TFC-TDF U-Net destilada | 11,965 dB | 3,63× HTDemucs | ~655 MB | MIT | HF (TFLite + ONNX) |
| HTDemucs | Hybrid Transformer Demucs | 11,41 dB | 1,00× (referencia) | ~1614 MB | MIT (repo original) | Repo oficial |
| UVR-MDX-NET-Voc_FT | TFC-TDF U-Net original | no disponible en la informacion | inferior a 1,3× (segun frontera Dichroic) | no disponible | no disponible | UVR / comunidad |

## Limitaciones y advertencias

- Modelo especializado exclusivamente en separación vocal; no realiza generación de texto, razonamiento, código ni tareas multimodales.
- El corte a 8,8 kHz descarta información por encima de esa frecuencia; no es adecuado para aplicaciones que requieran fidelidad de banda completa (por ejemplo, remasterización musical de alta calidad).
- Entrenado y evaluado sobre conjuntos concretos (musdb30, cc30, splice30); el rendimiento puede degradarse en géneros, idiomas o grabaciones alejadas de la distribución de entrenamiento.
- No se han publicado datos sobre sesgos demográficos ni sobre comportamiento con voces no occidentales o instrumentación atípica.
- Riesgo de artefactos y de filtración de acompañamiento en pasajes con voces muy procesadas, coros densos o reverberación intensa.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías; conviene validar el modelo en el dominio concreto antes de producción.
- El modelo está pensado para inferencia con overlap = 1.0; usar solapamiento puede alterar las métricas de calidad y velocidad reportadas.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KTibow/Voc_FT_4x_8k
- Repositorio Dichroic (GitHub): https://github.com/KTibow/dichroic
- Modelo base UVR-MDX-NET-Voc_FT: no disponible en la informacion proporcionada
- Paper de HTDemucs (referencia comparativa): no disponible en la informacion proporcionada
