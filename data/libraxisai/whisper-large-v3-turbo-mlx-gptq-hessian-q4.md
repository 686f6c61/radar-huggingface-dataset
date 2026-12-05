# LibraxisAI/whisper-large-v3-turbo-mlx-GPTQ-Hessian-q4

## Resumen

Whisper large-v3-turbo MLX GPTQ Hessian q4 es una versión cuantizada a 4 bits del modelo de reconocimiento automático de voz `openai/whisper-large-v3-turbo`, publicada por LibraxisAI. El checkpoint está diseñado específicamente para inferencia local de baja latencia y bajo consumo de memoria en Apple Silicon (Metal), empleando el formato afín nativo de MLX con `bits = 4` y `group_size = 32`. Frente a una cuantización ingenua round-to-nearest, el autor aplica GPTQ con compensación de error de segundo orden (matrices de Gram empíricas y descomposición de Cholesky) y búsqueda de rango de recorte asimétrico de 81 puntos.

El modelo resuelve el problema de la degradación acústica que sufren las cuantizaciones agresivas a 4 bits en lenguas morfológicamente ricas: la atenuación de consonantes y terminaciones palatales. Con un peso de solo 513,5 MB, el checkpoint reduce un 68,3 % el tamaño del maestro FP16 (1,62 GB) y un 43,8 % el de la variante Q8 del mismo autor (913,7 MB), manteniendo transcripciones idénticas al maestro en las pruebas publicadas.

Es relevante para desarrolladores que necesitan transcripción multilingüe en portátiles y equipos de sobremesa con Apple Silicon, sin GPU dedicada ni conexión a la nube. La arquitectura subyacente es el transformer encoder-decoder de Whisper (32 capas de encoder, 4 de decoder, `d_model = 1280`, 128 bins mel), con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), 32 capas encoder, 4 capas decoder, `d_model = 1280`, 128 bins mel |
| Parametros totales | no disponible (el maestro es `whisper-large-v3-turbo`; el checkpoint pesa 513,5 MB en 4 bits) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento, característica de Whisper) |
| Tipos de cuantizacion | MLX affine 4 bits, `group_size = 32` (códigos U32 empaquetados + escalas y sesgos F16 por grupo); GPTQ con Hessian y recorte asimétrico de 81 puntos |
| Idiomas soportados | en, pl, de, fr, es, it, pt, nl, ru, zh, ja, ko, ar, hi, multilingual |
| Licencia | MIT |
| Formato de pesos | `weights.safetensors` (MLX affine), `config.json`, `tokenizer.json`, `mel_filters.npz` |

## Arquitectura y entrenamiento

El checkpoint deriva de `openai/whisper-large-v3-turbo`, un transformer encoder-decoder con 32 bloques en el encoder de audio y 4 en el decoder de texto, dimensión de modelo 1280 y vocabulario de 51.866 tokens con embedding atado. No se ha reentrenado el modelo: la aportación del autor es el procedimiento de cuantización post-entrenamiento. Se cuantizan 233 proyecciones (self-attention, cross-attention, MLP y el embedding de vocabulario atado), mientras que `encoder.conv1`, `encoder.conv2`, `decoder.positional_embedding`, todos los pesos y sesgos de LayerNorm y `alignment_heads` se mantienen en F16 o I64.

El proceso de cuantización usa señales de calibración multilingües (polaco e inglés, limpias y con ruido aumentado) con 24.000 frames de encoder y trayectorias autorregresivas completas del decoder forzadas por el maestro, disjuntas del conjunto de evaluación. Para cada capa se calcula la matriz de Gram empírica `H = X^T X + λI` con amortiguamiento adaptativo `λ = 0.01 * mean(diag(H))`, se busca un recorte asimétrico `(α, β) ∈ [0.88, 1.00]^2` sobre una rejilla de 81 puntos por grupo de 32 pesos minimizando el MSE de reconstrucción, y se propaga el error residual mediante la inversa de Cholesky triangular superior `H^-1 = U U^T` con `block_size = 32`. La fidelidad retenida frente al maestro es de MSE relativo de features del encoder de 0,05339 y divergencia KL de logits de vocabulario (temperatura 2,0) de 0,03982 nats.

## Capacidades

- Reconocimiento automático de voz (ASR) y transcripción de audio a texto.
- Transcripción multilingüe en 14 idiomas identificados y modo multilingüe genérico.
- Manejo de cambio de código (code-switching) entre inglés y polaco en terminología técnica, validado en las pruebas del autor.
- Detección y transcripción de numerales aislados en polaco, incluyendo terminaciones palatales frágiles a la cuantización.
- Inferencia local en Apple Silicon con backend Metal nativo.
- Integración con `mlx_whisper`, `LibraxisAI/mlx-batch-server` y `vetcoders/x9bus` (`x9stt`).
- No soporta tool calling, function calling, agentes, visión, audio de salida ni modo de razonamiento explícito: es un modelo ASR puro.

## Casos de uso

- Transcripción de reuniones en local: el modelo procesa audio de 30 s por segmento con decodificación voraz y cabe en memoria unificada de un Mac, lo que permite transcribir reuniones sin enviar datos a la nube.
- Subtitulado de vídeo multilingüe: con soporte para 14 idiomas y cambio de código, se puede usar en pipelines de generación de subtítulos para contenido técnico que mezcla inglés y lenguas europeas.
- Dictado y notas de voz en portátil: con 513,5 MB de pesos, la inferencia en un M1/M2 deja memoria libre para el resto del sistema, adecuado para aplicaciones de escritorio de dictado.
- Procesamiento por lotes de archivos de audio: mediante `mlx-batch-server` se pueden encolar transcripciones en un Mac mini o Mac Studio como servidor de ASR interno.
- Investigación en cuantización: el checkpoint sirve como referencia reproducible de GPTQ con Hessian sobre Whisper, útil para estudiar la degradación acústica en 4 bits frente a RTN y Q8.
- Transcripción de audio con ruido: la calibración incluye señales aumentadas con ruido, lo que lo hace apropiado para grabaciones de campo o llamadas con calidad variable.
- Cumplimiento y privacidad: al ejecutarse íntegramente en local con licencia MIT, encaja en entornos donde el audio no puede salir del dispositivo.

## Benchmarks y rendimiento

Evaluación publicada por el autor con `x9stt` (backend Metal nativo de `vetcoders/x9bus`), decodificación voraz, `language="pl"`, sin solapamiento con el conjunto de calibración.

| Checkpoint | Tamano de pesos | Numerales polacos aislados (5x "pięć") | Habla técnica mixta PL/EN (2 clips) | Logprob medio (5x "pięć") |
|---|---:|---|---|---:|
| `openai/whisper-large-v3-turbo` (FP16) | 1.617,8 MB | `Pięć, pięć, pięć, pięć, pięć.` | Exacto (`"session id"`, `"computer use"`) | -0,21 |
| `LibraxisAI/whisper-large-v3-turbo-mlx-q8` | 913,7 MB | `Pięć, pięć, pięć, pięć, pięć.` | Exacto (1:1 con FP16) | -0,22 |
| RTN MLX Q4 ingenuo (`mx.quantize`, `bits=4, gs=32`) | 513,5 MB | `pięk, pięk, pięk, pięk` (degradación palatal `ć → k` y un token perdido) | Exacto (1:1 con FP16) | -0,47 |
| `LibraxisAI/whisper-large-v3-turbo-mlx-GPTQ-Hessian-q4` | 513,5 MB | `Pięć, pięć, pięć, pięć, pięć.` | Exacto (1:1 con FP16 y Q8) | -0,24 |

Métricas de fidelidad frente al maestro: MSE relativo de features del encoder 0,05339; divergencia KL de logits de vocabulario con temperatura 2,0 de 0,03982 nats. No se han publicado resultados de WER, MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 513,5 MB solo para los pesos; con activaciones y buffers mel, el consumo real será mayor, aunque no se publica una cifra concreta.
- Hardware objetivo: Apple Silicon M1, M2, M3 y M4 con backend Metal.
- No está pensado para GPU NVIDIA ni CUDA: el formato es MLX affine y requiere kernels Metal nativos.
- Cabe holgadamente en cualquier Mac con memoria unificada de 8 GB o superior.
- Opciones de despliegue: `mlx_whisper`, `LibraxisAI/mlx-batch-server` y `vetcoders/x9bus` (`x9stt`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `LibraxisAI/whisper-large-v3-turbo-mlx-GPTQ-Hessian-q4` | no disponible (513,5 MB en 4 bits) | 30 s por segmento (Whisper) | MLX affine 4 bits | MIT | Hugging Face, 125 descargas |
| `openai/whisper-large-v3-turbo` (FP16) | no disponible (1,62 GB en FP16) | 30 s por segmento (Whisper) | Safetensors FP16 | MIT | Hugging Face, ampliamente disponible |
| `LibraxisAI/whisper-large-v3-turbo-mlx-q8` | no disponible (913,7 MB en 8 bits) | 30 s por segmento (Whisper) | MLX affine 8 bits | MIT | Hugging Face |
| RTN MLX Q4 ingenuo | no disponible (513,5 MB en 4 bits) | 30 s por segmento (Whisper) | MLX affine 4 bits | MIT | Conversión genérica |

## Limitaciones y advertencias

- Solo funciona en Apple Silicon con Metal: no hay soporte para CUDA, ROCm ni CPU x86 en el formato publicado.
- La evaluación publicada se limita a polaco e inglés; el rendimiento en el resto de los 14 idiomas declarados no está cuantificado.
- El proceso de cuantización se calibró con audio polaco e inglés, por lo que la fidelidad en otras lenguas puede diferir de la reportada.
- Riesgo de alucinación inherente a Whisper en segmentos con silencio, ruido extremo o audio musical; no se documenta mitigación específica.
- La decodificación voraz usada en las pruebas puede no ser óptima; no se publican resultados con beam search.
- El autor advierte de que la cuantización RTN a 4 bits degrada consonantes y terminaciones palatales; aunque este checkpoint lo corrige en las pruebas, no se garantiza en todos los dominios acústicos.
- Licencia MIT permite uso comercial, pero el modelo base conserva sus propias condiciones; conviene revisar la licencia de `openai/whisper-large-v3-turbo`.
- El repositorio declara `inference: false` en los metadatos, aunque el autor documenta rutas de inferencia validadas; verificar compatibilidad con la versión concreta de `mlx-whisper`.
- No se publican cifras de WER ni latencia, lo que dificulta estimar el impacto en producción.

## Enlaces

- Hugging Face: https://huggingface.co/LibraxisAI/whisper-large-v3-turbo-mlx-GPTQ-Hessian-q4
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Variante Q8 del mismo autor: https://huggingface.co/LibraxisAI/whisper-large-v3-turbo-mlx-q8
- Repositorio `vetcoders/x9bus`: https://github.com/vetcoders/x9bus
- Repositorio `LibraxisAI/mlx-batch-server`: https://github.com/LibraxisAI/mlx-batch-server
- Paquete `mlx-whisper`: https://pypi.org/project/mlx-whisper/
