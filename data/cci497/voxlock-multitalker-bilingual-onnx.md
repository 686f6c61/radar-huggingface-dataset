# cci497/voxlock-multitalker-bilingual-onnx

## Resumen

VoxLock Multi-talker Bilingual ONNX es un modelo de extracción de hablante objetivo (target-speaker extraction, TSE) en tiempo real, distribuido en formato ONNX para su despliegue en entornos de borde. Lo publica el usuario cci497 como ajuste fino del checkpoint original VoxLock de arbazsiddiqui, que a su vez deriva del baseline REAL-TSE de WeSep. El problema que resuelve es concreto: dado un fragmento de enrolamiento de 3 segundos que contiene únicamente la voz del hablante objetivo, el modelo aísla esa voz a partir de una mezcla mono a 16 kHz con hasta 8 hablantes simultáneos.

El modelo es bilingüe chino-inglés y está diseñado explícitamente para inferencia en streaming, no para procesamiento de archivos completos. Se compone de dos grafos ONNX separados: uno de codificación del enrolamiento (44 MB) y otro de separación causal con estado LSTM (54 MB, cuantizado a int8). El repositorio ocupa 0,1 GB y la licencia es Apache-2.0.

Su relevancia actual radica en que cubre un hueco práctico: la separación de hablantes en reuniones y robótica de interacción con hardware modesto. Con un RTF de 0,274 sobre CPU en un host con RTX 4070, el modelo puede ejecutarse en tiempo real sin GPU dedicada, lo que lo hace apto para dispositivos de borde.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Separador causal en streaming con estado LSTM (6 capas, 32 cabezas, dimensión 256) más codificador de enrolamiento con atención (k/v de 32 cabezas, 2 grupos, 64 dimensiones) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa chunks de 40 ms en streaming; enrolamiento fijo de 3 s a 16 kHz, 48000 muestras) |
| Tipos de cuantización | int8 (chunk_int8.onnx); el codificador de enrolamiento se distribuye en float32 |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (enroll.onnx, chunk_int8.onnx) |

## Arquitectura y entrenamiento

El modelo es un separador de hablante objetivo con arquitectura causal orientada a streaming. El grafo `enroll.onnx` procesa el audio de enrolamiento de 3 segundos (48000 muestras float32) y produce una representación espectral `enroll_n` de forma `[257, 376]` junto con tensores de atención `k` de forma `[32, 2, 64, 298]` y `v` de forma `[32, 2, 298, 64]`. El grafo `chunk_int8.onnx` consume estos tensores junto con el chunk de audio y el estado LSTM (`h` y `c`, ambos de forma `[6, 32, 256]`), y devuelve el chunk separado más el estado actualizado `h_out`/`c_out` para el siguiente chunk. La naturaleza causal del modelo implica que debe usarse con la implementación de streaming del proyecto VoxLock original, que aporta el STFT, el reflection padding, el overlap-add y el manejo de ganancia necesarios.

El ajuste fino se realizó sobre 319,19 horas de habla limpia bilingüe procedente de LibriSpeech, AISHELL-1 y AISHELL-3, con un total de 765 hablantes. No se especifica en la información disponible si hubo etapas de RLHF o DPO, ni el número total de tokens de entrenamiento. La innovación técnica destacable es la separación en dos grafos ONNX con estado LSTM explícito entre chunks, lo que permite inferencia incremental de 40 ms con un RTF de 0,274 en CPU (2 hilos) y una correlación absoluta de 0,992 con la salida de referencia en C++/PyTorch.

## Capacidades

- Extracción de hablante objetivo a partir de un enrolamiento de 3 segundos con solo la voz del objetivo.
- Separación de mezclas mono a 16 kHz con hasta 8 hablantes concurrentes.
- Procesamiento en streaming causal con chunks de 40 ms y estado LSTM persistente entre chunks.
- Soporte bilingüe chino-inglés en el mismo modelo.
- Inferencia en CPU mediante ONNX Runtime (RTF 0,274 con 2 hilos).
- Integración con el stack C++/ROS del proyecto Hanmole para robótica.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente de audio a audio.
- No dispone de modo thinking, visión ni audio generativo; su salida es la señal de audio separada.

## Casos de uso

- Reuniones con solapamiento de 3 a 5 hablantes: el modelo está recomendado explícitamente para este rango, donde ofrece la mayor mejora frente al checkpoint original (SI-SDR de 2,32 dB con 3 hablantes y -1,17 dB con 4). Se usaría como front-end antes de un sistema de reconocimiento automático de habla.
- Robótica de interacción: integrado en el stack C++/ROS de Hanmole, permite al robot aislar la voz de su interlocutor en entornos con ruido de otras personas, configurando `VoxLockTseConfig.model_dir` con el directorio de los dos ONNX.
- Transcripción selectiva en centros de llamadas: dado un enrolamiento del agente, se extrae su voz de la mezcla con el cliente para auditar la conversación por separado.
- Diarización asistida en reuniones de 5 o más hablantes: el modelo se usa como front-end combinado con diarización y, cuando hay array de micrófonos, con beamforming, tal como recomienda el autor.
- Recuperación en dos etapas para objetivos débiles: cuando el objetivo está unos 8 dB por debajo de un hablante dominante, se ejecuta primero la extracción del dominante y después una recuperación residual sobre la señal restante.
- Procesamiento en dispositivos de borde sin GPU: con RTF 0,274 en CPU de 2 hilos, cabe en hardware embebido para aplicaciones de captura de voz en tiempo real.
- A/B testing en escenarios de 2 hablantes: el autor indica que el modelo bilingüe robusto previo puede ser ligeramente mejor en este caso, por lo que este modelo sirve como candidato de comparación.

## Benchmarks y rendimiento

Evaluación sobre un conjunto fijo bilingüe de multi-talker, con 24 mezclas por fila (12 chinas y 12 inglesas). Formato: SI-SDR / fuga de fondo en dB (mayor SI-SDR y fuga más negativa son mejores).

| Hablantes | VoxLock original | Este modelo |
|---:|---:|---:|
| 2 | 3,13 / -9,01 | 4,97 / -14,48 |
| 3 | -2,54 / -0,67 | 2,32 / -10,67 |
| 4 | -5,61 / +3,37 | -1,17 / -5,33 |
| 5 | -6,06 / +3,79 | -3,05 / -2,32 |
| 6 | -9,48 / +7,52 | -5,20 / -0,03 |
| 8 | -11,36 / +9,81 | -8,03 / +4,34 |

Métricas de tiempo de ejecución medidas en un host con NVIDIA RTX 4070:

| Métrica | Valor |
|---|---|
| Chunks de streaming | 40 ms |
| Hilos de CPU | 2 |
| RTF ONNX int8 | 0,274 |
| RTF sonda C++ | 0,261 |
| Correlación absoluta C++/PyTorch | 0,992 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está pensado para ejecución en CPU mediante ONNX Runtime.
- GPU recomendadas: no se especifican; la medición de referencia se hizo en un host con RTX 4070, pero el RTF reportado corresponde a CPU.
- Cabe en GPU de consumo: sí, por el reducido tamaño de los grafos (44 MB y 54 MB), aunque el caso de uso objetivo es CPU.
- Opciones de despliegue: ONNX Runtime (validado), integración C++/ROS del proyecto Hanmole. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: RTF de 0,274 con 2 hilos de CPU implica procesar 40 ms de audio en aproximadamente 11 ms, es decir, unas 3,6 veces más rápido que tiempo real. El autor recomienda remedir el RTF en el dispositivo de destino.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto / enrolamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VoxLock Multi-talker Bilingual ONNX (este) | TSE causal en streaming, ONNX int8 | zh, en | Enrolamiento de 3 s, chunks de 40 ms | Apache-2.0 | Hugging Face |
| VoxLock original (arbazsiddiqui) | TSE causal en streaming | en | Enrolamiento de 3 s | no disponible en la información | Hugging Face, GitHub |
| Baseline REAL-TSE (WeSep) | TSE | no disponible | no disponible | no disponible | Repositorio WeSep |

La comparación cuantitativa disponible es la de la tabla de benchmarks: este modelo supera al VoxLock original en todos los rangos de hablantes evaluados, con mejoras de SI-SDR de 1,84 dB con 2 hablantes y de 3,31 dB con 8 hablantes, y reduce la fuga de fondo de forma consistente.

## Limitaciones y advertencias

- El enrolamiento debe contener exclusivamente al hablante objetivo; si está contaminado con otra voz, el modelo tratará esa otra voz como parte del objetivo.
- Voces similares siguen filtrándose, especialmente parejas de hablantes del mismo idioma con timbre parecido.
- Un objetivo unos 8 dB más débil que un hablante dominante puede colapsar en una sola pasada; es necesario el flujo de recuperación residual en dos etapas.
- La separación monocanal no garantiza salida limpia con 5 o más hablantes activos simultáneamente; con 6 a 8 hablantes la métrica de fuga sigue siendo positiva.
- El modelo está entrenado para entrada mono a 16 kHz y no es un denoiser general.
- Es causal y está pensado para streaming; no debe usarse para inferencia de archivo completo en una sola pasada.
- No se han publicado datos sobre sesgos demográficos ni sobre el comportamiento con acentos fuera de los corpus de entrenamiento (LibriSpeech, AISHELL-1, AISHELL-3).
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de artefactos o de atribución errónea de voz en mezclas complejas.
- La licencia Apache-2.0 permite uso comercial, pero debe conservarse el archivo NOTICE con la atribución a VoxLock y al baseline REAL-TSE de WeSep.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cci497/voxlock-multitalker-bilingual-onnx
- Modelo base: https://huggingface.co/arbazsiddiqui/voxlock
- Repositorio original de VoxLock: https://github.com/arbazsiddiqui/voxlock
- Integración C++/ROS: https://github.com/Hanmole/hanmole_vision
