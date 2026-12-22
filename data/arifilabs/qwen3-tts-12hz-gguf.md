# ArifiLabs/Qwen3-TTS-12Hz-GGUF

## Resumen

ArifiLabs/Qwen3-TTS-12Hz-GGUF es una cuantizacion GGUF del modelo de sintesis de voz Qwen3-TTS-12Hz-1.7B-CustomVoice de Alibaba Qwen, preparada especificamente para el runtime nativo en C++20 `llama-voice.cpp`. El modelo original es un TTS expresivo con codec de 12 Hz, 9 voces de estudio, soporte para 10 idiomas y control de estilo mediante instrucciones en lenguaje natural (`--instruct`).

La aportacion principal de esta ficha es la cuantizacion mixta (Q5_0 en el modelo principal y Q4_K en el predictor de codigos), que reduce los pesos a 1,42 GiB, junto con un vocoder BigVGAN compartido en Q8_0 de 165 MiB y un mecanismo `CodecStream` con estado que acelera la generacion por fragmentos entre 3,6x y 6,3x. Segun el autor, esto permite alcanzar 2,18x tiempo real y un TTFA de 512 ms en GPU de consumo con Vulkan.

Su relevancia radica en que ofrece sintesis de voz en streaming local sin dependencias de Python, con licencia Apache-2.0 y un runtime C++ portable, lo que facilita el despliegue en entornos de escritorio, embebidos o servidores sin pila Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS con codec de 12 Hz y vocoder BigVGAN (transformador sobre tokens de codigo, segun modelo base Qwen3-TTS) |
| Parametros totales | 1.916.676.352 (aprox. 1,7B en el modelo base; 1,42 GiB en Q5_0 + Q4_K) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_0 (modelo principal) + Q4_K (predictor de codigos); vocoder en Q8_0 y F16 |
| Idiomas soportados | en, zh, ja, ko, fr, de, es, it, pt, ru (10 idiomas) |
| Licencia | Apache-2.0 (pesos); runtime y scripts de conversion MITNC-1.0 |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

El modelo base Qwen3-TTS-12Hz-1.7B-CustomVoice es un sistema de sintesis de voz de Alibaba Qwen basado en un codec de audio de 12 Hz, con un vocoder BigVGAN para la reconstruccion de la forma de onda. Esta cuantizacion GGUF separa el modelo principal (cuantizado a Q5_0) del predictor de codigos (Q4_K) y del vocoder BigVGAN (Q8_0 o F16), permitiendo cargar el vocoder de forma compartida entre distintos modelos (el autor indica que se comparte con Breeze-TTS-2).

La innovacion tecnica destacable es el `CodecStream` con estado, que acelera la generacion de fragmentos en streaming entre 3,6x y 6,3x respecto a la generacion no incremental. El runtime `llama-voice.cpp v0.7.3` (C++20, 48/48 tests) implementa la inferencia sin Python. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo base.

## Capacidades

- Sintesis de voz (text-to-speech) expresiva con codec de 12 Hz y vocoder BigVGAN.
- Control de estilo mediante instrucciones en lenguaje natural (`--instruct`), por ejemplo "Warm, confident tech presenter".
- 9 voces de estudio predefinidas (la documentacion menciona la voz `ryan` como ejemplo).
- Soporte de 10 idiomas: ingles, chino, japones, coreano, frances, aleman, espanol, italiano, portugues y ruso.
- Generacion en streaming con baja latencia (TTFA de 512 ms segun el autor).
- Ejecucion local sin dependencias de Python mediante el runtime C++ `llama-voice.cpp`.
- No se documentan capacidades de tool calling, agentes, vision ni audio de entrada.

## Casos de uso

- Asistentes de voz locales en escritorio: el modelo puede sintetizar respuestas en streaming con 512 ms de TTFA, adecuado para interfaces conversacionales que requieren baja latencia sin depender de la nube.
- Lectura de contenidos en aplicaciones de accesibilidad: con 10 idiomas y 9 voces, permite narrar articulos, notificaciones o documentos en el idioma del usuario con control de estilo.
- Generacion de audio para videojuegos y prototipos: el control `--instruct` permite ajustar el tono (presentador tecnico, narrador calmo, etc.) sin reentrenar, util para dialogos de personajes.
- Integracion en pipelines C++ o embebidos: al ejecutarse con `llama-voice.cpp` sin Python, se puede incrustar en aplicaciones nativas, dispositivos de borde o sistemas con recursos limitados (1,42 GiB de pesos).
- Locucion automatizada de boletines o podcasts: la sintesis en streaming y el soporte multilingue permiten generar narraciones largas por fragmentos con throughput de 2,18x tiempo real en Vulkan.
- Evaluacion comparativa de motores TTS: el autor publica un comparador en vivo con 25 modelos, util para seleccionar motor segun latencia, calidad y tamano antes de integrarlo en produccion.
- Generacion de avisos y respuestas en centros de atencion: con voces de estudio y control de estilo, se pueden producir mensajes consistentes para IVR o notificaciones de voz.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (runtime `llama-voice.cpp v0.7.3`, GPU de consumo con Vulkan):

| Metrica | Valor |
|---|---|
| Velocidad en tiempo real (CLI en frio) | 2,02x RT (2,2x en caliente) |
| Velocidad en tiempo real (Vulkan) | 2,18x RT |
| TTFA (time to first audio) | 512 ms |
| Vocoder BigVGAN 12 Hz | 17,30x RT (+38% en GPU) |
| Aceleracion de streaming con CodecStream | 3,6x a 6,3x |
| Reduccion de tamano del vocoder Q8_0 | -18,1% (165 MiB frente a 233,2 MiB en F16) |

No se han publicado resultados de benchmarks de calidad (MOS, WER, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,42 GiB para el modelo Q5_0 + Q4_K, mas 165 MiB del vocoder Q8_0 (o 233,2 MiB en F16), con KV en F16 segun la documentacion.
- GPU recomendadas: el autor reporta resultados en GPU de consumo con Vulkan; no se especifican modelos concretos (A100, H100, RTX 4090, etc.) en la informacion disponible.
- Cabe en GPU de consumo: si, con menos de 2 GiB de pesos mas el vocoder, es viable en tarjetas de gama media y baja con soporte Vulkan.
- Opciones de despliegue: `llama-voice.cpp` (runtime nativo C++20, CLI `llama-voice-cli`), con descarga integrada del pack `qwen3-tts-pack`. No se documentan soportes de vLLM, Ollama ni TGI.
- Latencia y throughput estimados: TTFA de 512 ms y 2,18x tiempo real en Vulkan; el vocoder alcanza 17,30x RT.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-GGUF (esta ficha) | 1,7B; 1,42 GiB Q5_0+Q4_K + 165 MiB vocoder | no disponible | 2,18x RT, 512 ms TTFA (Vulkan) | Apache-2.0 | GGUF en HF |
| OmniVoice-GGUF (mencionado por el autor) | 3,4x menor que esta ficha | no disponible | no disponible | no disponible | GGUF en HF |
| Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice (base) | 1,7B | no disponible | no disponible | Apache-2.0 | HF (safetensors) |

El autor indica que OmniVoice-GGUF es preferible para clonacion zero-shot en mas de 600 idiomas, mientras que esta ficha se orienta a sintesis expresiva en streaming con control `--instruct`. No se dispone de mas datos comparativos de otros modelos TTS en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion y artefactos en la sintesis: no se documentan metricas de calidad (MOS, WER) que respalden la fidelidad de la voz generada.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto o idioma: el soporte se limita a 10 idiomas; no se especifica la longitud maxima de texto por peticion.
- Restricciones de licencia: los pesos son Apache-2.0, pero el runtime y los scripts de conversion de Arifi Labs son MITNC-1.0, que puede imponer condiciones adicionales para uso comercial; conviene revisar sus terminos.
- Dependencia de un runtime especifico: el modelo esta empaquetado para `llama-voice.cpp`; no se garantiza compatibilidad directa con otros motores GGUF como llama.cpp estandar u Ollama.
- Cuantizacion mixta Q5_0 + Q4_K: puede introducir perdida de calidad respecto al modelo base en F16, no cuantificada en la documentacion.
- El vocoder Q8_0 recomendado es compartido con Breeze-TTS-2, lo que implica una dependencia de gestion de ficheros compartidos en despliegues multi-modelo.
- Metadatos del Hub: el repositorio registra 0 likes y 1547 descargas en la fecha de consulta, lo que sugiere una adopcion limitada y poca validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ArifiLabs/Qwen3-TTS-12Hz-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice
- Runtime `llama-voice.cpp` v0.7.3: https://github.com/ArifiLabs/llama-voice.cpp/releases/tag/v0.7.3
- Comparador de audio en vivo: https://arifilabs.com/llama-voice-cpp/benchmarks.html
- Space de demostracion: https://huggingface.co/spaces/ArifiLabs/llama-voice-showcase
- Coleccion de GGUFs de voz: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Product hub: https://arifilabs.com/llama-voice-cpp/
