# Acapellas/htdemucs-ft-onnx

## Resumen

HT-Demucs FT ONNX es una exportación completa a formato ONNX del modelo `htdemucs_ft` de Demucs, un sistema de separación de fuentes musicales que divide una canción en cuatro pistas (batería, bajo, otros y voz). Lo desarrolla el usuario Acapellas (con material asociado del ecosistema StemSplit) y se publica bajo licencia MIT. Resuelve el problema de ejecutar separación de stems de alta calidad sin depender de PyTorch en tiempo de inferencia, algo relevante para despliegues en producción, dispositivos móviles y entornos con recursos limitados.

El repositorio empaqueta los cuatro submodelos especialistas de `htdemucs_ft` (uno por stem) junto con un script agregador en numpy de unas 250 líneas que ejecuta la separación completa usando únicamente `onnxruntime`. Cada archivo `.onnx` pesa aproximadamente 316 MB, con un total de unos 1,26 GB. La verificación de paridad frente a la versión PyTorch original reporta una diferencia máxima absoluta inferior a 1e-3 por stem.

La relevancia actual del modelo reside en su calidad de separación de voz: alcanza un SDR de 9,19 dB en el test de MUSDB18-HQ, el valor más alto entre los separadores de código abierto según el benchmark propio del autor. Además, al funcionar sobre `onnxruntime`, permite ejecución en CPU, CoreML, CUDA y DirectML con un binario mucho más ligero que una instalación completa de PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HT-Demucs (hybrid transformer Demucs), exportado a ONNX; cuatro submodelos especialistas por stem |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio; procesa por fragmentos o chunks) |
| Tipos de cuantizacion | no disponible (los pesos publicados son ONNX de precisión original; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (procesamiento de audio; la model card declara `en` como idioma) |
| Licencia | MIT |
| Formato de pesos | ONNX (4 archivos `.onnx` de ~316 MB cada uno, ~1,26 GB total) |

## Arquitectura y entrenamiento

El modelo base es HT-Demucs FT, una variante de Demucs que combina un encoder/decoder convolucional con componentes de transformer híbrido para la separación de fuentes musicales. La versión "FT" (fine-tuned) entrena un especialista independiente por cada stem, de modo que cada submodelo se optimiza para extraer una fuente concreta. El repositorio exporta esos cuatro especialistas a ONNX y los agrega mediante una matriz de pesos one-hot por stem, lo que hace que la salida del conjunto sea idéntica a la del especialista correspondiente.

La exportación requirió resolver varios bloqueos técnicos de `torch.onnx.export` sobre Demucs: STFT compleja, uso de `fractions.Fraction`, `random.randrange` y `aten::_native_multi_head_attention`. El paquete `demucs-onnx` incorpora esas correcciones para permitir exportar checkpoints propios. La paridad entre ONNX y PyTorch se verificó con una diferencia máxima absoluta inferior a 1e-3 en todos los stems. No se detallan en la información disponible el número de tokens de audio, la composición exacta del dataset de entrenamiento ni si hubo etapas de RLHF o DPO, que en un modelo de audio no resultan directamente aplicables.

## Capacidades

- Separación de audio en cuatro stems: batería, bajo, otros y voz, a partir de una mezcla musical estéreo.
- Aislamiento de voz con la mayor calidad reportada en código abierto según el benchmark del autor (SDR 9,19 dB).
- Generación de pistas de karaoke combinando `other` y restando `vocals`.
- Exportación de stems individuales en WAV para su uso en DAW (Ableton, Logic, Reaper).
- Ejecución multiplataforma vía `onnxruntime`: CPU, CoreML (iOS/macOS), CUDA y DirectML (Windows).
- Uso como librería Python (`bag_infer.separate_all`, `bag_infer.separate`) y como CLI con selección de execution provider.
- Integración en aplicaciones móviles sustituyendo una instalación de PyTorch de más de 1 GB por el binario de `onnxruntime` de unos 50 MB.
- No soporta tool calling, agentes, razonamiento multi-step ni capacidades de texto o visión; es exclusivamente un modelo de audio a audio.

## Casos de uso

- Karaoke automatizado: a partir de una canción se generan `other.wav` y `vocals.wav` en una sola pasada, permitiendo construir la pista instrumental y el acapela sin pasos adicionales.
- Exportación de stems para producción musical: los cuatro WAV resultantes se cargan como canales separados en un DAW para remezclar, editar o procesar cada fuente de forma independiente.
- Software de DJ con stems en vivo: cargar las cuatro pistas como fuentes mezclables en tiempo real, aprovechando la baja latencia relativa del modelo en GPU (unos 6 s por canción de 3 minutos en una L4).
- Aplicaciones de música con IA: alimentar cada stem a modelos posteriores como transcripción de batería, conversión de línea de bajo a MIDI o corrección de tono vocal.
- Muestreo de acapelas: obtener voces aisladas con el SDR más alto disponible en código abierto para su uso en producción musical o bancos de samples.
- Separación en dispositivo móvil: integrar los modelos ONNX en apps iOS o Android mediante CoreML u `onnxruntime` móvil, evitando dependencias pesadas de PyTorch.
- Procesamiento por lotes en servidor: usar el modo bag completo con `OMP_NUM_THREADS` ajustado o CUDA para separar catálogos de canciones de forma desatendida.
- Investigación en separación de fuentes: servir como referencia de paridad ONNX/PyTorch y como base para comparativas con otros separadores del benchmark 2026.

## Benchmarks y rendimiento

Resultados de SDR por stem en el test de MUSDB18-HQ (50 canciones), evaluados con BSS Eval v4 vía `museval`:

| Stem | SDR (dB) | Posición en el benchmark 2026 |
|---|---:|---|
| vocals | 9,19 | 1 (mayor SDR vocal en código abierto) |
| drums | 10,11 | 2 (mdx_extra_q lidera con 11,49) |
| bass | 10,38 | 2 (mdx_extra_q lidera con 11,42) |
| other | 6,34 | 2 (mdx_extra_q lidera con 7,67) |

Rendimiento de inferencia medido en Apple M4 Pro y extrapolado en GPU:

| Modo | Hardware | Tiempo por canción de 3 min |
|---|---|---:|
| Un especialista | M4 Pro CPU | ~22 s |
| Bag completo | M4 Pro CPU | ~88 s (RTF ~0,5) |
| Bag completo | M4 Pro CPU, 8 hilos | ~60 s |
| Bag completo | NVIDIA L4 CUDA | ~6 s (extrapolado) |
| Bag completo | NVIDIA T4 | ~16 s (extrapolado) |
| Bag completo (PyTorch) | M4 Pro MPS | ~47 s |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; cada especialista ONNX pesa ~316 MB, por lo que el bag completo requiere cargar los cuatro modelos (~1,26 GB de pesos) más los buffers de audio.
- GPU recomendadas: NVIDIA L4 (~6 s por canción, extrapolado) y T4 (~16 s, extrapolado) para el bag completo; cualquier GPU con soporte CUDA es válida.
- GPU de consumo: el modelo cabe en GPUs de consumo con suficiente memoria para los cuatro modelos; no se detallan requisitos mínimos de VRAM.
- CPU: funciona en CPU pura; en un Apple M4 Pro el bag completo tarda ~88 s por canción y ~60 s con 8 hilos.
- Aceleradores: CoreML en Apple, DirectML en Windows y CUDA en NVIDIA, todos mediante `onnxruntime`.
- Despliegue: `onnxruntime` con el script `bag_infer.py`, el paquete `demucs-onnx` de PyPI (`demucs-onnx separate`), o carga directa de los cuatro modelos ONNX en aplicaciones web y móviles.
- Latencia y throughput: RTF ~0,5 en CPU de M4 Pro para el bag completo; usar un solo especialista reduce el tiempo unas 4 veces y el tamaño un 75 %.

## Comparativa con modelos similares

| Modelo | Tipo | Stems | SDR vocals (MUSDB18-HQ) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HT-Demucs FT ONNX (este) | ONNX, 4 especialistas | 4 | 9,19 dB | MIT | Hugging Face, PyPI (`demucs-onnx`) |
| mdx_extra_q | Modelo MDX | 4 | no disponible en la información | no disponible | Benchmark 2026 (lidera drums, bass y other) |
| htdemucs_ft PyTorch | PyTorch original | 4 | 9,19 dB (paridad verificada) | MIT | Repositorio original de Demucs |
| Especialistas individuales (drums, bass, other, vocals) | ONNX, un solo stem | 1 | 9,19 dB (vocals) | MIT | Hugging Face (repos por stem) |

El modelo se posiciona como la mejor opción de código abierto para aislamiento vocal, mientras que `mdx_extra_q` supera en drums, bass y other según el benchmark del autor. Frente a la versión PyTorch, ofrece la misma calidad con inferencia sin PyTorch y menor huella de despliegue.

## Limitaciones y advertencias

- Solo procesa audio; no tiene capacidades de texto, razonamiento, código ni visión, por lo que no debe evaluarse como modelo de lenguaje.
- El rendimiento en GPU (L4, T4) está extrapolado a partir de mediciones por especialista, no medido directamente para el bag completo.
- El bag completo es lento en CPU (~88 s por canción de 3 minutos); para producción con un solo stem conviene usar los repos especialistas, que son un 75 % más pequeños y unas 4 veces más rápidos.
- No se documentan variantes cuantizadas ni requisitos mínimos de VRAM, lo que dificulta planificar despliegues en hardware muy limitado.
- La calidad de separación depende del dominio musical; los SDR reportados provienen de MUSDB18-HQ y pueden no generalizar a géneros o grabaciones atípicas.
- Riesgo de artefactos y sangrado entre stems en mezclas complejas, habitual en separación de fuentes; no se cuantifica en la información disponible.
- La licencia MIT permite uso comercial, pero conviene verificar las licencias de los datasets de entrenamiento originales de Demucs si se redistribuye el modelo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece aún de validación comunitaria amplia.
- El campo `inference: false` en la model card indica que no está configurado para inferencia automática en el Hub; requiere ejecución manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Acapellas/htdemucs-ft-onnx
- Dataset de benchmark: https://huggingface.co/datasets/StemSplitio/stem-separation-benchmark-2026
- Paquete `demucs-onnx` en GitHub: https://github.com/StemSplit/demucs-onnx
- Especialista drums: https://huggingface.co/StemSplitio/htdemucs-ft-drums-onnx
- Especialista bass: https://huggingface.co/StemSplitio/htdemucs-ft-bass-onnx
- Especialista other: https://huggingface.co/StemSplitio/htdemucs-ft-other-onnx
- Especialista vocals: https://huggingface.co/StemSplitio/htdemucs-ft-vocals-onnx
- Informe técnico de exportación (Day 1 spike): https://huggingface.co/StemSplitio/htdemucs-ft-drums-onnx#how-it-was-built
