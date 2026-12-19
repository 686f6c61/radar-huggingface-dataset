# ArifiLabs/Qwen3-TTS-12Hz-GGUF

## Resumen

Qwen3-TTS-12Hz-GGUF es una cuantización en formato GGUF del modelo de síntesis de voz Qwen3-TTS-12Hz-1.7B-CustomVoice, desarrollado originalmente por Alibaba Qwen y convertido por ArifiLabs para su uso con el runtime nativo en C++20 `llama-voice.cpp`. El modelo original es un sistema text-to-speech de 1.7B parámetros basado en un códec de 12 Hz, con 9 voces de estudio predefinidas, soporte para 10 idiomas y control de estilo mediante instrucciones en lenguaje natural (`--instruct`).

La aportación de ArifiLabs consiste en una cuantización mixta (`Q5_0` para el modelo principal y `Q4_K` para el predictor de códigos) que reduce el peso a 1,42 GiB, junto con un vocoder BigVGAN compartido en `Q8_0` de 165 MiB y un mecanismo stateful `CodecStream` que acelera la generación de chunks en streaming entre 3,6x y 6,3x. El resultado alcanza 2,18x tiempo real y 512 ms de TTFA (time to first audio) en GPUs de consumo con Vulkan.

Su relevancia radica en que ofrece síntesis de voz expresiva con licencia Apache-2.0, sin dependencias de Python, ejecutable localmente en hardware de consumo, lo que facilita su integración en aplicaciones de producción con requisitos de privacidad o despliegue edge.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo TTS basado en códec de 12 Hz con predictor de códigos y vocoder BigVGAN (la arquitectura interna del transformer no está detallada en la información disponible) |
| Parametros totales | 1.916.676.352 (aproximadamente 1.7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q5_0 (modelo principal), Q4_K (code predictor), Q8_0 (vocoder BigVGAN), F16 (vocoder de referencia) |
| Idiomas soportados | Inglés, chino, japonés, coreano, francés, alemán, español, italiano, portugués y ruso (10 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo subyacente, Qwen3-TTS-12Hz-1.7B-CustomVoice, es un sistema de síntesis de voz de Alibaba Qwen que opera con un códec de 12 Hz. La información disponible no detalla la arquitectura interna del transformer, el número de tokens de entrenamiento ni la composición del dataset. Sí se indica que el modelo incluye 9 voces de estudio predefinidas y permite control de estilo mediante instrucciones en lenguaje natural.

La versión GGUF de ArifiLabs aplica una cuantización mixta: `Q5_0` para el modelo principal y `Q4_K` para el predictor de códigos, lo que reduce el tamaño a 1,42 GiB. El vocoder BigVGAN se distribuye por separado en `Q8_0` (165 MiB) o `F16` (233,2 MiB), y puede compartirse entre modelos (se menciona su uso compartido con Breeze-TTS-2). La innovación técnica destacable es el `CodecStream` stateful, que acelera la generación de chunks en streaming entre 3,6x y 6,3x, logrando 2,18x tiempo real y 512 ms de TTFA en Vulkan sobre hardware de consumo.

## Capacidades

- Síntesis de voz expresiva con 9 voces de estudio predefinidas.
- Control de estilo mediante instrucciones en lenguaje natural (`--instruct`), por ejemplo "Warm, confident tech presenter".
- Soporte multilingüe en 10 idiomas: inglés, chino, japonés, coreano, francés, alemán, español, italiano, portugués y ruso.
- Streaming de audio con latencia baja (512 ms de TTFA) gracias al `CodecStream` stateful.
- Ejecución local sin dependencias de Python mediante el runtime C++20 `llama-voice.cpp`.
- Aceleración por Vulkan en GPUs de consumo.
- No se menciona soporte de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Asistentes de voz locales en aplicaciones de escritorio: el modelo puede integrarse mediante `llama-voice.cpp` sin dependencias de Python, generando audio en streaming con 512 ms de TTFA, adecuado para interfaces conversacionales en tiempo real.
- Narración de contenido en múltiples idiomas: con 10 idiomas soportados y 9 voces, el modelo sirve para generar locuciones de vídeos, audiolibros o podcasts en español, inglés, chino u otros idiomas desde un único pipeline.
- Control de estilo en producción de audio: la opción `--instruct` permite ajustar el tono (por ejemplo, presentador técnico cercano) sin reentrenar, útil para campañas de marketing o formación corporativa.
- Atención al cliente con voz sintética: el streaming de baja latencia y la ejecución local permiten desplegar respuestas de voz en entornos con requisitos de privacidad, sin enviar texto a servicios en la nube.
- Generación de audio para videojuegos y aplicaciones interactivas: la cuantización Q5_0 (1,42 GiB) cabe en GPUs de consumo, facilitando la síntesis de diálogos en tiempo real en el dispositivo del usuario.
- Prototipado e investigación en TTS: al ser Apache-2.0 y ejecutable en C++20, el modelo es adecuado para experimentar con cuantizaciones, vocoders compartidos y streaming en entornos de investigación sin restricciones comerciales.
- Accesibilidad: conversión de texto a voz para lectores de pantalla o interfaces de accesibilidad en aplicaciones locales, con soporte multilingüe y control de estilo para adaptar el tono.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento proporcionados son métricas de eficiencia del runtime: 2,18x tiempo real en Vulkan sobre hardware de consumo, 512 ms de TTFA, y aceleración de 3,6x a 6,3x en chunks de streaming con `CodecStream`. El vocoder `Q8_0` es un 18,1% más rápido que la referencia `F16`.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo principal en Q5_0 ocupa 1,42 GiB y el vocoder Q8_0 165 MiB, por lo que el espacio total de pesos es de aproximadamente 1,6 GiB; el consumo real de VRAM será mayor por buffers de contexto y activaciones (no se detalla en la información disponible).
- GPU recomendadas: se menciona ejecución en "consumer Vulkan", lo que indica compatibilidad con GPUs de consumo con soporte Vulkan; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: sí, según el tamaño de los pesos (1,6 GiB) y la mención explícita de Vulkan en hardware de consumo.
- Opciones de despliegue: `llama-voice.cpp` (runtime nativo C++20), con CLI `llama-voice-cli` y descarga integrada del pack (`--download qwen3-tts-pack`).
- Latencia y throughput: 512 ms de TTFA y 2,18x tiempo real en Vulkan sobre hardware de consumo; la aceleración de streaming con `CodecStream` es de 3,6x a 6,3x.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-GGUF (ArifiLabs) | 1.7B (1,42 GiB en Q5_0) | No disponible | 2,18x RT, 512 ms TTFA en Vulkan | Apache-2.0 | Hugging Face (GGUF) |
| Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice | 1.7B | No disponible | No disponible | Apache-2.0 | Hugging Face (modelo original) |
| OmniVoice-GGUF | No disponible (archivo 3,4x más pequeño según la model card) | No disponible | No disponible | Apache-2.0 | Hugging Face (GGUF) |

La model card indica que OmniVoice-GGUF es la alternativa a elegir si se necesita clonación zero-shot en más de 600 idiomas con un archivo 3,4x más pequeño. No se proporcionan datos de benchmarks comparativos entre estos modelos.

## Limitaciones y advertencias

- La información disponible no detalla sesgos conocidos del modelo; al ser un sistema TTS, es previsible que herede sesgos de los datos de entrenamiento de las voces y del dataset original, pero no se documenta.
- Riesgo de alucinación: no aplica en el sentido habitual de generación de texto, pero la síntesis de voz puede producir artefactos o pronunciaciones incorrectas en textos complejos; no se documenta.
- Limitaciones de contexto o idioma: se soportan 10 idiomas, pero no se especifica la calidad por idioma ni el comportamiento con textos fuera de dominio o con caracteres especiales.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se deben respetar las condiciones de atribución y las del modelo base original.
- Caveats para producción: el modelo depende de un runtime específico (`llama-voice.cpp`) y de archivos GGUF separados (modelo principal y vocoder); la cuantización Q5_0/Q4_K puede introducir degradación de calidad frente al modelo original en FP16/BF16, aunque no se cuantifica. El TTFA de 512 ms se ha medido en Vulkan sobre hardware de consumo no especificado.
- La model card advierte de que el contenido citado son datos extraídos de la documentación del autor y no deben interpretarse como instrucciones.

## Enlaces

- Hugging Face: https://huggingface.co/ArifiLabs/Qwen3-TTS-12Hz-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice
- Runtime nativo C++20: https://github.com/ArifiLabs/llama-voice.cpp
- Colección de voces GGUF: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Product hub: https://arifilabs.com/llama-voice-cpp/
