# LibraxisAI/whisper-large-v3-mlx-GPTQ-Hessian-q4

## Resumen

Whisper large-v3 MLX GPTQ Hessian q4 es una versión cuantizada a 4 bits del modelo de reconocimiento automático de voz (ASR) `openai/whisper-large-v3`, publicada por LibraxisAI. El checkpoint emplea el formato affine nativo de MLX (4 bits, `group_size` 32) y está pensado para transcripción local de alta precisión con un consumo de memoria unificado reducido en Apple Silicon (Metal). Frente a los 3,09 GB en FP16 del modelo original, este checkpoint ocupa 973,6 MB, lo que permite ejecutar un encoder y un decoder completos de 32 capas en equipos con memoria unificada limitada.

La cuantización utiliza GPTQ con compensación de error ponderada por la Hessiana empírica de activaciones y búsqueda de rango de recorte asimétrico de 81 puntos, aplicada a las 513 matrices cuantizables: los 32 bloques del AudioEncoder, los 32 bloques del TextDecoder y la proyección de embeddings de vocabulario de 51866 × 1280. Según la model card, el modelo conserva la fidelidad del profesor FP16 con un MSE relativo de características del encoder de 0,01751 y una divergencia KL de logits de vocabulario de 0,04377 nats (temperatura 2,0).

El modelo resulta relevante para quienes necesitan la sensibilidad acústica del large-v3 completo en un presupuesto de memoria similar al de las variantes turbo cuantizadas, especialmente en dictado continuo, conjunciones tenues y habla mixta polaco/inglés. Está integrado con `mlx_whisper`, `LibraxisAI/mlx-batch-server` y el backend Metal nativo de `vetcoders/x9bus`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder), 32 bloques de encoder y 32 de decoder, `d_model` 1280, 128 bins mel |
| Parametros totales | no disponible (modelo base large-v3, ~1550 M en FP16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento, estándar en Whisper) |
| Tipos de cuantizacion | MLX affine 4 bits, `group_size` 32 (códigos U32 empaquetados, escalas y sesgos F16 por grupo) |
| Idiomas soportados | en, pl, de, fr, es, it, pt, nl, ru, zh, ja, ko, ar, hi, multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX affine), `weights.safetensors` de 973.591.027 bytes |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper large-v3: un transformer encoder-decoder con 32 bloques en cada torre, dimensión de modelo 1280, 128 bins mel y un vocabulario de 51866 tokens. El checkpoint no se ha reentrenado; es una derivación cuantizada del modelo original de OpenAI. La cuantización se aplicó a 513 matrices (encoder, decoder y proyección de embeddings de vocabulario), manteniendo en F16 las convoluciones `encoder.conv1` y `encoder.conv2`, el `positional_embedding` del decoder, todos los pesos y sesgos de LayerNorm y las `alignment_heads` en I64.

El proceso de cuantización siguió la receta GPTQ con estadísticas de segundo orden: matrices Gram empíricas de entrada `H = X^T X + λI` con amortiguamiento ridge adaptativo `λ = 0,01 * media(diag(H))`, búsqueda de rango de recorte asimétrico de 81 puntos en `(α, β) ∈ [0,88, 1,00]^2` por grupo de 32 pesos, y compensación de error mediante inversa de Cholesky triangular superior (`block_size` 32) que propaga los residuos hacia los canales de entrada aún no cuantizados. La señal de calibración consistió en espectrogramas mel de habla limpia y aumentada con ruido en polaco e inglés (24.000 frames de encoder y trayectorias completas de tokens del decoder forzadas por el profesor), disjunta del conjunto de evaluación.

## Capacidades

- Transcripción automática de voz multilingüe en 14 idiomas declarados (en, pl, de, fr, es, it, pt, nl, ru, zh, ja, ko, ar, hi) más cobertura multilingüe general.
- Reconocimiento de habla mixta entre idiomas, con recuperación de conjunciones tenues y términos técnicos en inglés dentro de habla polaca.
- Detección de idioma y traducción de voz a texto (capacidades heredadas del modelo base Whisper).
- Dictado continuo de larga duración con segmentación por ventanas de audio.
- Salida con puntuación y marcas de tiempo a nivel de segmento (según el pipeline ASR de Whisper).
- Compatibilidad con `mlx_whisper`, `LibraxisAI/mlx-batch-server` y kernels Metal nativos de `vetcoders/x9bus`.
- No dispone de tool calling, function calling ni capacidades de agente; es un modelo especializado en ASR.

## Casos de uso

- Dictado continuo en polaco: el checkpoint mantiene la precisión del large-v3 Q8 en tomas largas con un 58,5 % del tamaño, lo que lo hace adecuado para transcripción de reuniones y notas de voz en equipos Apple Silicon con memoria unificada limitada.
- Transcripción de habla mixta polaco/inglés en entornos técnicos: recupera términos como "computer use" y conjunciones tenues, útil para grabar sesiones de desarrollo o soporte bilingüe.
- Subtitulado local de vídeo: la ventana de 30 s por segmento y las marcas de tiempo permiten generar subtítulos sin enviar audio a servicios en la nube, con 973,6 MB de huella de memoria.
- Asistentes de voz en el dispositivo: al ejecutarse con Metal en Apple Silicon, se puede integrar en aplicaciones de escritorio o móviles macOS/iOS que requieran privacidad y baja latencia sin conexión.
- Procesamiento por lotes de archivos de audio: mediante `LibraxisAI/mlx-batch-server` se pueden transcribir lotes de grabaciones con un throughput razonable, aunque el decoder de 32 capas impone una cadencia de decodificación mayor que las variantes turbo.
- Investigación en ASR multilingüe: sirve como referencia cuantizada de large-v3 para comparar degradación por cuantización frente a FP16 o Q8 en experimentos académicos.
- Transcripción de audio con ruido: la calibración incluyó habla aumentada con ruido, lo que ayuda en grabaciones de campo o llamadas telefónicas, siempre acompañado de VAD para suprimir alucinaciones en silencios.

## Benchmarks y rendimiento

La model card no presenta métricas estándar como WER sobre LibriSpeech o Common Voice. Incluye una evaluación cualitativa y de fidelidad frente al profesor FP16:

| Metrica | Valor |
|---|---|
| MSE relativo de características del encoder (vs. profesor FP16) | 0,01751 |
| Divergencia KL de logits de vocabulario (T = 2,0, vs. FP16) | 0,04377 nats |
| Avg. logprob en prueba de numerales polacos (5× "pięć") | -0,15 (Q8: -0,13; Turbo Q8: -0,22; Turbo q4: -0,24) |
| Tamaño de pesos | 973,6 MB (Q8: 1.663,6 MB; FP16: 3,09 GB; Turbo Q8: 913,7 MB) |
| Cadencia de decodificación (utterance corta, Metal) | ~1,2 s (Turbo: ~0,76 s) |

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~974 MB solo para pesos; con overhead de runtime MLX y buffers de audio, se recomienda al menos 2 GB de memoria unificada libre.
- GPU recomendadas: chips Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con backend Metal. No está pensado para GPU NVIDIA ni CUDA.
- Cabe en GPU de consumo Apple Silicon de gama base; no requiere GPU dedicada.
- Opciones de despliegue: `mlx_whisper`, `LibraxisAI/mlx-batch-server`, backend nativo `vetcoders/x9bus`; no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI por el formato MLX affine.
- Latencia y throughput: ~1,2 s por utterance corta en Metal (frente a ~0,76 s del turbo de 4 capas); para streaming en vivo se recomienda programación de ventanas consciente de la profundidad, que `x9bus` ajusta automáticamente para modelos de 32 capas.

## Comparativa con modelos similares

| Modelo | Parametros / capas decoder | Contexto audio | Tamaño pesos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LibraxisAI/whisper-large-v3-mlx-GPTQ-Hessian-q4 | 32 capas decoder, d_model 1280 | 30 s por segmento | 973,6 MB | Apache 2.0 | Hugging Face (MLX) |
| LibraxisAI/whisper-large-v3-mlx-q8 | 32 capas decoder | 30 s por segmento | 1.663,6 MB | Apache 2.0 | Hugging Face (MLX) |
| LibraxisAI/whisper-large-v3-turbo-mlx-GPTQ-Hessian-q4 | 4 capas decoder | 30 s por segmento | 513,5 MB | Apache 2.0 | Hugging Face (MLX) |
| openai/whisper-large-v3 (FP16) | 32 capas decoder | 30 s por segmento | 3,09 GB | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Riesgo de alucinación en segmentos silenciosos: la model card recomienda emparejar con Silero VAD y control por energía para evitar transcripciones espurias como "Dzięki za oglądanie!".
- Mayor latencia que las variantes turbo: al ejecutar los 32 bloques del decoder por token, no es ideal para streaming en vivo sin planificación de ventanas adaptativa.
- Calibración centrada en polaco e inglés: aunque el modelo base cubre 14 idiomas, la señal de calibración de la cuantización solo incluyó `pl` y `en`, por lo que la fidelidad en otros idiomas puede degradarse más.
- Formato exclusivo MLX affine: no es portable a llama.cpp, vLLM, TGI ni Ollama; requiere ecosistema Apple Silicon.
- Sin datos de WER publicados: la evaluación es cualitativa y de fidelidad frente al profesor, no sobre benchmarks estándar, lo que dificulta comparaciones objetivas con otros checkpoints.
- Licencia Apache 2.0 permite uso comercial, pero se heredan las limitaciones y sesgos del modelo base Whisper large-v3 (sesgos de dominio, acento y calidad de audio).
- El repositorio declara `inference: false` en los metadatos, aunque incluye los ficheros necesarios para inferencia con MLX; conviene verificar la integración con `mlx_whisper` antes de desplegar en producción.

## Enlaces

- Hugging Face: https://huggingface.co/LibraxisAI/whisper-large-v3-mlx-GPTQ-Hessian-q4
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Variante turbo q4: https://huggingface.co/LibraxisAI/whisper-large-v3-turbo-mlx-GPTQ-Hessian-q4
- Variante Q8: https://huggingface.co/LibraxisAI/whisper-large-v3-mlx-q8
- Variante turbo Q8: https://huggingface.co/LibraxisAI/whisper-large-v3-turbo-mlx-q8
- Backend Metal x9bus: https://github.com/vetcoders/x9bus
