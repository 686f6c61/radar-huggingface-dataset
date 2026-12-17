# Harsha001/Phonon-2-XDNA2

## Resumen

Phonon-2-XDNA2 es una exportación optimizada para NPU de AMD Ryzen AI (arquitectura XDNA2) del modelo de reconocimiento automático de voz Phonon-2, desarrollado por FermionResearch a partir de NVIDIA Parakeet TDT 0.6B v3. El paquete, publicado por el usuario Harsha001, ejecuta el encoder completo (609 millones de parámetros) como grafos ONNX estáticos de forma fija en BF16 sobre la NPU, mientras que la extracción de características y el decodificador TDT (18 millones de parámetros) corren en CPU con NumPy y ONNX Runtime.

El interés de esta ficha radica en que demuestra un flujo de despliegue sin PyTorch ni SDK propietario: mediante Windows ML, el proveedor de ejecución VitisAI para NPU se descarga automáticamente y coloca los 1.366 operadores del encoder en un único subgrafo sin fallback a CPU. El modelo transcribe audio en inglés con una ventana máxima de 36 segundos por fragmento y una precisión de 2,16 % WER en LibriSpeech test-clean y 4,32 % en test-other, prácticamente idéntica a la referencia en FP32.

Es relevante ahora porque permite dictado continuo y transcripción en segundo plano en portátiles Ryzen AI 300 / AI MAX liberando CPU y GPU, aunque en un solo flujo la CPU de 16 núcleos resulta más rápida que la NPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder Conformer (subsampling + 24 bloques Conformer + proyección) + decodificador TDT (LSTM + red joint) |
| Parámetros totales | 627 M (609 M encoder + 18 M decoder/joint) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 10 s, 20 s o 36 s por grafo; audio más largo se trocea en fragmentos de hasta 36 s |
| Tipos de cuantización | BF16 en NPU (conversión automática desde FP32); FP32 en CPU; pesos del encoder en FP32 (2,44 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (opset 18 encoder, opset 17 decoder/joint), `encoder.weights` FP32, `mel_filters.npy`, `vocab.json` |
| Tamaño del repo | 2,5 GB |
| Biblioteca | onnxruntime |
| Pipeline | automatic-speech-recognition |
| Vocabulario | 8.192 piezas + 5 duraciones TDT |

## Arquitectura y entrenamiento

El modelo base es Phonon-2 de FermionResearch, derivado de NVIDIA Parakeet TDT 0.6B v3. El encoder sigue la arquitectura Conformer: tres etapas de subsampling seguidas de 24 bloques Conformer con atención y módulo convolucional, más una proyección final, sumando 609 millones de parámetros. El decodificador es un TDT (Token-and-Duration Transducer) con red de predicción LSTM y red joint de 18 millones de parámetros, que predice simultáneamente tokens y duraciones.

La exportación a XDNA2 se realizó en cinco pasos documentados: expansión de los pesos QAT del encoder (que toman uno de cinco valores aprendidos por fila y se expanden exactamente a FP32 denso), reescritura del grafo a forma estática con máscaras de padding como tensores de entrada y máscara aditiva finita (-10.000) para evitar infinitos en BF16, exportación con `torch.onnx` (dynamo, opset 18) para 1.000, 2.000 y 3.600 frames de características, unificación de pesos en un fichero compartido y compilación con el proveedor VitisAI que instala Windows ML (`MicrosoftCorporationII.WinML.AMD.NPU.EP` 1.8.75), que convierte el grafo FP32 a BF16.

No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Reconocimiento automático de voz (ASR) en inglés con salida de texto.
- Decodificación TDT con búsqueda greedy sobre vocabulario de 8.192 piezas.
- Procesamiento de audio de cualquier tasa de muestreo (se remuestrea a 16 kHz), mono o estéreo.
- Troceado automático de audio largo en fragmentos de hasta 36 s cortando en el momento más silencioso cercano a cada corte.
- Ejecución del encoder en NPU XDNA2 (BF16) o en CPU (FP32, ONNX Runtime) seleccionable con `--device`.
- Extracción de características mel de 128 bandas y decodificación en CPU con NumPy y ONNX Runtime.
- No soporta tool calling, agentes, visión, audio generativo ni razonamiento multi-paso: es un modelo puramente ASR.

## Casos de uso

- Dictado continuo en portátil Ryzen AI: el encoder en NPU deja CPU y GPU libres para el editor o la aplicación activa, con transcripción en tiempo real de fragmentos de hasta 36 s.
- Transcripción en segundo plano de reuniones o notas de voz: el troceado en cortes silenciosos permite procesar grabaciones largas sin bloquear el resto del sistema.
- Subtitulado y accesibilidad en aplicaciones de escritorio Windows 11: integración directa vía Windows ML sin instalar SDK de AMD ni PyTorch.
- Pipelines de voz a texto en producción con latencia controlada: 466 ms para 10 s de audio (21x tiempo real) en NPU y 172 ms en CPU de 16 núcleos (58x tiempo real).
- Procesamiento por lotes de archivos WAV en servidores con CPU: la ruta `--device cpu` con ONNX Runtime ofrece 59-63x tiempo real, adecuada para transcripción masiva sin GPU.
- Prototipado de asistentes de voz en inglés sobre hardware AMD: el modelo sirve como bloque ASR en una cadena mayor de NLP sin depender de CUDA.
- Evaluación comparativa de rendimiento NPU frente a CPU en Strix Halo: el repositorio incluye scripts de medición en `build/` para reproducir los benchmarks publicados.

## Benchmarks y rendimiento

Precisión en LibriSpeech (Open ASR Leaderboard, `hf-audio/esb-datasets-test-only-sorted`, normalizador de texto inglés, WER de corpus, menor es mejor):

| Modelo / ruta | test-clean | test-other |
|---|---:|---:|
| Este repo, encoder en NPU (BF16) | 2,16 % | 4,32 % |
| Mismo pipeline, referencia FP32 en CPU (loader de Fermion) | 2,14 % | 4,34 % |
| Cifras publicadas por Fermion para Phonon-2 | 1,72 % | 3,92 % |

Velocidad del encoder en Ryzen AI MAX+ 395 (Strix Halo, NPU XDNA2 de 50 TOPS, 16 núcleos Zen 5), estado estacionario:

| Ventana | NPU (BF16) | CPU 16 núcleos (FP32, ONNX Runtime) |
|---|---:|---:|
| 10 s | 466 ms (21x tiempo real) | 172 ms (58x tiempo real) |
| 20 s | 738 ms (27x tiempo real) | 318 ms (63x tiempo real) |
| 36 s | 2.001 ms (18x tiempo real) | 607 ms (59x tiempo real) |

Sobre los conjuntos de test completos, con cada utterance rellenado hasta su ventana, el encoder en NPU promedió 12-13x tiempo real. La NPU queda a 0,02 puntos de la referencia FP32 en ambos conjuntos; la referencia FP32 medida con los mismos scripts está 0,42 puntos por encima de las cifras publicadas por Fermion.

## Requisitos de hardware

- NPU AMD XDNA2 (Ryzen AI 300 / Ryzen AI MAX, p. ej. Strix Point, Strix Halo) con Windows 11 y driver de NPU actualizado.
- CPU alternativa: cualquier CPU x86 con ONNX Runtime; el benchmark usa 16 núcleos Zen 5.
- VRAM/RAM: el repo ocupa 2,5 GB; `encoder.weights` en FP32 son 2,44 GB; cada encoder compilado en `npu_cache/` ocupa unos 0,8 GB (tres longitudes ≈ 2,4 GB adicionales).
- No requiere GPU dedicada; no se ha publicado soporte CUDA en este paquete.
- Compilación inicial: `--prepare` compila las tres longitudes en unos 90 minutos; sin `--prepare`, cada longitud se compila la primera vez que aparece audio de ese tamaño (~25 minutos) y luego carga en 2 segundos.
- Despliegue: Python 3.12, `onnxruntime`, `huggingface_hub`, Windows ML (proveedor `MicrosoftCorporationII.WinML.AMD.NPU.EP` 1.8.75). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks (21-27x tiempo real en NPU, 58-63x en CPU para ventanas individuales; 12-13x en NPU sobre conjuntos completos).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | WER LibriSpeech (clean / other) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phonon-2-XDNA2 (este repo) | 627 M (609 M encoder) | 10/20/36 s por grafo | 2,16 % / 4,32 % (NPU BF16) | CC-BY-4.0 | Hugging Face, ONNX para Windows ML |
| Phonon-2 (FermionResearch) | 627 M | No disponible | 1,72 % / 3,92 % (publicado) | No disponible en esta ficha | Hugging Face, transformers |
| NVIDIA Parakeet TDT 0.6B v3 | ~600 M | No disponible | No disponible en esta ficha | No disponible en esta ficha | Hugging Face, NeMo |

## Limitaciones y advertencias

- Solo inglés: no soporta otros idiomas.
- Ventana máxima de 36 s por fragmento; audios más largos dependen del troceado en cortes silenciosos, que puede degradar la precisión si no hay pausas claras.
- En un solo flujo la CPU es más rápida que la NPU (172 ms frente a 466 ms para 10 s); el beneficio de la NPU es liberar CPU/GPU y el menor consumo, no medido en el repositorio.
- Requiere Windows 11 y hardware AMD Ryzen AI 300 / AI MAX; no es portable a Linux, macOS ni GPU NVIDIA sin reexportar.
- La compilación inicial es lenta (~90 minutos para las tres longitudes) y genera ~0,8 GB por longitud en caché.
- La referencia FP32 medida por el autor está 0,42 puntos por encima de las cifras publicadas por Fermion, con discrepancias léxicas como "misses" frente a "Mrs."; conviene comparar contra la fila de referencia FP32, no contra las cifras de Fermion.
- Licencia CC-BY-4.0: permite uso comercial con atribución; verificar las condiciones del modelo base Phonon-2 y de Parakeet TDT 0.6B v3 antes de producción.
- Riesgo de alucinación en ASR: posibles sustituciones léxicas en audio ruidoso o con acentos no representados; no se han publicado análisis de sesgos.
- El autor advierte que el modelo DeepSeek-V4.1-Flash-1214 mencionado en la model card no se ha ejecutado en GPU Strix Halo; es un aviso independiente de este paquete.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/Phonon-2-XDNA2
- Modelo base Phonon-2: https://huggingface.co/FermionResearch/Phonon-2
- Modelo original NVIDIA Parakeet TDT 0.6B v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Dataset de evaluación Open ASR Leaderboard: `hf-audio/esb-datasets-test-only-sorted`
- Aviso del autor sobre DeepSeek-V4.1-Flash-1214 para Strix Halo: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
