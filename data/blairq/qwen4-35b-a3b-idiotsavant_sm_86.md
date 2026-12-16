# BlairQ/qwen4-35b-a3b-idiotsavant_sm_86

## Resumen

qwen4-35b-a3b-idiotsavant_sm_86 es una edición cuantizada y "abliterada" (sin censura) del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario BlairQ. Parte de la edición sin censura yanauto/Qwen4-35B-A3B-Heretic, a la que se ha fusionado el adaptador LoRA rdsm/qwen4_hermes_tune-qwen4-35b-a3b-rl-v2-lora (RL agéntico) con peso 1.0 en las capas de atención y atención lineal. El resultado se comprime a pesos int4 con rotación de Hadamard en la entrada de cada capa lineal cuantizada, y se sirve en formato W4A8 (pesos int4, activaciones int8 por token, KV cache int8).

El modelo es un MoE de 35B de parámetros totales con 3B activos por token, con una ventana de contexto de 450.000 tokens por petición y soporte multilingüe (inglés, español y chino). Su relevancia radica en que consigue ejecutar un modelo de esta escala en 2× RTX 3090 (arquitectura Ampere, sm_86) con 253 tok/s de generación en una sola petición y 651 tok/s agregados con 6 peticiones concurrentes, gracias a un stack de inferencia específico (vllm-idiotsavant) que implementa las rotaciones, los kernels enteros y la decodificación especulativa DFlash2.

Es importante señalar que no es un checkpoint int4 "plug-and-play": requiere el fork vllm-idiotsavant para funcionar, ya que vLLM estándar o transformers producirán salida basura al no aplicar las rotaciones de Hadamard ni el formato int4 personalizado de la tabla de embeddings.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) basada en transformer con capas de atención y atención lineal; cuantización W4A8 con rotación de Hadamard |
| Parámetros totales | 35B (según el nombre del modelo base Qwen/Qwen4-35B-A3B; recuento no verificado) |
| Parámetros activos | 3B (según el nombre del modelo base; recuento no verificado) |
| Longitud de contexto | 450.000 tokens por petición; KV cache de 1.388.513 tokens en int8 en 2× RTX 3090 |
| Tipos de cuantización | W4A8 (pesos int4 × activaciones int8 por token), KV cache int8, cabeza de salida int8, hyper-connections int8, tabla de embeddings int4 por capa en RAM de host |
| Idiomas soportados | en, es, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors, GPTQ/QuaRot con rotación de Hadamard); tabla de embeddings en formato int4 personalizado (ple_int4g32m.json) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un MoE con 35B de parámetros totales y 3B activos por token, que combina capas de atención con capas de atención lineal. Sobre la edición sin censura yanauto/Qwen4-35B-A3B-Heretic se fusionó el LoRA rdsm/qwen4_hermes_tune-qwen4-35b-a3b-rl-v2-lora (RL agéntico) con peso 1.0 en las capas de atención y atención lineal. El resultado ocupa 32,6 GB en pesos int4.

La innovación técnica principal es la cuantización W4A8 con rotación de Hadamard: cada capa lineal cuantizada espera que su entrada se multiplique por la rotación listada en `config.json` → `residual_rotation` (tamaño de bloque y signos por familia), lo que reduce el error de cuantización. Además, la tabla de embeddings por capa está en un formato int4 personalizado (`ple_int4g32m.json`) residente en RAM de host. El stack de servicio incluye un drafter DFlash2 (`dflash2/`) entrenado contra este checkpoint para decodificación especulativa, que alcanza 4,43 tokens por paso en peticiones de codificación agéntica con muestreo de opencode y 5 tokens de borrador. No se dispone de información sobre el número de tokens de entrenamiento ni la composición del dataset del modelo base en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento en modo thinking, con control de `reasoning_effort` (por ejemplo, `xhigh`).
- Capacidades de visión: el pipeline es image-text-to-text, por lo que acepta entradas de imagen y texto.
- Codificación agéntica: orientado a tareas de programación con agentes (etiqueta agentic-coding), con soporte de tool calling y razonamiento multi-paso.
- Capacidades multilingües en inglés, español y chino.
- Modo sin censura (abliterated/uncensored), sin las restricciones de rechazo del modelo original.
- Decodificación especulativa mediante el drafter DFlash2 incluido en el repositorio.
- Integración con el agente opencode: 10/10 sesiones anti-bucle sin bucles ni llamadas rotas según la model card.

## Casos de uso

- Codificación agéntica en producción: el modelo está ajustado con RL agéntico y soporta tool calling, por lo que puede integrarse en agentes como opencode para tareas de edición de código multi-paso. En la model card se verificó una tarea de RPG de consola con 17 tests unitarios pasando.
- Atención al cliente automatizada: con 450.000 tokens de contexto por petición y 6 peticiones concurrentes, puede mantener conversaciones multi-turno muy largas con historial extenso y documentación adjunta.
- Análisis de documentos e imágenes: al ser un modelo image-text-to-text, puede procesar capturas, diagramas o documentos escaneados junto con texto en un mismo contexto de 450k tokens.
- Generación de código con razonamiento extendido: el modo thinking con `reasoning_effort` `xhigh` permite resolver problemas de programación complejos (LiveCodeBench v6 con 63,4 de puntuación), adecuado para pipelines de revisión y generación de código.
- Despliegue en hardware de consumo: al caber en 2× RTX 3090 con 8,0 GiB de KV cache por tarjeta, es adecuado para entornos de desarrollo o laboratorios con GPUs Ampere de gama alta pero sin acceso a A100/H100.
- Investigación en modelos sin censura: útil para estudiar el comportamiento de modelos abliterated y comparar con la versión oficial en tareas de seguridad y alineamiento.
- Servicio de inferencia de alto rendimiento: con 253 tok/s en una petición y 651 tok/s agregados con 6, permite servir cargas interactivas con baja latencia en un nodo de dos GPUs.

## Benchmarks y rendimiento

Resultados medidos con el modelo tal como se sirve (W4A8, KV int8, DFlash2, 2× RTX 3090, contexto de 450.000 tokens, 6 peticiones concurrentes), `reasoning_effort` `xhigh`, modo thinking, una ejecución por celda. "Previous" es el checkpoint anterior del mismo repositorio (misma base y receta de cuantización, sin LoRA).

| Benchmark | n | Este modelo | Previous | Qwen4-35B-A3B BF16 (card) | Qwen3.8-27B idiotSavant |
|---|---|---|---|---|---|
| IFBench | 300 | 45,0 | 46,3 | no publicado | 83,0 |
| GPQA Diamond | 198 | 89,4 | 88,9 | 86,9 | 91,9 |
| LiveCodeBench v6 | 131 | 63,4 | 63,4 | no publicado | 90,8 |

LiveCodeBench v6 por dificultad (easy 31 / medium 39 / hard 61): 90,3 / 76,9 / 41,0 en este modelo, frente a 87,1 / 74,4 / 44,3 en el checkpoint anterior.

Tokens de salida por respuesta (incluyendo thinking) y tiempo de pared:

| Benchmark | Este modelo: mediana / p90 / media | Previous: mediana / p90 / media | Minutos (este / previous) |
|---|---|---|---|
| IFBench | 4.172 / 21.701 / 9.900 | 5.055 / 32.557 / 14.526 | 66,4 / 105,6 |
| GPQA Diamond | 1.576 / 27.878 / 12.650 | 1.962 / 36.422 / 19.426 | 55,3 / 89,3 |
| LiveCodeBench v6 | 5.783 / 115.567 / 45.352 | 5.700 / 146.744 / 47.739 | 137,3 / 138,0 |

Lectura: el LoRA rdsm empata en puntuación y piensa menos (menor p90 y media en los tres benchmarks, GPQA en 55 minutos frente a 89). GPQA Diamond (89,4) supera el BF16 oficial (86,9). Está muy por debajo del hermano de 27B en IFBench (45,0 frente a 83,0) y LiveCodeBench (63,4 frente a 90,8).

Velocidad: generación de 253 tok/s con 1 petición y 651 tok/s totales con 6; prefill de 8.191 tok/s a 28k y 7.781 tok/s a 57k, en 2× RTX 3090 (TP=2).

## Requisitos de hardware

- VRAM estimada: el modelo pesa 32,6 GB en pesos int4; el KV cache int8 de 1.388.513 tokens ocupa 8,0 GiB por tarjeta en 2× RTX 3090. La tabla de embeddings int4 por capa reside en RAM de host.
- GPUs recomendadas: 2× RTX 3090 (sm_86, Ampere) es la configuración medida y soportada. No hay datos de otras GPUs en la información disponible.
- Cabe en GPU de consumo: sí, en 2× RTX 3090 con tensor parallelism (TP=2).
- Opciones de despliegue: exclusivamente vllm-idiotsavant (fork de vLLM con las rotaciones, kernels enteros, embeddings int4 y especulación DFlash2). Imagen Docker pública `ghcr.io/blairq/vllm-idiotsavant` y fichero compose `docker/idiotsavant/docker-compose.qwen4-35b-sm86.yml`. vLLM estándar y transformers no funcionan.
- Latencia y throughput: 253 tok/s con 1 petición, 651 tok/s agregados con 6; prefill de 8.191 tok/s a 28k tokens y 7.781 tok/s a 57k.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Benchmarks destacados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen4-35b-a3b-idiotsavant_sm_86 (este) | 35B totales / 3B activos | 450.000 tokens | GPQA 89,4; LiveCodeBench 63,4; IFBench 45,0 | apache-2.0 | Hugging Face (35 descargas) |
| Qwen/Qwen4-35B-A3B (BF16 oficial) | 35B totales / 3B activos | no disponible | GPQA 86,9 | no disponible en la información | Hugging Face |
| yanauto/Qwen4-35B-A3B-Heretic | 35B totales / 3B activos | no disponible | no disponible | no disponible | Hugging Face |
| Qwen3.8-27B idiotSavant (hermano) | 27B (no MoE según el nombre) | no disponible | GPQA 91,9; LiveCodeBench 90,8; IFBench 83,0 | no disponible | Hugging Face (BlairQ) |

## Limitaciones y advertencias

- No es un checkpoint int4 estándar: sin el fork vllm-idiotsavant (rotaciones de Hadamard y formato int4 personalizado de embeddings) el modelo produce salida basura. vLLM estándar y transformers no son compatibles.
- Modelo abliterated/uncensored: ha eliminado las restricciones de rechazo del modelo original, por lo que puede generar contenido sensible o inapropiado sin filtros; requiere salvaguardas externas en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de fidelidad factual en la información disponible.
- Rendimiento inferior al hermano de 27B en IFBench (45,0 frente a 83,0) y LiveCodeBench (63,4 frente a 90,8), lo que limita su uso en tareas de instrucción compleja y programación de alta dificultad.
- Los benchmarks se midieron con una sola ejecución por celda y con muestreo, por lo que diferencias de uno o dos puntos están dentro del ruido entre ejecuciones.
- El contexto de 450.000 tokens por petición solo permite 3,09 peticiones completas simultáneas con el KV cache de 1.388.513 tokens en 2× RTX 3090; con 6 peticiones concurrentes el contexto efectivo por petición se reduce.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- La licencia apache-2.0 del repositorio no garantiza que el modelo base Qwen/Qwen4-35B-A3B ni la edición Heretic tengan las mismas condiciones; conviene verificar las licencias de los modelos de origen antes de uso comercial.
- Solo se declaran idiomas en, es y zh; el rendimiento en otros idiomas no está evaluado.

## Enlaces

- Hugging Face: https://huggingface.co/BlairQ/qwen4-35b-a3b-idiotsavant_sm_86
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Edición sin censura de origen: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic
- LoRA agéntico fusionado: https://huggingface.co/rdsm/qwen4_hermes_tune-qwen4-35b-a3b-rl-v2-lora
- Stack de servicio (fork de vLLM): https://github.com/blairq/vllm-idiotsavant
- Compose de ejemplo: https://github.com/blairq/vllm-idiotsavant/blob/main/docker/idiotsavant/docker-compose.qwen4-35b-sm86.yml
- Imagen Docker: ghcr.io/blairq/vllm-idiotsavant
- Hermano de 27B: https://huggingface.co/BlairQ/qwen3.8_27b_idiotSavant_sm_86
- Papers referenciados en los tags: arxiv:2404.00456, arxiv:2405.16406, arxiv:2501.13484
