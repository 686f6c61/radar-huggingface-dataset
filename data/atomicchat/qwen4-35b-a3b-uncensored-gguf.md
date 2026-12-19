# AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF es una recopilación de cuantizaciones GGUF de Qwen4-35B-A3B, el modelo multimodal de Qwen (Alibaba) de 35.000 millones de parámetros totales con 3.000 millones activos (arquitectura MoE), editado por AtomicChat para eliminar los mecanismos de rechazo mediante abliteration. El repositorio ofrece dos versiones (v1.8 original y v6 con Repair LoRA) y ocho formatos de cuantización AD (desde IQ2_XXS hasta NVFP4/BF16 en safetensors), además de una variante MLX de 4 bits para Apple Silicon.

La relevancia de esta ficha radica en que el modelo base es un MoE multimodal de última generación (pipeline image-text-to-text) que, al tener solo 3.000 millones de parámetros activos, se puede ejecutar en hardware de consumo con cuantizaciones agresivas, manteniendo una calidad de razonamiento y visión notable. La versión "uncensored" elimina las restricciones de contenido del modelo original, lo que lo hace útil para investigación y aplicaciones que requieren respuestas sin filtros, pero también introduce riesgos importantes de seguridad y cumplimiento que se detallan más abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | AD-IQ2_XXS, AD-IQ2_XS, AD-IQ3_S, AD-IQ4_XS, BF16, FP8, NVFP4 (safetensors) y MLX 4-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), safetensors, MLX |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, lo que permite un coste computacional de inferencia comparable a un modelo denso de 3B pero con capacidad de representación de 35B. El pipeline declarado es image-text-to-text, por lo que incorpora un codificador visual y es capaz de procesar imágenes junto con texto. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original.

La edición de AtomicChat aplica abliteration (una técnica de edición de pesos que elimina la dirección de activación asociada al rechazo de contenido) y cuantización con imatrix para preservar la calidad en los formatos de baja precisión. La versión v6 introduce un Repair LoRA independiente que, según el autor, reduce un 19,1 % los tokens de salida y un 17,1 % el tiempo de ejecución en 2.400 ejecuciones emparejadas frente a la v1.8. También se ofrecen GGUFs con una tabla n-gram separada. No se especifican innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de contexto no especificada.
- Procesamiento multimodal image-text-to-text: interpretación de imágenes y preguntas visuales.
- Generación y edición de código, con soporte para tool calling y function calling (heredado del modelo base Qwen4).
- Razonamiento de varios pasos y uso en agentes, aunque el modo "thinking" no está confirmado en la documentación disponible.
- Capacidades multilingües: no se detallan los idiomas soportados.
- Respuestas sin filtros de contenido (abliteration), lo que permite temas que el modelo original rechazaría.

## Casos de uso

- **Atención al cliente automatizada**: el modelo puede gestionar conversaciones multi-turno con contexto largo y, al ser multimodal, también interpretar capturas o documentos enviados por el usuario; su tamaño activo de 3B permite desplegarlo en servidores modestos.
- **Análisis de documentos e imágenes en local**: para pipelines de extracción de información de facturas, tickets o capturas de pantalla, el modelo procesa imagen y texto conjuntamente sin salir del entorno del usuario.
- **Generación de código en producción**: el soporte de tool calling y el tamaño MoE lo hacen adecuado para integrarse en pipelines de CI/CD que generan parches o revisan código, con la ventaja de ejecutarse en hardware propio.
- **Investigación en seguridad de IA**: la versión abliterated permite estudiar el comportamiento de modelos sin mecanismos de rechazo, útil para analizar sesgos, jailbreaks y alineación.
- **Asistentes de escritorio con privacidad**: al ejecutarse con llama.cpp o Atomic Chat en una GPU de consumo, se puede ofrecer un asistente multimodal sin enviar datos a la nube.
- **Generación de contenido creativo sin restricciones**: escritura de ficción, guiones o material editorial que el modelo original filtraría, con la advertencia de revisión humana obligatoria.
- **Prototipado rápido de agentes multimodales**: la disponibilidad de cuantizaciones desde IQ2_XXS hasta BF16 permite iterar en portátiles y escalar a servidores sin cambiar de modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta métricas comparativas internas entre versiones: en 2.400 ejecuciones emparejadas, la v6 con Repair LoRA usó un 19,1 % menos de tokens de salida y tardó un 17,1 % menos que la v1.8.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma oficial; el recuento de parámetros no está verificado y no se debe inferir el tamaño de pesos a partir de él. El repositorio completo ocupa 1072 GB por incluir todas las cuantizaciones y versiones.
- **GPU recomendadas**: no especificadas por el autor. Por el tamaño activo de 3B, las cuantizaciones IQ2/IQ3/IQ4 son las candidatas para GPU de consumo (RTX 4090, 3090, 4080); las versiones BF16/FP8/NVFP4 requieren GPUs de数据中心 (A100, H100) o múltiples tarjetas.
- **Cabe en consumer GPU**: sí, en principio con las cuantizaciones más bajas (IQ2_XXS a IQ4_XS), aunque no hay cifras oficiales de VRAM.
- **Opciones de despliegue**: llama.cpp (formato nativo GGUF), Atomic Chat, y MLX para Apple Silicon (variante 4-bit). No se mencionan vLLM, Ollama ni TGI.
- **Latencia y throughput**: no disponibles; solo la mejora relativa del 17,1 % en tiempo de la v6 frente a la v1.8.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B Uncensored (este) | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF, safetensors, MLX |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors |
| Qwen3.8-27B (referenciado por AtomicChat) | 27B | no disponible | no disponible | GGUF |
| Modelos MoE de ~30-35B de otros fabricantes | ~30-35B | no disponible | variable | variable |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- **Sesgos y contenido dañino**: la abliteration elimina los mecanismos de rechazo, por lo que el modelo puede generar contenido ilegal, dañino o sesgado sin filtros; requiere supervisión humana y políticas de uso estrictas.
- **Riesgo de alucinación**: no hay datos de evaluación; como todo LLM, puede inventar hechos, y la edición de pesos puede degradar la coherencia en temas sensibles.
- **Limitaciones de contexto e idioma**: no se especifican ni la ventana de contexto ni los idiomas soportados.
- **Licencia**: Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado recae en el desplegador; conviene revisar la licencia del modelo base Qwen4-35B-A3B.
- **Caveats de producción**: el recuento de parámetros no está verificado; el repositorio de 1072 GB obliga a descargar solo los shards necesarios; las versiones v1.8 y v6 comparten nombres de fichero y deben guardarse en carpetas separadas; no hay benchmarks públicos que avalen la calidad tras la abliteration.
- **Formato GGUF**: pensado para llama.cpp y Atomic Chat; no hay soporte documentado para vLLM o TGI.

## Enlaces

- Hugging Face: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Colección Uncensored: https://huggingface.co/collections/AtomicChat/qwen4-35b-a3b-uncensored-6b12666ecac890776f865b5d
- Variante MLX 4-bit: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-4bit
- Repair LoRA (v6): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/resolve/v6/Qwen4-35B-A3B-Uncensored-Repair-LoRA.gguf
- Repositorio Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X/Twitter: https://x.com/atomic_chat_hq
- API gratuita: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
