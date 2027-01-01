# FluorByte/glados-ru-qwen3-tts-0.6b

## Resumen

GLaDOS RU es un modelo de texto a voz (TTS) en ruso, adaptado a la voz del personaje GLaDOS de la localización oficial rusa de Portal 2, sobre la base de Qwen3-TTS-12Hz-0.6B. Lo publica FluorByte en Hugging Face y se distribuye bajo licencia Apache 2.0. El modelo resuelve la síntesis de voz con clonación de referencia para ruso, con soporte secundario de inglés, sobre una arquitectura de tipo talker con cuantización discreta de 12 Hz.

Técnicamente es un fine-tune con LoRA (r=32, α=64) integrado en los pesos base, manteniendo congelados el modelo base y el codificador de hablante. El repositorio pesa unos 2,5 GB e incluye el checkpoint en bf16, un tokenizador de voz a 12 Hz y un fichero de audio de referencia obligatorio para la clonación de voz.

La relevancia actual reside en que ofrece un TTS ruso con identidad vocal muy concreta (GLaDOS) en un tamaño compacto, desplazable en GPU de consumo con alrededor de 3,5 GB de VRAM, e integrable en pipelines mediante la API de Python de Qwen3-TTS y un runner CLI incluido.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Talker de Qwen3-TTS (12 Hz) con LoRA integrado sobre el modelo base; incluye `speech_tokenizer` a 12 Hz y codificador de hablante congelado |
| Parametros totales | no disponible (el nombre del modelo indica 0.6B, sin verificar en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos en bf16) |
| Idiomas soportados | ruso (principal), inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, bf16) + tokenizador de voz en subcarpeta `speech_tokenizer/` |

## Arquitectura y entrenamiento

El modelo parte de `Qwen3-TTS-12Hz-0.6B-Base`, un TTS de Qwen3 que genera tokens de habla a 12 Hz y opera en modo Base/ICL, es decir, con clonación de voz mediante un prompt de referencia (audio más su transcripción). Sobre esa base se aplicó un LoRA con rango 32 y α=64, tasa de aprendizaje 1e-4, durante 2 épocas sobre 1379 réplicas en ruso extraídas de Portal 2. El modelo base y el `speaker_encoder` permanecieron congelados durante el entrenamiento, y los pesos LoRA se fusionaron posteriormente en `model.safetensors`.

No se documentan el número de tokens de habla utilizados ni detalles del dataset más allá de las 1379 réplicas. Tampoco se indica si hubo etapas de alineación preferente (RLHF/DPO) adicionales; el entrenamiento descrito es exclusivamente supervisado con LoRA. El modelo mantiene el formato ICL y requiere en inferencia el fichero `refs/ref_multi_4lines_22s.wav` junto con su texto, que ya se incluyen en el repositorio.

## Capacidades

- Síntesis de voz en ruso a partir de texto, con inglés como idioma secundario.
- Clonación de voz por referencia (ICL): usa un audio de referencia y su transcripción para reproducir la identidad vocal de GLaDOS.
- Generación en modo no streaming (`non_streaming_mode=True`) devolviendo arrays de audio y frecuencia de muestreo.
- Interfaz por línea de comandos mediante `run_local.py`, con modo de frase única e interactivo.
- Integración programática mediante la API `Qwen3TTSModel` de la librería `qwen-tts` (`create_voice_clone_prompt`, `generate_voice_clone`).
- No se documentan capacidades de tool calling, razonamiento multi-paso ni visión; es un modelo exclusivamente de TTS.

## Casos de uso

- Doblaje de personajes en escenas concretas: con el audio de referencia del repositorio se generan líneas en ruso manteniendo la voz de GLaDOS, útil para prototipos de localización de contenido audiovisual.
- Assistentes de voz personalizados en ruso: el modelo permite dotar a un bot de una voz identificable y consistente, con salida WAV generada por lotes en modo interactivo.
- Prototipado de voces de personaje para videojuegos o mods: al ser un LoRA sobre una base de 0.6B y Apache 2.0, se puede ajustar o reentrenar la voz para nuevos personajes reutilizando el mismo pipeline.
- Generación de avisos y locuciones en ruso: el runner CLI permite producir ficheros WAV por línea de texto, integrándose en scripts de automatización.
- Pruebas de calidad de clonación de voz: el repositorio incluye una referencia fija y métricas publicadas (WER ≈ 0.12, similitud ECAPA ≈ 0.77) que permiten comparar resultados frente a otras configuraciones.
- Experimentación académica en TTS ligero: para estudiar el impacto de LoRA en modelos TTS de 12 Hz o comparar estrategias de clonación en ruso sobre hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card sí proporciona métricas propias de evaluación de calidad de voz:

| Metrica | Valor |
|---|---|
| WER | ≈ 0.12 |
| Similitud de voz (coseno ECAPA con centroide) | ≈ 0.77 |
| Similitud de voz en réplicas vivas del dataset | 0.81–0.83 |
| RTF en GTX 1650 | ≈ 8–9 |

## Requisitos de hardware

- VRAM estimada: pico de unos 3,5 GB en bf16; el autor recomienda dejar al menos unos 0,9 GB libres tras la carga del modelo.
- GPU recomendadas: cualquier GPU NVIDIA con soporte de bf16 y atención SDPA; el autor lo ha probado en una GTX 1650 (Turing). En GPUs con Tensor Cores la generación será más rápida que el RTF ≈ 8–9 citado para Turing.
- Cabe en GPU de consumo: sí, en bf16 con alrededor de 3,6–4 GB libres; en Turing (GTX 1650) es obligatorio usar bf16 y SDPA, ya que fp16 produce desbordamiento y NaNs.
- Opciones de despliegue: script `run_local.py` incluido en el repositorio y la librería `qwen-tts` (API `Qwen3TTSModel`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en GTX 1650 el RTF es de aproximadamente 8–9, sin tiempo real por hardware; no se dan cifras para otras GPU.

## Comparativa con modelos similares

No se han identificado modelos comparables con información detallada en la documentación disponible. La única referencia directa es el modelo base sobre el que se construye este fine-tune:

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLaDOS RU (este modelo) | ~0.6B (según nombre, sin verificar) | no disponible | ru, en | Apache 2.0 | Hugging Face, repo 2,5 GB |
| Qwen3-TTS-12Hz-0.6B-Base | ~0.6B (según nombre, sin verificar) | no disponible | no disponible en esta ficha | no disponible en esta ficha | Base upstream de este fine-tune |

## Limitaciones y advertencias

- El modelo depende del fichero de referencia `refs/ref_multi_4lines_22s.wav`; sin él, la voz generada cambia.
- No admite marcas de acento ni símbolos especiales: la model card indica que los símbolos de acentuación no se interpretan y degradan las palabras.
- Se documentan errores puntuales en la sílaba tónica.
- La precisión de transcripción es limitada (WER ≈ 0.12) y la similitud de voz (≈ 0.77) es inferior a la de las réplicas originales (0.81–0.83).
- Rendimiento lejos de tiempo real en GPU modesta (RTF ≈ 8–9 en GTX 1650).
- En GPUs Turing es necesario bf16 + SDPA; fp16 provoca NaNs.
- El uso con memoria GPU parcialmente ocupada puede causar OOM por el pico de ~3,5 GB.
- Uso comercial: la licencia Apache 2.0 lo permite, pero la voz clonada corresponde a un personaje de videojuego y el aviso sobre derechos de la propiedad intelectual del personaje recae en el usuario.
- La tarjeta no documenta contextos máximos de texto ni límites de longitud de entrada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/FluorByte/glados-ru-qwen3-tts-0.6b
- Documentación e instalación de la librería `qwen-tts` (referida en la model card): no se proporciona enlace en la información disponible.
- Modelo base `Qwen3-TTS-12Hz-0.6B-Base`: no se proporciona enlace en la información disponible.
- Paper, blog o demo: no se proporcionan enlaces en la información disponible.
