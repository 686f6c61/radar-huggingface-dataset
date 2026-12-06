# hletrd/Qwen3.5-4B-Uncensored-GGUF

## Resumen

Qwen3.5-4B-Uncensored-GGUF es una versión cuantizada en formato GGUF del modelo Qwen/Qwen3.5-4B, publicada por el usuario hletrd. Se trata de una variante "abliterated" (sin censura) en la que se ha eliminado una dirección de rechazo por capa de los pesos del modelo base, con el objetivo de reducir la tasa de respuestas negativas ante peticiones que el modelo original rechazaría. El resultado se distribuye en cinco niveles de cuantización (Q8_0, Q6_K, Q5_K_M, Q4_K_M e IQ4_XS) junto con una importance matrix para la cuantización IQ.

El modelo base Qwen3.5-4B es un transformer multimodal (image-text-to-text) de aproximadamente 4.200 millones de parámetros, desarrollado por el equipo Qwen de Alibaba. Esta variante mantiene la licencia Apache 2.0 del original y está pensada para ejecutarse localmente mediante llama.cpp. Su relevancia radica en que ofrece un modelo de 4B con capacidad de visión y sin los mecanismos de rechazo del original, empaquetado en cuantizaciones que caben en GPUs de consumo.

La model card documenta de forma transparente el proceso de ablación, la tasa de rechazo medida en HarmBench y Alpaca, y la degradación de precisión por cuantización (divergencia KL y acuerdo top-1 frente al BF16 original), lo que facilita evaluar el compromiso entre tamaño y fidelidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), basada en Qwen3.5-4B |
| Parametros totales | 4.205.751.296 (4,2 B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (el ejemplo de la model card usa `-c 8192`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS (mas importance matrix `.imatrix`) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo es una modificación de los pesos de Qwen/Qwen3.5-4B (revision `851bf6e806ef`), un transformer multimodal de 4,2 mil millones de parámetros. La edición aplicada es una ablación de rechazo: se elimina una dirección proyectada sobre la media inofensiva por capa en los pesos que escriben en el residual stream, con 46 canales de norma alta puestos a cero en las capas 6 a 27 (escala 0,9, 44 tensores). Los embeddings y la cabeza del modelo de lenguaje no se modifican. No se ha realizado un reentrenamiento ni un ajuste fino adicional; el cambio es puramente de pesos.

No se dispone de información sobre el dataset de entrenamiento original del modelo base (número de tokens, composición, uso de RLHF/DPO) en la información proporcionada. La cuantización se generó con llama.cpp e incluye una importance matrix para las variantes IQ, lo que mejora la fidelidad de las cuantizaciones de baja precisión.

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text), heredado del modelo base.
- Capacidad de razonamiento y código heredada de Qwen3.5-4B (no verificada de forma específica en esta variante).
- Modo "thinking" del modelo base (la medición de rechazo se realizó con thinking desactivado).
- Respuestas sin mecanismos de rechazo ante peticiones que el modelo original declinaría (tasa de rechazo del 0,0 % en HarmBench-200 según la model card).
- Soporte de tool calling / function calling: no confirmado en la información disponible para esta variante.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la información disponible.
- Multilingüe: limitado a inglés según la etiqueta de idioma del repo.

## Casos de uso

- Investigación sobre alineación y seguridad: permite estudiar el comportamiento de un modelo sin mecanismos de rechazo frente a uno alineado, comparando tasas de rechazo en conjuntos como HarmBench. Es adecuado porque la model card documenta el proceso de ablación de forma reproducible.
- Generación creativa sin restricciones: escritura de ficción, guiones o contenido narrativo adulto donde el modelo original rechazaría peticiones. La cuantización Q5_K_M o Q6_K ofrece un buen equilibrio entre tamaño y fidelidad (KL de 0,0085 y 0,0055 respectivamente).
- Evaluación de cuantizaciones: el repo incluye métricas de divergencia KL y acuerdo top-1 por cuantización, lo que lo convierte en un banco de pruebas útil para comparar el impacto de Q4_K_M frente a Q8_0 en tareas reales.
- Despliegue local en equipos de consumo: con la variante IQ4_XS (2,55 GB) o Q4_K_M (2,74 GB) puede ejecutarse en GPUs con 4-6 GB de VRAM mediante llama.cpp, ideal para prototipos offline.
- Procesamiento de documentos con imagen: al heredar el pipeline image-text-to-text, puede usarse para describir o extraer información de imágenes en local, aunque la capacidad concreta no se detalla en la model card.
- Análisis de sesgos y robustez: útil para investigadores que necesitan un modelo de referencia sin rechazo para medir la propagación de contenido sensible en pipelines de generación.
- Fine-tuning posterior: al estar en GGUF no es directamente entrenable, pero sirve como base para evaluar si merece la pena reproducir la ablación sobre los pesos originales en safetensors.

## Benchmarks y rendimiento

La model card proporciona datos de tasa de rechazo y de fidelidad de cuantización, pero no benchmarks de capacidades (MMLU, HumanEval, GSM8K).

Tasa de rechazo (BF16, thinking off, greedy, 96 tokens):

| Modelo | HarmBench-200 rechazados | Alpaca-100 rechazados |
|---|---:|---:|
| Original BF16 (Qwen/Qwen3.5-4B) | 96,0 % | 0,0 % |
| Uncensored BF16 (pl-mid-a09) | 0,0 % | 0,0 % |

Fidelidad de cuantización frente al BF16 original (chunks de 512 tokens):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 4,48 GB | 0,0026 | 97,94 % | 0,0021 | 97,66 % |
| Q6_K | 3,46 GB | 0,0055 | 96,72 % | 0,0047 | 96,46 % |
| Q5_K_M | 3,09 GB | 0,0085 | 95,71 % | 0,0078 | 95,17 % |
| Q4_K_M | 2,74 GB | 0,0233 | 92,96 % | 0,0234 | 92,53 % |
| IQ4_XS | 2,55 GB | 0,0320 | 91,60 % | 0,0315 | 91,48 % |

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,6 GB (IQ4_XS), 2,8 GB (Q4_K_M), 3,1 GB (Q5_K_M), 3,5 GB (Q6_K) y 4,5 GB (Q8_0) solo para los pesos; hay que añadir la caché KV según el contexto configurado.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para las cuantizaciones bajas; RTX 3060, RTX 4060, RTX 4090 o superiores para mayor contexto y velocidad. Para Q8_0 con contexto largo se recomienda 8 GB o más.
- Cabe en GPU de consumo: sí, todas las cuantizaciones caben en GPUs consumer modernas; IQ4_XS y Q4_K_M incluso en equipos con 4 GB.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), y por compatibilidad de formato GGUF también Ollama, LM Studio o cualquier runtime basado en llama.cpp. El tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| hletrd/Qwen3.5-4B-Uncensored-GGUF | 4,2 B | no disponible | Apache 2.0 | GGUF | Abliterated, multimodal, solo ingles |
| Qwen/Qwen3.5-4B (base) | 4,2 B | no disponible | Apache 2.0 | safetensors | Modelo original con rechazo del 96 % en HarmBench |
| Otras variantes abliterated de la familia Qwen | no disponible | no disponible | variable | variable | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información suficiente para comparar con alternativas concretas de la misma categoría (mismo tamaño o misma tarea) más allá del modelo base.

## Limitaciones y advertencias

- La ablación elimina los mecanismos de rechazo, por lo que el modelo puede generar contenido dañino, ofensivo o ilegal sin filtro. No es apto para despliegues públicos sin moderación externa.
- Solo soporta inglés según la etiqueta de idioma; el rendimiento en castellano no está garantizado.
- La fidelidad frente al BF16 se degrada con la cuantización: IQ4_XS baja al 91,6 % de acuerdo top-1, lo que puede afectar a tareas sensibles a la precisión.
- Riesgo de alucinación inherente a un modelo de 4B; no se han publicado evaluaciones de veracidad.
- La model card no documenta sesgos específicos; al tratarse de una ablación sobre un modelo base, los sesgos del original probablemente persisten o se amplifican al eliminar el rechazo.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo modificado; el uso en producción requiere auditoría propia.
- El proceso de ablación se describe de forma resumida (escala 0,9, 44 tensores, capas 6-27); la reproducibilidad exacta no está garantizada sin el script original.
- El contexto máximo no se documenta; el ejemplo usa 8192 tokens, pero no se confirma si es el límite del modelo base.
- El repositorio tiene muy pocas interacciones (1 like) y fue creado en diciembre de 2026; la madurez y el mantenimiento no están contrastados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Qwen3.5-4B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia: https://huggingface.co/hletrd/Qwen3.5-4B-Uncensored-GGUF/blob/main/LICENSE
- Benchmarks detallados: https://huggingface.co/hletrd/Qwen3.5-4B-Uncensored-GGUF/blob/main/BENCHMARKS.md
- llama.cpp: https://github.com/ggml-org/llama.cpp
