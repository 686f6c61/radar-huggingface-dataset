# Lucasgitguy-co/LvW-Stems

## Resumen

LvW-Stems es un modelo experimental de separación de fuentes musicales (music source separation) publicado por el usuario Lucasgitguy-co en Hugging Face. Su función es dividir audio estéreo de música en cuatro pistas (stems): voces, batería, bajo y "otros". Está implementado en ONNX con aproximadamente 9,5 millones de parámetros y pensado para ejecutarse en el navegador mediante WebGPU.

El modelo es una red de band-split que agrupa 1.024 bins espectrales en 32 bandas y predice una máscara softmax por stem, compartida entre los dos canales estéreo. Las transformadas de Fourier y la reconstrucción las realiza el entorno anfitrión (el navegador o el decodificador Python `separate.py`).

Su relevancia es limitada: el propio autor documenta que el modelo no supera el umbral de calidad de separación en ninguno de los cuatro stems (SDR medio de 2,55 dB frente a 8,38 dB de htdemucs en MUSDB18-HQ), aunque sí pasa los tests de velocidad en WebGPU (factor de tiempo real 0,086 en un Apple M4) y de continuidad en fronteras de chunk. Debe considerarse una prueba de concepto de separación en cliente, no un separador listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Band-split network con 7 bloques de convolución temporal y predicción de máscaras softmax por bin |
| Parametros totales | 9.497.472 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; procesa chunks de 256 frames (32 frames de contexto a cada lado, 192 hops útiles) |
| Tipos de cuantizacion | FP16 y INT8 (pesos cuantizados, activaciones en float32) |
| Idiomas soportados | No disponible (modelo de audio, sin interfaz de texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (`lvw-stems-fp16.onnx` 19,01 MB; `lvw-stems-int8.onnx` 9,63 MB) |

## Arquitectura y entrenamiento

La red es una band-split network con 9.497.472 parámetros aprendidos. Agrupa 1.024 bins en 32 bandas y aplica siete bloques de convolución temporal que comparten información entre bandas. A cada bin predice un softmax sobre los cuatro stems, retiene la fase de la mezcla y extiende la máscara media por frame a las frecuencias por encima de 11,025 kHz. La interfaz espera audio estéreo a 44,1 kHz procesado con ventana Hann periódica de 4.096 muestras, hop de 1.024 y FFT directa sin escalar; las características de entrada son el logaritmo natural de uno más la magnitud por canal, agregadas como media y diferencia absoluta en un tensor float32 de forma `[1, 256, 1024, 2]`. La salida son máscaras float32 `[1, 256, 1024, 4]` en orden vocals, drums, bass, other.

El entrenamiento partió de cero (from scratch) durante 6.000 pasos de AdamW en un Apple M4, con 3,295 horas de fragmentos de 992 grabaciones distintas de Free Music Archive (899 con licencia CC BY, 93 con CC0) y 32 grabaciones adicionales reservadas para selección de checkpoint. El mejor loss de validación se dio en el paso 5.500. Los objetivos de entrenamiento fueron pseudo-stems generados por Spleeter 4stems (máscaras de ratio de magnitud al cuadrado combinadas entre canales mediante la energía de la mezcla). No hubo RLHF, DPO ni ajuste posterior.

## Capacidades

- Separación de audio musical estéreo en cuatro stems: voces, batería, bajo y otros.
- Inferencia en navegador vía ONNX Runtime WebGPU, con fallback a CPU (desactivado en las pruebas del autor).
- Decodificación Python de referencia para uso fuera del navegador (`separate.py`, Python 3.12 con uv).
- Procesado por chunks secuenciales con solapamiento y reconstrucción Hann overlap-add normalizada.
- Fidelidad numérica en fronteras de chunk: error máximo absoluto de 1,86e-7 entre la suma de stems y la mezcla, verificado en ventanas de 4.096 muestras alrededor de 40 uniones.
- No soporta tool calling, agentes, razonamiento, visión, texto ni capacidades multilingües (no aplica).

## Casos de uso

- Prototipado de separadores de fuentes en el navegador: el modelo se integra en un Web Worker y permite experimentar con separación en cliente sin servidor, con un factor de tiempo real de 0,086 en WebGPU sobre Apple M4.
- Integración en reproductores web con pistas conmutables (karaoke, mute de instrumentos): encaja en el proyecto stem-player del autor, que reutiliza el mismo worker para portátil y altavoz.
- Pruebas de concepto de cuantización ONNX: el repositorio permite comparar FP16 frente a INT8 en el mismo pipeline (error medio de máscara 0,0010162 frente a 0,0000524 en CPU).
- Evaluación comparativa de arquitecturas band-split frente a htdemucs sobre MUSDB18-HQ: el README documenta el protocolo y los resultados para reproducir la comparación.
- Investigación sobre artefactos de chunking: el null test con desplazamiento de rejilla de 65.536 muestras sirve como plantilla de benchmarking numérico de solapamientos.
- Herramienta educativa para entender pipelines de separación (STFT, máscaras, overlap-add): el modelo de 19 MB y la documentación detallada de la interfaz lo hacen adecuado para laboratorios y demostraciones.
- No se recomienda para aplicaciones de producción con requisitos de calidad (edición musical profesional, transcripción asistida o remezclas), dado el bajo SDR documentado y el leakage entre instrumentos, especialmente entre bajo y batería.

## Benchmarks y rendimiento

SDR medio en dB sobre las 50 canciones de test de MUSDB18-HQ (estéreo, pista completa), con htdemucs como línea base (checkpoint 955717e8, sin random shifts, 25 % de solapamiento). Variante evaluada: LvW-Stems FP16 en ONNX Runtime sobre CPU.

| Stem | htdemucs | LvW-Stems fp16 | Shortfall |
| --- | ---: | ---: | ---: |
| Vocals | 8,70 | 2,72 | 5,98 |
| Drums | 9,94 | 3,53 | 6,41 |
| Bass | 8,71 | 2,05 | 6,66 |
| Other | 6,19 | 1,91 | 4,28 |
| Mean | 8,38 | 2,55 | 5,83 |

El umbral de calidad era una brecha máxima de 2,00 dB por stem; el modelo no lo cumplió en ninguno. El scoring suma 1e-7 a cada energía y calcula 10 log10 de la energía de referencia dividida por la energía del error cuadrático en ambos canales.

Rendimiento en Playwright Chromium 160.0.8195.19 sobre Apple M4 (16 GB): 180 segundos de FMA track 614 separados en 15,54 s en WebGPU (factor de tiempo real 0,086, límite 0,5), incluyendo startup del worker, pesos FP16 servidos localmente, inicialización, transformadas, inferencia y reconstrucción estéreo; excluye descarga, decodificación de audio y almacenamiento. Una segunda ejecución descargando los pesos desde Hugging Face tardó 33,81 s (factor 0,188), con cargas de sistema distintas.

Error medio absoluto de máscara sobre un extracto FMA de 256 frames, frente al checkpoint original en PyTorch:

| Archivo ONNX | Bytes | Error en CPU | Error en WebGPU |
| --- | ---: | ---: | ---: |
| lvw-stems-fp16.onnx | 19.014.539 | 0,0000524 | 0,0004505 |
| lvw-stems-int8.onnx | 9.629.674 | 0,0010162 | 0,0008997 |

## Requisitos de hardware

- VRAM estimada: no disponible en la información; con 19 MB (FP16) o 9,6 MB (INT8) de pesos, el requisito de memoria es despreciable frente al buffer de audio y los tensores de activación.
- GPU recomendadas en cliente: WebGPU en Apple M4 (se ha medido), cualquier GPU con soporte WebGPU; en el servidor la variante ONNX se ha probado sólo en CPU.
- Cabe en GPU consumer y en cualquier portátil compatible con WebGPU dado el tamaño del modelo; no se han publicado mediciones de VRAM.
- Opciones de despliegue: ONNX Runtime Web (WebGPU) en navegador y ONNX Runtime en Python mediante el decodificador `separate.py` del repositorio de origen. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de audio).
- Latencia y throughput: 15,54 s para 180 s de audio (factor de tiempo real 0,086) con pesos locales en WebGPU; 33,81 s (factor 0,188) descargando desde Hugging Face. No hay datos de throughput en CPU para la evaluación completa.

## Comparativa con modelos similares

| Modelo | Parámetros | Arquitectura | SDR medio en MUSDB18-HQ | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LvW-Stems | 9.497.472 | Band-split + 7 bloques temporales, ONNX | 2,55 dB (FP16, ONNX Runtime CPU) | MIT | Hugging Face, 5 descargas |
| htdemucs (baseline) | No disponible en la información | Híbrida transformador-convolución | 8,38 dB (checkpoint 955717e8, 25 % overlap) | Código MIT; pesos restringidos a uso científico | Codebase Demucs (facebookresearch) |
| Spleeter 4stems | No disponible en la información | U-Net sobre espectrograma | No disponible en la información | MIT (pesos); conversión ONNX Apache-2.0 | Paper JOSS y versión ONNX en Hugging Face |

Las cifras de SDR de htdemucs y Spleeter no son directamente comparables entre sí con las del README salvo por la línea base aportada por el autor; el modelo destaca únicamente en tamaño y despliegue en cliente.

## Limitaciones y advertencias

- Calidad de separación muy por debajo de la línea base: brecha media de 5,83 dB respecto a htdemucs, con fallo en las cuatro pistas frente al umbral de 2,00 dB. El autor recomienda usarlo solo como separador experimental.
- Leakage esperado entre instrumentos, en particular entre bajo y batería.
- Resolución espectral limitada por el diseño band-split (32 bandas) y por la extensión de la máscara media por frame por encima de 11,025 kHz, lo que reduce la precisión en altas frecuencias.
- Reutiliza la fase de la mezcla, lo que introduce artefactos en solos y pasajes con solapamiento de instrumentos.
- Entrenamiento sobre pseudo-stems de Spleeter, no sobre stems reales, lo que limita la calidad de los objetivos.
- Sin listening panel: las pruebas de calidad se basan únicamente en métricas numéricas (SDR, error de máscara, continuidad en fronteras).
- La única evaluación completa de SDR se hizo sobre 50 canciones de MUSDB18-HQ en CPU; no hay resultados publicados de INT8 ni de WebGPU en el conjunto completo.
- Repositorio con tamaño 0.0 GB, 5 descargas y 0 likes; sin garantías de mantenimiento.
- La licencia MIT aplica al modelo; el autor documenta que las pseudo-etiquetas de Spleeter provienen de pesos MIT, el audio de FMA es CC BY o CC0 y que no se usó audio de MUSDB18-HQ en entrenamiento ni selección de checkpoint.
- Los pesos de htdemucs empleados solo como referencia de evaluación tienen restricciones de uso científico, no comercial.
- El modelo no incluye ningún componente de texto, por lo que no se han evaluado sesgos lingüísticos ni de otro tipo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/LvW-Stems
- Pesos FP16: https://huggingface.co/Lucasgitguy-co/LvW-Stems/resolve/main/lvw-stems-fp16.onnx
- Pesos INT8: https://huggingface.co/Lucasgitguy-co/LvW-Stems/resolve/main/lvw-stems-int8.onnx
- Repositorio de código fuente: https://github.com/Gitguy268/LvW-Stems
- Integración en stem-player (PR 32): https://github.com/Gitguy268/stem-player/pull/32
- Spleeter 4stems (paper JOSS): https://doi.org/10.21105/joss.02154
- Spleeter 4stems ONNX: https://huggingface.co/Best-Practice/spleeter-4stems-onnx
- Free Music Archive: https://github.com/mdeff/fma
- MUSDB18-HQ: https://doi.org/10.5281/zenodo.3338373
- htdemucs (Demucs): https://github.com/facebookresearch/demucs/issues/327
