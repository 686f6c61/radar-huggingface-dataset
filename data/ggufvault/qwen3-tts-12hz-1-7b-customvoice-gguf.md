# ggufvault/Qwen3-TTS-12Hz-1.7B-CustomVoice-GGUF

## Resumen

Qwen3-TTS-12Hz-1.7B-CustomVoice-GGUF es la version cuantizada en formato GGUF del modelo de sintesis de voz Qwen3-TTS-12Hz-1.7B-CustomVoice, desarrollado originalmente por el equipo Qwen (Alibaba) y convertido a GGUF por el usuario ggufvault mediante llama.cpp. El modelo base es un sistema de text-to-speech (TTS) con arquitectura `Qwen3TTSForConditionalGeneration` (`qwen3_tts`), disenado para generar audio de voz natural a partir de texto, con soporte para voces personalizadas ("CustomVoice") y una frecuencia de muestreo de codificacion de 12 Hz.

El repositorio ofrece cuatro niveles de cuantizacion estatica K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) que permiten ejecutar el modelo en hardware de consumo, desde aproximadamente 1,8 GB de RAM/VRAM en Q4_K_M hasta unos 2,5 GB en Q8_0. Esta orientado a despliegue local mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI, lo que facilita integrar sintesis de voz en aplicaciones sin depender de APIs en la nube.

La relevancia actual radica en que democratiza un modelo TTS de 1,7B parametros con licencia Apache 2.0, permitiendo inferencia local en GPUs consumer y CPU, algo poco comun en modelos de sintesis de voz de calidad. El pipeline declarado en el Hub es `text-generation`, aunque el modelo base es especificamente un modelo TTS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3TTSForConditionalGeneration (qwen3_tts) |
| Parametros totales | 1.733.157.888 (1,73B; la model card indica 1,92B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de llama-cli usa -c 8192) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estatico) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `Qwen3TTSForConditionalGeneration`, una variante de la familia Qwen3 adaptada a sintesis de voz. El nombre "12Hz" hace referencia a la tasa de frames del codec de audio empleado para representar la senal de voz, lo que reduce la longitud de secuencia necesaria para generar audio respecto a codecs de mayor frecuencia. El modelo combina un backbone tipo transformer (herencia de Qwen3) con un modulo de generacion de tokens de audio, y soporta la generacion de voces personalizadas mediante condicionamiento ("CustomVoice").

La cuantizacion GGUF se realizo con llama.cpp usando cuantizacion K-Quant estatica. La calibracion se llevo a cabo con un corpus denominado `audio_speech_probes` (Audio-LLM & Neural TTS Prosody Corpus), con composicion "Speech Prosody + Codec Dialogue + Anchor", disenado para calibrar modelos TTS y audio-LLM con puntuacion natural, etiquetas de emocion, pausas y cadencias de dialogo. Los parametros de calibracion fueron `--chunks 40` y `--chunk 512`, lo que equivale a unos 20.480 tokens de calibracion. No se dispone de informacion sobre el numero total de tokens de entrenamiento del modelo base, la composicion completa del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto, con soporte de voces personalizadas ("CustomVoice").
- Generacion de audio con control de prosodia, pausas y etiquetas de emocion segun el corpus de calibracion.
- Formato de prompt ChatML con tokens especiales `<|im_start|>` y `<|im_end|>`.
- Soporte de tool calling / function calling segun el formato documentado en la model card (bloque `<tool_call>` con JSON).
- Compatibilidad con endpoints OpenAI a traves de llama.cpp (`llama serve`) y con Ollama, LM Studio, Jan y Open WebUI.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento (thinking): no disponible.
- Vision y audio de entrada: no disponible (el modelo es TTS, no multimodal de entrada).

## Casos de uso

- **Atencion al cliente automatizada con voz**: el modelo puede generar respuestas habladas naturales a partir de texto en un pipeline de IVR o chatbot telefonico, ejecutandose localmente con llama.cpp u Ollama sin coste por llamada a API.
- **Generacion de audiolibros y narracion**: con soporte de prosodia y pausas, es adecuado para convertir texto largo en audio narrado con voces personalizadas, controlando emocion y cadencia mediante el prompt.
- **Accesibilidad y lectores de pantalla**: integracion en aplicaciones de lectura de texto en voz alta para personas con discapacidad visual, con inferencia en el propio dispositivo gracias a los 1,8-2,5 GB de RAM necesarios en Q4_K_M.
- **Prototipado de asistentes de voz en local**: desarrolladores que necesitan un TTS ejecutable en portatil o GPU consumer para iterar sobre diseno de voz y prompts sin depender de servicios externos.
- **Generacion de voces para contenido multimedia**: creacion de locuciones para videos, podcasts o juegos con voces personalizadas, usando LM Studio o Open WebUI como interfaz.
- **Pipeline de agentes con salida de voz**: combinando el soporte de tool calling documentado con un orquestador, el modelo puede formar parte de agentes que deciden acciones y verbalizan resultados, aunque la salida de audio requiere un postprocesado del codec.
- **Testing de sistemas TTS en CI/CD**: validacion de calidad de sintesis en pipelines automatizados usando las distintas cuantizaciones (Q8_0 frente a Q4_K_M) para medir degradacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas objetivas como MOS (Mean Opinion Score), WER, ni comparativas numericas con otros modelos TTS.

## Requisitos de hardware

- **VRAM/RAM estimada** (segun la model card):
  - Q8_0: ~2,5 GB (archivo de 1,85 GB)
  - Q6_K: ~2,1 GB (archivo de 1,51 GB)
  - Q5_K_M: ~2,0 GB (archivo de 1,35 GB)
  - Q4_K_M: ~1,8 GB (archivo de 1,20 GB)
- **GPU recomendadas**: cualquier GPU consumer con al menos 2-3 GB de VRAM libre (GTX 1650, RTX 3050, RTX 4060, RTX 4090); tambien funciona en CPU. No se requiere A100 ni H100.
- **Cabe en GPU consumer**: si, en practicamente todas las GPU modernas, e incluso en CPU con suficiente RAM.
- **Opciones de despliegue**: llama.cpp (`llama serve`, `llama-cli`), Ollama, LM Studio, Jan, Open WebUI. El ejemplo de la model card usa `-ngl 99 -fa auto` para descargar todas las capas en GPU con flash attention automatica.
- **Latencia y throughput**: no disponible. Al ser un modelo de 1,7B en cuantizacion 4-8 bits, se espera inferencia en tiempo real en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-1.7B-CustomVoice-GGUF (este) | 1,73B (1,92B segun card) | no disponible | GGUF | Apache 2.0 | Cuantizado por ggufvault, ejecutable en llama.cpp/Ollama |
| Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice (base) | 1,73B | no disponible | safetensors | Apache 2.0 | Modelo original sin cuantizar, requiere transformers |
| Otros modelos TTS open source (p. ej. Kokoro, XTTS) | no disponible en la informacion | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- **Pipeline declarado incongruente**: el Hub declara `text-generation` como pipeline, aunque el modelo es TTS; los consumidores deben verificar la integracion real con llama.cpp y el postprocesado del codec de audio.
- **Idiomas no documentados**: no se especifica que idiomas soporta el modelo, lo que impide garantizar calidad multilingue sin pruebas previas.
- **Riesgo de alucinacion y artefactos de audio**: como todo modelo generativo TTS, puede producir prosodia incorrecta, pronunciacion erronea o artefactos en textos fuera de dominio; no hay benchmarks publicados que cuantifiquen esta tasa.
- **Sesgos**: no se documentan sesgos conocidos en la informacion disponible; el modelo puede reflejar sesgos de los datos de entrenamiento del base, no detallados.
- **Calibracion especifica**: las cuantizaciones se calibraron con un corpus concreto (`audio_speech_probes`), por lo que la degradacion puede variar en otros dominios.
- **Compatibilidad de runtime**: el soporte de la arquitectura `qwen3_tts` depende de la version de llama.cpp/Ollama; versiones antiguas pueden no cargar el modelo.
- **Licencia**: Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base Qwen por si existieran condiciones adicionales no reflejadas aqui.
- **Parametros discrepantes**: el Hub reporta 1.733.157.888 parametros mientras la model card indica 1,92B; conviene verificar en el archivo GGUF real.
- **Fecha de creacion futura**: el repositorio figura creado el 2026-12-13, dato a verificar por posible error de metadatos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3-TTS-12Hz-1.7B-CustomVoice-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Archivo Q4_K_M (recomendado): https://huggingface.co/ggufvault/Qwen3-TTS-12Hz-1.7B-CustomVoice-GGUF/resolve/main/Qwen3-TTS-12Hz-1.7B-CustomVoice-Q4_K_M.gguf
