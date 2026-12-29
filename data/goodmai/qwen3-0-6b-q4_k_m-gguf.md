# goodmai/Qwen3-0.6B-Q4_K_M-GGUF

## Resumen

goodmai/Qwen3-0.6B-Q4_K_M-GGUF es una cuantización GGUF en formato Q4_K_M del modelo Qwen/Qwen3-0.6B-FP8, generada con la herramienta Basalt (commit `812d08b2`) y verificada mediante el control "Gate C" (identificador `quant-matrix-1779-v026`). El modelo subyacente pertenece a la familia Qwen3 de Alibaba y cuenta con 751.632.384 parámetros según los metadatos del Hub, lo que lo sitúa en la categoría de modelos pequeños para generación de texto conversacional.

La relevancia de esta publicación radica en su orientación a Apple Silicon y a despliegues locales con muy poca memoria: la model card reporta un pico de GPU de 1,159 GB durante la conversión y velocidades de 136,64 tok/s en decodificación y 963,91 tok/s en prefill, con 22.848 aciertos de kernels nativos y cero fallbacks. El repositorio ocupa 1,0 GB.

Se trata de una publicación con 0 descargas y 0 likes en el momento de la consulta, creada y actualizada el 2026-12-29. La model card no proporciona datos sobre licencia, idiomas soportados ni benchmarks, por lo que esos apartados se documentan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3); detalles de capas y atención no disponibles |
| Parametros totales | 751.632.384 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (cuantización de 4 bits en formato K_M); el modelo base es FP8 |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | GGUF |
| Libreria | gguf |
| Modelo base | Qwen/Qwen3-0.6B-FP8 |
| Tamano del repositorio | 1,0 GB |
| Pipeline | text-generation |
| Tags | gguf, qwen3, basalt, apple-silicon, quantization, text-generation, conversational, endpoints_compatible |

## Arquitectura y entrenamiento

El modelo es una conversión cuantizada, no un entrenamiento desde cero. Parte de `Qwen/Qwen3-0.6B-FP8` (revisión `e5be08033360`) y aplica cuantización Q4_K_M, un esquema GGUF de 4 bits con mezcla de cuantizaciones por bloque (Q4_K para la mayoría de tensores y Q6_K para algunos críticos). La conversión se realizó con Basalt y tardó 6,02 s según la model card.

La model card indica que la verificación "Gate C" se superó con 22.848 aciertos de kernels nativos, 0 fallbacks y `silent_fallback: false`, lo que sugiere que las operaciones de la cuantización se ejecutaron con kernels optimizados para el backend objetivo (Apple Silicon). No se documentan datos de entrenamiento, composición del dataset, ni técnicas de alineación como RLHF o DPO; esa información corresponde al modelo base Qwen3 y no se incluye en esta ficha.

## Capacidades

- Generación de texto conversacional en un solo turno y multiturno (tag `conversational`).
- Compatible con endpoints de inferencia (`endpoints_compatible`).
- Ejecución local en Apple Silicon con kernels nativos, según la model card.
- Razonamiento y modo "thinking": el modelo base Qwen3 lo soporta, pero la model card de esta cuantización no documenta su comportamiento con etiquetas think.
- Soporte de tool calling, agentes y capacidades multilingües: no documentado en esta model card (corresponde al modelo base).

## Casos de uso

- Asistente conversacional local en Mac con Apple Silicon: el pico de GPU de 1,159 GB permite ejecutar el modelo en equipos con memoria unificada modesta, gestionando diálogos en local sin conexión.
- Prototipado rápido de aplicaciones de texto: el tamaño de 751 M de parámetros y el formato GGUF facilitan ciclos de iteración cortos en portátiles.
- Clasificación y extracción de información en pipelines ligeros: con 136,64 tok/s en decodificación, es viable procesar lotes pequeños de texto en tiempo casi interactivo.
- Generación de respuestas en asistentes embebidos: el formato Q4_K_M reduce el peso a ~1 GB, adecuado para integrarse en aplicaciones de escritorio o CLIs.
- Evaluación comparativa de cuantizaciones: sirve como referencia Q4_K_M frente a otras cuantizaciones del mismo Qwen3-0.6B (Q5, Q8, FP8) para medir degradación de calidad.
- Pruebas de compatibilidad GGUF: útil para validar runtimes que consumen GGUF (llama.cpp, Ollama, etc.) con un modelo pequeño y de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros). La model card solo reporta métricas de la conversión:

| Metrica | Valor |
|---|---|
| Tiempo de conversion | 6,02 s |
| Decode | 136,64 tok/s |
| Prefill | 963,91 tok/s |
| Pico de GPU | 1,159 GB |
| Aciertos de kernels nativos | 22.848 |
| Fallbacks | 0 |
| Silent fallback | false |

## Requisitos de hardware

- VRAM estimada: aproximadamente 1 GB en inferencia con Q4_K_M (el pico de GPU medido en conversión es 1,159 GB).
- GPU recomendadas: Apple Silicon (según los tags `apple-silicon` y `basalt`); no se documentan datos para NVIDIA.
- Cabe en GPU de consumo: sí, en cualquier GPU con ≥2 GB de VRAM, y en Mac con memoria unificada de 8 GB o superior.
- Opciones de despliegue: llama.cpp (formato GGUF), Ollama, y servidores compatibles con GGUF; el tag `endpoints_compatible` sugiere despliegue vía API.
- Latencia y throughput: decode 136,64 tok/s y prefill 963,91 tok/s en el entorno de verificación de Basalt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| goodmai/Qwen3-0.6B-Q4_K_M-GGUF | 751.632.384 | No disponible | No disponible | GGUF Q4_K_M | Hugging Face |
| Qwen/Qwen3-0.6B-FP8 (base) | 751.632.384 | No disponible | No disponible | FP8 | Hugging Face |
| Otras cuantizaciones Qwen3-0.6B (Q5, Q8) | 751.632.384 | No disponible | No disponible | GGUF | Hugging Face |

## Limitaciones y advertencias

- Licencia no disponible en la model card: verificar la licencia del modelo base Qwen/Qwen3-0.6B-FP8 antes de uso comercial.
- Idiomas soportados no documentados en esta ficha.
- No hay benchmarks publicados: no se puede evaluar la degradación de calidad introducida por Q4_K_M frente al FP8 base.
- Riesgo de alucinación inherente a modelos de 0,6 B de parámetros; adecuado para tareas simples, no para razonamiento complejo.
- Modelo con 0 descargas y 0 likes: sin validación comunitaria todavía.
- La cuantización Q4_K_M puede afectar a tareas sensibles a precisión numérica (código, matemáticas).
- La model card no documenta el comportamiento con tool calling ni con etiquetas think en esta cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/goodmai/Qwen3-0.6B-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-FP8
- Basalt (herramienta de cuantización): https://github.com/goodmai/basalt
