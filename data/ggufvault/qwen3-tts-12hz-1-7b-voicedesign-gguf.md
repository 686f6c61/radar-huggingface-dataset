# ggufvault/Qwen3-TTS-12Hz-1.7B-VoiceDesign-GGUF

## Resumen

Repositorio de cuantizaciones GGUF del modelo Qwen3-TTS-12Hz-1.7B-VoiceDesign, un modelo de síntesis de voz (text-to-speech) desarrollado por Qwen (Alibaba) y convertido a formato GGUF por el usuario ggufvault. El modelo base emplea la arquitectura `Qwen3TTSForConditionalGeneration` (identificador interno `qwen3_tts`) con aproximadamente 1.733 millones de parámetros según los metadatos del Hub, aunque la model card declara 1,92B.

Su relevancia radica en que permite ejecutar un modelo TTS de calidad en hardware de consumo mediante cuantizaciones estáticas K-Quant generadas con llama.cpp (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`), con ficheros que van de 1,20 GB a 1,85 GB. El repositorio está preparado para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI, y se distribuye bajo licencia Apache 2.0.

La nomenclatura "12Hz" del modelo base sugiere una frecuencia de trama de 12 Hz para la representación de audio, aunque la model card no detalla el mecanismo de tokenización de audio ni el códec empleado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3TTSForConditionalGeneration (`qwen3_tts`), transformer condicional para TTS |
| Parametros totales | 1.733.157.888 (metadatos del Hub); la model card declara 1,92B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (los ejemplos de llama.cpp usan `-c 8192`, pero no se especifica como contexto nativo) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos via llama.cpp) |
| Idiomas soportados | No disponible (etiqueta `multilingual` en los tags, sin listado concreto) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

Tamanos de fichero por cuantizacion: Q8_0 1,85 GB (~2,5 GB RAM/VRAM minima), Q6_K 1,51 GB (~2,1 GB), Q5_K_M 1,35 GB (~2,0 GB), Q4_K_M 1,20 GB (~1,8 GB).

## Arquitectura y entrenamiento

El modelo base es un sistema de texto a voz de Qwen con arquitectura `Qwen3TTSForConditionalGeneration`, orientado a la generacion condicional de audio a partir de texto. La model card del repositorio GGUF no documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO; tampoco detalla el codec de audio ni el mecanismo de representacion a 12 Hz que sugiere el nombre del modelo.

La innovacion principal de este repositorio concreto es la conversion a cuantizaciones estaticas K-Quant mediante llama.cpp, que reducen el peso de ~3,5 GB en BF16 a 1,20-1,85 GB manteniendo, segun el autor, calidad practicamente indistinguible de BF16 en Q8_0. El prompt usa formato ChatML con tokens de parada `<|im_end|>` y `<|im_start|>`, y los valores por defecto de muestreo del `generation_config.json` original son `temperature=0.9`, `top_p=1.0`, `top_k=50` y `repetition_penalty=1.05`.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto, con control de diseno de voz segun indica el sufijo "VoiceDesign".
- Generacion condicional de audio en formato compatible con la arquitectura Qwen3-TTS.
- Soporte de prompt en formato ChatML con roles system/user/assistant.
- Soporte de tool calling / function calling mediante el bloque `<tools>` y `<tool_call>` en el prompt, heredado del formato Qwen.
- Capacidad multilingue declarada en los tags (`multilingual`), sin listado de idiomas verificado.
- Compatible con endpoints y con el pipeline `text-generation` de Hugging Face.
- Ejecucion local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Narracion de contenido en local: generar audio de locucion para podcasts, audiolibros o videos explicativos ejecutando el GGUF Q4_K_M en un portatil con 2 GB de VRAM o RAM libre, sin depender de APIs en la nube.
- Asistentes de voz embebidos en aplicaciones de escritorio: integrar el modelo via llama.cpp u Ollama para sintetizar respuestas de un asistente local en tiempo real, aprovechando que el peso Q4_K_M cabe en GPUs de gama de entrada.
- Accesibilidad: convertir texto de interfaces, noticias o documentos en audio para usuarios con discapacidad visual, desplegando el modelo en un servidor domestico con Ollama y consumiendolo desde una aplicacion web.
- Prototipado de agentes conversacionales con voz: combinar el soporte de tool calling del formato ChatML con la sintesis TTS para construir pipelines donde un LLM decide acciones y el modelo TTS verbaliza las respuestas.
- Generacion de voces para contenido multimedia: producir locuciones con diseno de voz (VoiceDesign) para videos, demos o prototipos de juegos, usando Q6_K o Q8_0 cuando la fidelidad de audio es prioritaria.
- Evaluacion e investigacion en TTS cuantizado: comparar la degradacion de calidad entre Q8_0, Q6_K, Q5_K_M y Q4_K_M en un entorno reproducible con llama.cpp, como banco de pruebas para estudiar el impacto de la cuantizacion en modelos de audio.
- Despliegue en entornos sin GPU: servir el modelo con llama-server en CPU (`-ngl 0`) para aplicaciones de bajo volumen donde la latencia no es critica pero se requiere confidencialidad y coste cero de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo afirma cualitativamente que Q8_0 es "practicamente indistinguible de BF16" y que Q6_K conserva "casi perfectamente" el razonamiento y la codificacion, sin cifras objetivas (MOS, WER, latencia o throughput).

## Requisitos de hardware

- VRAM/RAM minima estimada segun la model card: ~1,8 GB para Q4_K_M, ~2,0 GB para Q5_K_M, ~2,1 GB para Q6_K y ~2,5 GB para Q8_0.
- Cabe holgadamente en GPUs de consumo: RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090 24 GB, e incluso GPUs con 4 GB de VRAM usando Q4_K_M.
- En GPUs de datacenter (A100, H100) el modelo ocupa una fraccion minima de la memoria; son utiles solo para servir muchas instancias concurrentes.
- Despliegue soportado: llama.cpp (`llama-cli`, `llama-server`, `llama serve`), Ollama (`ollama run hf.co/ggufvault/...`), LM Studio, Jan, KoboldCpp y Open WebUI.
- El autor recomienda `-ngl 99 -fa auto` para descargar todas las capas en GPU con atencion flash automatica.
- Latencia y throughput: no disponibles. No se publican mediciones de tiempo real ni de factor de tiempo real (RTF) para la sintesis de audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-1.7B-VoiceDesign (GGUF, este repo) | 1,73B (1,92B declarados) | No disponible | GGUF Q4_K_M a Q8_0 | Apache 2.0 | Cuantizado por ggufvault, listo para llama.cpp/Ollama |
| Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign (base) | 1,73B | No disponible | Safetensors | Apache 2.0 | Modelo original en BF16, requiere transformers |
| Otros modelos TTS open source (p. ej. Kokoro, XTTS-v2, Piper) | Variable (82M a ~500M) | No aplica | ONNX/GGUF/safetensors | MIT, CPML o Apache segun modelo | No se dispone de datos comparativos verificados en la informacion proporcionada |

No se dispone de comparativas cuantitativas publicadas entre este modelo y alternativas TTS en la informacion disponible; la comparacion se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base; al ser un sistema TTS, existe riesgo de reproducir sesgos de voz (genero, acento, edad) presentes en los datos de entrenamiento.
- No hay datos publicados sobre calidad objetiva (MOS, WER) ni sobre el impacto real de cada cuantizacion en la fidelidad del audio; las afirmaciones del autor son cualitativas.
- El listado de idiomas soportados no esta disponible; la etiqueta `multilingual` no garantiza cobertura concreta.
- La longitud de contexto nativa no esta documentada; el valor `-c 8192` de los ejemplos es una configuracion de llama.cpp, no una especificacion del modelo.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), el usuario debe verificar las condiciones del modelo base Qwen y de cualquier codec de audio asociado.
- La discrepancia entre los parametros del Hub (1,73B) y los declarados en la model card (1,92B) debe tenerse en cuenta al planificar memoria.
- El pipeline declarado es `text-generation`, lo que puede inducir a error: el modelo es TTS y su salida es audio, no texto; las herramientas que asumen salida textual pueden no funcionar correctamente.
- El repositorio tiene 0 likes y ~1968 descargas en el momento de la consulta; es una cuantizacion de terceros, no oficial de Qwen, por lo que conviene validar la calidad frente al modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3-TTS-12Hz-1.7B-VoiceDesign-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Fichero Q4_K_M: https://huggingface.co/ggufvault/Qwen3-TTS-12Hz-1.7B-VoiceDesign-GGUF/resolve/main/Qwen3-TTS-12Hz-1.7B-VoiceDesign-Q4_K_M.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
