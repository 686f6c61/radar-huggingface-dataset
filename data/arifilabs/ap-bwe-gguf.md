# ArifiLabs/AP-BWE-GGUF

## Resumen

AP-BWE-GGUF es una conversión a formato GGUF del modelo AP-BWE (amplitude-phase bandwidth extension), un extensor de ancho de banda de audio desarrollado originalmente por Ye-Xin Lu et al. (repositorio yxlu-0102/AP-BWE, licencia MIT) y empaquetado por ArifiLabs para su uso con el runtime nativo en C++20 llama-voice.cpp. El modelo restaura voz de banda estrecha muestreada a 8, 16 o 24 kHz hasta 48 kHz completos, sin el ruido característico de los enfoques basados en difusión.

ArifiLabs publica tres checkpoints emparejados por tasa de muestreo (8k→48k, 16k→48k y 24k→48k), cada uno en cuantización Q8_0 (33,8 MiB) y F16 sin pérdida (57,0 MiB), lo que permite ejecutar la extensión de banda en CPU o GPU Vulkan con el runtime llama-voice.cpp v0.7.3. El modelo está pensado para pipelines de TTS, telefonía, VoIP, radio y grabaciones de micrófono donde la fuente es de baja tasa y se quiere entregar audio a 48 kHz con fidelidad determinista.

El repositorio ocupa 0,3 GB, acumula 549 descargas y se actualizó el 31 de diciembre de 2026. El autor ha marcado los ficheros Q8_0 como legacy: el próximo motor Sada (Vulkan, clean-room) usará por defecto los pesos F16/F32 sin pérdida para modelos de menos de 300 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt v2 dual-path (amplitud + fase) para extensión de ancho de banda (AP-BWE) |
| Parametros totales | no disponible (el autor no publica el recuento; el repo indica que el alcance del recuento no está verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio-to-audio, no de texto) |
| Tipos de cuantizacion | Q8_0 (~33,8 MiB) y F16 sin pérdida (~57,0 MiB) por checkpoint |
| Idiomas soportados | no disponible (modelo de procesado de señal de voz, independiente del idioma) |
| Licencia | MIT (pesos); runtime y scripts de conversión de Arifi Labs: MITNC-1.0 |
| Formato de pesos | GGUF |
| Entrada / salida | 8/16/24 kHz → 48 kHz, mono o estéreo con canales independientes |
| Checkpoints | ap-bwe-8k-48k, ap-bwe-16k-48k, ap-bwe-24k-48k (en F16 y Q8_0) |
| Runtime | llama-voice.cpp v0.7.3 (C++20, ggml-Vulkan) |

## Arquitectura y entrenamiento

AP-BWE es un extensor de ancho de banda de doble rama basado en bloques ConvNeXt v2: una rama modela la envolvente de amplitud y la otra la fase, de modo que la reconstrucción de las frecuencias altas (hasta 48 kHz) preserva coherencia de fase y evita el siseo típico de los modelos generativos por difusión. El modelo se entrenó por separado para tres factores de extensión (2x, 3x y 6x, correspondientes a 24→48, 16→48 y 8→48 kHz), lo que exige emparejar el checkpoint con la tasa de origen; usar el checkpoint de 16k sobre audio de 24k produce artefactos de dureza en la banda de 8 a 12 kHz según la model card.

No se han publicado en la información disponible detalles sobre volumen de datos de entrenamiento, composición del dataset ni si se aplicó RLHF o DPO (no aplica en un modelo de audio). La model card destaca que la conversión a GGUF mantiene una correlación de 0,9998 con el modelo original y que la inferencia es determinista, sin muestreo estocástico ni alucinación de contenido.

## Capacidades

- Extensión de ancho de banda de voz de 8, 16 o 24 kHz a 48 kHz con reconstrucción conjunta de amplitud y fase.
- Procesado de audio mono o estéreo con canales independientes (útil para pistas de doble canal o llamadas).
- Salida determinista y sin siseo generativo, apta para postprocesado de TTS y STT.
- Ejecución en C++20 puro mediante llama-voice.cpp sobre ggml-Vulkan, sin dependencias de Python.
- Compatible con las salidas de motores TTS de 24 kHz (Kokoro, OmniVoice, Qwen3-TTS, Breeze-TTS-2, Reverb-TTS) y de micrófonos/telefonía de 8 y 16 kHz.
- Verificación de integridad mediante SHA-256 publicado en SHA256SUMS.txt para los seis ficheros.
- No soporta tool calling, razonamiento multietapa, visión ni generación de texto: es estrictamente un modelo audio-to-audio.

## Casos de uso

- Postprocesado de TTS: tomar la salida de 24 kHz de motores como Kokoro o Qwen3-TTS y extenderla a 48 kHz con ap-bwe-24k-48k antes de publicarla como locución o audiolibro, manteniendo la coherencia de fase.
- Telefonía y VoIP: subir grabaciones de centralita o radio a 8 kHz con ap-bwe-8k-48k para transcripción y archivo, mejorando la inteligibilidad percibida sin introducir siseo.
- Pipelines de STT: normalizar audio de micrófono de 16 kHz a 48 kHz con ap-bwe-16k-48k antes de pasarlo a un sistema de reconocimiento o de un modelo de audio multimodal.
- Atención al cliente con grabaciones: procesar llamadas de call center de 8 kHz para análisis de calidad, diarización y transcripción con audio de mayor ancho de banda.
- Producción de vídeo o podcast: mejorar pistas de voz grabadas con micrófonos baratos o de conferencia antes de la mezcla final, en un paso determinista y reproducible.
- Integración en aplicaciones de escritorio o embebidas: el runtime en C++20 con Vulkan y ficheros de 33,8 MiB permiten añadir extensión de banda a un reproductor o editor sin arrastrar un stack Python.
- Archivado y restauración de material histórico: tratar grabaciones de radio o cintas digitalizadas a 8 kHz para su conservación en 48 kHz con checksums verificables.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| Velocidad en GPU | 30,35x tiempo real | llama-voice.cpp v0.7.3, ggml-Vulkan |
| Velocidad en CPU | 10,50x tiempo real | llama-voice.cpp v0.7.3 |
| Rango declarado | 26x a 34x tiempo real | según checkpoint y hardware |
| Correlación con el original | 0,9998 | frente al modelo PyTorch de referencia |
| Uso de memoria GPU en CPU | 0 MiB | fichero Q8_0 de 33,8 MiB |

No se han publicado resultados de benchmarks objetivos tipo PESQ/STOI en la información disponible; el autor enlaza a un comparador de audio en vivo con 25 modelos en arifilabs.com.

## Requisitos de hardware

- VRAM en inferencia: despreciable; los checkpoints Q8_0 ocupan 33,8 MiB y los F16 57,0 MiB, por lo que caben en cualquier GPU consumer, iGPU o incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona con Vulkan en cualquier GPU moderna (integrada o dedicada) y en CPU pura.
- Cabe en GPU consumer: sí, en todas, incluido hardware integrado; en CPU no requiere VRAM.
- Despliegue: llama-voice.cpp v0.7.3 (CLI llama-voice-cli con descarga integrada y opción --ap-bwe), con backend ggml-Vulkan; no se mencionan integraciones con vLLM, llama.cpp estándar, Ollama o TGI.
- Latencia y throughput: 30,35x tiempo real en GPU y 10,50x en CPU según la model card; no se especifica el hardware exacto de medida.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Salida | Licencia | Runtime |
|---|---|---|---|---|---|
| AP-BWE-GGUF | Extensión de ancho de banda ConvNeXt v2 dual-path | 33,8-57,0 MiB | 48 kHz | MIT (pesos) | llama-voice.cpp, ggml-Vulkan |
| Overtone-GGUF | Generativo con carácter de estudio | no disponible | no disponible | no disponible | llama-voice.cpp |
| AP-BWE original (yxlu-0102) | Extensión de ancho de banda ConvNeXt v2 dual-path | pesos PyTorch | 48 kHz | MIT | PyTorch |
| Sada (próximo motor de Arifi Labs) | Motor Vulkan clean-room, pesos F16/F32 | <300 MB | 48 kHz | no disponible | Sada |

La model card sugiere AP-BWE-GGUF cuando se busca fidelidad determinista sin siseo, y Overtone-GGUF para voces con acabado más cálido; no se aportan datos numéricos sobre Overtone en la información disponible.

## Limitaciones y advertencias

- El checkpoint debe coincidir con la tasa de origen: usar 16k sobre audio de 24k produce picos de dureza en 8-12 kHz, según advierte la model card.
- Los ficheros Q8_0 están marcados como legacy y se depreciarán cuando se publique Sada; los usuarios de llama-voice.cpp v0.7.3 seguirán funcionando, pero el repositorio quedará como archivo histórico.
- No hay datos de entrenamiento, sesgos ni evaluaciones objetivas (PESQ, STOI, MUSHRA) publicados en la información disponible.
- No es un modelo generativo de lenguaje ni de audio: no produce contenido nuevo, solo reconstruye bandas altas, por lo que no hay riesgo de alucinación semántica pero sí de artefactos de reconstrucción si la fuente incumple la tasa esperada.
- Licencia MIT para los pesos, pero el runtime llama-voice.cpp y los scripts de conversión usan MITNC-1.0, con posibles restricciones comerciales adicionales que conviene revisar antes de usar en producción.
- El alcance de parámetros totales no está verificado por el autor; no se deben inferir tamaños ni VRAM a partir del recuento de parámetros.
- No se documenta soporte de idiomas ni de contenidos que no sean voz; el modelo está orientado a voz y no se garantiza su comportamiento con música u otros audios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ArifiLabs/AP-BWE-GGUF
- Modelo original AP-BWE (Ye-Xin Lu et al.): https://github.com/yxlu-0102/AP-BWE
- Runtime llama-voice.cpp v0.7.3: https://github.com/ArifiLabs/llama-voice.cpp/releases/tag/v0.7.3
- Comparador de audio en vivo: https://arifilabs.com/llama-voice-cpp/benchmarks.html
- Space de demostración: https://huggingface.co/spaces/ArifiLabs/llama-voice-showcase
- Colección de voces GGUF de Arifi Labs: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Página del producto: https://arifilabs.com/llama-voice-cpp/
