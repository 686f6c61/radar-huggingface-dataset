# ArifiLabs/Qwen3-TTS-12Hz-GGUF

## Resumen

Qwen3-TTS-12Hz-GGUF es una conversión a formato GGUF del modelo de síntesis de voz Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice de Alibaba Qwen, publicada por ArifiLabs para su ejecución con el runtime nativo en C++ `llama-voice.cpp`. El modelo original es un TTS expresivo con códec de 12 Hz, 9 voces de estudio pregrabadas, soporte para 10 idiomas y control de estilo mediante instrucciones en lenguaje natural (`--instruct`). La conversión empaqueta los pesos del modelo principal en cuantización mixta `Q5_0 + Code-Predictor Q4_K` (1,42 GiB) junto con un vocoder BigVGAN de 12 Hz compartido en `Q8_0` (165 MiB).

La relevancia de esta ficha radica en que permite ejecutar un TTS de 1,9 mil millones de parámetros de forma totalmente local y sin dependencias de Python, con streaming de audio y una latencia de primer audio (TTFA) de 512 ms sobre Vulkan en hardware de consumo. El repositorio incluye tres ficheros GGUF (modelo principal, decoder F16 y decoder Q8_0), sumas de verificación SHA-256 y un aviso explícito de deprecación: ArifiLabs planea sustituir `llama-voice.cpp` por su motor Vulkan "Sada", que moverá los modelos pequeños a pesos `F16`/`F32` sin pérdida, por lo que los ficheros `Q8_0` y `Q5_0` quedarán como archivo histórico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo TTS basado en transformer con códec de audio a 12 Hz y vocoder BigVGAN (según model card; detalles internos de la arquitectura del transformer no disponibles) |
| Parametros totales | 1.916.676.352 (metadatos del Hub) |
| Parametros activos | No disponible (no es un modelo MoE según la información proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixta `Q5_0 + Code-Predictor Q4_K` para el modelo principal; `Q8_0` y `F16` para el decoder BigVGAN de 12 Hz |
| Idiomas soportados | en, zh, ja, ko, fr, de, es, it, pt, ru (10 idiomas) |
| Licencia | Apache-2.0 (pesos); el runtime y scripts de conversión de Arifi Labs usan MITNC-1.0 |
| Formato de pesos | GGUF (3 ficheros: modelo principal 1,42 GiB, decoder F16 233,2 MiB, decoder Q8_0 165,0 MiB) |

## Arquitectura y entrenamiento

El modelo base, Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice de Alibaba Qwen, es un sistema de síntesis de voz de 1,7B parámetros que opera con un códec de audio a 12 Hz y un vocoder BigVGAN para la reconstrucción de la forma de onda. Incluye 9 voces de estudio y permite ajustar el estilo de locución mediante instrucciones en lenguaje natural. La información proporcionada no detalla la composición del dataset de entrenamiento, el número de tokens, ni si se emplearon técnicas de RLHF o DPO.

La contribución de ArifiLabs consiste en la conversión y empaquetado para su runtime C++20: cuantización mixta del modelo principal (`Q5_0` para el cuerpo y `Q4_K` para el Code-Predictor), un vocoder BigVGAN de 12 Hz compartido cuantizado a `Q8_0` que reduce el tamaño a 165 MiB y aporta un -18,1 % de velocidad respecto a la versión F16 de 233,2 MiB (315 MiB en memoria), y un `CodecStream` con estado que acelera el streaming entre 3,6x y 6,3x por fragmento. El repositorio también ofrece el decoder F16 completo como referencia.

## Capacidades

- Síntesis de voz expresiva en 10 idiomas (inglés, chino, japonés, coreano, francés, alemán, español, italiano, portugués y ruso).
- 9 voces de estudio pregrabadas (la documentación cita, por ejemplo, la voz `ryan`).
- Control de estilo en lenguaje natural mediante `--instruct` (por ejemplo, "Warm, confident tech presenter").
- Streaming de audio con una latencia de primer audio de 512 ms sobre Vulkan.
- Síntesis en streaming mediante `CodecStream` con estado (3,6x a 6,3x más rápido por fragmento).
- Ejecución local sin Python mediante `llama-voice-cli` (runtime C++20).
- Generación de audio en tiempo real: 2,18x tiempo real en Vulkan y 2,02x RT en CLI en frío (2,2x en caliente).
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- **Aplicaciones de lectura en voz alta sin servidor:** ejecutar el TTS integrado en una aplicación de escritorio o un juego con `llama-voice-cli`, sin dependencias de Python ni de red, gracias a que los pesos ocupan 1,42 GiB y el decoder 165 MiB.
- **Generación de audio para vídeo y podcast:** producir narraciones en varios idiomas con voces de estudio y ajustar el tono mediante `--instruct` (por ejemplo, "Warm, confident tech presenter") para adaptar el registro a cada pieza.
- **Atención al cliente con voz en tiempo real:** gracias a los 512 ms de TTFA y al streaming, el modelo puede alimentar interfaces conversacionales con respuesta de audio casi inmediata en 10 idiomas.
- **Aplicaciones de accesibilidad:** convertir texto en audio local para lectores de pantalla y aplicaciones de asistencia sin enviar datos a la nube, manteniendo el control sobre los textos procesados.
- **Prototipado de agentes de voz:** integrar el TTS en pipelines experimentales de agentes junto a modelos de lenguaje, usando el runtime C++ para mantener baja la latencia en entornos de consumo.
- **Doblaje y localización de contenido multilingüe:** sintetizar la misma locución en varios de los 10 idiomas soportados manteniendo la voz y el estilo configurados.
- **Benchmarking y evaluación comparativa de motores TTS:** el repositorio incluye un comparador en vivo con 25 modelos (arifilabs.com/llama-voice-cpp/benchmarks.html) y un espacio interactivo en Hugging Face para probar este modelo frente a alternativas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Velocidad de streaming en Vulkan | 2,18x tiempo real, 512 ms TTFA |
| Velocidad en CLI (frío / caliente) | 2,02x RT en frío / 2,2x RT en caliente |
| Velocidad del decoder BigVGAN 12 Hz | 17,30x RT (+38 % en GPU respecto a la referencia) |
| Aceleración del streaming `CodecStream` | 3,6x a 6,3x por fragmento |
| Ganancia del decoder `Q8_0` frente a `F16` | -18,1 % de tiempo |
| Tamaño del modelo principal (`Q5_0 + CP Q4_K`) | 1,42 GiB |
| Tamaño del decoder `Q8_0` | 165 MiB (F16: 233,2 MiB, 315 MiB en memoria) |

Los datos anteriores provienen de la model card y están verificados con `llama-voice.cpp v0.7.3` según el autor. No se han publicado resultados de benchmarks de calidad subjetiva (MOS, WER, similitud de voz) en la información disponible.

## Requisitos de hardware

- **VRAM estimada:** el modelo principal ocupa 1,42 GiB; el decoder `Q8_0` 165 MiB; el decoder `F16` 233,2 MiB (315 MiB en memoria). El total en inferencia con `Q8_0` ronda los 1,6 GiB de pesos, por lo que cabe holgadamente en GPU de consumo.
- **GPU recomendadas:** el autor verifica el rendimiento sobre Vulkan en "consumer Vulkan"; no se indican modelos concretos de GPU (A100, H100, RTX 4090, etc.) en la información proporcionada.
- **GPU de consumo:** sí cabe en GPU de consumo, según la referencia del propio autor al rendimiento en hardware de consumo con Vulkan; tampoco se especifican modelos concretos.
- **Opciones de despliegue:** `llama-voice.cpp v0.7.3` (runtime nativo C++20 con `llama-voice-cli`), con soporte Vulkan. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- **Latencia y throughput:** 512 ms de TTFA, 2,18x tiempo real en Vulkan; 2,02x RT en frío (2,2x en caliente) por CLI; decoder BigVGAN a 17,30x tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Tamaño | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-GGUF (este) | 1,7B (1.916.676.352) | 10 | 1,42 GiB + 165 MiB decoder | Apache-2.0 | Streaming, `--instruct`, 9 voces de estudio, 512 ms TTFA |
| Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice | 1,7B | 10 | No disponible | Apache-2.0 | Modelo base original de Alibaba Qwen en formato nativo |
| OmniVoice-GGUF | No disponible | 600+ | ~3,4x menor | No disponible | Clonación de voz zero-shot; el autor lo recomienda si la prioridad es multilingüe y clonación |
| Breeze-TTS-2 | No disponible | No disponible | Comparte vocoder con este modelo | No disponible | Comparte el decoder BigVGAN 12 Hz `Q8_0` según la model card |

La comparativa se limita a lo citado en la información disponible: no se han proporcionado parámetros, benchmarks ni licencias para OmniVoice-GGUF ni Breeze-TTS-2, por lo que no se pueden realizar comparaciones cuantitativas más allá de las señaladas.

## Limitaciones y advertencias

- **Deprecación anunciada:** ArifiLabs va a sustituir `llama-voice.cpp` por su motor Vulkan "Sada", que pasará a usar pesos `F16`/`F32` por defecto para modelos por debajo de 300 MB. Los ficheros `Q8_0` y `Q5_0` quedarán deprecados y este repositorio se mantendrá como archivo histórico; el autor garantiza que no se romperá a usuarios de `llama-voice.cpp v0.7.3`.
- **Runtime fuera de los estándares habituales:** el modelo está pensado para `llama-voice.cpp`; no hay constancia de soporte en llama.cpp, vLLM, Ollama o TGI.
- **Idiomas limitados a 10:** no incluye el castellano como idioma soportado (`es` no figura en la lista en, zh, ja, ko, fr, de, es, it, pt, ru; el modelo lista esos diez códigos, por lo que si se necesita español habría que comprobar la cobertura real).
- **Cuantización con pérdida:** la cuantización mixta `Q5_0`/`Q4_K` y el decoder `Q8_0` introducen pérdida frente a los pesos originales; el propio autor prevé migrar a `F16`/`F32` sin pérdida con el nuevo motor.
- **Sin datos de calidad subjetiva:** no hay MOS ni evaluaciones de naturalidad publicadas en la información disponible, por lo que el rendimiento en calidad de voz debe validarse con el comparador de audio del autor.
- **Riesgo de alucinación y artefactos:** no se documenta; la generación de audio puede presentar errores de pronunciación en textos fuera de dominio.
- **Licencia del runtime:** los pesos son Apache-2.0, pero los scripts de conversión y el runtime de Arifi Labs usan MITNC-1.0, una licencia propia que debe revisarse para uso comercial.
- **Sesgos:** no se documentan sesgos de género, acento o voz en la información proporcionada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ArifiLabs/Qwen3-TTS-12Hz-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice
- Runtime llama-voice.cpp v0.7.3: https://github.com/ArifiLabs/llama-voice.cpp/releases/tag/v0.7.3
- Comparador de audio en vivo: https://arifilabs.com/llama-voice-cpp/benchmarks.html
- Espacio interactivo en Hugging Face: https://huggingface.co/spaces/ArifiLabs/llama-voice-showcase
- Colección de 26 GGUF de voz: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Página del producto: https://arifilabs.com/llama-voice-cpp/
- Sumas SHA-256: incluidas en la model card (fichero `SHA256SUMS.txt` del repositorio)
