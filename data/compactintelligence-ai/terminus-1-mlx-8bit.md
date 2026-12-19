# compactintelligence-ai/Terminus-1-MLX-8bit

## Resumen

Terminus 1 MLX 8-bit es una cuantización en 8 bits del modelo Terminus 1, desarrollado por Compact Intelligence, empaquetada en formato MLX para su ejecución en Apple Silicon. Terminus 1 es un modelo de lenguaje de 1,7 mil millones de parámetros con una arquitectura híbrida de atención por ventana deslizante y atención completa, orientado a generación de texto y conversación con soporte para nueve idiomas, incluyendo inglés y ocho idiomas índicos (hindi, bengalí, tamil, telugu, maratí, guyaratí, canarés y malabar).

Esta variante de 8 bits reduce el peso de los pesos a 1,7 GB y un pico de memoria de 1,92 GB, lo que permite ejecutarlo en Macs con 16 GB de RAM o más con una pérdida de calidad mínima respecto al modelo BF16 de referencia (3,4 GB). Es relevante porque ofrece un equilibrio entre fidelidad numérica y consumo de memoria en hardware de consumo de Apple, con una licencia abierta propia (Compact Open Model License v1.0) y disponibilidad en múltiples formatos (BF16, GGUF, MLX, ONNX).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 28 capas (7 bloques de [3 ventana deslizante + 1 atención completa]) |
| Parámetros totales | 1,7B |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana deslizante de 512 tokens por capa) |
| Tipos de cuantización | 8-bit MLX (8,50 bits por peso, group size 64, modo affine); el modelo base ofrece también 4-bit, BF16, GGUF y ONNX |
| Idiomas soportados | inglés, hindi, bengalí, tamil, telugu, maratí, guyaratí, canarés, malabar |
| Licencia | Compact Open Model License v1.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

Terminus 1 emplea una arquitectura transformer con 28 capas organizadas en 7 bloques que alternan tres capas de atención de ventana deslizante (512 tokens) con una capa de atención completa. El tamaño oculto es de 2048, con 8 cabezas de consulta, 2 cabezas KV, dimensión de cabeza de 256 y una puerta de salida sigmoidea en la atención. El vocabulario es de 65.536 tokens. Esta combinación de atención local y global busca reducir el coste computacional de la atención en secuencias largas manteniendo acceso a contexto global en capas intercaladas.

No se ha proporcionado información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detallan innovaciones adicionales como decodificación especulativa. La cuantización en 8 bits utiliza group size 64 y modo affine, con 8,50 bits por peso efectivos, lo que según el autor mantiene una generación coherente y supera la comprobación de identidad, aunque no es bit-idéntica al modelo BF16.

## Capacidades

- Generación de texto y conversación multi-turno en inglés y ocho idiomas índicos.
- Razonamiento y respuesta a preguntas en contexto conversacional.
- Capacidad multilingüe nativa para hindi, bengalí, tamil, telugu, maratí, guyaratí, canarés y malabar, además de inglés.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (modo de razonamiento, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente en idiomas índicos: el modelo puede gestionar conversaciones multi-turno en hindi, bengalí, tamil y otros idiomas índicos, lo que lo hace adecuado para despliegues en mercados del sur de Asia con hardware Apple Silicon de gama media.
- Asistentes locales en Mac: con 1,92 GB de pico de memoria, puede ejecutarse en un Mac con 16 GB de RAM para asistentes personales offline sin depender de la nube.
- Generación de contenido multilingüe: redacción de textos y resúmenes en inglés y en los ocho idiomas índicos soportados para aplicaciones editoriales o de localización.
- Prototipado rápido en Apple Silicon: gracias a la integración con `mlx-lm`, se puede cargar y ejecutar con unas pocas líneas de Python para experimentar con prompts y evaluar calidad antes de pasar a producción.
- Educación y tutoría en idiomas regionales: respuestas conversacionales en idiomas índicos para plataformas educativas con requisitos de privacidad y ejecución local.
- Evaluación comparativa de cuantizaciones: como build de referencia de 8 bits, sirve para medir la degradación frente a BF16 en tareas concretas antes de decidir el despliegue en 4 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 1,7 GB de pesos y 1,92 GB de pico de memoria en un M2 de 8 GB según el autor.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra); no está pensado para GPU NVIDIA por el formato MLX.
- Cabe en GPU de consumo: sí, en Macs con 8 GB o más (el build de 4 bits ocupa 917 MB y 1,06 GB de pico; el de 8 bits requiere 16 GB o más según el autor para mayor comodidad).
- Opciones de despliegue: `mlx-lm` (librería oficial para MLX); el modelo base dispone de builds GGUF (llama.cpp), ONNX y BF16.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Terminus 1 MLX 8-bit | 1,7B | no disponible (ventana 512) | 9 (inglés + 8 índicos) | Compact Open Model License v1.0 | MLX safetensors |
| Terminus 1 BF16 | 1,7B | no disponible (ventana 512) | 9 | Compact Open Model License v1.0 | safetensors |
| Terminus 1 MLX 4-bit | 1,7B | no disponible (ventana 512) | 9 | Compact Open Model License v1.0 | MLX safetensors |
| Terminus 1 GGUF | 1,7B | no disponible (ventana 512) | 9 | Compact Open Model License v1.0 | GGUF |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Al ser una cuantización en 8 bits, no es bit-idéntica al modelo BF16; las puntuaciones de benchmarks pueden diferir ligeramente respecto a la referencia.
- La ventana deslizante de 512 tokens por capa limita el contexto efectivo en capas locales; no se especifica la longitud de contexto total soportada.
- No hay información sobre sesgos conocidos ni sobre tasas de alucinación.
- La licencia Compact Open Model License v1.0 es una licencia propia; es necesario revisar sus términos para uso comercial antes de desplegar en producción.
- El formato MLX está restringido a Apple Silicon; para otros entornos debe usarse el build GGUF, ONNX o BF16 del modelo base.
- El modelo está orientado a texto; no se documentan capacidades de visión, audio ni tool calling.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/compactintelligence-ai/Terminus-1-MLX-8bit
- Modelo base BF16: https://huggingface.co/compactintelligence-ai/Terminus-1
- Build GGUF: https://huggingface.co/compactintelligence-ai/Terminus-1-GGUF
- Build MLX (BF16): https://huggingface.co/compactintelligence-ai/Terminus-1-MLX
- Build MLX 4-bit: https://huggingface.co/compactintelligence-ai/Terminus-1-MLX-4bit
- Build ONNX: https://huggingface.co/compactintelligence-ai/Terminus-1-ONNX
- Demo (Space): https://huggingface.co/spaces/Salvor-Hardin/Terminus-1
- Blog de investigación: https://compactintelligence.in/blog/terminus-1
- Repositorio GitHub: https://github.com/varun29-git/terminus-1
