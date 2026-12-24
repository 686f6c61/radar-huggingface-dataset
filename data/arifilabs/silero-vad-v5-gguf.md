# ArifiLabs/Silero-VAD-v5-GGUF

## Resumen

Silero VAD v5 (GGUF) es una conversion al formato GGUF del detector de actividad de voz (VAD) Silero VAD v5, originalmente desarrollado por el equipo de Silero (snakers4) y distribuido bajo licencia MIT. La version GGUF la publica ArifiLabs con el objetivo de ejecutarlo en C++20 puro dentro del runtime propio `llama-voice.cpp`, eliminando la dependencia de PyTorch TorchScript u ONNX Runtime que normalmente requiere este modelo.

Se trata de un modelo de deteccion de voz de tamano muy reducido (1,18 MiB segun la model card; los metadatos del Hub reportan 309.633 parametros) pensado para segmentar audio en tramos de voz y silencio. Su relevancia radica en que permite incorporar VAD en pipelines de STT/TTS con un coste de recursos minimo: el autor reporta 1.819x tiempo real en CPU, 0 MiB de VRAM y una unica dependencia binaria.

No es un modelo generativo ni un LLM: no produce texto, no tiene ventana de contexto en el sentido habitual y su salida es una probabilidad o etiqueta de voz por frame de audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de actividad de voz neuronal (red recurrente pequena; arquitectura exacta no disponible en la informacion proporcionada) |
| Parametros totales | 309.633 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (procesa audio por frames; tamano de frame no disponible en la informacion proporcionada) |
| Tipos de cuantizacion | GGUF (archivo unico de 1,18 MiB; niveles de cuantizacion disponibles no detallados) |
| Idiomas soportados | No aplica (modelo de audio independiente del idioma); la model card indica `en` como idioma en metadatos |
| Licencia | MIT (pesos); runtime y scripts de conversion de Arifi Labs bajo MITNC-1.0 |
| Formato de pesos | GGUF (`silero-vad-v5.gguf`, 1,2 MiB) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna ni el proceso de entrenamiento del modelo original. Se sabe que es la version v5 de Silero VAD, un detector neuronal de actividad de voz que trabaja sobre frames de audio y cuya inferencia se distribuia habitualmente como TorchScript o ONNX. ArifiLabs ha realizado la conversion a GGUF para su ejecucion en C++20 dentro de `llama-voice.cpp`.

Como innovacion practica, la conversion elimina las dependencias de Python, PyTorch y ONNX Runtime, y la model card menciona que el modelo se empaqueta con "Schmitt-trigger speech-preserving trim bounds", es decir, umbrales con histeresis para recortar audio preservando segmentos de voz y evitar cortes en los bordes. Se reporta verificacion sobre `llama-voice.cpp v0.7.3` con 1.813x tiempo real en CPU (1,76 ms) y 0 MiB de GPU.

## Capacidades

- Deteccion de actividad de voz (VAD) sobre flujo de audio, devolviendo segmentos de voz y silencio.
- Ejecucion en CPU pura en C++20 sin dependencias externas de runtime.
- Procesamiento de audio a velocidad muy superior al tiempo real (reportado: 1.813x-1.819x RT en CPU).
- Integracion como modulo de VAD de servidor en `llama-voice-server` junto a modelos STT.
- Recorte de audio con umbrales con histeresis (Schmitt-trigger) para preservar la voz en los bordes de segmento.
- No soporta generacion de texto, tool calling, agentes, vision ni audio-to-text.

## Casos de uso

- Segmentacion previa a STT: colocar el VAD delante de un modelo de reconocimiento de voz para no enviar silencios al transcriptor, reduciendo coste y latencia. Su coste (1,18 MiB, 0 MiB VRAM) lo hace apto para entornos donde el STT es el recurso escaso.
- Servidores de voz autoalojados: la propia model card muestra su uso con `llama-voice-server --vad models/silero-vad-v5.gguf --stt ...`, para filtrar turnos de voz entrantes en un servidor unificado sin Python.
- Asistentes de voz en tiempo real en dispositivos de borde: al ejecutarse en CPU a 1.813x RT, se puede usar para activar la captura solo cuando hay voz, ahorrando energia y ancho de banda en Raspberry Pi o mini-PC.
- Pipelines de grabacion y transcripcion por lotes: recortar automaticamente horas de audio eliminando silencios antes de la transcripcion, reduciendo el volumen de datos procesado por el STT.
- Deteccion de turnos en sistemas de telefonia o VoIP: con los umbrales con histeresis del paquete se pueden definir cortes de turno sin partir palabras en los limites del segmento.
- Preprocesado para dataset de habla: separar intervalos con voz de intervalos sin voz para construir datasets de entrenamiento o evaluacion de modelos de audio.
- Filtrado en pipelines de moderacion de audio: descartar clips sin voz antes de aplicar modelos mas costosos de verificacion.

## Benchmarks y rendimiento

| Metrica | Valor reportado |
|---|---|
| Velocidad en CPU (llama-voice.cpp v0.7.3) | 1.813x tiempo real (1,76 ms) |
| Velocidad en CPU (anuncio general) | 1.819x tiempo real |
| VRAM en GPU | 0 MiB |
| Tamano en disco | 1,18 MiB (1,2 MiB) |
| Checksum SHA-256 | `10842fbc79d1cb60829845ba6e556fc120e0478b631011f7f71bbba6555421ab` |

No se han publicado en la informacion disponible resultados de benchmarks de precision (AUC, F1, tasa de falsos positivos) frente a otros VAD.

## Requisitos de hardware

- VRAM estimada: 0 MiB (ejecucion en CPU).
- GPU recomendadas: no aplica; el modelo no depende de GPU.
- Consumo de disco: 1,18 MiB para el unico archivo GGUF.
- Despliegue: `llama-voice.cpp` (`llama-voice-cli` y `llama-voice-server`) en C++20; la model card no menciona soporte en llama.cpp, Ollama, vLLM ni TGI.
- Latencia/throughput reportados: 1,76 ms por ~1 s de audio (1.813x RT) en CPU segun el autor, con hardware no especificado.
- Cabe en cualquier CPU moderna; el cuello de botella sera el audio de entrada, no el modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Formato/runtime | Licencia | Notas |
|---|---|---|---|---|
| Silero VAD v5 (GGUF, ArifiLabs) | 309.633 | GGUF en C++20 (`llama-voice.cpp`) | MIT | 1,18 MiB, 0 MiB VRAM, 1.813x RT CPU |
| Silero VAD v5 (original, snakers4) | No disponible | TorchScript / ONNX Runtime | MIT | Requiere Python y runtime de PyTorch/ONNX |
| SAVA-GGUF (ArifiLabs) | No disponible | GGUF en C++20 | No disponible en la informacion | Mencionado como socio para inmunidad a ruido fuerte y cierre de turno prosodico de 224 ms |

No se han encontrado en la informacion proporcionada otros VAD en formato GGUF comparables con metricas detalladas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde instrucciones; cualquier uso como LLM es incorrecto.
- No ofrece metricas de precision, AUC ni tasa de falsos positivos en la model card; conviene validar en el dominio concreto antes de producion.
- La model card cubre solo un unico archivo GGUF; no se detallan variantes de cuantizacion ni configuracion de frame.
- El runtime asociado (`llama-voice.cpp`) se publica bajo MITNC-1.0, distinta de la licencia MIT de los pesos; verificar terminos si se usa comercialmente el runtime.
- Silero VAD tiende a confundirse con ruido continuo de fondo (ventilador, agua) segun la propia model card, que recomienda combinarlo con `SAVA-GGUF` en esos entornos.
- No se especifica el hardware exacto de las mediciones de 1.813x RT; los numeros dependen del CPU y del formato de audio.
- La compatibilidad se ha verificado unicamente en `llama-voice.cpp v0.7.3`; no hay garantia declarada con otros runtimes.
- Licencia MIT permite uso comercial, pero la atribucion a los modelos y autores originales debe mantenerse.

## Enlaces

- Hugging Face: https://huggingface.co/ArifiLabs/Silero-VAD-v5-GGUF
- Original upstream: https://github.com/snakers4/silero-vad
- Runtime llama-voice.cpp (release v0.7.3): https://github.com/ArifiLabs/llama-voice.cpp/releases/tag/v0.7.3
- Comparador de audio en vivo: https://arifilabs.com/llama-voice-cpp/benchmarks.html
- Space de demostracion: https://huggingface.co/spaces/ArifiLabs/llama-voice-showcase
- Coleccion de 26 GGUF de voz: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Hub de producto: https://arifilabs.com/llama-voice-cpp/
