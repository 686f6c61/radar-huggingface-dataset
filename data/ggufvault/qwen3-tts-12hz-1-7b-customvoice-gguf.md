# ggufvault/Qwen3-TTS-12Hz-1.7B-CustomVoice-GGUF

## Resumen
`ggufvault/Qwen3-TTS-12Hz-1.7B-CustomVoice-GGUF` es un repositorio de copias cuantizadas en formato GGUF del modelo `Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice`, un modelo Qwen3 orientado a síntesis de voz (text-to-speech) con voces personalizables. La cuantización la ha realizado la cuenta comunitaria ggufvault mediante `llama.cpp`, generando ficheros estáticos K-Quant en cuatro niveles: Q8_0, Q6_K, Q5_K_M y Q4_K_M, listos para ejecutarse en Ollama, llama.cpp, LM Studio, Jan y Open WebUI sin necesidad de GPU de datacenter.

El modelo base declara 1.733.157.888 parámetros en los metadatos del Hub y 1.92B en la model card, con la arquitectura `Qwen3TTSForConditionalGeneration` (identificador interno `qwen3_tts`). El tamaño compacto (1,20 a 1,85 GB según cuantización) permite desplegarlo en portátiles y GPUs de consumo, algo poco habitual en modelos de TTS de calidad.

Es relevante porque ofrece una vía práctica de evaluar el TTS de Qwen3 en local con licencia Apache 2.0, eliminando la dependencia de infraestructura en la nube. El repo se publicó el 13 de diciembre de 2026, se actualizó el 24 de diciembre de 2026 y acumula 1.673 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3TTSForConditionalGeneration (`qwen3_tts`) |
| Parametros totales | 1.733.157.888 (metadatos Hub) / 1.92B (model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de llama.cpp usa `-c 8192`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

Tamaños de fichero por cuantización:

| Cuantizacion | Tamano | RAM/VRAM minima | Bits por peso |
|---|---|---|---|
| Q8_0 | 1,85 GB | ~2,5 GB | 8 |
| Q6_K | 1,51 GB | ~2,1 GB | 6 |
| Q5_K_M | 1,35 GB | ~2,0 GB | 5 |
| Q4_K_M | 1,20 GB | ~1,8 GB | ~4,85 |

## Arquitectura y entrenamiento
El modelo base emplea la arquitectura `Qwen3TTSForConditionalGeneration`, una variante de la familia Qwen3 adaptada a texto-a-voz con control de voz personalizada ("CustomVoice") y una salida muestreada a 12 Hz (de ahí el sufijo `12Hz` del nombre). Esta cuantización se ha convertido con `llama.cpp` mediante K-Quant estático, es decir, cada nivel de cuantización usa un esquema fijo de precisión por bloques, no una calibración dinámica posterior.

El proceso de calibración declarado utiliza un corpus llamado `audio_speech_probes` ("Audio-LLM & Neural TTS Prosody Corpus"), compuesto por "Speech Prosody + Codec Dialogue + Anchor". Ese corpus está orientado a ajustar la puntuación prosódica, las etiquetas de emoción, las pausas y las cadencias de diálogo en modelos TTS y audio-LLM con backbone de lenguaje. La configuración empleada pasa `--chunks 40` y `--chunk 512`, lo que equivale a unos 20.480 tokens de calibración. No se especifican en la información disponible datos sobre dataset de entrenamiento original, número de tokens, uso de RLHF o DPO del modelo base; tampoco se detalla si hubo entrenamiento en varias fases.

Los parámetros de muestreo por defecto declarados en el `generation_config.json` del repo son `temperature=0.9`, `top_p=1.0`, `top_k=50` y `repetition_penalty=1.05`. El formato de prompt es ChatML, con tokens de parada `<|im_end|>` y `<|im_start|>`, y el repo documenta también un formato con tool calling usando etiquetas `<tool_call>`.

## Capacidades
- Síntesis de voz (texto-a-voz) a partir de texto, con la indicación de custom voice que sugiere control sobre la voz generada.
- Inferencia en formato conversacional mediante prompt ChatML (system/user/assistant).
- Tool calling / function calling en formato JSON dentro de etiquetas `<tool_call>`.
- Ejecución local en tiempo de ejecución compatible con llama.cpp (llama-cli, llama serve), Ollama, LM Studio, Jan y Open WebUI.
- Cuantizaciones de alta precisión (Q8_0) hasta compresión agresiva (Q4_K_M) con, según el autor, retención casi completa de calidad.
- No se declaran capacidades específicas de visión, audio de entrada, ni tool calling multi-paso; no se especifica soporte multilingüe concreto.

## Casos de uso
- Generación de audiolibros y locuciones en local: usar Q6_K o Q8_0 con llama.cpp y los parámetros de muestreo recomendados para producir audio narrado sin salida a APIs externas, con coste marginal nulo.
- Asistentes conversacionales con voz: integrar el modelo como capa TTS de un asistente que ya gestione texto, aprovechando el formato ChatML y el control de la voz (custom voice) para mantener un timbre coherente entre turnos.
- Agentes automatizados de atención telefónica: encadenar un modelo de razonamiento (texto) con este TTS para leer respuestas en tiempo real, usando Q4_K_M en un servidor pequeño con ~1,8 GB de memoria.
- Prototipado en portátiles y GPUs de consumo: emplear Q4_K_M (1,20 GB) en una RTX 4060 o incluso CPU con llama.cpp para pruebas de concepto, sin necesidad de GPU dedicada de 24 GB.
- Generación masiva de prompts de voz o mensajes de voz personalizados (recordatorios, notificaciones, onboarding): empaquetar con Ollama y llamar desde scripts (`ollama run hf.co/...:Q4_K_M`) ya que el modelo es ligero y se puede mantener residente en memoria.
- Investigación en prosodia y voz sintética: usar Q8_0 como referencia local, junto con el corpus de calibración, para estudiar el efecto de la cuantización en la calidad del audio generado.
- Evaluación de despliegues en LM Studio / Open WebUI: aprovechar el soporte nativo de GGUF para ofrecer TTS dentro de interfaces web internas sin infraestructura adicional.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card solo declara cualitativamente que Q8_0 es "prácticamente indistinguible de BF16", Q6_K mantiene "casi perfecta" la retención de razonamiento y código, y Q4_K_M es el "daily driver" recomendado por velocidad/calidad. No hay cifras de MMLU, HumanEval, GSM8K, ni evaluaciones objetivas de TTS (MOS, WER). Tampoco se publican latencias ni throughput medidos.

## Requisitos de hardware
- VRAM/RAM estimada en inferencia (según la tabla del repo):
  - Q8_0: ~2,5 GB
  - Q6_K: ~2,1 GB
  - Q5_K_M: ~2,0 GB
  - Q4_K_M: ~1,8 GB
- GPU recomendadas: cualquier GPU con 2-4 GB de VRAM libre (RTX 3050, RTX 4060, RTX 3060); A100/H100 no son necesarias para esta cuantización, pero son compatibles.
- Cabe cómodamente en GPU de consumo (RTX 40xx y 30xx), y también en CPU con llama.cpp usando 1,8-2,5 GB de RAM según cuantización.
- Opciones de despliegue: llama.cpp (`llama serve`, `llama-cli`), Ollama (`ollama run`), LM Studio, Jan, Open WebUI. El repo documenta `-ngl 99 -fa auto` para descargar todas las capas a GPU con flash attention automática y `-c 8192` como longitud de contexto en el ejemplo.
- Latencia y throughput estimados: no disponibles. Los parámetros de muestreo (temp 0.9, top_p 1.0, top_k 50, repeat-penalty 1.05) están documentados para reproducir el comportamiento del modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato/Disponibilidad | Notas |
|---|---|---|---|---|---|
| ggufvault/Qwen3-TTS-12Hz-1.7B-CustomVoice-GGUF | 1.73B (metadatos) / 1.92B (card) | no disponible | Apache 2.0 | GGUF, 4 cuantizaciones | Foco TTS con voz personalizada |
| Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice | 1.73B / 1.92B | no disponible | Apache 2.0 | Safetensors en HF | Modelo base del que deriva esta copia |
| Otros TTS ligeros (p. ej. variantes de Qwen3-TTS cuantizadas en GGUF) | ~1-2B | no disponible | a confirmar | GGUF | No disponibles en la información proporcionada |

No hay datos en la información disponible sobre modelos comparables concretos con benchmarks o LONG CONTEXT. Las alternativas de TTS en GGUF de tamaño similar son múltiples, pero no se dispone de tabla objetiva para comparar.

## Limitaciones y advertencias
- Es una copia cuantizada comunitaria, no un modelo entrenado por el autor. La calidad final depende del modelo base `Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice` y del proceso de cuantización.
- No se publican resultados de benchmarks; las afirmaciones de "calidad casi BF16" proceden del autor del repo y no están verificadas con datos objetivos.
- El repositorio usa la pipeline tag `text-generation` pese a ser un modelo TTS; herramientas de descubrimiento del Hub pueden clasificarlo erróneamente. Conviene revisar la etiqueta `text-to-speech` y el nombre del modelo antes de integrarlo.
- Riesgo de alucinación en la salida: al ser una variante de Qwen3, cualquier uso conjunto con un LLM de texto (chat con voz) hereda los riesgos habituales de alucinación, sesgos y contenido generado.
- La longitud de contexto no está documentada; el ejemplo de llama.cpp usa 8192 tokens, pero no se confirma ese valor como oficial. No debe asumirse contexto largo sin validarlo.
- No se especifican idiomas soportados; no se debe asumir multilingüismo sin comprobación empírica.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar también la licencia del modelo base original por si hubiera términos adicionales no reflejados en el repo.
- El nombre "12Hz" hace referencia a la tasa de muestreo de la salida del codec, no a la frecuencia de muestreo del audio resultante; verificar la cadena de decodificación de audio antes de integrar en producción.
- El repo puede dividir los pesos en shards; el autor indica descargar todos y pasar solo el primero (`00001-of-0000N`) a llama.cpp/Ollama/LM Studio.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3-TTS-12Hz-1.7B-CustomVoice-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice
- Cuenta del cuantizador: https://huggingface.co/ggufvault
- Descarga directa Q4_K_M: https://huggingface.co/ggufvault/Qwen3-TTS-12Hz-1.7B-CustomVoice-GGUF/resolve/main/Qwen3-TTS-12Hz-1.7B-CustomVoice-Q4_K_M.gguf
- Descarga directa Q6_K: https://huggingface.co/ggufvault/Qwen3-TTS-12Hz-1.7B-CustomVoice-GGUF/resolve/main/Qwen3-TTS-12Hz-1.7B-CustomVoice-Q6_K.gguf
- Descarga directa Q5_K_M: https://huggingface.co/ggufvault/Qwen3-TTS-12Hz-1.7B-CustomVoice-GGUF/resolve/main/Qwen3-TTS-12Hz-1.7B-CustomVoice-Q5_K_M.gguf
- Descarga directa Q8_0: https://huggingface.co/ggufvault/Qwen3-TTS-12Hz-1.7B-CustomVoice-GGUF/resolve/main/Qwen3-TTS-12Hz-1.7B-CustomVoice-Q8_0.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
