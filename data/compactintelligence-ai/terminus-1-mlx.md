# compactintelligence-ai/Terminus-1-MLX

## Resumen

Terminus-1-MLX es la conversión a formato MLX (Apple Silicon / Metal) de Terminus 1, un modelo de lenguaje de 1.700 millones de parámetros desarrollado por compactintelligence-ai. Se trata de un modelo de generación de texto conversacional con arquitectura propia denominada Spark2_5, que combina atención de ventana deslizante con atención completa en un patrón de 3 capas deslizantes por cada capa de atención completa, lo que reduce el coste computacional en contextos largos. El modelo base está entrenado y afinado para conversación multilingüe, con soporte declarado para ocho idiomas: inglés, hindi, bengalí, tamil, telugu, maratí, guyaratí y canarés.

La relevancia de esta variante MLX radica en que permite ejecutar el modelo de forma nativa en GPU de Apple Silicon (Metal) sin necesidad de CUDA, con builds cuantizados de 4 y 8 bits que reducen el peso a 917 MB y 1,7 GB respectivamente, haciendo viable la inferencia en Macs de 8 GB de memoria unificada. El repositorio principal contiene los pesos de referencia en BF16 (3,4 GB) y requiere copiar manualmente el archivo `spark2_5.py` al directorio de modelos de `mlx-lm`, ya que la arquitectura no está integrada de serie en la librería.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Spark2_5 (transformer híbrido con atención de ventana deslizante y atención completa) |
| Parametros totales | 1.707.657.216 (1,7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explícita; ventana deslizante de 512 tokens |
| Tipos de cuantizacion | BF16 (este repo), 8-bit, 4-bit (repos separados) |
| Idiomas soportados | en, hi, bn, ta, te, mr, gu, kn |
| Licencia | Compact Open Model License v1.0 (license: other) |
| Formato de pesos | safetensors (MLX), con builds GGUF y ONNX en repos hermanos |

## Arquitectura y entrenamiento

Terminus 1 emplea la arquitectura Spark2_5, un transformer de 28 capas organizadas en 7 bloques de 4 capas cada uno, donde cada bloque contiene 3 capas de atención de ventana deslizante (512 tokens) seguidas de 1 capa de atención completa. El tamaño oculto es de 2048, con 8 cabezas de consulta, 2 cabezas KV (GQA) y dimensión de cabeza de 256, además de una puerta de salida sigmoidea en la atención. El vocabulario es de 65.536 tokens. Este diseño híbrido reduce el coste cuadrático de la atención en secuencias largas manteniendo capacidad de recuperación global en las capas de atención completa.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo base (compactintelligence-ai/Terminus-1) fue afinado para conversación, y esta variante MLX es una conversión directa del BF16 a formato MLX para Metal, sin cambios en los pesos. La model card indica que el modo de razonamiento (etiquetas think) funciona correctamente y que la identidad del modelo se verifica en inglés e hindi.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y siete idiomas de la India (hindi, bengalí, tamil, telugu, maratí, guyaratí, canarés).
- Modo de razonamiento explícito mediante etiquetas think, activable o desactivable en la plantilla de chat (`enable_thinking`).
- Inferencia nativa en Apple Silicon mediante MLX y Metal.
- Capacidad de atención con ventana deslizante de 512 tokens, adecuada para contextos moderados.
- No se documentan capacidades de tool calling, function calling, visión, audio ni agentes multi-paso en la información disponible.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse íntegramente en un Mac con 8 GB de memoria unificada usando el build de 4 bits (917 MB), gestionando conversaciones multi-turno en inglés e hindi sin conexión a la nube.
- Prototipado de aplicaciones multilingües para el mercado indio: con soporte para ocho idiomas, es adecuado para chatbots de atención al cliente en hindi, tamil o telugu en entornos de desarrollo con Apple Silicon.
- Investigación sobre arquitecturas híbridas de atención: la combinación de ventana deslizante de 512 tokens con atención completa en un patrón 3:1 permite estudiar el equilibrio entre coste y capacidad de recuperación en secuencias largas.
- Evaluación de cuantización en MLX: los builds de 4 y 8 bits permiten comparar la degradación de calidad frente al BF16 de referencia en tareas de generación conversacional.
- Generación de texto en dispositivos con recursos limitados: el build de 4 bits con 1,06 GB de pico de memoria es viable en Macs de 8 GB, útil para demos y aplicaciones de escritorio.
- Fine-tuning ligero en Apple Silicon: al ser un modelo de 1,7B en MLX, puede servir como base para ajuste con LoRA en hardware de Apple, aunque no se documenta soporte oficial de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 3,5 GB de pico para BF16 (este repo), 1,92 GB para 8-bit, 1,06 GB para 4-bit.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con Metal; no aplica a GPU NVIDIA o AMD.
- Cabe en consumer GPU: sí, en Macs con 8 GB de memoria unificada usando el build de 4 bits; 16 GB o más para 8-bit y BF16.
- Opciones de despliegue: `mlx-lm` (requiere copiar `spark2_5.py` al directorio de modelos de la librería), y builds alternativos en GGUF (llama.cpp) y ONNX en repos hermanos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Terminus-1-MLX | 1,7B | ventana deslizante 512 (contexto total no disponible) | 8 (en + 7 idiomas de India) | Compact Open Model License v1.0 | MLX, GGUF, ONNX, BF16 |
| Alternativas de ~1-2B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables documentados en la información proporcionada para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- La arquitectura Spark2_5 no está integrada en `mlx-lm`; es necesario copiar manualmente `spark2_5.py` al directorio de modelos, lo que añade fricción al despliegue y puede romperse con actualizaciones de la librería.
- La ventana deslizante de 512 tokens limita la recuperación de información en contextos largos, aunque las capas de atención completa mitigan parcialmente este efecto.
- No hay datos publicados de benchmarks, por lo que el rendimiento real frente a modelos de tamaño similar no está verificado de forma independiente.
- La licencia "Compact Open Model License v1.0" es de tipo "other"; deben revisarse los términos exactos en el archivo LICENSE antes de uso comercial.
- Riesgo de alucinación no cuantificado; al ser un modelo de 1,7B, la fiabilidad en tareas factuales y de razonamiento complejo es previsiblemente limitada.
- Sesgos conocidos no documentados en la información disponible.
- Solo se ha verificado la identidad del modelo en inglés e hindi; el resto de idiomas declarados no cuenta con verificación explícita en la model card.
- El repositorio tiene 231 descargas y 0 likes, lo que indica una adopción muy baja y poca validación comunitaria.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/compactintelligence-ai/Terminus-1-MLX
- Modelo base BF16: https://huggingface.co/compactintelligence-ai/Terminus-1
- Build GGUF: https://huggingface.co/compactintelligence-ai/Terminus-1-GGUF
- Build ONNX: https://huggingface.co/compactintelligence-ai/Terminus-1-ONNX
- Build MLX 4-bit: https://huggingface.co/compactintelligence-ai/Terminus-1-MLX-4bit
- Build MLX 8-bit: https://huggingface.co/compactintelligence-ai/Terminus-1-MLX-8bit
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Salvor-Hardin/Terminus-1
- Blog de investigación: https://compactintelligence.in/blog/terminus-1
- Repositorio GitHub: https://github.com/varun29-git/terminus-1
