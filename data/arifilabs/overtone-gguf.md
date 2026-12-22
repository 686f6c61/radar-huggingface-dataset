# ArifiLabs/Overtone-GGUF

## Resumen

Overtone-GGUF es la conversión a formato GGUF del modelo Overtone de mrfakename, un modelo generativo de restauración de audio a 48 kHz que reconstruye la banda armónica completa de 0 a 24 kHz en señales estéreo o mono. ArifiLabs publica esta versión cuantizada y optimizada específicamente para su runtime nativo en C++20 `llama-voice.cpp`, con kernels Vulkan personalizados que aceleran la inferencia entre 1,91x y 2,73x en tiempo real.

El modelo está pensado para tareas de masterización y restauración de audio offline, como convertir locuciones TTS de 24 kHz a WAV de estudio a 48 kHz y 24 bits. Su relevancia radica en que ofrece una alternativa local, sin Python ni dependencias pesadas, para pipelines de postproducción de audio donde la calidad de la banda alta (el "aire" por encima de 12 kHz) es crítica.

Con 30,78 millones de parámetros y un tamaño de repositorio de 0,1 GB, es un modelo compacto que cabe en cualquier GPU de consumo y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo generativo de audio, conversión GGUF de mrfakename/overtone) |
| Parametros totales | 30.780.998 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo audio-to-audio, no basado en texto) |
| Tipos de cuantizacion | Q8_0, F16 |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma) |
| Licencia | Apache-2.0 (pesos); runtime y scripts de conversión de Arifi Labs: MITNC-1.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo original `mrfakename/overtone` en la información proporcionada. Se trata de un modelo generativo de restauración de audio a 48 kHz que reconstruye la banda de 0 a 24 kHz, operando como pipeline `audio-to-audio`. El modelo base cuenta con 30.780.998 parámetros.

La contribución de ArifiLabs consiste en la conversión a GGUF (variantes Base F16, Base Q8_0 y Small F16) y la optimización mediante cuatro fusiones de kernels Vulkan personalizadas que reducen el coste en un 30,8% y alcanzan entre 1,91x y 2,73x de velocidad en tiempo real en un SER7, con correlación de 1,000000 respecto al modelo de referencia. También se añade una opción `--overtone-pause-gate` para protección de silencios. Los detalles de datos de entrenamiento, composición del dataset y si hubo RLHF/DPO no están disponibles.

## Capacidades

- Restauración de audio generativa a 48 kHz con reconstrucción de la banda armónica de 0 a 24 kHz.
- Superresolución de audio: conversión de señales de 24 kHz a 48 kHz.
- Soporte de audio estéreo y mono.
- Masterización de audio con salida en WAV de 24 bits (`--pcm24`).
- Protección de silencios mediante `--overtone-pause-gate`.
- Ejecución nativa en C++20 sin Python mediante `llama-voice.cpp`.
- Aceleración por GPU con Vulkan (kernels fusionados personalizados).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües de texto (es un modelo de audio).

## Casos de uso

- Masterización de locuciones TTS: convertir voces sintéticas generadas a 24 kHz en WAV de estudio a 48 kHz y 24 bits, recuperando el aire armónico por encima de 12 kHz que el TTS original no produce.
- Producción de audiolibros: restaurar y masterizar capítulos narrados offline con calidad de estudio, aprovechando el procesamiento por lotes sin dependencias de Python.
- Reels y contenido para redes sociales: mejorar el audio de piezas cortas donde la calidez de la banda alta marca la diferencia perceptiva, con el modelo Q8_0 como opción por defecto.
- Postproducción de voz en pipelines de video: integrar `llama-voice-cli` en flujos de renderizado para elevar la calidad de pistas de voz antes de la mezcla final.
- Restauración de grabaciones históricas o de baja tasa de muestreo: reconstruir contenido armónico ausente en material grabado a 24 kHz o inferior.
- Procesamiento local en hardware modesto: al ocupar 35,2 MiB en Q8_0, puede ejecutarse en equipos sin GPU dedicada o con GPU de consumo, útil para estudios pequeños y flujos offline.
- Comparación y selección de modelos de restauración: usar el comparador en vivo de Arifi Labs para evaluar Overtone frente a AP-BWE-GGUF y LavaSR-v2-GGUF según el caso (calidad frente a velocidad).

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Aceleración por fusiones Vulkan | -30,8% de coste |
| Velocidad en tiempo real (SER7, Vulkan) | 1,91x a 2,73x RT |
| Correlación con el modelo de referencia | 1,000000 |
| Arranque en frío (llama-voice.cpp v0.7.3) | 1,83x |
| Arranque en caliente (GPU) | 1,9x a 2,7x |
| Tamano Q8_0 | 35,2 MiB |
| Tamano F16 Base | 58,8 MiB |
| Tamano Small F16 | 35,7 MiB |

No se han publicado resultados de benchmarks de calidad perceptual (MOS, PESQ, etc.) en la información disponible. Los datos de velocidad corresponden a pruebas del autor en un SER7 con Vulkan.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para todas las variantes (Q8_0 de 35,2 MiB, F16 Base de 58,8 MiB, Small F16 de 35,7 MiB).
- GPU recomendadas: cualquier GPU con soporte Vulkan; el autor reporta pruebas en un SER7 (APU AMD). No se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo con Vulkan, e incluso en CPU.
- Opciones de despliegue: `llama-voice.cpp` (runtime nativo C++20 con backend `ggml-vulkan`), CLI `llama-voice-cli`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 1,91x a 2,73x en tiempo real en SER7 con Vulkan; 1,83x en arranque en frío.

## Comparativa con modelos similares

| Modelo | Enfoque | Velocidad | Licencia | Disponibilidad |
|---|---|---|---|---|
| Overtone-GGUF | Restauración generativa 48 kHz, aire 0-24 kHz | 1,91x-2,73x RT (Vulkan) | Apache-2.0 | GGUF en HF, runtime llama-voice.cpp |
| AP-BWE-GGUF | Restauración determinista sin siseo | 12x más rápido que Overtone | no disponible | GGUF en HF (colección Arifi Labs) |
| LavaSR-v2-GGUF | Streaming para asistentes de voz | 311x RT | no disponible | GGUF en HF (colección Arifi Labs) |

El autor recomienda Overtone-GGUF cuando prima la calidad del aire armónico en masterización offline, AP-BWE-GGUF para restauración determinista rápida y LavaSR-v2-GGUF para streaming en tiempo real de asistentes de voz. No se dispone de datos de parámetros ni contexto de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de audio, no de texto: no soporta generación de texto, código, razonamiento ni tool calling.
- No se dispone de información sobre sesgos, riesgo de alucinación auditiva ni límites de calidad en señales de entrada muy degradadas.
- La licencia Apache-2.0 cubre los pesos, pero el runtime y los scripts de conversión de Arifi Labs usan MITNC-1.0, que puede imponer restricciones adicionales; revisar antes de uso comercial.
- El modelo está optimizado para `llama-voice.cpp`; no se garantiza compatibilidad con otros runtimes GGUF como llama.cpp estándar.
- Los datos de rendimiento provienen de pruebas del autor en un SER7; el rendimiento real variará según hardware y backend.
- No hay información sobre el proceso de entrenamiento ni sobre posibles artefactos generativos en la reconstrucción de la banda alta.
- El modelo base es de terceros (mrfakename); ArifiLabs solo realiza la cuantización y optimización.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ArifiLabs/Overtone-GGUF
- Modelo base original: https://huggingface.co/mrfakename/overtone
- Runtime llama-voice.cpp v0.7.3: https://github.com/ArifiLabs/llama-voice.cpp/releases/tag/v0.7.3
- Comparador de audio en vivo: https://arifilabs.com/llama-voice-cpp/benchmarks.html
- Space interactivo en HF: https://huggingface.co/spaces/ArifiLabs/llama-voice-showcase
- Colección de 26 GGUFs de voz: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Product hub: https://arifilabs.com/llama-voice-cpp/
