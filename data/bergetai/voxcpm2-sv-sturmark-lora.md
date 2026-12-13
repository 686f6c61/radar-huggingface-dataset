# bergetai/voxcpm2-sv-sturmark-lora

## Resumen

voxcpm2-sv-sturmark-lora es un adaptador LoRA para el modelo de síntesis de voz openbmb/VoxCPM2, desarrollado por Berget AI. Su objetivo es corregir la pronunciación y la prosodia del sueco en un modelo base entrenado mayoritariamente con otros idiomas. El adaptador se ha ajustado sobre un audiolibro narrado profesionalmente en sueco (unas 7,5 horas, 5.139 pares de audio y transcripción, un único hablante), de modo que reproduce la R alveolar, la prosodia sueca y el acento en palabras compuestas que el modelo base no genera de forma natural.

El modelo base VoxCPM2 es un sistema TTS de 2.000 millones de parámetros con una arquitectura de difusión autorregresiva sin tokenizador (tokenizer-free diffusion AR), que combina un modelo de lenguaje y un bloque DiT (diffusion transformer) sobre un codificador AudioVAE. Este adaptador activa LoRA tanto en el LM como en el DiT, con rango 16 y alpha 32, y se distribuye bajo licencia Apache 2.0.

Es relevante porque cubre un hueco concreto: según la evaluación del autor, alternativas como Zonos 3 Mini, KugelAudio, Qwen3-TTS y Piper no producían habla sueca natural. El adaptador está pensado para un único timbre (el del narrador del audiolibro) y no convierte el modelo base en multilingüe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre VoxCPM2 (difusión autorregresiva sin tokenizador; LM + DiT + AudioVAE) |
| Parametros totales | No disponible para el adaptador; modelo base de 2B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (max_len por defecto de 4096 en generación) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Sueco (sv) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (repositorio con lora_config.json y pesos del adaptador) |

## Arquitectura y entrenamiento

El adaptador se monta sobre openbmb/VoxCPM2, un TTS de 2B parámetros con arquitectura de difusión autorregresiva sin tokenizador. El ajuste LoRA usa rango 16 y alpha 32, con adaptadores habilitados en el modelo de lenguaje (enable_lm) y en el bloque DiT (enable_dit). El entrenamiento se hizo en fp32 con learning rate 1e-4, batch 1 con acumulación de gradiente 4, durante 4.000 pasos (aproximadamente 3,3 épocas), sobre una única GPU AMD MI300X con ROCm 7.2.

Los datos proceden de un audiolibro en sueco narrado profesionalmente: 5.139 segmentos de 2 a 15 segundos (4.883 de entrenamiento y 256 de validación), con audio original a 24 kHz remuestreado a 16 kHz, la tasa del codificador AudioVAE. Las transcripciones se obtuvieron por alineamiento forzado con KBLab/kb-whisper-large. El narrador cedió su voz para entrenamiento sin compensación económica, con acuerdo firmado con Berget AI en noviembre de 2026.

## Capacidades

- Síntesis de voz (text-to-speech) en sueco con prosodia natural y R alveolar correcta.
- Clonación de voz implícita: el adaptador reproduce el timbre del narrador del audiolibro.
- Pronunciación adecuada de palabras compuestas suecas y del acento léxico.
- Generación controlable mediante cfg_value (por defecto 2.0) y inference_timesteps (por defecto 10).
- Ejecución en CUDA, CPU y MPS (Apple Silicon) a través de la librería voxcpm.
- No soporta tool calling, agentes, visión ni audio de entrada; es exclusivamente TTS.
- No añade capacidades multilingües al modelo base.

## Casos de uso

- Audiolibros en sueco: el adaptador se entrenó con narración profesional de audiolibros, por lo que es adecuado para convertir texto largo en narración con pausas naturales, sintetizando frase a frase o elevando max_len.
- Accesibilidad y lectura de pantalla: integración en lectores de texto a voz para contenidos en sueco con una voz estable y consistente.
- Locución para contenido editorial: generación de voces en off para vídeos, pódcast o material formativo en sueco con un timbre concreto y controlado.
- Prototipado de asistentes de voz en sueco: uso del adaptador como motor TTS en pipelines de conversación, con la salvedad de que solo cubre la fase de síntesis.
- Investigación en TTS de bajos recursos: base reproducible para estudiar el ajuste LoRA de modelos de difusión AR sobre un único hablante e idioma.
- Evaluación comparativa de TTS sueco: referencia para comparar prosodia y naturalidad frente a Zonos 3 Mini, KugelAudio, Qwen3-TTS o Piper en el mismo conjunto de frases.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una evaluación cualitativa frente a Zonos 3 Mini, KugelAudio, Qwen3-TTS y Piper, en la que ninguna de las alternativas produjo habla sueca natural, pero no se aportan métricas numéricas (MOS, WER, similitud de hablante).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el modelo base es de 2B parámetros y el adaptador LoRA añade una sobrecarga mínima.
- GPU recomendadas: el entrenamiento se realizó en 1× AMD MI300X con ROCm 7.2; para inferencia se documentan CUDA, CPU y MPS.
- GPU de consumo: no se especifica compatibilidad concreta con RTX 4090 u otras; el tamaño del modelo base (2B) sugiere que puede caber en GPUs de consumo con memoria suficiente, pero no hay datos confirmados.
- Despliegue: librería voxcpm (pip install voxcpm soundfile), Python 3.12 y torch ≥ 2.5. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Notas para AMD: instalar torch y torchaudio como pareja emparejada desde el índice ROCm 7.2; el mixed bf16/fp32 falla en el forward pass, por lo que hay que forzar fp32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| voxcpm2-sv-sturmark-lora | Adaptador LoRA sobre base de 2B | No disponible | Sueco | Apache 2.0 | Hugging Face |
| Zonos 3 Mini | No disponible | No disponible | No disponible | No disponible | No disponible |
| KugelAudio | No disponible | No disponible | No disponible | No disponible | No disponible |
| Qwen3-TTS | No disponible | No disponible | No disponible | No disponible | No disponible |
| Piper | No disponible | No disponible | No disponible | No disponible | No disponible |

La model card cita estas alternativas en su evaluación cualitativa en sueco, pero no aporta parámetros, contexto, licencia ni resultados numéricos que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Los números deben escribirse con letras en el texto de entrada ("fyrtiotre" en lugar de "43").
- Los saltos de línea a nivel de frase en el texto producen pausas naturales; un formato distinto puede degradar la prosodia.
- Para textos largos hay que elevar max_len (por defecto 4096) o sintetizar frase a frase.
- El adaptador reproduce el timbre del narrador y la prosodia sueca, pero no hace multilingüe al modelo base.
- Riesgo de suplantación: no debe usarse para generar voz que se haga pasar por el narrador original.
- Solo cubre un hablante y un idioma; no es adecuado para voces múltiples ni para otros idiomas.
- No se han publicado métricas objetivas de calidad ni evaluaciones de sesgos; el riesgo de alucinación acústica o artefactos en textos fuera de dominio no está cuantificado.
- En AMD, el entrenamiento y el servicio requieren fp32 forzado y versiones emparejadas de torch y torchaudio; el mixed precision falla.
- La licencia Apache 2.0 permite uso comercial, pero las restricciones de uso de la voz del narrador deben respetarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bergetai/voxcpm2-sv-sturmark-lora
- Modelo base: https://huggingface.co/openbmb/VoxCPM2
- Blog de Berget AI con la evaluación completa: no disponible (la model card lo menciona sin enlace)
- Repositorio de la librería voxcpm: no disponible
- Modelo de transcripción KBLab/kb-whisper-large: https://huggingface.co/KBLab/kb-whisper-large
