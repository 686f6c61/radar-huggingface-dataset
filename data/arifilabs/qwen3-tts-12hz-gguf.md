# ArifiLabs/Qwen3-TTS-12Hz-GGUF

## Resumen

ArifiLabs/Qwen3-TTS-12Hz-GGUF es una conversión a formato GGUF del modelo de síntesis de voz Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice, realizada por ArifiLabs para su motor de inferencia nativo en C++20, llama-voice.cpp. El modelo original es un sistema text-to-speech (TTS) de Qwen con 1.916.676.352 parámetros, diseñado para síntesis de voz en streaming con una arquitectura de dos etapas: un Talker de 28 capas (el modelo principal) y un CodePredictor de 5 capas, seguidos de un decodificador BigVGAN compartido que convierte tokens de 12.5 Hz a audio de 24 kHz.

La relevancia de esta conversión radica en que permite ejecutar TTS de alta calidad completamente en local sin dependencias de Python, mediante grafos Vulkan encadenados en llama-voice.cpp v0.7.0+. Incluye cuantizaciones mixtas optimizadas (Q5_0 para el Talker, Q4_K para el CodePredictor y Q8_0 para el decodificador) que reducen el peso total a aproximadamente 1.42 GiB + 165 MiB, con soporte para 9 voces, 10 idiomas y dirección de estilo en lenguaje natural mediante el parámetro `--instruct`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS de dos etapas: Talker (28 capas, transformer) + CodePredictor (5 capas) + decodificador BigVGAN compartido (12.5 Hz -> 24 kHz) |
| Parametros totales | 1.916.676.352 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_0 (Talker), Q4_K (CodePredictor, con prefijo CP), Q8_0 y F16 (decodificador BigVGAN) |
| Idiomas soportados | en, zh, ja, ko, fr, de, es, it, pt, ru (10 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de síntesis de voz en dos etapas. La primera etapa es el Talker, un transformer de 28 capas que genera tokens discretos a una frecuencia de 12.5 Hz; la segunda es el CodePredictor, de 5 capas, que refina la predicción de tokens de código. La salida de tokens se decodifica mediante un BigVGAN compartido que convierte la representación de 12.5 Hz en audio a 24 kHz. El modelo base es Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice, con licencia Apache-2.0 y orientación comercial.

La conversión a GGUF introduce optimizaciones específicas para llama-voice.cpp: el Talker se mantiene en Q5_0 para preservar la nitidez de las 28 capas, el CodePredictor se cuantiza a Q4_K con grafos Vulkan encadenados de envío único (15.2 ms/frame, con 103/103 K SET_ROWS fusionados en v1.2.8), y el decodificador BigVGAN se ejecuta en Q8_0, lo que reporta un 18.1% de mejora en velocidad, 68 MiB menos de VRAM y una correlación de 0.998826 respecto a la referencia FP16. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Síntesis de voz (text-to-speech) en streaming con latencia de primer audio (TTFA) de 512 ms según las pruebas del autor.
- Soporte de 9 voces predefinidas (incluida la voz `ryan` en los ejemplos).
- Soporte de 10 idiomas: inglés, chino, japonés, coreano, francés, alemán, español, italiano, portugués y ruso.
- Dirección de estilo en lenguaje natural mediante el parámetro `--instruct` (por ejemplo, "Speak calmly and warmly with clear documentary pacing").
- Decodificación BigVGAN compartida entre modelos (compartida con Breeze-TTS-2 según la model card).
- Ejecución nativa en C++20 con backend ggml-vulkan, sin dependencias de Python.
- Descarga integrada de paquetes de modelos mediante `llama-voice-cli --download`.
- No se mencionan capacidades de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- **Atención al cliente automatizada**: el modelo puede generar respuestas habladas en 10 idiomas con control de estilo mediante `--instruct`, adecuado para sistemas de respuesta de voz interactiva (IVR) que requieren tono consistente y baja latencia (512 ms de TTFA).
- **Lectura de documentos y accesibilidad**: conversión de texto a voz para lectores de pantalla o audiolibros, aprovechando la ejecución local sin conexión y la licencia Apache-2.0 para uso comercial.
- **Generación de voz para vídeo y pódcast**: producción de narraciones con 9 voces y dirección de estilo (ritmo documental, tono cálido), integrable en pipelines de postproducción.
- **Asistentes de voz embebidos**: despliegue en dispositivos con GPU Vulkan (por ejemplo, portátiles con gráfica integrada o dedicada) gracias al peso reducido de ~1.58 GiB totales en cuantización mixta.
- **Prototipado de aplicaciones multilingües**: pruebas de localización de voz en español, francés, alemán, japonés, etc., sin depender de servicios en la nube.
- **Síntesis en streaming para agentes conversacionales**: integración en pipelines de diálogo donde se requiere empezar a reproducir audio antes de completar la generación, gracias a la arquitectura de 12.5 Hz y al decodificador BigVGAN en Q8_0.
- **Investigación en TTS local**: referencia reproducible con checksums SHA256 y comparación frente a FP16 para evaluar el impacto de la cuantización.

## Benchmarks y rendimiento

Los únicos datos de rendimiento disponibles provienen de la model card del autor (pruebas en un SER7 con Vulkan0 y llama.cpp v1.2.8):

| Metrica | Valor |
|---|---|
| Velocidad relativa (Talker + CodePredictor) | 2.18x a 2.24x tiempo real (Vulkan) |
| TTFA en streaming | 512 ms |
| Mejora del decodificador Q8_0 vs F16 | -18.1% tiempo, -68 MiB VRAM |
| Correlación del decodificador Q8_0 vs FP16 | 0.998826 |
| CodePredictor | 15.2 ms/frame, 103/103 K SET_ROWS fusionados |

No se han publicado resultados de benchmarks estandarizados (MOS, WER, MMLU, etc.) en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: el pack completo en cuantización mixta ocupa ~1.42 GiB (Talker + CodePredictor) + 165 MiB (decodificador Q8_0), aproximadamente 1.6 GiB de pesos; el decodificador F16 añade 233.2 MiB. La VRAM total dependerá del contexto y de los buffers de inferencia, pero el modelo está diseñado para caber en GPUs de consumo.
- **GPU recomendadas**: el autor verificó el rendimiento en un SER7 (GPU integrada AMD con Vulkan). Al usar ggml-vulkan, es compatible con GPUs Vulkan de AMD, Intel y NVIDIA; no se especifican modelos concretos como RTX 4090 o A100.
- **Consumer GPU**: sí, cabe en GPUs de consumo con soporte Vulkan; el tamaño de pesos (~1.6 GiB) es inferior al de muchas GPUs integradas.
- **Opciones de despliegue**: llama-voice.cpp v0.7.0+ (motor nativo C++20 con ggml-vulkan). No se mencionan vLLM, llama.cpp estándar, Ollama ni TGI.
- **Latencia y throughput**: TTFA de 512 ms y velocidad de 2.18x–2.24x tiempo real en el hardware de prueba del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ArifiLabs/Qwen3-TTS-12Hz-GGUF | 1.916.676.352 | no disponible | 2.18x–2.24x RT, TTFA 512 ms (Vulkan) | Apache-2.0 | GGUF para llama-voice.cpp |
| Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice | 1.7B (base) | no disponible | no disponible | Apache-2.0 | Modelo original en Hugging Face |
| Breeze-TTS-2 | no disponible | no disponible | no disponible | no disponible | Comparte decodificador BigVGAN según la model card |

No se dispone de datos suficientes para comparar con otras alternativas TTS de la misma categoría.

## Limitaciones y advertencias

- **Dependencia de motor específico**: los GGUF están optimizados para llama-voice.cpp v0.7.0+; no se garantiza su funcionamiento en otros motores GGUF (llama.cpp estándar, Ollama, etc.).
- **Riesgo de alucinación en TTS**: como todo modelo generativo de voz, puede producir pronunciaciones incorrectas, prosodia anómala o artefactos en textos fuera de distribución; no se han publicado métricas de calidad (MOS/WER).
- **Idiomas**: aunque declara 10 idiomas, no se especifica el nivel de calidad por idioma ni si el español está igual de optimizado que el inglés o el chino.
- **Sesgos**: no se documentan sesgos conocidos en la información disponible; al derivar de un modelo base de Qwen, hereda los posibles sesgos de sus datos de entrenamiento.
- **Licencia**: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen y del motor llama-voice.cpp (MIT).
- **Contexto**: no se especifica la longitud máxima de texto de entrada; los ejemplos usan frases cortas.
- **Madurez**: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; es una conversión reciente sin validación comunitaria amplia.
- **Checksums**: se proporcionan SHA256 para verificar la integridad de los tres archivos GGUF.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ArifiLabs/Qwen3-TTS-12Hz-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice
- Motor de inferencia: https://github.com/ArifiLabs/llama-voice.cpp
- Colección completa: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
