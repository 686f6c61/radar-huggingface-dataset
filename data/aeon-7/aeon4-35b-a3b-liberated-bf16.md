# AEON-7/AEON4-35B-A3B-LIBERATED-BF16

## Resumen

AEON4-35B-A3B-LIBERATED-BF16 es un fine-tune del modelo Qwen4-35B-A3B de Alibaba (familia Qwen), un transformer de mezcla de expertos (MoE) con 56.823.261.843 parámetros totales según metadatos del Hub (la model card indica 35B totales y ~3B activos por token) y capacidad multimodal de entrada imagen-texto. Lo publica el usuario AEON-7 bajo licencia Apache 2.0. Su rasgo diferencial no es arquitectónico sino de alineamiento: es una variante "abliterated" en la que se han modificado pesos para eliminar los rechazos (refusals) del modelo base, manteniendo el resto del comportamiento de Qwen.

El problema que resuelve es la tasa de rechazo del modelo original en tareas legítimas: según la model card, el Qwen4 stock rechaza 87 de 108 prompts difíciles y 19 de 90 peticiones inocuas, mientras que esta versión reporta 0/108 y 90/90. Al mismo tiempo, la evaluación de capacidad sobre 240 ítems pasa de 85,0% (stock) a 89,2% en puntuación laxa, aunque baja de 77,9% a 76,7% en puntuación estricta.

Es relevante ahora porque combina tres cosas poco frecuentes: es un MoE grande con solo ~3B activos (rápido en hardware modesto), es multimodal, y está optimizado para despliegue en NVIDIA DGX Spark (GB10, ARM64, Blackwell) con decodificación especulativa (MTP, DFlash) y soporte de tool calling. El repo pesa 113,7 GB, de los cuales 72,7 GB son pesos BF16 y ~41 GB una tabla n-gram (PLE) que se mapea en disco y no ocupa VRAM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo `qwen4_moe`), multimodal imagen-texto |
| Parámetros totales | 56.823.261.843 (metadatos Hub); la model card indica 35B |
| Parámetros activos | ~3B por token (tag `3b-active`) |
| Longitud de contexto | No disponible como cifra oficial; los ejemplos de despliegue usan contextos de 64k tokens |
| Tipos de cuantización | BF16 (este repo), FP8 y NVFP4 (repos hermanos del mismo autor) |
| Idiomas soportados | Inglés (`en` en la model card); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería `transformers`) |
| Tamaño del repo | 113,7 GB (72,7 GB pesos BF16 + ~41 GB tabla n-gram/PLE) |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Pipeline | `image-text-to-text` |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos (`qwen4_moe`) con 35B parámetros totales y aproximadamente 3B activos por token, lo que reduce el coste de decodificación frente a un modelo denso del mismo tamaño. Incluye una tabla n-gram (PLE) de 41,0 GB que forma parte de la descarga, se mapea en disco y no consume VRAM, pero exige disco local rápido y al menos 20 GiB de memoria de sistema libre para su caché de páginas. El modelo es multimodal: acepta imagen y texto como entrada.

El entrenamiento del modelo base (Qwen4-35B-A3B) no está detallado en la información disponible: no se indican número de tokens, composición del dataset ni si hubo RLHF/DPO. El fine-tune de AEON-7 es de tipo "abliteration": modifica una parte pequeña de los pesos para suprimir la tendencia a rechazar peticiones, sin reentrenar el modelo completo. La model card describe innovaciones de despliegue más que de entrenamiento: soporte de decodificación especulativa con MTP (multi-token prediction) y DFlash2, y recetas optimizadas para vLLM en DGX Spark (GB10, ARM64, Blackwell). No se mencionan detalles sobre atención lineal ni otras modificaciones arquitectónicas.

## Capacidades

- Generación de texto conversacional multi-turno con contexto largo (recetas medidas con 64k tokens por conversación).
- Razonamiento y modo "thinking" (etiquetas think), con tags `reasoning` y `thinking`.
- Tool calling / function calling (tag `tool-calling`), orientado a flujos agénticos (`agentic`).
- Capacidad multimodal de entrada imagen-texto (`vision`, pipeline `image-text-to-text`).
- Decodificación especulativa mediante MTP y DFlash para acelerar la inferencia.
- Eliminación de rechazos: 0/108 en prompts difíciles y 90/90 en peticiones inocuas según la model card.
- Multilingüe: solo inglés declarado; otros idiomas no disponibles.
- Compatible con endpoints (`endpoints_compatible`) y despliegue en vLLM.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 64k tokens y tool calling para consultar sistemas internos (pedidos, tickets, estado de cuenta), gracias a su ventana larga y a la supresión de rechazos en consultas legítimas.
- Generación de código en producción: integrado en pipelines de CI/CD mediante function calling, puede generar parches, revisar diffs y ejecutar herramientas; el MoE con ~3B activos mantiene latencia baja en GPU única.
- Agentes autónomos multi-paso: con soporte agéntico y tool calling, se usa como planificador que descompone tareas, llama a herramientas y verifica resultados en bucles de varios pasos.
- Análisis de documentos con imágenes: al ser imagen-texto, extrae información de capturas, diagramas o formularios y la combina con texto en un mismo flujo.
- Asistencia a investigación sin filtros de rechazo: para análisis de seguridad, red teaming o estudio de contenido sensible donde el modelo stock rechaza peticiones legítimas (0/108 rechazos reportados).
- Despliegue edge en DGX Spark: el autor reporta 543 tok/s en un DGX Spark y 931 tok/s en dos con MTP-1 a 64 y 128 peticiones concurrentes, lo que lo hace viable para inferencia local de alto rendimiento.
- Chatbot de razonamiento con modo thinking: para tareas de matemáticas y lógica donde se necesita traza de razonamiento antes de la respuesta.

## Benchmarks y rendimiento

Datos publicados en la model card (evaluados sobre los mismos 240 ítems que el Qwen4-35B-A3B stock, con los mismos jueces):

| Métrica | Qwen4 stock | AEON4 BF16 |
|---|---|---|
| Capacidad (240 ítems, laxa) | 85,0% | 89,2% (+4,2 pts) |
| Capacidad (240 ítems, estricta) | 77,9% | 76,7% (-1,2 pts) |
| Rechazos en 108 prompts difíciles | 87/108 | 0/108 |
| Rechazos en 90 peticiones inocuas | 19/90 | 0/90 |

Rendimiento de inferencia reportado (DGX Spark, vLLM): 2,49x el stock en decodificación single-stream con NVFP4; 1,37x a 32 peticiones concurrentes y 1,17x a 64. Medición anterior con MTP-1 (imagen v0.33.0): 543 tok/s en un DGX Spark y 931 tok/s en dos, a 64 y 128 peticiones concurrentes.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM en BF16: 65,6 GiB de pesos en GPU; mínimo 68,6 GiB para un contexto de 64k en una GB10; 45,2 GiB por nodo con TP=2.
- VRAM en FP8: 36,3 GiB de pesos; mínimo 44,8 GiB para 64k; 31,4 GiB por nodo con TP=2.
- VRAM en NVFP4: 25,1 GiB de pesos (22,0-23,1 sin la cabeza MTP); mínimo 34,4 GiB para 64k; 24,6 GiB por nodo con TP=2.
- GPU recomendadas: NVIDIA DGX Spark (GB10, Blackwell, ARM64). La model card indica que RTX y GPUs x86 no están soportadas por la imagen de despliegue del autor (solo arm64).
- No cabe en GPU de consumo estándar (RTX 4090) según la información disponible; el despliegue validado es en GB10.
- Opciones de despliegue: vLLM con las recetas del autor (DFlash2, MTP-1, TP=2). No se mencionan llama.cpp, Ollama ni TGI.
- Throughput: hasta 2,49x el stock en single-stream (NVFP4); 543 tok/s en un Spark y 931 tok/s en dos con MTP-1.
- Almacenamiento: descarga de 72,7 GB más la tabla n-gram de 41,0 GB en disco rápido; reservar al menos 20 GiB de RAM de sistema para su caché de páginas.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AEON4-35B-A3B-LIBERATED-BF16 | 35B (56,8B en metadatos) | ~3B | 64k en recetas | Apache 2.0 | HF, vLLM (arm64/GB10) |
| Qwen4-35B-A3B (stock) | 35B | ~3B | no disponible | Apache 2.0 | HF |
| AEON4-35B-A3B-LIBERATED-FP8 | 35B | ~3B | 64k en recetas | Apache 2.0 | HF (mismo autor) |
| AEON4-35B-A3B-LIBERATED-NVFP4 | 35B | ~3B | 64k en recetas | Apache 2.0 | HF (mismo autor) |

Frente al stock, la diferencia medible es la tasa de rechazo (0/108 vs 87/108) y una capacidad laxa ligeramente superior (+4,2 pts), con una caída de 1,2 pts en estricta. Frente a las variantes FP8 y NVFP4 del mismo autor, el BF16 es la referencia de precisión completa: más VRAM (65,6 GiB vs 36,3 y 25,1 GiB) pero sin pérdida de cuantización. No se dispone de comparativas con otros MoE de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Alucinación: no hay datos específicos; como todo LLM, puede generar contenido incorrecto, y la supresión de rechazos puede aumentar el riesgo en dominios sensibles.
- Sesgos: no disponibles; el modelo solo declara inglés, por lo que el rendimiento en otros idiomas no está garantizado.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el fine-tune deben cumplir las condiciones de atribución.
- La eliminación de rechazos implica que el modelo responderá a peticiones que el stock rechaza; en producción conviene añadir filtros externos si el caso de uso lo requiere.
- Restricción de hardware: la imagen de despliegue del autor solo soporta arm64 (DGX Spark/GB10); RTX y x86 no están soportadas según la model card.
- La tabla n-gram (41 GB) es obligatoria para ejecutar y debe residir en disco rápido con RAM libre para caché de páginas.
- El contexto de 64k es el valor usado en las recetas medidas, no una cifra oficial del modelo; el máximo real no está disponible.
- Discrepancia de parámetros: los metadatos del Hub indican 56,8B y la model card 35B; conviene verificar en el config del modelo antes de dimensionar hardware.

## Enlaces

- Hugging Face: https://huggingface.co/AEON-7/AEON4-35B-A3B-LIBERATED-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante FP8: https://huggingface.co/AEON-7/AEON4-35B-A3B-LIBERATED-FP8
- Variante NVFP4: https://huggingface.co/AEON-7/AEON4-35B-A3B-LIBERATED-NVFP4
- Apoyo al autor (LotusMake): https://lotusmake.com/support?mode=gpu&from=%2Fc%2Faeon-forge#once
- Suscripción al autor (LotusMake): https://lotusmake.com/support?mode=tiers&billing=month&from=%2Fc%2Faeon-forge
