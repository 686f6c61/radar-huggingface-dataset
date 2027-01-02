# K-Ai-Official/AKIO-30M

## Resumen
AKIO-30M es un modelo de lenguaje de tipo decoder-only desarrollado por K-Ai (Kortex AI), entrenado desde inicialización aleatoria sobre texto en indonesio, inglés y japonés. Forma parte de la generación "Haru (春)" y es el hermano mayor de AKIO-10M, con 29.920.128 parámetros verificados programáticamente y una ventana de contexto de 512 tokens.

El modelo emplea una arquitectura transformer estándar con RMSNorm pre-norm, RoPE, SwiGLU y embeddings atados, con un tokenizador SentencePiece BPE de 8000 piezas y byte-fallback. Está pensado como modelo base para investigación y educación, no como asistente conversacional ni como modelo listo para producción.

Su relevancia reside en ser un entrenamiento from-scratch totalmente reproducible y auditado (sin pesos preentrenados de terceros), con datos públicos documentados y métricas de validación reales publicadas. No obstante, con aproximadamente 49 millones de tokens vistos durante el entrenamiento, está claramente subentrenado para su tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, pre-norm RMSNorm, RoPE, SwiGLU, embeddings atados, sin sesgos |
| Parametros totales | 29.920.128 (29,92 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors en float16; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | Indonesio (id), ingles (en), japones (ja) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors (`model.safetensors`) + tokenizador SentencePiece (`akio_sp.model`) + `akio_model.py` |

Detalles adicionales de arquitectura: 14 capas, dimensión oculta 384, 6 cabezas de atención, FFN de 1152. Tokenizador SentencePiece BPE con 8000 piezas y byte-fallback, reutilizado de AKIO-10M.

## Arquitectura y entrenamiento
Arquitectura transformer decoder-only clásica, con normalización RMSNorm pre-norm, posiciones rotatorias (RoPE), activación SwiGLU en la FFN y embeddings de entrada y salida atados. No utiliza sesgos en las capas lineales. El modelo no es compatible con la librería `transformers`: requiere cargar el código propio incluido en el repositorio (`akio_model.py` con las clases `AkioConfig` y `AkioModel`).

El entrenamiento se realizó desde inicialización aleatoria (sin pesos preentrenados de Qwen, Gemma, Llama, GPT ni similares) con objetivo de modelado de lenguaje causal (entropía cruzada next-token), optimizador AdamW, warmup con decaimiento coseno y gradient clipping. Se ejecutó una modalidad `small` de 3000 pasos con batch de 32 x 1 acumulación x 512 tokens, precisión mixta float16 sobre una Tesla T4. El corpus contiene 47.125.334 tokens y en el entrenamiento se vieron 49.152.000 tokens (aproximadamente una pasada por el corpus).

Los datos de entrenamiento son exclusivamente públicos: `wikimedia/wikipedia` (configs 20231101.id, 20231101.en, 20231101.ja), `roneneldan/TinyStories` (inglés) y `openai/gsm8k` (main, matemáticas; también reservado para evaluación). No se usó ningún dato privado. Según la propia model card, la regla habitual de ~20 tokens por parámetro sugiere que este checkpoint está subentrenado.

## Capacidades
- Generación de texto autoregresiva en indonesio, inglés y japonés.
- Modelado de lenguaje causal puro: no es un asistente conversacional y no está ajustado por instrucciones.
- Soporte de matemáticas básico por exposición al dataset GSM8K, aunque sin evaluación de razonamiento reportada.
- No dispone de tool calling ni function calling.
- No dispone de capacidades de agente ni razonamiento multi-paso gestionado.
- No dispone de visión, audio ni modo de pensamiento (thinking).
- Evaluación reportada: pérdida de validación global 2,902, perplejidad 18,207 por token y pérdida sobre texto hold-out de GSM8K-test de 1,903.

## Casos de uso
- Investigación educativa sobre modelos from-scratch: permite estudiar el pipeline completo de entrenamiento de un LM (tokenizador, configuración, bucle de entrenamiento y evaluación) con código y datos auditables, gracias a que todo el proceso está documentado y es reproducible con un único fichero de pesos safetensors de 0,1 GB.
- Experimentos de scaling laws a pequeña escala: comparar AKIO-30M con AKIO-10M y AKIO-60M sobre el mismo tokenizador y el mismo corpus held-out permite medir el efecto del tamaño con las mismas condiciones, como demuestra la tabla comparativa publicada (pérdida global 3,169 en 10M frente a 2,902 en 30M).
- Enseñanza de técnicas de tokenización: su tokenizador SentencePiece BPE de 8000 piezas con byte-fallback y reparto multilingüe (id/en/ja) sirve como caso de estudio para analizar cómo afecta el vocabulario pequeño a la codificación de texto japonés e indonesio.
- Pruebas unitarias de infraestructura de inferencia: al ser un modelo pequeño (30M) y con peso de 0,1 GB, es adecuado para validar despliegues propios, scripts de carga de safetensors, integración con SentencePiece y benchmarking de latencia en GPU consumer (T4, RTX 3060, etc.).
- Generación de texto creativo de baja exigencia en inglés sobre estilo cuento (TinyStories): útil para prototipos de story generation donde no se requiera precisión factual, siendo consciente de las limitaciones descritas en la model card.
- Fine-tuning experimental en dominios muy acotados: su tamaño reducido permite ajustar el modelo completo en una única GPU consumer para tareas como clasificación o generación plantillada en indonesio o japonés, aunque la ventana de contexto de 512 tokens limita los documentos largos.

## Benchmarks y rendimiento
Métricas publicadas en la model card para esta ejecución (evaluación interna, ventanas de 512 tokens, pérdida media por token):

| Metrica | Valor |
|---|---|
| Validation loss (todas las lenguas) | 2,902 |
| Validation perplexity (por token) | 18,207 |
| GSM8K-test text loss (held-out) | 1,903 |

Comparativa cualitativa con AKIO-10M sobre el mismo tokenizador y texto held-out (menor es mejor):

| Conjunto | AKIO-10M | AKIO-30M |
|---|---|---|
| id | 2,947 | 2,701 |
| en | 3,173 | 2,904 |
| ja | 3,491 | 3,220 |
| math | 2,223 | 1,947 |
| math_test | 2,174 | 1,903 |
| all_validation | 3,169 | 2,902 |

No se han publicado resultados en benchmarks estándar de la industria (MMLU, HumanEval, GSM8K accuracy, etc.). La model card indica explícitamente que no se evaluaron pruebas de comprensión lectora, generación de código ni seguimiento de instrucciones.

## Requisitos de hardware
- VRAM estimada para inferencia en float16: aproximadamente 60 MB para los pesos (29,92 M parámetros x 2 bytes), más el overhead de activaciones y tokenizador; en la práctica cabe en cualquier GPU consumer moderna e incluso en CPU.
- GPUs recomendadas: cualquier GPU NVIDIA desde una T4 en adelante (RTX 3060, RTX 4090, A100, H100) es sobrada; también funciona en CPU razonablemente bien para latencia no crítica.
- Cabe holgadamente en GPU consumer: si, en cualquier GPU con más de 1 GB de VRAM (RTX 3050, RTX 4060, RTX 4090, etc.).
- Opciones de despliegue: no es compatible con `transformers`, por lo que vLLM, TGI, llama.cpp u Ollama no funcionan de serie; la integración requiere descargar el repositorio y usar `akio_model.py` con `safetensors.torch.load_file` y `sentencepiece`, tal como se documenta en el ejemplo de la model card.
- Latencia y throughput: no disponibles en la información proporcionada. Dado el tamaño, se espera muy baja latencia por token en cualquier GPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad | Rendimiento reportado |
|---|---|---|---|---|---|---|
| AKIO-30M | 29,92 M | 512 | id, en, ja | cc-by-sa-4.0 | Hub, codigo propio | val loss 2,902; ppl 18,207 |
| AKIO-10M | no disponible en detalle (hermano menor) | 512 (mismo tokenizador) | id, en, ja | cc-by-sa-4.0 | Hub | val loss 3,169; ppl no disponible |
| AKIO-60M | no disponible en detalle (hermano mayor) | 512 (mismo tokenizador) | id, en, ja | cc-by-sa-4.0 | Hub | no disponible |

Comparativa con modelos de la familia TinyStories / LM pequeños de código abierto: no se dispone de resultados comparativos homogéneos publicados en la información proporcionada, ya que la perplejidad solo es comparable entre modelos que comparten tokenizador. La model card advierte explícitamente que la perplejidad por token no debe compararse con modelos con otro tokenizador.

## Limitaciones y advertencias
- Subentrenado: ~49 M de tokens vistos para 30 M de parámetros (≈1,6 tokens por parámetro), lejos de los ~20 tokens por parámetro habituales; la propia model card lo califica como subentrenado.
- Alucinaciones y hechos falsos: las generaciones de ejemplo producen texto con formato verosímil pero contenido erróneo (por ejemplo, "Indonesia adalah negara di Afrika Utara", o "The capital of France is located in the area of the Lutheran Church").
- Repetición degenerativa: los ejemplos muestran bucles de repetición de palabras (p. ej. "Lutheran Lutheran Lutheran").
- No es un asistente conversacional: no se ajustó por instrucciones ni RLHF/DPO; no debe usarse como chatbot.
- Ventana de contexto de 512 tokens: insuficiente para documentos largos, conversaciones multi-turno extensas o tareas de código de ficheros completos.
- Idiomas limitados: solo indonesio, inglés y japonés; no hay cobertura documentada de castellano ni de otras lenguas.
- Licencia CC-BY-SA 4.0: permite uso comercial con atribución, pero la cláusula share-alike impone que las obras derivadas se distribuyan bajo la misma licencia; además, los datasets originales imponen condiciones propias (Wikipedia: cc-by-sa-3.0 y GFDL; TinyStories: cdla-sharing-1.0; GSM8K: mit) que pueden afectar a la redistribución del modelo y de sus derivados.
- Incompatibilidad con el ecosistema `transformers`: requiere cargar código no auditado del propio repositorio, lo que añade riesgo para despliegues en producción.
- No evaluado en tareas de comprensión lectora, código, matemáticas de razonamiento (accuracy) ni seguimiento de instrucciones; solo consta la pérdida sobre texto held-out.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/K-Ai-Official/AKIO-30M
- Hermano mayor AKIO-60M: https://huggingface.co/K-Ai-Official/AKIO-60M
- Hermano menor AKIO-10M (enlace referenciado en la model card): https://huggingface.co/K-Ai-Official/AKIO-10M
- Dataset Wikipedia (id): https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Ficheros auxiliares del repositorio citados en la model card: `akio_model.py`, `config.json`, `akio_sp.model`, `dataset_manifest.json`, `license_report.md`, `evaluation_report.json` (disponibles en el repositorio del modelo)
