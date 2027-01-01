# ArifiLabs/Moonshine-Streaming-Medium-GGUF

## Resumen

Moonshine Streaming Medium (GGUF) es una cuantización en formato GGUF del modelo de reconocimiento automático del habla `moonshine-ai/moonshine-streaming-medium` de Useful Sensors / Moonshine AI, publicada por ArifiLabs para su uso con el runtime nativo en C++20 `llama-voice.cpp` sobre `ggml-vulkan`. El modelo original es un encoder Conformer con ventana deslizante de 266 millones de parámetros y un decoder Transformer con RoPE parcial, diseñado específicamente para transcripción en streaming en inglés.

La relevancia de esta ficha radica en que ofrece el modelo con cuantizaciones `Q8_0` (282,1 MiB) y `Q5_0` (199,9 MiB) que, según el autor, mantienen una paridad exacta de 0,00 % de WER respecto al modelo de referencia y alcanzan entre 30,4x y 36,3x de tiempo real sobre un equipo con gráfica integrada Vulkan (SER7), con 39,3x RT en la verificación con `llama-voice.cpp v0.7.3`. Se trata, por tanto, de una vía para desplegar ASR en streaming de baja latencia sin dependencias de Python y con un peso de menos de 300 MiB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Conformer encoder con ventana deslizante + decoder Transformer con RoPE parcial |
| Parámetros totales | 265.898.113 (≈266 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana deslizante nativa del encoder Conformer, tamaño no especificado) |
| Tipos de cuantización | Q8_0 (282,1 MiB) y Q5_0 (199,9 MiB) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT (pesos); runtime y scripts de conversión de Arifi Labs: MITNC-1.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es un sistema de ASR con encoder Conformer y ventana deslizante de 266 M de parámetros, acoplado a un decoder Transformer con RoPE parcial. Esta combinación está orientada a transcripción incremental de audio en inglés, de modo que el encoder procesa tramas de audio en ventana deslizante y el decoder genera texto de forma autorregresiva. El paquete publicado por ArifiLabs no reentrena el modelo: convierte los pesos originales a GGUF y los cuantiza a `Q8_0` y `Q5_0`, manteniendo, según sus mediciones, una paridad de 0,00 % de WER frente a la implementación de referencia en C++.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni otras innovaciones de entrenamiento del modelo original en la documentación proporcionada. El runtime `llama-voice.cpp` está implementado en C++20 sobre `ggml-vulkan`, con 48/48 tests superados en la versión v0.7.3, y el autor anuncia su sustitución futura por un motor de audio Vulkan denominado Sada, manteniendo este repositorio como archivo histórico.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés con salida de texto.
- Transcripción en streaming gracias a la arquitectura Conformer con ventana deslizante.
- Inferencia nativa en C++20 sin dependencias de Python mediante `llama-voice-cli`.
- Aceleración por GPU vía Vulkan (`ggml-vulkan`).
- Ejecución en equipos con gráfica integrada (verificado en SER7 Vulkan).
- Dos perfiles de precisión/tamaño intercambiables: `Q8_0` (máxima precisión) y `Q5_0` (menor huella).
- No se documentan capacidades de traducción, diarización, timestamps por palabra, tool calling, agentes ni multimodalidad distinta del audio.

## Casos de uso

- Transcripción en tiempo real en aplicaciones de escritorio: integrar `llama-voice-cli` o la librería `llama-voice.cpp` para convertir micrófono en texto con latencia baja (110,2 ms para 4,34 s de audio en la verificación del autor).
- Subtitulado de vídeo o reuniones en inglés: el modelo procesa audio en streaming y puede alimentar un pipeline de generación de subtítulos sin depender de servicios en la nube.
- Asistentes por voz locales y privados: al ejecutarse íntegramente en local con pesos de menos de 300 MiB, es adecuado para dispositivos donde no se quiere enviar audio a servidores externos.
- Procesamiento por lotes de grabaciones en inglés en servidores sin GPU dedicada: el rendimiento de 30x-36x RT sobre Vulkan integrado permite transcribir horas de audio en minutos en hardware modesto.
- Integración en aplicaciones C++ embebidas o de borde: el runtime C++20 y el formato GGUF facilitan el despliegue en sistemas con recursos limitados y sin intérprete de Python.
- Evaluación y comparación de motores ASR: el repositorio incluye checksums SHA-256 y un comparador público con 25 modelos, útil para validar pipelines de ASR antes de fijar un modelo en producción.
- Prototipado de comandos de voz en inglés: la ventana deslizante y el bajo consumo permiten usar el modelo como primer eslabón de un pipeline de intención de voz en aplicaciones de escritorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (WER sobre LibriSpeech, MMLU u otros) en la información disponible. El autor sí reporta métricas de rendimiento del runtime:

| Métrica | Valor reportado |
|---|---|
| Rendimiento en SER7 Vulkan | 30,4x a 36,3x tiempo real |
| Verificación con `llama-voice.cpp v0.7.3` | 39,3x RT GPU (110,2 ms para 4,34 s de audio), 0,0 % WER |
| Mejora frente a v0.7.2 | +9 % |
| Mejora frente al baseline C++ de referencia | 1,12x a 1,48x más rápido |
| Paridad de WER con el modelo de referencia | 0,00 % |
| Tamaño Q8_0 con caché KV F16 | 283 MiB |
| Tests del runtime v0.7.3 | 48/48 superados |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 300 MiB para `Q8_0` (282,1 MiB de pesos más caché KV F16) y alrededor de 200 MiB para `Q5_0`.
- GPU recomendadas: funciona en gráficas integradas con Vulkan (verificado en SER7); no se han publicado requisitos para A100, H100 o RTX 4090 porque el modelo es lo suficientemente pequeño para no necesitarlas.
- Cabe en cualquier GPU de consumo con soporte Vulkan; el cuello de botella no es la VRAM sino el backend de ejecución.
- Opciones de despliegue: `llama-voice.cpp` (runtime nativo C++20 con Vulkan), `llama-voice-cli` para uso desde línea de comandos. No se menciona soporte para vLLM, TGI, Ollama ni llama.cpp estándar.
- Latencia y throughput: 110,2 ms para 4,34 s de audio (39,3x RT) en SER7 Vulkan; rango general de 30,4x a 36,3x RT en el mismo hardware.
- Repositorio de 0,5 GB en total, incluyendo ambos ficheros GGUF y activos auxiliares.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Velocidad reportada | Disponibilidad |
|---|---|---|---|---|---|---|
| Moonshine Streaming Medium (GGUF, ArifiLabs) | ≈266 M | No disponible | Inglés | MIT (pesos) | 30,4x-36,3x RT (Vulkan) | GGUF en Hugging Face, runtime `llama-voice.cpp` |
| Cohere-Transcribe-2.0-Nano-GGUF | No disponible | No disponible | 14 idiomas | No disponible | 56x-177x RT | GGUF en Hugging Face |
| `moonshine-ai/moonshine-streaming-medium` (original) | ≈266 M | No disponible | Inglés | MIT | Referencia C++ | Pesos originales en Hugging Face |

El propio autor recomienda `Cohere-Transcribe-2.0-Nano-GGUF` si se prioriza velocidad, cobertura de 14 idiomas y robustez frente a ruido de campo lejano, y este modelo si se busca un Conformer en streaming en inglés con licencia MIT y un peso de 200-282 MiB.

## Limitaciones y advertencias

- Soporte exclusivo de inglés: no se documenta multilingüismo.
- El modelo es una cuantización del original; aunque se reporta 0,00 % de WER de paridad, cualquier cambio en el runtime o en la cuantización puede afectar a la precisión sin que se publiquen benchmarks de WER estandarizados.
- Riesgo de alucinación en ASR: no se documentan métricas de inserción de texto en silencio o ruido, un punto crítico en producción.
- El runtime `llama-voice.cpp` está marcado como sustituible por Sada; el autor indica que el repositorio quedará como archivo histórico, por lo que el soporte a largo plazo no está garantizado.
- Licencia dual: los pesos son MIT, pero el runtime y los scripts de conversión de Arifi Labs usan MITNC-1.0, que puede imponer restricciones adicionales al uso comercial del motor; conviene revisar el texto exacto antes de desplegarlo.
- No se ha publicado información sobre sesgos, robustez frente a acentos, ruido de fondo, audio telefónico ni sobre el proceso de entrenamiento del modelo base.
- No se documenta soporte en backends distintos de Vulkan, lo que limita el despliegue a entornos con esa API disponible.

## Enlaces

- RepositorioGGUF: https://huggingface.co/ArifiLabs/Moonshine-Streaming-Medium-GGUF
- Modelo base: https://huggingface.co/moonshine-ai/moonshine-streaming-medium
- Runtime `llama-voice.cpp` v0.7.3: https://github.com/ArifiLabs/llama-voice.cpp/releases/tag/v0.7.3
- Comparador de audio en vivo: https://arifilabs.com/llama-voice-cpp/benchmarks.html
- Space de demostración: https://huggingface.co/spaces/ArifiLabs/llama-voice-showcase
- Colección de voice GGUFs: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Hub del producto: https://arifilabs.com/llama-voice-cpp/
