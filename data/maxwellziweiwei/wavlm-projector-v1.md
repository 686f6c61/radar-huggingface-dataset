# maxwellziweiwei/WavLM-Projector-v1

## Resumen

WavLM-Projector-v1 es un sistema de reconocimiento automático del habla (ASR) en inglés construido con el framework CAT (Cognitive ASR Toolkit) del grupo THU-SPMI. Combina un codificador de voz WavLM-Base, previamente ajustado sobre LibriSpeech, con un proyector voz-texto que traduce las representaciones acústicas al espacio de embeddings de entrada de Qwen3-1.7B-Base, que actúa como modelo de lenguaje congelado. Sobre este último se entrenan únicamente adaptadores LoRA.

El modelo resuelve la tarea de transcripción de voz a texto en inglés y reporta un WER del 2,84 % en LibriSpeech test-clean y del 6,79 % en test-other. Es relevante como ejemplo de integración modular entre un encoder acústico clásico y un LLM moderno mediante un proyector, un patrón habitual en sistemas de voz conversacionales y en pipelines de ASR con LM de apoyo.

El repositorio tiene 1,5 GB y contiene checkpoints nativos de CAT, no una exportación estándar de Transformers. El proyecto es de un autor individual (maxwellziweiwei), con 43 descargas y ninguna interacción social, lo que lo sitúa como un artefacto de investigación más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: encoder WavLM-Base (transformer convolucional) + proyector voz-texto + LLM Qwen3-1.7B-Base con LoRA |
| Parametros totales | No disponible (el repositorio ocupa 1,5 GB; el backbone Qwen3-1.7B aporta 1,7 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende de la ventana del LLM Qwen3-1.7B-Base, no documentada en la ficha) |
| Tipos de cuantizacion | No disponible (checkpoints .pt de CAT, sin versiones GGUF ni cuantizadas publicadas) |
| Idiomas soportados | Inglés (según la model card y el tag `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoints PyTorch `.pt` de CAT (`best-3.pt`, `speech_encoder/best-2.pt`), más `config.json` y `hyper-p.json` |

## Arquitectura y entrenamiento

El sistema sigue un esquema encoder-proyector-LLM. El encoder es un `WavLMEncoder` de CAT inicializado desde un checkpoint WavLM-Base ya ajustado sobre LibriSpeech, con representaciones de 768 dimensiones y una cabeza configurada de 100 clases (que describe la cabeza del encoder de voz, no el vocabulario del tokenizer de Qwen). El proyector mapea de 768 a 4.096 dimensiones ocultas y de ahí a 2.048 de salida, con `k=5`. El LLM es Qwen3-1.7B-Base, congelado, con dropout de atención 0,1 y gradient checkpointing activado.

En la etapa documentada, el encoder, el proyector y el backbone Qwen permanecen congelados; solo se entrenan adaptadores LoRA de rango 512 (con `lora_scaling=256`) aplicados a las proyecciones de atención `q_proj`, `k_proj`, `v_proj`, `o_proj` y a las de MLP `gate_proj`, `down_proj`, `up_proj`. El entrenamiento usa los tres subconjuntos de LibriSpeech (`train-clean-100`, `train-clean-360`, `train-other-500`) con `dev-clean` y `dev-other` para desarrollo, batch de 64, acumulación de gradiente 2,0, clipping de norma 5,0, optimizador Adam con LR 1e-5 y betas (0,9, 0,98), weight decay 1e-6, scheduler `SchedulerEarlyStop` y AMP desactivado. La receta expone cuatro GPUs CUDA (índices 4,5,6,7 locales del host de entrenamiento).

## Capacidades

- Transcripción de voz a texto en inglés sobre audio de habla leída (dominio LibriSpeech).
- Integración de representaciones acústicas en un LLM mediante proyector, lo que permite aprovechar el modelado de lenguaje de Qwen3-1.7B en la decodificación.
- Decodificación con beam search (beam size 4) mediante `cat.llm.decode`.
- Evaluación con métricas WER y SER reportadas para dos splits de LibriSpeech.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio de salida ni modo de razonamiento extendido.
- Capacidad multilingüe: no disponible; solo se reporta inglés.
- No se documenta capacidad de diálogo multiturno ni instrucciones; es un sistema ASR, no un asistente.

## Casos de uso

- Transcripción de audiolibros y corpus de habla leída: el modelo está entrenado y evaluado sobre LibriSpeech, por lo que encaja en la transcripción de narraciones con dicción clara y vocabulario controlado, aprovechando el WER del 2,84 % en test-clean.
- Generación de subtítulos para contenido educativo en inglés: la combinación de encoder acústico y LM permite mantener coherencia ortográfica y de puntuación en grabaciones de clase con ruido moderado.
- Pipeline de investigación en ASR modular: sirve como base para estudiar el efecto de distintos proyectores o adaptadores LoRA sobre un LLM congelado, dado que la receta CAT y los hiperparámetros están publicados.
- Evaluación comparativa de encoders acústicos: al partir de WavLM-Base ajustado en LibriSpeech, permite medir el impacto del proyector y del LM en el WER frente a sistemas CTC o attention-based clásicos.
- Prototipado de asistentes de voz en inglés: la salida de texto puede alimentar un módulo posterior de NLU, aunque el modelo en sí no gestiona diálogo ni tool calling.
- Benchmark interno de robustez: los splits test-clean y test-other permiten comparar la degradación del sistema entre habla limpia y condiciones más difíciles (SER del 33,47 % frente al 53,62 %).

## Benchmarks y rendimiento

| Split de LibriSpeech | WER | SER | Errores de palabra / palabras de referencia | Inserciones | Deleciones | Sustituciones |
|---|---:|---:|---:|---:|---:|---:|
| test-clean | 2,84 % | 33,47 % | 1.491 / 52.576 | 173 | 106 | 1.212 |
| test-other | 6,79 % | 53,62 % | 3.553 / 52.343 | 393 | 324 | 2.836 |

Los resultados corresponden al promedio de los tres mejores checkpoints, decodificación en GPU con `cat.llm.decode`, beam size 4 y batch de decodificación 1, con `built_model_by=cat.llm.train`. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 1,5 GB y el backbone Qwen3-1.7B en precisión completa requiere del orden de 3,4 GB solo para pesos, más el encoder WavLM y el proyector.
- GPU recomendadas: no documentadas por el autor; el entrenamiento usó cuatro GPUs CUDA (índices 4,5,6,7) sin especificar modelo.
- ¿Cabe en GPU de consumo? Probablemente sí en tarjetas con 8-12 GB de VRAM si se ejecuta en FP16, aunque no hay confirmación del autor ni versiones cuantizadas publicadas.
- Opciones de despliegue: exclusivamente CAT (`cat.llm.decode`), con un checkout que incluya las clases `cat.llm.train`, `cat.llm.decode` y los modelos correspondientes. No hay exportación a vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER LibriSpeech test-clean | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WavLM-Projector-v1 | WavLM-Base + Qwen3-1.7B con LoRA | No disponible | 2,84 % | Apache 2.0 | Checkpoints CAT en HF |
| Whisper large-v3 (referencia) | 1.550 M | 30 s de audio | ~1,8-2,0 % (referencia pública) | MIT | Transformers, whisper.cpp, APIs |
| Wav2Vec 2.0 Large (referencia) | 317 M | No aplica (CTC) | ~1,8-2,0 % con LM | MIT/Apache | Transformers, fairseq |
| SpeechT5 / otros encoder-LLM | Variable | Variable | No disponible | Variable | Variable |

Las cifras de Whisper y Wav2Vec 2.0 son referencias públicas habituales y no provienen de la información proporcionada; se incluyen solo como orientación cualitativa. No se dispone de comparaciones directas publicadas por el autor.

## Limitaciones y advertencias

- Solo se reporta evaluación en inglés y sobre habla leída de LibriSpeech; el rendimiento en otros idiomas, acentos o audio fuera de dominio no está documentado.
- El SER es elevado (33,47 % en test-clean y 53,62 % en test-other), lo que indica que muchas frases contienen al menos un error aunque el WER sea bajo.
- Los checkpoints son nativos de CAT y requieren un checkout compatible del repositorio THU-SPMI/CAT; no es un modelo exportable a Transformers, vLLM o llama.cpp sin trabajo adicional.
- No hay versiones cuantizadas ni GGUF publicadas, lo que limita el despliegue en entornos de bajos recursos.
- Riesgo de alucinación del componente LLM: al ser Qwen3-1.7B-Base congelado con LoRA, puede generar texto plausible no presente en el audio, especialmente en segmentos ruidosos o silenciosos.
- Sesgos: no documentados por el autor; al entrenarse solo con LibriSpeech, hereda los sesgos de dominio y de hablantes de ese corpus.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-1.7B-Base y WavLM-Base tienen sus propias licencias que deben verificarse por separado.
- Proyecto de un autor individual, con 43 descargas y sin mantenimiento documentado; no recomendable como dependencia crítica en producción sin validación propia.
- No se documenta soporte de tool calling, agentes ni diálogo multiturno, por lo que no debe presentarse como un asistente conversacional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maxwellziweiwei/WavLM-Projector-v1
- Checkpoint principal: https://huggingface.co/maxwellziweiwei/WavLM-Projector-v1/blob/main/best-3.pt
- Encoder de voz: https://huggingface.co/maxwellziweiwei/WavLM-Projector-v1/blob/main/speech_encoder/best-2.pt
- Configuración: https://huggingface.co/maxwellziweiwei/WavLM-Projector-v1/blob/main/config.json
- Receta de entrenamiento: https://huggingface.co/maxwellziweiwei/WavLM-Projector-v1/blob/main/hyper-p.json
- Modelos upstream: https://huggingface.co/maxwellziweiwei/WavLM-Projector-v1/blob/main/UPSTREAM_MODELS.md
- Framework CAT: https://github.com/thu-spmi/CAT
- WavLM-Base: https://huggingface.co/microsoft/wavlm-base
- Qwen3-1.7B-Base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Corpus LibriSpeech: https://www.openslr.org/12/
