# Lwei3341/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B Uncensored es una versión modificada del modelo multimodal Qwen4-35B-A3B de Alibaba, publicada por el usuario Lwei3341 y cuantizada por AtomicChat. Se trata de un derivado "abliterated" (sin rechazos) que elimina las respuestas de negativa del modelo original mediante técnicas de abliteration, manteniendo la arquitectura Mixture-of-Experts (MoE) del modelo base con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token.

El modelo está distribuido exclusivamente en formato GGUF para su uso con llama.cpp y la aplicación Atomic Chat, con cuantizaciones que van desde 23 GB hasta 60 GB. Incluye además adaptadores LoRA opcionales de reparación (rank-8) y una tabla n-gram separada para decodificación especulativa. La licencia declarada es Apache 2.0.

Es relevante para quienes necesitan un modelo multimodal local sin restricciones de contenido, aunque plantea serias advertencias éticas y de seguridad. El repositorio tiene 517,5 GB de tamaño total y, en el momento de la consulta, cero descargas y cero likes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), multimodal image-text-to-text |
| Parámetros totales | 35.000 millones (según nombre; el dato de safetensors del repo indica 26.817.024, probablemente recuento parcial) |
| Parámetros activos | Aproximadamente 3.000 millones (A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF: AD-IQ2_XS, AD-IQ4_XS y otras hasta 8 variantes; además BF16, NVFP4 y FP8 en safetensors del repo de AtomicChat |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), safetensors (BF16, NVFP4, FP8) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que permite un coste de inferencia cercano al de un modelo denso de 3B pese a la capacidad total. Es multimodal (procesa imagen y texto). Sobre este base, AtomicChat aplica abliteration para eliminar los comportamientos de rechazo, y publica un adaptador LoRA de reparación de rango 8 (v6) que corrige degradaciones introducidas por la abliteration.

El proceso de cuantización usa imatrix (importance matrix) y una tabla n-gram separada en el segundo shard (`per_layer_token_embd.weight`) para decodificación especulativa. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento multi-paso (MMLU-Pro, MATH-500, BIG-Bench Hard evaluados).
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Razonamiento matemático (MATH-500).
- Modo de razonamiento con etiquetas think y "high reasoning effort" configurable.
- Ejecución local en llama.cpp y Atomic Chat.
- Soporte de adaptadores LoRA en tiempo de carga.
- Decodificación especulativa mediante tabla n-gram separada.
- Comportamiento sin rechazos (uncensored) por diseño.
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente: no disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: permite estudiar cómo responde un modelo sin salvaguardas frente a prompts dañinos, comparándolo con el original (que rechazó 19 de 20 prompts dañinos en las pruebas del autor).
- Generación creativa sin restricciones: escritura de ficción con temáticas sensibles donde el modelo base rechazaría.
- Evaluación de cuantizaciones: el repo ofrece múltiples niveles (IQ2_XS a IQ4_XS, BF16, FP8, NVFP4) para medir el impacto de la compresión en calidad.
- Despliegue local en hardware de consumo: las cuantizaciones de 23 GB caben en GPUs de 24 GB, útil para prototipado offline.
- Procesamiento multimodal local: análisis de imágenes y texto sin enviar datos a la nube.
- Benchmarking de decodificación especulativa: la tabla n-gram separada permite medir aceleraciones en llama.cpp.
- Reproducción de experimentos: el autor publica métricas pareadas con semilla 42 y límite de 2.048 tokens, facilitando la replicabilidad.

## Benchmarks y rendimiento

Datos del autor sobre AD-IQ4_XS en 300 tareas pareadas (A100 PCIe 40 GB, semilla 42, high reasoning effort, límite 2.048 tokens):

| Métrica | Anterior AD-IQ4_XS | v6 + repair |
|---|---:|---:|
| Tokens generados medios | 646,7 | 523,2 |
| Segundos hasta completar | 6,45 | 5,35 |
| Respuestas que alcanzan el límite | 32/300 | 15/300 |
| MMLU-Pro correctas | 103/140 | 107/140 |
| MATH-500 correctas (subconjunto entero) | 94/100 | 94/100 |
| BIG-Bench Hard correctas (6 tareas) | 59/60 | 58/60 |
| Total correctas | 256/300 | 259/300 |

Intervalos bootstrap del 95 %: ahorro de 84-166 tokens y 0,71-1,52 segundos por tarea. Diferencia de precisión +1,0 pp (intervalo −2,3 a +4,3). La proporción de spans repetidos de 16 tokens cayó del 0,216 % al 0,127 %. No hay benchmarks publicados para las demás cuantizaciones.

## Requisitos de hardware

- VRAM estimada: desde ~23 GB (AD-IQ2_XS) hasta ~60 GB (cuantizaciones mayores); BF16 requiere aproximadamente 70 GB.
- GPU recomendadas: A100 40 GB (usadas en las pruebas del autor, dos unidades), H100, o GPUs con 24 GB para las cuantizaciones pequeñas.
- Cabe en GPU de consumo: sí, las cuantizaciones de 23 GB en RTX 3090/4090 (24 GB); las mayores requieren 48-80 GB.
- Despliegue: llama.cpp (llama-server), Atomic Chat, API vía aimlapi.com.
- Latencia: 5,35 s de media por tarea en AD-IQ4_XS con dos A100 (datos del autor); throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 35B/3B activos | No disponible | Apache 2.0 | Safetensors | Rechaza prompts dañinos |
| Qwen4-35B-A3B Uncensored (este) | 35B/3B activos | No disponible | Apache 2.0 | GGUF, safetensors | Sin rechazos, LoRA de reparación |
| Alternativas abliterated de la familia Qwen | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos abliterated comparables en la información proporcionada.

## Limitaciones y advertencias

- Eliminación deliberada de salvaguardas: el modelo no rechaza prompts dañinos, lo que plantea riesgos éticos y legales.
- Riesgo elevado de alucinación y de contenido dañino en producción.
- La abliteration degrada la calidad; el LoRA de reparación solo mitiga parcialmente (precisión +1,0 pp con intervalo que incluye cero).
- Idiomas soportados no documentados.
- Longitud de contexto no especificada.
- El modelo base es Qwen4-35B-A3B; verificar la licencia Apache 2.0 del original para uso comercial.
- Repositorio con cero descargas: poca validación comunitaria.
- El dato de safetensors (26.817.024) no coincide con el nombre (35B); posible recuento parcial o error.
- Requiere descargar varios shards; el shard 2 contiene solo la tabla n-gram.
- Uso responsable: no desplegar en aplicaciones de cara al público sin filtros adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/Lwei3341/Qwen4-35B-A3B-Uncensored-GGUF
- Repo de AtomicChat: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Guía Atomic Chat: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Métricas públicas: https://huggingface.co/datasets/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF-public-metrics
- API: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
- GitHub Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X: https://x.com/atomic_chat_hq
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
