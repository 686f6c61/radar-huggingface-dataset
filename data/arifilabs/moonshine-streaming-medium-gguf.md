# ArifiLabs/Moonshine-Streaming-Medium-GGUF

## Resumen

Moonshine Streaming Medium GGUF es una cuantizacion en formato GGUF del modelo de reconocimiento automatico del habla (ASR) `moonshine-ai/moonshine-streaming-medium`, publicada por ArifiLabs para su runtime nativo en C++20 `llama-voice.cpp`. El modelo original lo desarrolla Moonshine AI (Useful Sensors) bajo licencia MIT y esta disenado especificamente para transcripcion en streaming de ingles con baja latencia.

La arquitectura combina un codificador Conformer de 14 capas con ventana deslizante y un decodificador de 14 capas con RoPE parcial, sobre un vocabulario BPE de 32.768 tokens. El modelo cuenta con 265.898.113 parametros totales (aproximadamente 266M), lo que lo situa en la gama media de los modelos ASR ligeros y permite ejecutarlo en hardware modesto.

Su relevancia radica en que esta cuantizacion GGUF habilita inferencia sin Python ni dependencias pesadas mediante `ggml-vulkan`, alcanzando entre 30,4x y 36,3x tiempo real en una GPU integrada Radeon 780M (Beelink SER7) con un delta de WER del 0,00% respecto a la referencia C++. Esto lo convierte en una opcion practica para transcripcion en tiempo real en dispositivos de borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador Conformer de 14 capas (ventana deslizante) + decodificador de 14 capas con RoPE parcial |
| Parametros totales | 265.898.113 (~266M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q5_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo emplea un codificador Conformer de 14 capas con atencion de ventana deslizante, una variante que combina convoluciones y atencion para capturar dependencias locales y globales en la senal de audio, adecuada para transcripcion en streaming. El decodificador consta de 14 capas con RoPE (Rotary Position Embedding) parcial y opera sobre un vocabulario BPE de 32.768 tokens.

No se dispone de informacion detallada sobre el numero de horas de audio de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de ajuste fino como RLHF o DPO. La model card de esta cuantizacion no incluye esos datos y la informacion proporcionada no los detalla. La innovacion principal de esta publicacion es la cuantizacion GGUF optimizada para `ggml-vulkan`, que mantiene paridad de calidad (0,00% de diferencia de WER frente a la referencia C++) mientras reduce el tamano a 282,1 MiB (Q8_0) o 199,9 MiB (Q5_0).

## Capacidades

- Reconocimiento automatico del habla (ASR) en ingles con modo streaming.
- Transcripcion de ficheros de audio en formatos WAV, FLAC y MP3 mediante la CLI de `llama-voice.cpp`.
- Inferencia de baja latencia apta para tiempo real (30,4x a 36,3x RT en Vulkan sobre Radeon 780M).
- Ejecucion sin Python ni dependencias de framework, usando un runtime C++20 con backend `ggml-vulkan`.
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni razonamiento multi-paso; es un modelo exclusivamente ASR.

## Casos de uso

- Transcripcion en tiempo real en dispositivos de borde: el modelo puede procesar audio en streaming en equipos con GPU integrada (por ejemplo, Radeon 780M) gracias a su velocidad de 30x-36x tiempo real y su huella de 200-282 MiB, sin necesidad de Python ni servidores externos.
- Subtitulado automatico de video en ingles: la CLI de `llama-voice.cpp` acepta WAV, FLAC y MP3, por lo que puede integrarse en un pipeline que extraiga audio y genere subtitulos con baja latencia.
- Asistentes de voz locales: al ejecutarse en C++20 con Vulkan, puede embeberse en aplicaciones de escritorio o sistemas empotrados que requieran transcripcion offline sin conexion a la nube.
- Notas de reunion y dictado: la ventana deslizante del codificador Conformer favorece el procesamiento continuo de audio largo, adecuado para grabar y transcribir sesiones.
- Automatizacion de atencion al cliente por voz: puede alimentar un sistema de transcripcion previo a un modulo de comprension del lenguaje, con la ventaja de que el modelo ASR es ligero y desplegable en el mismo hardware.
- Procesamiento por lotes de grabaciones: la cuantizacion Q5_0 (199,9 MiB) permite desplegar en maquinas con 8 GB de RAM, util para transcribir archivos de audio archivados en equipos de gama baja.

## Benchmarks y rendimiento

La model card proporciona datos de velocidad y paridad de calidad medidos en un Beelink SER7 con GPU Radeon 780M usando Vulkan:

| Fichero | Tamano | Velocidad | Calidad / paridad | Notas |
|---|---|---|---|---|
| `moonshine-streaming-medium-q8_0.gguf` | 282,1 MiB | 30,4-36,3x RT (Vulkan) | 0,00% de diferencia de WER vs referencia | Precision recomendada (Q8_0, 14L enc + 14L dec) |
| `moonshine-streaming-medium-q5_0.gguf` | 199,9 MiB | Compacto (Vulkan / CPU) | Huella -29% menor | Cuantizacion Q5_0 para maquinas de 8 GB |

No se han publicado resultados de benchmarks estandar de ASR (como LibriSpeech WER, Common Voice, etc.) en la informacion disponible. Los unicos datos numericos son los de velocidad y la paridad de WER frente a la referencia C++.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 282,1 MiB en Q8_0 y 199,9 MiB en Q5_0, segun el tamano de los ficheros GGUF.
- GPU recomendadas: la model card verifica funcionamiento en Radeon 780M (GPU integrada, Beelink SER7) mediante Vulkan; no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU consumer e integradas: si, con menos de 300 MiB de pesos, es apto para GPUs integradas y equipos con 8 GB de RAM (variante Q5_0).
- Opciones de despliegue: `llama-voice.cpp` (runtime C++20 con `ggml-vulkan`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput estimados: 30,4x a 36,3x tiempo real en Vulkan sobre Radeon 780M con Q8_0, lo que implica un factor de tiempo real muy superior al necesario para streaming.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Moonshine Streaming Medium GGUF (este) | ~266M | No disponible | 30,4-36,3x RT en Radeon 780M; 0,00% delta WER vs referencia C++ | MIT | Hugging Face (ArifiLabs) |
| ArifiLabs/Cohere-Transcribe-2.0-Nano-GGUF | No disponible | No disponible | 177x RT en Vulkan por lotes | Apache-2.0 | Hugging Face (ArifiLabs) |
| moonshine-ai/moonshine-streaming-medium (original) | ~266M | No disponible | Referencia C++ (base de comparacion) | MIT | Hugging Face (Moonshine AI) |

La model card sugiere Cohere-Transcribe-2.0-Nano-GGUF como alternativa para 14 idiomas o audio ruidoso en campo lejano, con licencia Apache-2.0 y 177x tiempo real en modo por lotes. No se dispone de datos de benchmarks de calidad comparativos entre ambos.

## Limitaciones y advertencias

- Solo soporta ingles; no es multilingue (la model card recomienda Cohere-Transcribe-2.0-Nano-GGUF para 14 idiomas).
- No se han publicado resultados de WER absolutos en benchmarks estandar, solo la paridad relativa (0,00% de diferencia) frente a la referencia C++.
- La calidad en audio ruidoso o de campo lejano no esta documentada; la model card sugiere otra alternativa para esos escenarios.
- El despliegue esta ligado al runtime `llama-voice.cpp`; no se documenta compatibilidad con otros motores como vLLM, llama.cpp u Ollama.
- La licencia MIT permite uso comercial, pero conviene verificar la atribucion a Moonshine AI (Useful Sensors) y a ArifiLabs segun la model card.
- Al ser una cuantizacion, la variante Q5_0 reduce la huella un 29% pero no se documenta su impacto exacto en WER frente a Q8_0.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/ArifiLabs/Moonshine-Streaming-Medium-GGUF
- Modelo base: https://huggingface.co/moonshine-ai/moonshine-streaming-medium
- Runtime C++: https://github.com/ArifiLabs/llama-voice.cpp
- Product hub: https://arifilabs.com/llama-voice-cpp/
- Alternativa multilingue: https://huggingface.co/ArifiLabs/Cohere-Transcribe-2.0-Nano-GGUF
