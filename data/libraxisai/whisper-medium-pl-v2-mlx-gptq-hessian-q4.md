# LibraxisAI/whisper-medium-pl-v2-mlx-GPTQ-Hessian-q4

## Resumen

`whisper-medium-pl-v2-mlx-GPTQ-Hessian-q4` es un checkpoint de reconocimiento automático de voz (ASR) en polaco, cuantizado a 4 bits, derivado de `bardsai/whisper-medium-pl-v2`, un ajuste fino del modelo `openai/whisper-medium` sobre Common Voice 11 y FLEURS en polaco. Lo publica LibraxisAI y su objetivo es permitir transcripción local de audio polaco en hardware Apple Silicon (M1 a M4) con una huella de memoria muy reducida: 482,9 MB de pesos en formato MLX safetensors, frente a los 3,06 GB del checkpoint original en PyTorch FP32.

La arquitectura es la de Whisper medium: encoder de 24 capas, decoder de 24 capas, dimensión de modelo 1024, 80 bins mel y vocabulario de 51.865 tokens. La cuantización emplea GPTQ con compensación de error mediante descomposición de Cholesky de la Hessiana empírica de activaciones, con búsqueda de rango asimétrico de 81 puntos por grupo de 32 pesos, aplicada a 385 matrices (encoder, decoder y proyección de vocabulario).

Es relevante ahora porque demuestra que un modelo ASR especializado en un idioma puede ejecutarse en memoria unificada de un Mac con una pérdida de fidelidad medida y acotada (MSE relativo de características del encoder de 0,01085 y KL de logits de vocabulario de 0,06696 nats frente al profesor FP16), lo que habilita dictado y transcripción por lotes sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder), `d_model: 1024`, 24 capas de audio, 24 capas de texto, 80 bins mel |
| Parametros totales | no disponible (repo de 0,5 GB; pesos cuantizados de 482,9 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1500 frames de audio (30 s) por ventana, valor estandar de Whisper; no especificado en la model card |
| Tipos de cuantizacion | MLX affine 4 bits, `group_size: 32`; GPTQ con Hessiana empírica y clipping asimétrico de 81 puntos |
| Idiomas soportados | polaco (`pl`) |
| Licencia | apache-2.0 |
| Formato de pesos | MLX safetensors (`weights.safetensors`, 482.915.489 bytes), más `tokenizer.json`, `mel_filters.npz` y `config.json` |

## Arquitectura y entrenamiento

El modelo base es un Whisper medium estándar: encoder convolucional más transformer de 24 capas para el audio, decoder autorregresivo de 24 capas para el texto, dimensión 1024 y proyección de vocabulario de 51.865 entradas. El ajuste fino original de bardsai sobre Common Voice 11 y FLEURS en polaco alcanza un WER de 8,71 % y un CER de 2,41 % en el split de test de Common Voice 11.0 (`pl`).

La conversión a 4 bits aplica GPTQ por bloques de 32 pesos con estadísticas de segundo orden: matrices Gram empíricas por capa (`H = X^T X + λI`, con `λ = 0,01 * mean(diag(H))`) sobre las 385 proyecciones cuantizadas, búsqueda de clipping asimétrico `(α, β)` en una rejilla de 81 puntos dentro de `[0,88, 1,00]^2` ponderada por la diagonal de la Hessiana, y compensación de error mediante la inversa triangular superior de Cholesky `H^-1 = U U^T`. La calibración usó voz polaca limpia y aumentada con ruido. Permanecen sin cuantizar `encoder.conv1`, `encoder.conv2`, `decoder.positional_embedding`, los pesos y sesgos de LayerNorm (en F16) y `alignment_heads` (I64). La fidelidad frente al profesor FP16 se midió como MSE relativo de características del encoder de 0,01085 y divergencia KL de logits de vocabulario con temperatura 2,0 de 0,06696 nats.

## Capacidades

- Transcripción de voz a texto en polaco, con decodificación greedy y `language="pl"`.
- Procesamiento por lotes de audio y dictado local de baja latencia en Apple Silicon.
- Manejo de habla polaca continua y de frases mixtas polaco/inglés, con adaptación fonética de términos extranjeros a la ortografía polaca.
- Integración con VAD externo (Silero VAD) para filtrado de silencios, según la ruta de inferencia probada.
- No soporta tool calling ni function calling: es un modelo ASR puro.
- No dispone de modo de razonamiento, visión ni audio más allá de la transcripción.
- Capacidad multilingüe limitada: solo polaco; no se recomienda para inglés u otros idiomas sin adaptación.

## Casos de uso

- Dictado en escritorio sobre Mac: el modelo ocupa 482,9 MB de memoria unificada y puede mantenerse residente mientras el usuario dicta, con latencia baja gracias a la decodificación greedy en Metal.
- Transcripción por lotes de reuniones y entrevistas en polaco: se puede encadenar con VAD para segmentar y transcribir horas de audio en un solo equipo Apple Silicon sin GPU dedicada.
- Voice-to-agent: alimentar pipelines de agentes conversacionales en polaco con transcripciones de baja latencia, usando `mlx-batch-server` como servidor local.
- Subtitulado y generación de actas: transcripción de material audiovisual polaco para posteriores tareas de resumen o indexación, con la ventaja de que los pesos caben en memoria junto con otros modelos pequeños.
- Evaluación comparativa de ASR: servir como referencia cuantizada para medir la degradación frente al checkpoint FP32 o al q8 en experimentos de compresión.
- Prototipado en portátiles Apple: permite desarrollar y validar funcionalidades de voz en polaco en un MacBook sin depender de servicios en la nube, con licencia Apache 2.0 para uso comercial.

## Benchmarks y rendimiento

La model card incluye una evaluación cualitativa y de log-probabilidades en Metal con `x9stt`, decodificación greedy y VAD Silero, sin solapamiento con el audio de calibración:

| Checkpoint | Pesos | Capas decoder | Numerales aislados (5× "pięć") | Frase polaca continua | Frase mixta PL/EN |
|---|---:|---:|---|---|---|
| whisper-large-v3-turbo-mlx-q8 | 913,7 MB | 4 | `Pięć pięć pięć pięć pięć` (-0,22) | `Zastanawiamy, czy już się udało temu modelu wejść w rolę…` (-0,31) | `…pracuje z computer use.` |
| whisper-medium-pl-v2-mlx-q8 | 861,8 MB | 24 | `pięć, pięć, pięć, pięć, pięć, pięć.` (-0,13) | `Mamy zasadę, jakiejś, by już się udało temu modelu wejść w rolę i jest …` (-0,19) | `…pierwsza aplikacja, przy której się pracuje z Computerius.` |
| whisper-medium-pl-v2-mlx-GPTQ-Hessian-q4 | 482,9 MB | 24 | `pięć, pięć, pięć, pięć, pięć, pięć.` (-0,13) | no disponible (texto truncado en la información) | no disponible (texto truncado en la información) |

El WER de referencia del modelo base es 8,71 % y el CER 2,41 % en Common Voice 11.0 (`pl`). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM/memoria: 482,9 MB de pesos; con overhead de runtime MLX se puede estimar un consumo de aproximadamente 1 GB de memoria unificada, aunque la cifra exacta no está publicada.
- Hardware objetivo: Apple Silicon M1, M2, M3 y M4 con backend Metal.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por el formato MLX; para CUDA habría que usar el checkpoint original en PyTorch o una conversión a otro runtime.
- Cabe holgadamente en cualquier Mac con memoria unificada, incluidos modelos de 8 GB.
- Despliegue: `mlx-whisper`, `LibraxisAI/mlx-batch-server` y `vetcoders/x9bus` (`x9stt`). No compatible con `faster-whisper`/CTranslate2 ni `whisper.cpp`/GGML por diferencias de layout de tensores.
- Latencia y throughput: no disponibles de forma numérica; la model card solo indica decodificación greedy con VAD y backend Metal nativo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-medium-pl-v2-mlx-GPTQ-Hessian-q4 | Whisper medium (24+24 capas, d_model 1024) | 30 s por ventana | WER 8,71 % / CER 2,41 % en CV11 pl (modelo base); fidelidad q4 medida frente a FP16 | Apache 2.0 | Hugging Face, solo MLX |
| whisper-medium-pl-v2-mlx-q8 (mismo autor) | Whisper medium | 30 s por ventana | Misma base; 861,8 MB, mayor margen de 8 bits | Apache 2.0 | Hugging Face, MLX |
| whisper-large-v3-turbo-mlx-q8 (mismo autor) | Whisper large-v3-turbo (4 capas decoder) | 30 s por ventana | 913,7 MB; buena calidad en frases mixtas PL/EN según la tabla | Apache 2.0 | Hugging Face, MLX |
| bardsai/whisper-medium-pl-v2 (upstream) | Whisper medium | 30 s por ventana | WER 8,71 % / CER 2,41 % en CV11 pl | Apache 2.0 | Hugging Face, PyTorch |

## Limitaciones y advertencias

- Solo transcribe polaco; el inglés y otros idiomas se adaptan fonéticamente a la ortografía polaca, lo que produce errores en contextos multilingües.
- No debe usarse en decisiones médicas, legales o de seguridad sin revisión de un experto.
- Riesgo de alucinación típico de Whisper en audio con ruido, silencios largos o habla solapada; se recomienda VAD y revisión humana en producción.
- La cuantización a 4 bits introduce degradación medible (MSE 0,01085, KL 0,06696 nats frente a FP16); para máxima fidelidad existe el checkpoint q8 del mismo autor.
- Incompatible con runtimes no MLX (`faster-whisper`, CTranslate2, `whisper.cpp`, GGML); requiere reescritura de layout para otros backends.
- La inferencia alojada en Hugging Face está desactivada (`inference: false`); el despliegue es local y autocontrolado.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del checkpoint upstream y de los datos de entrenamiento originales.
- La información de evaluación disponible está parcialmente truncada; no hay cifras completas de WER para la versión q4 frente al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/LibraxisAI/whisper-medium-pl-v2-mlx-GPTQ-Hessian-q4
- Modelo base: https://huggingface.co/bardsai/whisper-medium-pl-v2
- Checkpoint q8 companion: https://huggingface.co/LibraxisAI/whisper-medium-pl-v2-mlx-q8
- Checkpoint large-v3-turbo q8: https://huggingface.co/LibraxisAI/whisper-large-v3-turbo-mlx-q8
- Servidor de inferencia: https://github.com/LibraxisAI/mlx-batch-server
- Runtime x9bus: https://github.com/vetcoders/x9bus
- Paquete mlx-whisper: https://pypi.org/project/mlx-whisper/
- Modelo original de OpenAI: https://huggingface.co/openai/whisper-medium
