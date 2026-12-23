# ArifiLabs/SAVA-GGUF

## Resumen

SAVA-GGUF es la conversión a formato GGUF de SAVA (Speech Activity and Voice Activity), un modelo de detección de actividad de voz y predicción de fin de turno (end-of-turn) desarrollado originalmente por Inworld AI. Lo publica ArifiLabs, que aporta el conversor desde PyTorch y un runtime en C++20 (llama-voice.cpp) para ejecutar el modelo en streaming sin dependencias de Python ni GPU. El modelo tiene 25,5 millones de parámetros y procesa audio en ventanas de 40 ms, prediciendo tanto la actividad de habla como cuatro horizontes de fin de turno (0, 200, 400 y 800 ms).

La relevancia del modelo está en su tamaño y su objetivo: sustituir detectores de VAD genéricos en pipelines de voz conversacional (asistentes, agentes telefónicos, smart home) con un modelo que además proporciona información prosódica sobre cuándo el usuario ha terminado de hablar, permitiendo reducir la latencia percibida en aplicaciones de voz en tiempo real. La versión GGUF Q8_0 ocupa 26,4 MiB y según el autor alcanza 29,3 veces tiempo real en un solo núcleo de CPU con AVX-512, lo que lo hace adecuado para dispositivos de borde.

Arquitectura Mamba-2 combinada con atención de ventana deslizante (XSA RoPE GQA), lo que le permite mantener estado en streaming de forma eficiente frente a transformers puros. Licencia Apache-2.0 para los pesos; el runtime de ArifiLabs usa MITNC-1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba-2 + sliding-window XSA RoPE GQA (híbrida SSM/atención) |
| Parametros totales | 25.521.558 (25,5 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesamiento en streaming por ventanas de 40 ms) |
| Tipos de cuantizacion | F16 (48,8 MiB) y Q8_0 (26,4 MiB) |
| Idiomas soportados | no disponible (modelo de audio, independiente de idioma) |
| Licencia | Apache-2.0 (pesos); runtime MITNC-1.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

SAVA combina bloques Mamba-2 (State Space Model) con atención de ventana deslizante con RoPE y GQA en el estilo XSA. Esta arquitectura híbrida es la que permite que el modelo mantenga un estado recurrente compacto entre ventanas, algo crítico para procesar audio en streaming sin repetir el contexto completo en cada paso. El modelo emite una predicción cada 40 ms: actividad de habla (VAD binario o probado) y cuatro probabilidades de fin de turno a distintos horizontes temporales (0 ms, 200 ms, 400 ms y 800 ms).

Los datos de entrenamiento (composición del dataset, número de horas de audio, si hubo etapas de ajuste fino o datos sintéticos) no están disponibles en la información proporcionada. Tampoco se indica si el modelo utiliza datos multilingües o si está entrenado exclusivamente con inglés. La conversión a GGUF realizada por ArifiLabs es bit-exacta en F16 respecto al modelo original (correlación 1.0) y prácticamente sin pérdida en Q8_0 (correlación 0,99998), lo que confirma que el proceso de cuantización no degrada la señal.

## Capacidades

- Detección de actividad de voz (VAD) en streaming a 25 frames por segundo (una decisión cada 40 ms).
- Estimación de cuatro horizontes de fin de turno (0, 200, 400 y 800 ms), permitiendo control de "eager drafting" en asistentes de voz.
- Ejecución en CPU con muy baja memoria (0 MiB de VRAM) y sin dependencias de Python en el runtime de llama-voice.cpp.
- Funcionamiento en entornos ruidosos: el autor lo recomienda explícitamente para smart home con ventiladores, agua corriente y zumbido de fondo.
- Integración con Wyoming (protocolo de servidores de voz) y con el servidor de llama-voice.cpp para pipelines de VAD + STT.
- No incluye capacidades de generación de texto, razonamiento, tool calling, visión ni agentes.

## Casos de uso

- Asistentes de voz en smart home con ruido ambiental: SAVA filtra actividad de voz real frente a zumbidos, ventiladores y agua, y además decide cuándo el usuario ha terminado de hablar para no interrumpir pausas naturales.
- Reducción de latencia en agentes telefónicos: las predicciones de fin de turno a 0/200/400/800 ms permiten al orquestador empezar a generar respuesta antes de que el usuario termine (eager drafting), reduciendo la latencia percibida sin cortar a mitad de frase.
- Servidores de voz embebidos (edge) en Raspberry Pi, mini-PCs o dispositivos IoT: con 26,4 MiB de peso y 1,35 ms por frame en un solo núcleo, cabe en dispositivos sin GPU y sin inferencia en cloud.
- Pipeline completo de transcripción en local: combinado con un STT GGUF (el README muestra ejemplo con cohere-transcribe-2.0-nano-q5_0), SAVA actúa como puerta de entrada que segmenta el audio antes de enviarlo al reconocedor.
- Barge-in controlado en llamadas con IA: la detección precisa de fin de turno permite aliviar la gestión de "interrupciones" del usuario sin falsos positivos por pausas naturales.
- Prototipado y evaluación de VAD en entornos sin GPU: el runtime zero-PyTorch de ArifiLabs permite comparar SAVA frente a Silero VAD y otros 25 modelos en la misma máquina con la herramienta pública de benchmarks, útil para elegir el VAD adecuado antes de llevarlo a producción.
- Sistemas de grabación y transcripción en batch: chunking de grabaciones largas (reuniones, entrevistas) usando los 4 horizontes de EOT para segmentar por turno de hablante en lugar de por silencio rígido.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Latencia por frame (Q8_0, 1 core AVX-512) | 1,35 ms (29,3x tiempo real) |
| Latencia por frame (F16, 1 core AVX-512) | 1,72 ms |
| VRAM GPU requerida | 0 MiB |
| Correlación Q8_0 vs F16 | 0,99998 |
| Correlación F16 vs PyTorch original | 1,000000 (max_err 0,00000) |
| Mejora frente a PyTorch 4 hilos | 11,4x según el autor |
| Tamaño de fichero Q8_0 / F16 | 26,4 MiB / 48,8 MiB |
| Latencia de cierre de turno en vivo | 224 ms (eager close sin cortar pausas) |

No se han publicado resultados de benchmarks académicos (F1 de VAD, métricas de EOT sobre corpus estándar) en la información disponible. El autor referencia una comparativa pública con 25 modelos en arifilabs.com, pero no se incluyen en la model card los números concretos.

## Requisitos de hardware

- VRAM: 0 MiB en GPU; el runtime llama-voice.cpp ejecuta en CPU.
- RAM: inferior a 100 MiB para el fichero GGUF (26,4 MiB Q8_0 o 48,8 MiB F16) más el estado del runtime.
- CPU: funciona en cualquier x86-64; el rendimiento de 1,35 ms/frame se ha verificado en una CPU con AVX-512 en un solo núcleo. Con AVX2 el coste será mayor pero sigue siendo viable.
- Cabe en GPU consumer y no consumer: el modelo no usa GPU.
- Despliegue: llama-voice-cli / llama-voice-server (runtime propio en C++20 de ArifiLabs). No hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI, ya que el modelo es de audio streaming y depende del runtime específico de llama-voice.cpp.
- Throughput estimado: 25 frames/s de audio en tiempo real, con margen de ~29x en un solo núcleo, dejando capacidad para ejecutar simultáneamente otros modelos (STT/TTS) en el mismo equipo.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto/procesado | Licencia | Estado |
|---|---|---|---|---|---|
| SAVA-GGUF | Mamba-2 + XSA, VAD + EOT | 25,5 M (26,4 MiB Q8_0) | Streaming, 40 ms/frame, 4 horizontes EOT | Apache-2.0 (pesos) | Disponible (GGUF) |
| Silero-VAD v5 (GGUF de ArifiLabs) | VAD binario (LSTM/CNN) | ~1,2 MiB | Streaming, sin EOT prosódico | MIT (versión original) | Disponible |
| Srota-Turn (GGUF de ArifiLabs) | Turn-taking estéreo (usuario + IA) | no disponible | Full-duplex con barge-in en dos canales | no disponible | Disponible |

Frente a Silero-VAD, SAVA es ~22 veces más grande pero añade predicción de fin de turno multisuperficie, lo que justifica el mayor coste en aplicaciones conversacionales. Frente a Srota-Turn, SAVA se enfoca en VAD + EOT mono-canal (micrófono), mientras Srota-Turn ataca barge-in en canal de usuario + canal del modelo.

## Limitaciones y advertencias

- No hay datos sobre sesgos ni sobre comportamiento con distintos acentos o idiomas; el autor no documenta la composición lingüística del entrenamiento.
- Riesgo de falsos positivos en VAD con música, televisión de fondo o ruido no estacionario (no documentado en la modelo card).
- Las métricas publicadas son de rendimiento (latencia, correlación con PyTorch) y no de precisión sobre corpus estándar de VAD/EOT; faltan F1, AUC o errores absolutos medios para evaluar calidad en producción.
- El runtime recomendado (llama-voice.cpp) está licenciado bajo MITNC-1.0 (no comercial), aunque los pesos son Apache-2.0. Para uso comercial hay que revisar detenidamente los términos del runtime o portar los GGUF a otro ejecutor compatible.
- El fichero GGUF no es estándar de llama.cpp; se necesita el runtime específico de ArifiLabs para la integración completa con Wyoming y llama-voice-server.
- Dependencia de AVX-512 para alcanzar el rendimiento máximo publicado; en otros procesadores (ARM, AVX2, Apple Silicon) las cifras serán distintas y no están documentadas.
- No reemplaza a un STT: out del modelo son probabilidades de actividad y fin de turno, no transcripción ni comprensión del contenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ArifiLabs/SAVA-GGUF
- Modelo base original: https://huggingface.co/inworld/sava
- Repositorio upstream Inworld: https://github.com/inworld-ai/sava
- Runtime llama-voice.cpp (v0.7.3): https://github.com/ArifiLabs/llama-voice.cpp/releases/tag/v0.7.3
- Comparador público de audio: https://arifilabs.com/llama-voice-cpp/benchmarks.html
- Space interactivo en HF: https://huggingface.co/spaces/ArifiLabs/llama-voice-showcase
- Colección de GGUFs de voz de ArifiLabs: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Product hub del proyecto: https://arifilabs.com/llama-voice-cpp/
