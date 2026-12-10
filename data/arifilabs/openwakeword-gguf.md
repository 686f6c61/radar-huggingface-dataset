# ArifiLabs/openWakeWord-GGUF

## Resumen

openWakeWord-GGUF es una conversión al formato GGUF del sistema de detección de palabras de activación (wake word) openWakeWord, desarrollado originalmente por David Scripka y empaquetado por Arifi Labs. No se trata de un modelo de lenguaje generativo, sino de un pipeline completo de clasificación de audio que integra en un único archivo de 4,71 MiB la etapa de extracción de mel-espectrograma, la red de embeddings de voz de Google y cinco clasificadores de wake word (`hey_jarvis`, `alexa`, `hey_mycroft`, `hey_rhasspy` y `timer`).

El objetivo es ejecutar detección de wake word 24/7 en CPU pura, sin dependencias de ONNX, TFLite ni Python, con un consumo estimado del 3 al 5 % de un núcleo de CPU y 0 MiB de VRAM. Está diseñado para integrarse con el motor ArifiLabs/llama-voice.cpp y exponerse a Home Assistant mediante el protocolo Wyoming en el puerto 10400, lo que lo convierte en una pieza orientada a asistentes de voz locales y domótica autoalojada.

La relevancia del proyecto reside en la combinación de un footprint mínimo (4,71 MiB), licencia Apache-2.0 y una arquitectura de tres etapas (detección, puerta LLR de Cohere y denoiser DPDFNet) que, según el autor, alcanza un 92,2 % de recall en entornos ruidosos (107/116) con 0 falsos positivos de 81 sobre ruido de televisión o conversación. El modelo solo declara soporte para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de clasificacion de audio: mel-espectrograma + embedding de voz (Google) + 5 clasificadores de wake word |
| Parametros totales | 1.234.214 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio por ventanas, no aplica contexto textual) |
| Tipos de cuantizacion | F32/F16 (archivo unico) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |
| Tamano del archivo | 4,7 MiB (`openwakeword.gguf`) |
| Pipeline | audio-classification |
| VRAM | 0 MiB (inferencia en CPU) |

## Arquitectura y entrenamiento

El sistema reproduce el diseño de openWakeWord original: una primera etapa calcula el mel-espectrograma de la señal de audio, una segunda etapa obtiene embeddings de voz mediante la red de Google, y una tercera etapa aplica clasificadores ligeros específicos para cada wake word. La conversión a GGUF reempaqueta estas tres etapas en un solo archivo compatible con llama-voice.cpp, eliminando la necesidad de ONNX Runtime o TFLite.

No se detallan en la información disponible los datos de entrenamiento empleados (número de tokens o horas de audio, composición del dataset, uso de RLHF/DPO u otras técnicas). El autor menciona que el paquete se combina con una puerta de verosimilitud LLR basada en Cohere (Stage-2) y con el denoiser DPDFNet para reducir falsos positivos en entornos ruidosos, pero no se especifica si estos componentes forman parte del archivo GGUF o se aplican en el motor llama-voice.cpp.

## Capacidades

- Detección de palabras de activación en streaming continuo: `hey_jarvis`, `alexa`, `hey_mycroft`, `hey_rhasspy` y `timer`.
- Clasificación de audio en tiempo real sobre CPU, sin GPU ni aceleradores.
- Integración nativa con Home Assistant mediante Wyoming (puerto 10400).
- Ejecución 24/7 con consumo estimado de 3 a 5 % de un núcleo de CPU.
- Funcionamiento sin Python, ONNX ni TFLite (solo C++20 y ggml).
- Combinable con denoiser DPDFNet y puerta LLR de Cohere para mitigar falsos positivos en entornos ruidosos.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Asistente de voz para el hogar: el modelo detecta la wake word configurada y despierta el pipeline de ASR y LLM en Home Assistant a través de Wyoming, manteniendo el micrófono siempre activo sin consumo de GPU.
- Domótica autoalojada de bajo consumo: al ejecutarse en CPU con 0 MiB de VRAM, puede desplegarse en Raspberry Pi o mini-PC junto al resto de servicios del hogar sin competir por recursos de GPU.
- Sustitución de asistentes comerciales: permite montar un pipeline de voz local (wake word, denoise, ASR, LLM) sin enviar audio a la nube, útil en escenarios de privacidad estricta.
- Detección de comandos temporales: el clasificador `timer` permite activar rutinas de temporizador por voz en aplicaciones de cocina, laboratorio o producción.
- Integración en dispositivos empotrados: el archivo de 4,71 MiB y la ausencia de dependencias Python facilitan su inclusión en firmware C++ para altavoces inteligentes o intercomunicadores.
- Kioscos y paneles de control por voz: detección de wake word en entornos con ruido de fondo moderado, apoyándose en el denoiser DPDFNet y la puerta LLR para reducir activaciones espurias.
- Evaluación e investigación en keyword spotting: el paquete permite reproducir el pipeline openWakeWord en C++ para comparar latencia y precisión frente a implementaciones ONNX/TFLite.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| Recall en entorno ruidoso | 92,2 % (107/116) | Con Stage-2 Cohere LLR y DPDFNet Natural |
| Falsos positivos en TV/conversacion | 0/81 | Sobre el conjunto de prueba del autor |
| Consumo de CPU | 3-5 % de 1 nucleo | Inferencia 24/7 |
| VRAM | 0 MiB | Inferencia en CPU |

No se han publicado resultados comparativos con otros modelos de wake word (MMLU, HumanEval, GSM8K u otros benchmarks estándar no aplican a este tipo de modelo) en la información disponible. Las cifras anteriores proceden de la model card del autor y no han sido verificadas de forma independiente.

## Requisitos de hardware

- VRAM: 0 MiB; la inferencia es exclusivamente en CPU.
- CPU: cualquier procesador x86-64 o ARM moderno; consumo estimado de 3 a 5 % de un núcleo.
- GPU: no necesaria ni soportada para esta tarea.
- Cabe en cualquier dispositivo con al menos unos pocos MiB de RAM libre, incluidos Raspberry Pi y mini-PC.
- Despliegue: llama-voice.cpp (`llama-voice-server --wake models/openwakeword.gguf --wyoming-wake-port 10400`), con integración Wyoming para Home Assistant.
- Latencia y throughput: no disponibles de forma numérica; el autor no publica cifras de latencia por frame.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| ArifiLabs/openWakeWord-GGUF | 1.234.214 | no aplica | en | Apache-2.0 | GGUF | Conversion C++ de openWakeWord, 5 wake words, 0 VRAM |
| dscripka/openWakeWord (upstream) | no disponible | no aplica | en | Apache-2.0 | ONNX/TFLite | Implementacion original en Python, requiere runtime ONNX/TFLite |
| Porcupine (Picovoice) | no disponible | no aplica | multi | comercial | binario propietario | Wake word comercial, requiere licencia |
| Snowboy | no disponible | no aplica | multi | Apache-2.0 (archivado) | binario | Proyecto discontinuado |

La comparativa con modelos generativos no procede: openWakeWord es un clasificador de audio especializado, no un LLM. Las alternativas reales son otros motores de keyword spotting.

## Limitaciones y advertencias

- Solo soporta inglés; no se declaran capacidades multilingües.
- El recall del 92,2 % y los 0/81 falsos positivos proceden de la model card del autor y no de una evaluación independiente; deben tratarse como cifras orientativas.
- El rendimiento en entornos ruidosos depende de componentes externos (DPDFNet y puerta LLR de Cohere) que no forman parte del archivo GGUF.
- Riesgo de falsos positivos ante audio de televisión, conversaciones o palabras fonéticamente similares a las wake words configuradas.
- No es un modelo generativo: no responde a preguntas ni ejecuta comandos por sí mismo; solo activa el pipeline.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es nula.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las licencias de los componentes upstream (openWakeWord y embeddings de Google) antes de redistribuir en producto.
- La fecha de creación del repositorio (2026-12-10) y la ausencia de benchmarks independientes aconsejan validar el modelo en el hardware y el entorno acústico objetivo antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/ArifiLabs/openWakeWord-GGUF
- Motor llama-voice.cpp: https://github.com/ArifiLabs/llama-voice.cpp
- Denoiser DPDFNet-GGUF: https://huggingface.co/ArifiLabs/DPDFNet-GGUF
- Bundle integral para hogar inteligente: https://huggingface.co/ArifiLabs/llama-voice-gguf
- Modelo upstream openWakeWord: https://github.com/dscripka/openWakeWord
