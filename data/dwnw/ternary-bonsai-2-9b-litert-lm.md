# dwnw/Ternary-Bonsai-2-9B-litert-lm

## Resumen

Ternary Bonsai 2 9B es un modelo de visión-lenguaje de clase 9B desarrollado por Prism ML, derivado de Qwen/Qwen3.5-9B con la arquitectura sin cambios y pesos ternarios ({-1, 0, +1}) empaquetados en formato 2-bit. El repositorio aquí descrito es un port a LiteRT-LM del decodificador de texto, empaquetado como un único fichero `.litertlm` de 4,9 GB, pensado para inferencia on-device en dispositivos con recursos limitados.

El modelo original MLX ocupa 3,46 GB en disco (lenguaje + torre de visión), frente a los ~17,9 GB de la versión FP16 del lenguaje, lo que representa una reducción de aproximadamente 5x. Hereda del backbone híbrido de Qwen3.5-9B una ventana de contexto de 262.000 tokens, con 24 capas de atención lineal y 8 de atención completa. La licencia Apache 2.0 y el soporte de visión lo sitúan como candidato para aplicaciones multimodales en local.

La relevancia actual reside en la combinación de cuantización ternaria extrema (2-bit) con un modelo de 9B y contexto largo, algo poco común en el ecosistema open source, y en la disponibilidad de múltiples backends (MLX para Apple Silicon, GGUF para CUDA/CPU/llama.cpp y LiteRT-LM para móviles y edge).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido de atención (24 capas de atención lineal + 8 de atención completa), derivado de Qwen3.5-9B |
| Parametros totales | ~8,95B (lenguaje, 32 bloques, hidden 4096) + ~0,46B (torre de visión) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.000 tokens |
| Tipos de cuantizacion | Ternaria {-1, 0, +1} en MLX 2-bit affine (grupo 128); INT4 b128 con activaciones FP32 en el port LiteRT-LM; FP16 para la torre de visión |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (2-bit, grupo 128) + torre de visión FP16; GGUF en repositorio hermano; `.litertlm` en este repositorio |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B sin modificar la arquitectura: 32 bloques con dimensión oculta 4096, de los cuales 24 capas usan atención lineal y 8 atención completa, lo que permite sostener un contexto de 262.000 tokens con coste cuadrático reducido. La innovación principal es la cuantización ternaria: los pesos del lenguaje se almacenan como valores {-1, 0, +1} y se decodifican exactamente a esos valores, con una base de rotación Hadamard por bloques plegada en los pesos almacenados. El runtime aplica la transformación equivalente a las activaciones, de modo que la inferencia reproduce el comportamiento del modelo original.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El repositorio incluye una cabeza de predicción multi-token (MTP) de 0,14 GB en 4-bit para decodificación especulativa, validada con el runtime incluido sobre mlx-vlm 0.6.3 y no re-verificada en 0.7.8. El port LiteRT-LM aquí publicado cubre solo el decodificador de texto, en INT4 con grupo 128 y activaciones FP32, sin torre de visión.

## Capacidades

- Generación de texto y razonamiento con modo thinking activado por defecto (etiquetas think en la plantilla de chat).
- Comprensión de imágenes en el paquete MLX original mediante la torre de visión oficial en FP16 (pipeline `image-text-to-text`).
- Contexto largo de 262.000 tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Decodificación especulativa opcional mediante la cabeza MTP incluida en `mtp/`, con verificación por el modelo principal.
- Uso solo texto pasando cero imágenes en el paquete MLX.
- Servidor compatible con OpenAI vía `mlx_vlm.server`.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling y uso de agentes: no documentados explícitamente en la model card.

## Casos de uso

- Asistente multimodal on-device en Apple Silicon: el paquete MLX de 3,46 GB cabe en memoria unificada de portátiles y equipos de sobremesa con chip M, permitiendo consultas sobre imágenes sin conexión a la nube.
- Procesamiento de documentos largos: el contexto de 262.000 tokens permite resumir, extraer entidades o responder preguntas sobre contratos, informes o expedientes completos en una sola pasada.
- Edición de código con decodificación especulativa: la cabeza MTP acelera tareas de copia intensiva como reescrituras y parches de código, donde el borrador acierta con frecuencia y el modelo principal verifica cada token.
- Despliegue en móviles y edge con LiteRT-LM: el bundle `.litertlm` de 4,9 GB en INT4 está pensado para dispositivos Android y entornos LiteRT, útil en aplicaciones de texto en local sin GPU dedicada.
- Chat multi-turno con thinking controlado: desactivando thinking mediante `enable_thinking=False` se obtienen respuestas cortas con menor latencia, adecuadas para atención al cliente automatizada; con thinking activo se reservan al menos 8.192 tokens de salida.
- Servidor local compatible con OpenAI: `python -m mlx_vlm.server` expone el modelo como endpoint HTTP para integrarlo en pipelines internos de prototipado o evaluación.
- Análisis de imágenes en flujos de trabajo de accesibilidad: descripción de capturas o fotografías en local con la torre de visión, sin enviar datos a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria para el paquete MLX: 3,46 GB en disco (lenguaje 2-bit + visión FP16); requiere memoria unificada de Apple Silicon con Metal.
- VRAM para el port LiteRT-LM: fichero de 4,9 GB en INT4 b128 con activaciones FP32; pensado para dispositivos edge y móviles.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) para MLX; CUDA y CPU mediante los paquetes GGUF del repositorio hermano; LiteRT-LM para aceleradores compatibles en Android y edge.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con al menos 8 GB de memoria unificada para el paquete MLX; en GPU NVIDIA de consumo se debe usar la variante GGUF.
- Opciones de despliegue: `mlx-vlm` 0.7.8 o superior (carga nativa con `model_type: prism_hadamard_qwen35`), `mlx_vlm.server` como servidor OpenAI-compatible, loader incluido en `runtime/` para versiones antiguas de mlx-vlm, llama.cpp sobre Metal con los GGUF, y LiteRT-LM para el bundle `.litertlm`. `mlx-lm` 0.32.0 todavía no carga este paquete.
- Latencia y throughput: no disponibles. La model card indica que la decodificación especulativa con MTP es aproximadamente igual de rápida o ligeramente más lenta que la decodificación plana en chat general, y más rápida en tareas de copia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary Bonsai 2 9B (este) | ~8,95B + 0,46B visión | 262.000 | Ternaria 2-bit / INT4 | Apache 2.0 | MLX, GGUF, LiteRT-LM |
| Qwen/Qwen3.5-9B (base) | ~9B | 262.000 | FP16/BF16 y cuantizaciones estándar | Apache 2.0 | Hugging Face |
| Ternary-Bonsai-2-9B-gguf | ~8,95B + 0,46B visión | 262.000 | Ternaria 2-bit en GGUF | Apache 2.0 | Hugging Face (repositorio hermano) |

El modelo base Qwen3.5-9B ofrece la misma arquitectura y contexto en FP16 (~17,9 GB), por lo que Ternary Bonsai 2 9B reduce el espacio en disco aproximadamente 5x a cambio de una cuantización agresiva. El repositorio GGUF del mismo autor cubre CUDA, CPU y llama.cpp sobre Metal, mientras que este repositorio cubre LiteRT-LM para edge.

## Limitaciones y advertencias

- El port LiteRT-LM de este repositorio contiene solo el decodificador de texto: no incluye la torre de visión ni la cabeza MTP del paquete MLX original.
- La decodificación greedy con thinking activado puede quedarse atascada razonando en algunos prompts; se recomienda muestreo explícito con los parámetros indicados.
- El modo thinking puede consumir más de 3.000 tokens incluso en prompts simples; se deben reservar al menos 8.192 tokens de salida o desactivar thinking.
- `mlx-lm` 0.32.0 no puede cargar el paquete; es necesario `mlx-vlm` 0.7.8 o superior o el loader de `runtime/`.
- La cabeza MTP se validó con mlx-vlm 0.6.3 y no se ha re-verificado en 0.7.8.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al derivar de Qwen3.5-9B, hereda los sesgos del modelo base.
- Idiomas soportados: no disponibles en la model card.
- Licencia Apache 2.0, permisiva para uso comercial, siguiendo el modelo base.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/dwnw/Ternary-Bonsai-2-9B-litert-lm
- Repositorio GGUF: https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-gguf
- Demo y ejemplos: https://github.com/PrismML-Eng/Bonsai-demo
- Web de Prism ML: https://prismml.com
- Discord de Prism ML: https://discord.gg/prismml
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
