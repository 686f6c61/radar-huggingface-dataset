# compactintelligence-ai/Terminus-1-MLX-4bit

## Resumen

Terminus 1 es un modelo de lenguaje de 1,7B parámetros desarrollado por Compact Intelligence, orientado a generación de texto conversacional y con soporte para nueve idiomas, ocho de ellos de la familia índica (hindi, bengalí, tamil, telugu, maratí, guyaratí, canarés y malabar). Esta ficha corresponde a la variante MLX cuantizada a 4 bits, pensada para ejecutarse en Apple Silicon y con un peso de 917 MB, lo que permite su despliegue en Macs de 8 GB de memoria unificada.

La arquitectura emplea atención híbrida con ventana deslizante: 28 capas organizadas en siete bloques de tres capas de atención local (ventana de 512 tokens) seguidas de una capa de atención completa. El vocabulario es de 65.536 tokens y el modelo base se distribuye también en BF16, GGUF y ONNX, además de las variantes MLX de 8 bits y 4 bits.

Su relevancia actual radica en cubrir el nicho de modelos compactos multilingües con cobertura real de lenguas índicas, ejecutables en hardware de consumo, bajo una licencia propia (Compact Open Model License v1.0) en lugar de una licencia estándar permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención híbrida (sliding-window + full attention), 28 capas en 7 bloques de [3 sliding-window, 1 full attention] |
| Parametros totales | 1,7B (según model card; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como valor explícito; ventana deslizante de 512 tokens por capa local |
| Tipos de cuantizacion | 4-bit MLX (4,50 bits por peso, group size 64, modo affine); también existen builds de 8 bits y BF16 |
| Idiomas soportados | en, hi, bn, ta, te, mr, gu, kn, ml |
| Licencia | Compact Open Model License v1.0 (etiquetada como "other") |
| Formato de pesos | safetensors (librería MLX) |

## Arquitectura y entrenamiento

Terminus 1 es un transformer decoder-only de 1,7B parámetros con hidden size de 2048 y 28 capas. La atención combina ventanas deslizantes de 512 tokens con atención completa en un patrón de 7 bloques de cuatro capas (tres locales y una global), lo que reduce el coste de atención en contextos largos manteniendo capacidad de recuperación global. Cada capa usa 8 cabezas de consulta y 2 cabezas KV con dimensión de cabeza 256, e incorpora una puerta de salida sigmoide sobre la atención. El vocabulario tiene 65.536 tokens.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineamiento como RLHF o DPO. La model card no documenta innovaciones adicionales como decodificación especulativa o atención lineal. El modelo base se publica en BF16, y esta variante MLX 4-bit se obtiene por cuantización con group size 64 y modo affine, alcanzando 4,50 bits por peso.

## Capacidades

- Generación de texto y conversación multi-turno en inglés y ocho lenguas índicas.
- Razonamiento y respuesta a preguntas en contextos de hasta 512 tokens por ventana local, con capas globales intercaladas.
- Capacidad multilingüe con cobertura de hindi, bengalí, tamil, telugu, maratí, guyaratí, canarés y malabar.
- Generación de código y matemáticas: no documentada explícitamente en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.
- Modo "thinking": no documentado.

## Casos de uso

- Asistente conversacional local en Mac: con 917 MB de pesos y 1,06 GB de pico de memoria en un M2 de 8 GB, el modelo puede ejecutarse completamente en local para chat personal sin conexión, usando `mlx_lm.generate` o la API de Python de `mlx-lm`.
- Atención al cliente multilingüe en India: el modelo cubre inglés y ocho lenguas índicas, lo que permite gestionar consultas de usuarios en su idioma nativo sin modelos separados por lengua.
- Prototipado rápido en Apple Silicon: al ser una build MLX nativa, se integra en flujos de desarrollo en macOS con tiempos de carga bajos y sin necesidad de GPU dedicada.
- Clasificación y etiquetado de textos en lenguas índicas: el modelo puede usarse para tareas de extracción de información o resumen en corpus multilingües donde los modelos occidentales tienen cobertura limitada.
- Generación de respuestas en aplicaciones de bajo consumo: adecuado para dispositivos con 8 GB de RAM donde no caben modelos de 7B o superiores.
- Evaluación comparativa de cuantización: esta build sirve como referencia para medir la degradación de calidad frente al BF16 y al MLX 8-bit en tareas concretas.
- Educación e investigación: modelo pequeño y abierto (bajo licencia propia) para experimentos de fine-tuning y estudio de arquitecturas híbridas de atención.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta una comprobación de identidad con decodificación greedy ("I'm Terminus 1, an AI assistant developed by Compact Intelligence") y advierte de que, al ser una build cuantizada, las puntuaciones de benchmark diferirán ligeramente del BF16 de referencia.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 1,06 GB de pico en inferencia (medido en M2 de 8 GB); pesos de 917 MB.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4) con al menos 8 GB de memoria unificada.
- Cabe en GPU de consumo: sí, en Macs de 8 GB; no está pensado para GPUs NVIDIA (formato MLX).
- Opciones de despliegue: `mlx-lm` (librería oficial de MLX); para otros entornos existen builds GGUF (llama.cpp/Ollama) y ONNX en repositorios separados.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Terminus 1 MLX 4-bit | 1,7B | no disponible (ventana local 512) | 9 (en + 8 índicos) | Compact Open Model License v1.0 | HF (MLX, GGUF, ONNX, BF16) |
| Gemma 2 2B | 2,6B | 8K | multilingüe | Gemma License | HF, GGUF, MLX |
| Qwen2.5 1.5B | 1,5B | 32K | multilingüe (incluye hindi) | Apache 2.0 | HF, GGUF, MLX |
| SmolLM2 1.7B | 1,7B | 8K | inglés principalmente | Apache 2.0 | HF, GGUF |

Terminus 1 destaca por su cobertura de ocho lenguas índicas y por una licencia propia que no es Apache 2.0; en cambio, Qwen2.5 1.5B ofrece contexto mucho mayor (32K) y licencia Apache 2.0, y Gemma 2 2B tiene más parámetros y contexto de 8K. No se dispone de datos de benchmarks para comparar rendimiento real.

## Limitaciones y advertencias

- Build cuantizada a 4 bits: no es bit-idéntica al BF16; las puntuaciones de benchmark y la calidad de generación pueden degradarse ligeramente.
- Licencia "Compact Open Model License v1.0": no es una licencia estándar permisiva; es necesario revisar los términos del archivo LICENSE antes de uso comercial.
- Contexto efectivo limitado por la ventana deslizante de 512 tokens en las capas locales; el comportamiento en contextos muy largos no está documentado.
- Riesgo de alucinación inherente a modelos de 1,7B parámetros; no hay datos de evaluación que lo cuantifiquen.
- Sesgos: no documentados en la información disponible.
- Solo disponible en formato MLX para esta build; para GPUs NVIDIA hay que usar las builds GGUF u ONNX.
- Recuento de parámetros no verificado por Hugging Face.
- No hay información sobre tool calling, agentes ni modo de razonamiento explícito.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/compactintelligence-ai/Terminus-1-MLX-4bit
- Modelo base BF16: https://huggingface.co/compactintelligence-ai/Terminus-1
- Build GGUF: https://huggingface.co/compactintelligence-ai/Terminus-1-GGUF
- Build MLX BF16: https://huggingface.co/compactintelligence-ai/Terminus-1-MLX
- Build MLX 8-bit: https://huggingface.co/compactintelligence-ai/Terminus-1-MLX-8bit
- Build ONNX: https://huggingface.co/compactintelligence-ai/Terminus-1-ONNX
- Blog de investigación: https://compactintelligence.in/blog/terminus-1
- Repositorio GitHub: https://github.com/varun29-git/terminus-1
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Salvor-Hardin/Terminus-1
