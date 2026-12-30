# AlbyteECO/SubRoformer-Eco

## Resumen

SubRoformer-Eco es un modelo de separación de fuentes musicales (music source separation) de 97,2 millones de parámetros desarrollado por AlbyteECO. Deriva de SubRoformer-B y se distribuye como un fine-tune "endurecido para producción" con licencia MIT y entrenamiento realizado sobre fuentes con permisividad comercial (CC-BY-4.0). Su tarea principal es separar una mezcla de audio estéreo a 48 kHz en cuatro pistas: voces, bajo, batería y "other".

El modelo se apoya en una arquitectura MaskNetwork de tipo RoFormer/Band-Split que transforma una representación espectral compleja en máscaras por fuente. La innovación de despliegue es su contrato Split-DSP: la parte neural se exporta a ONNX (FP16 de 187,59 MB) y el análisis/síntesis de la señal se delega a un banco de filtros polifásico en `dsp.safetensors` (23,48 MB) pensado para implementarse en Rust con `rustfft`, sin necesidad de reconstrucción desde memoria.

Es relevante ahora porque ofrece separación de 4 pistas con un consumo de memoria muy bajo (1,94 GiB de Peak RSS y 0,92 GB de Peak VRAM en Tesla T4) y un checkpoint final ("Ramen") obtenido mediante un barrido de Model Soup de 10 candidatos en espacio de pesos, con ganancias declaradas frente al modelo base upstream: +4,69 dB de SDR en voces y +2,09 dB en la media de 4 pistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MaskNetwork tipo RoFormer con Split-DSP (análisis/síntesis polifásico separado en `dsp.safetensors`) |
| Parametros totales | 97,2 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa ventanas estéreo de 2 s; audio a 48 kHz, `[B, 2, 96000]`) |
| Tipos de cuantizacion | FP32, FP16 (producción), INT8 (experimental) |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (395,40 MB) y ONNX (FP32 373,53 MB, FP16 187,59 MB, INT8 99,72 MB) |

## Arquitectura y entrenamiento

SubRoformer-Eco emplea una `MaskNetwork` con representación espectral real de dimensiones `[B, 128, T, 128]` que produce máscaras `[B, 4, 128, T, 128]` (4 stems), exportada con opset 17 de ONNX y frontera de E/S en FP32. La entrada de audio es estéreo a 48 kHz (`[B, 2, 96000]`, es decir, bloques de 2 s), que pasa por un análisis polifásico FP32 implementado en el banco de filtros `dsp.safetensors`; tras aplicar las máscaras, una síntesis FP32 con solapamiento y suma (OLA) reconstruye las cuatro pistas con "0-sample drift".

El checkpoint final, denominado "Ramen", es una combinación lineal en espacio de pesos: `0,30 × Base + 0,35 × P2 + 0,35 × 3C`, seleccionada mediante un Model Soup sweep de 10 candidatos sin regresión en ninguna de las cuatro pistas. El autor indica que el 100 % del pipeline de fine-tuning usa fuentes con licencia CC-BY-4.0 y filtrado "Food Grade" (solo datos DIAMOND), y remite a `NOTICE` para la procedencia de los pesos base. No se especifica en la información disponible el número de tokens/horas de entrenamiento, la composición exacta del dataset ni si se aplicó RLHF o DPO (no aplicable a una tarea de separación de audio). La evaluación se realizó sobre un conjunto congelado de 12 pistas de 10 s y 8 pistas de 10 s solo instrumentales, remuestreado a 44,1 kHz y con enmascarado de ventanas silenciosas (RMS < 1e-4).

## Capacidades

- Separación conjunta de 4 pistas (voces, bajo, batería y "other") en audio estéreo a 48 kHz.
- Procesado por bloques de 2 s con reconstrucción OLA de deriva nula.
- Inferencia en ONNX Runtime vía `ort` y DSP en Rust con `rustfft` (despliegue standalone sin PyTorch).
- Cuantización FP32, FP16 e INT8 (esta última experimental) con E/S FP32 en el modelo ONNX.
- Procesado por lotes (`B`) y streaming con indexación de offsets en ficheros tar para mantener la RAM constante.
- Medición interna de calidad de máscara (mask SNR) y detección de NaN/Inf (0 en todos los artefactos publicados).
- No dispone de capacidades de texto, visión, tool calling ni razonamiento multi-paso; es exclusivamente un modelo audio-to-audio.

## Casos de uso

- Separación de pistas para producción musical: el modelo genera stems de voces, bajo, batería y resto a partir de una mezcla estéreo, lo que permite remezclas y masterización independiente sin acceder a las sesiones originales.
- Karaoke y extracción de voz: al aislar la pista de voces con +4,69 dB de SDR sobre el base upstream, es adecuado para generar versiones instrumentales y pistas vocales limpias.
- Pipeline de streaming en Rust: el contrato Split-DSP (ONNX FP16 de 187,59 MB + `dsp.safetensors` de 23,48 MB) permite integrar la separación en servicios nativos con `ort` + `rustfft` sin dependencias de PyTorch, con RTF de 0,127 (7,9× más rápido que tiempo real) en CUDA.
- Procesado por lotes en nodos de bajo coste: el streaming por offsets tar y el pico de 1,94 GiB de RSS permiten procesar catálogos largos en instancias con poca memoria.
- Anonimización o limpieza de grabaciones habladas: la evaluación incluye voz hablada (CSTR VCTK) junto a canto (VocalSet) y acompañamiento multiinstrumento (Slakh2100), por lo que el modelo mantiene la voz en pistas con habla.
- Creación de datasets de entrenamiento para otros modelos de audio: la separación de stems permite construir pares (mezcla, fuente) a gran escala con licencia MIT y fuentes CC-BY-4.0.
- Aplicaciones editoriales y de postproducción: extracción de diálogo o música de fondo en piezas audiovisuales antes de la mezcla final.

## Benchmarks y rendimiento

Conjunto congelado: 12 × 10 s de pistas mixtas + 8 × 10 s de pistas solo instrumentales, remuestreo a 44,1 kHz, enmascarado de ventanas silenciosas, sin post-procesado de ganancia. RTF medido en Tesla T4 (PT = PyTorch).

| Modelo | Stems | Vocals SDR (dB) | SI-SDR (dB) | Media 4-Stem | Bleed (dBFS) | RTF (T4) | Peak VRAM | Peak RSS | W/T/L vs Ramen |
|---|---|---|---|---|---|---|---|---|---|
| SubRoformer-Eco (Ramen) | 4 | 13,315 | 18,504 | 16,967 | -82,405 | 1,5038 (PT) | 0,92 GB | 1,94 GiB | — |
| SubRoformer-B Base (1.4M) | 4 | 8,629 | 17,891 | 14,877 | -82,993 | 1,5585 (PT) | 0,92 GB | 1,96 GiB | 0/0/12 |
| HTDemucs (v4) | 4 | 0,973 | 10,669 | 10,347 | -67,556 | 0,2243 | 0,54 GB | 2,48 GiB | 0/0/12 |
| Mel-Band RoFormer (Kim) | 2 | 0,102 | 12,900 | — | -116,333 | 0,2566 | 1,87 GB | 3,06 GiB | 0/0/12 |
| BS-RoFormer (ep_317) | 2 | 10,072 | 16,764 | — | -147,112 | 0,7582 | 1,58 GB | 3,06 GiB | 0/0/12 |

Artefactos y eficiencia (latencia sobre bloques de 2 s):

| Artefacto | Ruta | Tamano | vs FP32 | Latencia media (2 s) | RTF (2 s) | Mask SNR mediana | NaN/Inf | Estado |
|---|---|---|---|---|---|---|---|---|
| `subroformer_eco_final_v2.safetensors` | `weights/` | 395,40 MB | — | 9.564,81 ms (CPU) | 4,782× | referencia | 0 | Maestro PyTorch |
| `subroformer_eco_core_fp32.onnx` | `onnx/` | 373,53 MB | 1,00× | 641,80 ms (CUDA) | 0,321× | 112,44 dB | 0 | Referencia de paridad |
| `subroformer_eco_core_fp16.onnx` | `onnx/` | 187,59 MB | 1,99× | 253,75 ms (CUDA) | 0,127× | 48,98 dB | 0 | Producción |
| `subroformer_eco_core_int8.onnx` | `experimental/` | 99,72 MB | 3,75× | 9.063,73 ms (CPU) | 4,532× | 14,24 dB | 0 | Experimental |

Nota del autor: los modelos orientados solo a canto (Mel-Band RoFormer, HTDemucs) suprimen segmentos de habla, lo que hunde su Vocals SDR en pistas con voz hablada; la comparación más justa es Ramen frente a SubRoformer-B Base (12/0/0).

## Requisitos de hardware

- VRAM: 0,92 GB de pico en Tesla T4 con el checkpoint de producción; el ONNX FP16 ocupa 187,59 MB en disco frente a 373,53 MB del FP32 y 99,72 MB del INT8.
- Memoria de sistema: 1,94 GiB de Peak RSS con streaming por offsets tar (frente a 2,48–3,06 GiB de los modelos comparados).
- GPU recomendadas: Tesla T4 como referencia medida (253,75 ms por bloque de 2 s con ONNX FP16 en CUDA); no se publican medidas específicas para A100, H100 ni RTX 4090. Por tamaño (97,2 M de parámetros y menos de 1 GB de VRAM) cabe en cualquier GPU consumer con más de 1 GB de VRAM.
- CPU: 9.564,81 ms por bloque de 2 s con safetensors en PyTorch (RTF 4,782×); el ONNX INT8 experimental tarda 9.063,73 ms en CPU (RTF 4,532×), lo que equivale a 37,69× más rápido que PyTorch CPU según el autor.
- Despliegue: ONNX Runtime vía `ort` y DSP en Rust con `rustfft` (ruta recomendada), más PyTorch con safetensors como maestro.
- Throughput: RTF 0,127 en CUDA (7,9× más rápido que tiempo real) con el ONNX FP16.
- Almacenamiento: repositorio de 1,1 GB, incluidos pesos, ONNX, `dsp.safetensors` (23,48 MB) y `dsp_buffers.json`.

## Comparativa con modelos similares

| Modelo | Parametros | Stems | Contexto / bloque | Rendimiento (Vocals SDR / 4-Stem) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SubRoformer-Eco | 97,2 M | 4 | 2 s a 48 kHz | 13,315 dB / 16,967 dB | MIT | Hugging Face, ONNX + Rust |
| SubRoformer-B Base | 97,2 M | 4 | 2 s a 48 kHz | 8,629 dB / 14,877 dB | no disponible en la informacion | Upstream del proyecto |
| HTDemucs v4 | no disponible | 4 | no disponible | 0,973 dB / 10,347 dB | no disponible en la informacion | Público (Meta) |
| BS-RoFormer (ep_317) | no disponible | 2 | no disponible | 10,072 dB / — | no disponible en la informacion | Público |
| Mel-Band RoFormer (Kim) | no disponible | 2 | no disponible | 0,102 dB / — | no disponible en la informacion | Público |

SubRoformer-Eco mejora al base upstream en las 12 comparaciones (12/0/0) y supera en SDR de voces y media de 4 pistas a HTDemucs v4, a costa de un RTF PyTorch mayor (1,5038 frente a 0,2243). Frente a BS-RoFormer, que solo separa 2 pistas, Ramen ofrece 4 pistas y mayor Vocals SDR (13,315 frente a 10,072 dB), aunque BS-RoFormer obtiene un mejor Bleed (-147,112 dBFS frente a -82,405 dBFS).

## Limitaciones y advertencias

- El modelo no está publicado con datos de sesgo demográfico ni de rendimiento por género musical; la información disponible no permite evaluar sesgos.
- Riesgo de alucinación en sentido literal no aplica, pero sí artefactos de separación: la cuantización INT8 reduce la mask SNR mediana a 14,24 dB frente a 48,98 dB en FP16, por lo que se marca como experimental.
- El conjunto de evaluación es reducido (12 + 8 pistas de 10 s) y a 44,1 kHz, pese a que el modelo opera a 48 kHz; las cifras no garantizan generalización a otros dominios.
- Los modelos comparados orientados a canto rinden peor en pistas con habla, lo que sesga la comparativa directa; el propio autor recomienda la comparación con SubRoformer-B Base.
- Longitud de contexto y número de idiomas no disponibles: es un modelo de audio, no de texto.
- Licencia MIT en el modelo, pero la procedencia de los pesos base upstream debe consultarse en `NOTICE`; el autor afirma usar solo fuentes CC-BY-4.0 en el fine-tuning.
- En producción conviene usar la ruta ONNX FP16 con DSP en Rust: el maestro PyTorch en CPU tiene RTF 4,782×, inviable en tiempo real.
- El bloque de procesado es de 2 s, por lo que hay que gestionar el solapamiento y la suma (OLA) para evitar cortes en pistas largas.

## Enlaces

- Hugging Face: https://huggingface.co/AlbyteECO/SubRoformer-Eco
- Paper (arXiv 2611.08130): https://arxiv.org/abs/2611.08130
- Benchmark y metodología: `BENCHMARK.md` en el repositorio del modelo
- Procedencia de pesos base: `NOTICE` en el repositorio del modelo
