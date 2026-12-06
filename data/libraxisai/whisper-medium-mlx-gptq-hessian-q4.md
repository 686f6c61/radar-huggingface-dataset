# LibraxisAI/whisper-medium-mlx-GPTQ-Hessian-q4

## Resumen

`whisper-medium-mlx-GPTQ-Hessian-q4` es un checkpoint de reconocimiento automatico del habla (ASR) derivado de `openai/whisper-medium`, cuantizado a 4 bits en formato afín de MLX por el autor LibraxisAI. Su proposito es permitir transcripcion local de alta fidelidad con un consumo de memoria unificado inferior a 500 MB en Apple Silicon (Metal), partiendo de los 1,53 GB en FP16 del modelo original. El modelo conserva la arquitectura completa de Whisper medium: 24 bloques de encoder, 24 bloques de decoder y una proyeccion de vocabulario ligada de 51.865 x 1.024.

La cuantizacion emplea GPTQ con compensacion de error por bloques mediante descomposicion de Cholesky ponderada por la Hessiana empirica de activaciones, junto con una busqueda de rango asimetrico de 81 puntos por grupo de 32 pesos. Se cuantizan 385 matrices en total, incluyendo la proyeccion de embedding del vocabulario, mientras que las convoluciones del encoder, el embedding posicional, las LayerNorm y las `alignment_heads` permanecen en F16 o I64.

Es relevante ahora porque demuestra que es posible mantener un decoder autoregresivo profundo (24 capas) en menos de 500 MB, algo que los decoders superficiales de 4 capas de la familia turbo no logran sin perdida de fluidez en dictado continuo. El bundle es autocontenido (pesos, config, tokenizer y filtros mel) y compatible con `mlx_whisper` y con el backend Metal nativo `x9bus`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), 24 bloques de encoder y 24 de decoder |
| Parametros totales | no disponible (derivado de whisper-medium; repo de 0,5 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | 4 bits afín MLX (`bits: 4`, `group_size: 32`), GPTQ con Hessiana |
| Idiomas soportados | en, pl, de, fr, es, it, pt, nl, ru, zh, ja, ko, ar, hi, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX affine: codigos U32 empaquetados, escalas F16, sesgos F16) |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-medium` en F16, con `d_model = 1024`, 24 bloques de encoder, 24 bloques de decoder y 80 bins mel. La cuantizacion se aplica sobre 385 matrices: los 24 bloques del AudioEncoder, los 24 del TextDecoder y la proyeccion `token_embedding` de 51.865 x 1.024 (vocabulario ligado). Quedan sin cuantizar `encoder.conv1`, `encoder.conv2`, `decoder.positional_embedding`, todos los pesos y sesgos de LayerNorm (F16) y `alignment_heads` (I64).

La metodologia GPTQ usa senal de calibracion multilingue (polaco e ingles, voz limpia y aumentada con ruido), con 24.000 frames de encoder y trayectorias completas de tokens del decoder en modo teacher-forced, estrictamente disjuntas del conjunto de evaluacion. Por capa se calculan matrices de Gram empiricas `H = X^T X + λI` con amortiguamiento adaptativo `λ = 0.01 * mean(diag(H))`. Antes de la propagacion de error se realiza una busqueda de rango asimetrico de 81 puntos `(α, β) ∈ [0.88, 1.00]^2` ponderada por la diagonal de la Hessiana para cada grupo de 32 pesos. La compensacion de error usa la inversa triangular superior de Cholesky `H^-1 = U U^T` con `block_size = 32`, propagando los residuos de cuantizacion hacia los canales de entrada aun no cuantizados. La fidelidad frente al profesor se mide con MSE relativo de features del encoder de 0,01451 y divergencia KL de logits de vocabulario con temperatura 2,0 de 0,07829 nats.

## Capacidades

- Transcripcion de voz a texto multilingue en 14 idiomas declarados mas modo multilingue.
- Decodificacion autoregresiva con 24 capas de decoder, lo que preserva morfologia y puntuacion en dictado continuo.
- Deteccion y transcripcion de numerales aislados con puntuacion natural (evaluado con `5× "pięć"` en polaco).
- Manejo de cambios de codigo (code-switching) limitado: en la evaluacion, compuestos tecnicos en ingles dentro de frases polacas se renderizan foneticamente (`"computer use"` → `"komputerius"`).
- Compatibilidad directa con `mlx_whisper`, `LibraxisAI/mlx-batch-server` y los kernels Metal de `vetcoders/x9bus`.
- Inferencia local en Apple Silicon con memoria unificada inferior a 500 MB.
- No se documenta soporte de tool calling, function calling, agentes ni modos de razonamiento extendido; es un modelo exclusivamente ASR.

## Casos de uso

- Dictado local en portatiles Apple Silicon: el checkpoint ocupa 482,9 MB y cabe holgadamente en memoria unificada, permitiendo transcripcion continua sin conexion a red y sin cargar el modelo FP16 de 1,53 GB.
- Subtitulado y transcripcion de reuniones multilingues: los 24 idiomas declarados y el decoder de 24 capas permiten generar texto con puntuacion y morfologia correctas en espanol, aleman, frances, polaco, etc.
- Procesamiento por lotes en servidores Metal: integrable con `LibraxisAI/mlx-batch-server` para transcribir colas de audio en Mac Studio o Mac mini con GPU integrada.
- Asistentes de voz en aplicaciones de escritorio macOS: al ser un bundle autocontenido (pesos, config, tokenizer y `mel_filters.npz`), se puede empaquetar dentro de una app sin dependencias externas.
- Preprocesado de audio para pipelines de NLP: transcripcion previa a resumen, analisis de sentimiento o indexacion de contenido hablado, con VAD (Silero) y compuerta de energia para evitar alucinaciones en silencios.
- Investigacion en cuantizacion: sirve como referencia reproducible de GPTQ con Hessiana sobre un encoder-decoder ASR, con metricas de fidelidad (MSE de encoder 0,01451, KL 0,07829 nats) publicadas para comparar recetas.
- Transcripcion de contenido tecnico en polaco con terminologia local: mantiene fluidez y puntuacion en dictado largo, aunque para mezcla intensiva polaco/ingles conviene un modelo large-v3.

## Benchmarks y rendimiento

Evaluacion realizada por el autor con `x9stt` (backend Metal nativo de `vetcoders/x9bus`), decodificacion greedy, `language="pl"`, sin solapamiento con el conjunto de calibracion:

| Checkpoint | Tamano pesos | Capas decoder | Numerales polacos aislados (5× "pięć") | Morfologia polaca continua | Code-switching tecnico EN | Logprob medio |
|---|---:|---:|---|---|---|---:|
| whisper-large-v3-turbo-mlx-q8 | 913,7 MB | 4 | `Pięć pięć pięć pięć pięć` | Fuerte | Exacto (`"computer use"`) | -0,22 |
| whisper-large-v3-turbo-mlx-GPTQ-Hessian-q4 | 513,5 MB | 4 | `Pięć, pięć, pięć, pięć, pięć.` | Elisiones menores en tomas largas | Exacto (`"computer use"`) | -0,24 |
| **whisper-medium-mlx-GPTQ-Hessian-q4** | **482,9 MB** | **24** | **`Pięć, pięć, pięć, pięć, pięć.`** | **Fuerte (decoder de 24 capas)** | **Fonetico (`"komputerius"`)** | **-0,27** |
| whisper-large-v3-mlx-GPTQ-Hessian-q4 | 973,6 MB | 32 | `Pięć, pięć, pięć, pięć, pięć.` | Maxima (decoder de 32 capas) | Exacto (`"computer use"`) | -0,15 |

No se han publicado resultados de benchmarks estandar (WER sobre LibriSpeech, Common Voice, FLEURS, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 482,9 MB para los pesos (460,54 MiB en `weights.safetensors`); el consumo real anade el buffer de audio y el estado de decodificacion, pero se mantiene por debajo de 1 GB en la practica.
- GPU recomendadas: cualquier chip Apple Silicon con Metal (serie M1, M2, M3, M4 y variantes Pro, Max, Ultra). No esta pensado para CUDA ni ROCm.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon; no aplica a GPUs NVIDIA o AMD de escritorio por el formato MLX.
- Opciones de despliegue: `mlx_whisper`, `LibraxisAI/mlx-batch-server`, backend Metal nativo `vetcoders/x9bus` (variable `CODESCRIBE_MODEL_PATH`). No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma cuantificada; el autor solo reporta evaluacion cualitativa y logprobs medios.

## Comparativa con modelos similares

| Modelo | Parametros | Capas decoder | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| **whisper-medium-mlx-GPTQ-Hessian-q4** | whisper-medium (24 enc / 24 dec) | 24 | 30 s audio | Apache 2.0 | MLX 4-bit | Hugging Face |
| whisper-large-v3-turbo-mlx-GPTQ-Hessian-q4 | whisper-large-v3-turbo (4 dec) | 4 | 30 s audio | Apache 2.0 | MLX 4-bit | Hugging Face |
| whisper-large-v3-mlx-GPTQ-Hessian-q4 | whisper-large-v3 (32 dec) | 32 | 30 s audio | Apache 2.0 | MLX 4-bit | Hugging Face |
| openai/whisper-medium (FP16) | whisper-medium | 24 | 30 s audio | Apache 2.0 | safetensors F16 | Hugging Face |

Frente a las variantes turbo, este checkpoint ofrece un decoder mas profundo con menor tamano de pesos, a costa de peor code-switching tecnico. Frente a large-v3, sacrifica precision en mezcla de idiomas y en morfologia compleja a cambio de menos de la mitad de memoria.

## Limitaciones y advertencias

- Frontera de vocabulario de 80 mel heredada de `whisper-medium`: compuestos tecnicos en ingles dentro de frases en otros idiomas pueden transcribirse foneticamente (`"computer use"` → `"komputerius"`). Para dictado mixto polaco/ingles se recomienda un modelo large-v3.
- Riesgo de alucinacion en segmentos silenciosos o con ruido; el autor recomienda emparejar con Silero VAD y compuerta de energia.
- Elises menores en tomas largas de morfologia compleja, aunque el decoder de 24 capas reduce este problema frente a los decoders de 4 capas.
- Solo compatible con el ecosistema MLX y Apple Silicon; no se puede ejecutar en CUDA, ROCm ni CPU convencional sin conversion.
- La evaluacion publicada se limita al idioma polaco y a un conjunto reducido de pruebas cualitativas; no hay WER estandar publicado.
- Licencia Apache 2.0 permite uso comercial, pero se heredan los sesgos y limitaciones del modelo original `openai/whisper-medium`.
- El campo `inference: false` en la model card indica que no esta pensado para el pipeline `transformers` estandar; requiere el runtime MLX.
- Datos de calibracion limitados a polaco e ingles: el comportamiento en otros idiomas declarados no esta validado de forma especifica.

## Enlaces

- Hugging Face: https://huggingface.co/LibraxisAI/whisper-medium-mlx-GPTQ-Hessian-q4
- Modelo base: https://huggingface.co/openai/whisper-medium
- Variante large-v3-turbo q4 de referencia: https://huggingface.co/LibraxisAI/whisper-large-v3-turbo-mlx-GPTQ-Hessian-q4
- Variante large-v3 q4: https://huggingface.co/LibraxisAI/whisper-large-v3-mlx-GPTQ-Hessian-q4
- Variante medium q8: https://huggingface.co/LibraxisAI/whisper-medium-mlx-q8
- Backend Metal nativo: https://github.com/vetcoders/x9bus
