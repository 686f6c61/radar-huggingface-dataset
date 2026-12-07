# Fevahs/htdemucs-core-onnx

## Resumen

HT-Demucs core ONNX es una reexportación del modelo Hybrid Transformer Demucs de Meta, publicada por el usuario Fevahs, que separa una mezcla musical estéreo en cuatro pistas (batería, bajo, otros y voz). El repositorio no entrena ni modifica los pesos originales: toma los pesos oficiales de `htdemucs` (demucs 4.1.0) y los exporta a ONNX en fp32 con opset 17, eliminando del grafo la STFT y la STFT inversa para que el modelo pueda ejecutarse en runtimes de GPU como DirectML, que fallan o agotan la memoria con los nodos ScatterND, Range y Slice que genera la STFT nativa.

El resultado es un grafo de 3.823 nodos frente a los aproximadamente 25.000 de una exportación completa, con un peso de 174.363.262 bytes (unos 0,2 GB). La entrada se divide en dos tensores: el espectrograma `spec` de forma `[1, 4, 2048, 336]` y la onda `wave` de forma `[1, 2, 343980]`, correspondiente a un segmento de 7,8 s a 44,1 kHz. La salida son `stems_spec` y `stems_wave`, y el llamador reconstruye cada pista aplicando la STFT inversa y la desnormalización fuera del grafo.

Es relevante para quien necesite ejecutar separación de fuentes musicales en hardware de consumo con GPU AMD o en cualquier runtime ONNX que no soporte bien la STFT embebida, manteniendo la fidelidad numérica del modelo original (error máximo de 1,8e-5 en CPU y 3,2e-6 en DirectML).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hybrid Transformer Demucs (htdemucs), red híbrida transformer-convolucional con rama espectral y rama de onda |
| Parametros totales | no disponible (peso del grafo ONNX: 174.363.262 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; segmento de entrada de 343.980 muestras (7,8 s a 44,1 kHz) |
| Tipos de cuantizacion | fp32 (único formato publicado) |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17), fp32 |
| Entradas | `spec` `[1, 4, 2048, 336]` f32; `wave` `[1, 2, 343980]` f32 |
| Salidas | `stems_spec` `[1, 16, 2048, 336]` f32; `stems_wave` `[1, 8, 343980]` f32 |
| Fuentes separadas | 4 (drums, bass, other, vocals) |
| Frecuencia de muestreo | 44,1 kHz, estéreo |
| Nodos del grafo | 3.823 |
| SHA-256 | `83debc583e72f9d9e2015155b646fbad446fed5bc1870c8c3496247063c89aca` |

## Arquitectura y entrenamiento

El modelo subyacente es Hybrid Transformer Demucs de Meta, una arquitectura que combina una rama que opera sobre el espectrograma (con bloques transformer que modelan dependencias de largo alcance en tiempo y frecuencia) y una rama que opera directamente sobre la forma de onda, cuyas salidas se suman para reconstruir cada fuente. La exportación conserva únicamente el núcleo de la red: la STFT, la normalización por media y desviación típica conjunta, la STFT inversa y la suma de las dos ramas se realizan fuera del grafo, en el código del llamador (`htdemucs_core.py`, con una implementación en numpy de `stft`, `istft` y `separate`).

No se aportan datos sobre el entrenamiento en esta información: el repositorio solo reexporta los pesos oficiales de demucs 4.1.0 bajo licencia MIT y no documenta número de tokens, composición del dataset ni etapas de RLHF o ajuste fino. La innovación técnica de esta publicación es de ingeniería de despliegue, no de modelado: la eliminación de los nodos STFT del grafo (de unos 25.000 a 3.823 nodos) y la exportación de las GLU como dos slices en lugar de un Split, porque onnxruntime-directml 1.24 calcula incorrectamente la secuencia Split → Sigmoid → Mul. La precisión se valida contra el forward de PyTorch de demucs: error máximo de 1,8e-5 en el proveedor CPU de onnxruntime y de 3,2e-6 en DirectML sobre una AMD RX 6800, con picos de las pistas de 0,35.

## Capacidades

- Separación de fuentes musicales en cuatro pistas: batería, bajo, otros y voz, a partir de una mezcla estéreo a 44,1 kHz.
- Procesamiento por segmentos de 7,8 s (343.980 muestras) con solapamiento gestionado por el llamador.
- Ejecución en ONNX Runtime con proveedores CPU, CUDA y DirectML.
- Compatibilidad con GPUs AMD vía DirectML, que era el objetivo principal de la exportación.
- Reconstrucción numéricamente fiel al forward original de PyTorch (errores del orden de 1e-5 o menores).
- No soporta tool calling, agentes, generación de texto ni capacidades multilingües: es un modelo puramente de audio.

## Casos de uso

- Karaoke y eliminación de voz: se separa la pista de voz del resto y se usa la instrumental resultante; el modelo está pensado exactamente para este flujo y la pista de voz puede silenciarse o atenuarse.
- Remezcla y producción musical: obtener stems de batería, bajo, otros y voz para reequilibrar niveles, aplicar efectos por instrumento o crear versiones alternativas de una mezcla.
- Transcripción musical asistida: separar la pista de bajo o de batería antes de un análisis de tempo, afinación o transcripción rítmica, lo que simplifica el trabajo de los algoritmos posteriores.
- Muestreo y remuestreo creativo: extraer fragmentos de batería o voces de grabaciones para reutilizarlos en nuevas composiciones, con la ventaja de que el modelo corre en GPU de consumo.
- Despliegue en equipos con GPU AMD: al funcionar sobre DirectML, permite separar pistas en estaciones de trabajo Windows con tarjetas Radeon sin depender de CUDA, un escenario habitual en estudios pequeños.
- Procesamiento por lotes en servidor: con ONNX Runtime sobre CPU o CUDA se pueden encolar segmentos de 7,8 s y reconstruir pistas completas con solapamiento, útil para servicios de conversión de audio.
- Restauración y limpieza de archivos antiguos: aislar la voz o la instrumentación de grabaciones con ruido para su posterior remasterización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los únicos datos de rendimiento aportados son de precisión y velocidad de inferencia:

| Metrica | Valor |
|---|---|
| Error maximo vs. PyTorch (CPU, onnxruntime) | 1,8e-5 |
| Error maximo vs. PyTorch (DirectML, AMD RX 6800) | 3,2e-6 |
| Pico de las pistas separadas | 0,35 |
| Tiempo por segmento en DirectML (RX 6800) | ~0,23 s (34x tiempo real) |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el peso del grafo es de 174 MB en fp32, por lo que la inferencia cabe holgadamente en GPUs con 2 GB o más, aunque los tensores intermedios elevan el consumo real.
- GPU recomendadas: AMD RX 6800 (validada por el autor vía DirectML), cualquier GPU AMD compatible con DirectML, y GPUs NVIDIA mediante el proveedor CUDA de ONNX Runtime.
- Cabe en GPU de consumo: sí, con toda probabilidad, dado el tamaño del modelo; no se documentan pruebas en tarjetas de gama baja.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, DirectML), integrable desde Python con numpy para la STFT y la STFT inversa externas; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: ~0,23 s por segmento de 7,8 s en una RX 6800 con DirectML, es decir, unas 34 veces más rápido que el tiempo real; no hay datos para CPU ni para otras GPU.

## Comparativa con modelos similares

| Modelo | Fuentes | Entrada | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| HT-Demucs core ONNX (este) | 4 | 44,1 kHz estéreo, segmentos de 7,8 s | ONNX fp32 | MIT | Núcleo sin STFT, optimizado para DirectML |
| htdemucs original (Meta, demucs) | 4 | 44,1 kHz estéreo | PyTorch | MIT | Referencia oficial; requiere PyTorch y la STFT embebida |
| htdemucs_ft (Meta, demucs) | 4 | 44,1 kHz estéreo | PyTorch | MIT | Variante ajustada fina del original; no disponible en ONNX en esta información |
| Otras alternativas (Spleeter, Open-Unmix) | 2 a 4 | 44,1 kHz | TensorFlow / PyTorch | MIT | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- El repositorio solo reexporta pesos de Meta; no hay entrenamiento propio ni ajuste, por lo que hereda los sesgos y limitaciones del `htdemucs` original.
- El grafo no incluye la STFT ni la STFT inversa: el llamador debe implementarlas correctamente (normalización por media y desviación típica incluidas) o los resultados serán incorrectos.
- Solo se publica fp32; no hay versiones cuantizadas a fp16 o int8, lo que limita la reducción de memoria y el speedup en algunos hardwares.
- La exportación evita un fallo conocido de onnxruntime-directml 1.24 con Split → Sigmoid → Mul; otras versiones del runtime no están validadas en la información disponible.
- El modelo está pensado para segmentos de exactamente 343.980 muestras; el manejo de solapamiento y de audio de duración arbitraria corre a cargo del usuario.
- No hay información sobre el rendimiento en CPU ni en GPUs distintas de la RX 6800, ni sobre calidad subjetiva de separación en distintos géneros musicales.
- Licencia MIT: permite uso comercial, pero conviene conservar el aviso de copyright original de Meta y del reexportador.
- Riesgo de artefactos en pasajes con instrumentos solapados en frecuencia (por ejemplo, voces y guitarras), habitual en modelos de separación de fuentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Fevahs/htdemucs-core-onnx
- Repositorio oficial de Demucs (Meta): https://github.com/facebookresearch/demucs
