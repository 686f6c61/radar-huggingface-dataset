# KTibow/Voc_FT_4x

## Resumen

Voc_FT_4x es un modelo de separación de fuentes de audio especializado en la extracción de voces (vocal separation), desarrollado por KTibow como parte del proyecto Dichroic. No es un modelo de lenguaje: es una red neuronal convolucional de tipo U-Net con bloques TFC-TDF (time-frequency convolutional con time-distributed fully connected) derivada de UVR-MDX-NET-Voc_FT, optimizada para ejecutarse a 4× la velocidad del modelo base manteniendo la banda completa de 11,8 kHz. El modelo se distribuye en formato LiteRT (TFLite) y ONNX, con soporte para WebGPU y NPU.

La propuesta de valor es una frontera de Pareto de velocidad frente a calidad: según la model card, supera a HTDemucs en +0,94 dB de uSDR vocal en el conjunto público (12,345 dB frente a 11,41 dB) ejecutándose a 3,44× su velocidad en WebGPU fp16, y con un uso de memoria de proceso de aproximadamente 648 MB frente a los ~1614 MB de HTDemucs. Está pensado para inferencia en el navegador y en dispositivos de consumo, no para servidores de altas prestaciones.

El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, el repositorio ocupa 0.0 GB y no declara pipeline ni idiomas. Es relevante para desarrolladores que necesitan separación vocal en tiempo real o de baja latencia en el cliente (navegador, móvil, NPU), donde el coste computacional y la memoria son la restricción principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TFC-TDF U-Net (MDX-Net), variante `K2048_d32_noL0TDF` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; procesa chunks de 11,865 s a 44,1 kHz |
| Tipos de cuantizacion | fp16 (ONNX y LiteRT WebGPU); fp32 en E/S del ONNX |
| Idiomas soportados | no disponible (modelo de audio, no linguistico) |
| Licencia | MIT |
| Formato de pesos | TFLite (`model.tflite`), ONNX (`model_fp16.onnx`), `config.json` |
| Frecuencia de muestreo | 44.100 Hz, estéreo |
| STFT | `n_fft = 7680`, `hop = 1024`, ventana Hann periodica, `center = True` |
| Tensor de entrada/salida | `[1, 4, 2048, 512]` (estéreo × real/imag) |
| Corte de banda | 11,8 kHz |
| Duracion por chunk | 11,865 s |
| Overlap recomendado | 1.0 (desactivar solapamiento) |
| Compensacion de salida | 1.021 |
| Layout de capas | L0 32/48/32/32, L1 96/96, p70 deep (104/96/120/144), sin TDF en L0 |
| Libreria | litert |

## Arquitectura y entrenamiento

La arquitectura es una U-Net que opera sobre representaciones tiempo-frecuencia (espectrogramas STFT) con bloques TFC-TDF, el esquema clasico de MDX-Net para separación de fuentes. La variante `K2048_d32_noL0TDF` elimina las capas TDF de 40 canales en el nivel L0, lo que la hace compatible con WebGPU de Adreno y con ejecución en NPU, y mantiene la banda completa de 11,8 kHz. El modelo parte de UVR-MDX-NET-Voc_FT y se ha destilado sobre si mismo (self-distillation) durante 50.000 pasos para recuperar calidad tras la poda de capas y el aumento de velocidad.

No se dispone de información sobre el volumen exacto de datos de entrenamiento, la composición del dataset ni el uso de técnicas de RLHF o DPO (no aplicables a este tipo de modelo). La innovación técnica destacable es la combinación de poda estructural selectiva (eliminación de TDF en L0), self-distillation y un layout de canales alineado con las restricciones de WebGPU y NPU, que permite ejecutar el modelo en el navegador con precisión fp16 y un SNR de 45,47 dB respecto a fp32.

## Capacidades

- Separación de voces (vocal separation) sobre mezclas musicales estéreo a 44,1 kHz.
- Conservación de la banda completa hasta 11,8 kHz, sin recorte de agudos.
- Procesamiento por chunks de 11,865 s con overlap configurable (recomendado 1.0).
- Inferencia en navegador mediante LiteRT.js con WebGPU y precisión fp16.
- Ejecución en NPU mediante el layout `ntc` de TDF.
- Compatibilidad con ONNX Runtime, OpenVINO, DirectML y CoreML a través de `model_fp16.onnx`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje.
- No tiene capacidades multilingües ni de generación de texto.

## Casos de uso

- **Separación vocal en el navegador:** integrar `model.tflite` con LiteRT.js y WebGPU permite extraer la voz de una canción directamente en el cliente, sin enviar audio a un servidor. Los ~648 MB de memoria de proceso y los 868 ms por chunk lo hacen viable en equipos de consumo.
- **Karaoke y edición de audio en tiempo real:** con un chunk de 11,865 s y overlap desactivado, el modelo puede generar pistas instrumentales o vocales al vuelo en aplicaciones de edición, a 3,44× la velocidad de HTDemucs.
- **Procesamiento por lotes en dispositivos con NPU:** el layout `ntc` y la ausencia de TDF en L0 permiten desplegar el modelo en NPU de móviles o mini-PC, reduciendo el consumo energético frente a ejecuciones en CPU.
- **Pipelines de preproducción musical:** usar `model_fp16.onnx` con ONNX Runtime u OpenVINO para separar voces de maquetas antes de la mezcla, con una calidad media de 11,773 dB uSDR en el conjunto de tres sets (Q3).
- **Transcripción y análisis de audio previo:** separar la voz antes de pasarla a un sistema ASR o de análisis prosódico, aprovechando la banda completa de 11,8 kHz para preservar consonantes y fricativas.
- **Aplicaciones de accesibilidad y doblaje:** aislar voces de material audiovisual en el dispositivo para subtitulado, doblaje o reducción de ruido de fondo, sin depender de infraestructura en la nube.
- **Investigación en separación de fuentes:** servir como punto de referencia de la frontera de Pareto velocidad/calidad del proyecto Dichroic, reproducible con `config.json` y los conjuntos musdb30, cc30 y splice30.

## Benchmarks y rendimiento

Datos publicados en la model card (overlap = 1.0):

| Metrica | Valor |
|---|---|
| `musdb30` vocal uSDR (50 clips) | 10,219 dB |
| `cc30` vocal uSDR (50 clips) | 14,471 dB |
| `splice30` vocal uSDR | 10,630 dB |
| Media publica (`musdb30 + cc30`, 100 clips) | 12,345 dB (HTDemucs: 11,41 dB) |
| Media de 3 sets (`Q3`, 150 clips) | 11,773 dB |
| Velocidad LiteRT.js WebGPU fp16 (minibot Vega 8) | 3,44× HTDemucs (13,67× RT, 868 ms/chunk) |
| SNR fp16 frente a fp32 | 45,47 dB |
| Memoria de proceso WebGPU pico | ~648 MB (HTDemucs: ~1614 MB) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks de lenguaje, ya que el modelo no realiza tareas de texto.

## Requisitos de hardware

- **VRAM estimada:** no disponible de forma explícita; la memoria de proceso WebGPU pico medida es de ~648 MB en fp16.
- **GPU recomendadas:** cualquier GPU con soporte WebGPU; el benchmark se realizó en un mini-PC con Vega 8 (GPU integrada).
- **Consumer GPU:** sí, cabe en GPU integradas y en cualquier GPU de consumo con WebGPU; también en NPU compatibles con el layout `ntc`.
- **Opciones de despliegue:** LiteRT.js (WebGPU, fp16), LiteRT con NPU, ONNX Runtime, OpenVINO, DirectML y CoreML mediante `model_fp16.onnx`.
- **Latencia y throughput:** 868 ms por chunk de 11,865 s en Vega 8 con WebGPU fp16, equivalente a 3,44× la velocidad de HTDemucs y 13,67× en tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / chunk | Calidad vocal (uSDR) | Velocidad relativa | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Voc_FT_4x | no disponible | 11,865 s a 44,1 kHz | 12,345 dB (media publica) | 3,44× HTDemucs | MIT | Hugging Face (TFLite + ONNX) |
| HTDemucs | no disponible | no disponible | 11,41 dB (media publica) | 1,00× | MIT | Repositorio oficial de Demucs |
| UVR-MDX-NET-Voc_FT (base) | no disponible | no disponible | no disponible | no disponible | no disponible | UVR / Hugging Face |

La comparación se limita a los datos publicados en la model card; no se dispone de cifras de UVR-MDX-NET-Voc_FT para parámetros, velocidad o calidad en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado en separación vocal: no realiza generación de texto, razonamiento, código ni tareas de lenguaje.
- No hay información sobre sesgos, composición del dataset de entrenamiento ni evaluación en dominios distintos de música (podcast, cine, habla espontánea).
- Riesgo de artefactos y alucinaciones espectrales en mezclas con voces muy reverberadas, coros densos o instrumentos con contenido armónico en la banda vocal.
- El rendimiento medido se limita a los conjuntos musdb30, cc30 y splice30; no se han publicado evaluaciones en otros corpus.
- El chunk de 11,865 s y el overlap recomendado de 1.0 implican que mezclas más largas deben trocearse, con posible discontinuidad en las fronteras si no se gestiona el solapamiento.
- La licencia MIT permite uso comercial, pero conviene verificar la procedencia de los datos de entrenamiento del modelo base UVR-MDX-NET-Voc_FT.
- El repositorio tiene 0 descargas y 0 likes: no hay evidencia de uso en producción ni validación independiente.
- La fecha de creación indicada (2026-12-13) es futura respecto a la consulta; conviene verificar la integridad y vigencia de los artefactos antes de desplegarlos.

## Enlaces

- Hugging Face: https://huggingface.co/KTibow/Voc_FT_4x
- Repositorio del proyecto Dichroic: https://github.com/KTibow/dichroic
