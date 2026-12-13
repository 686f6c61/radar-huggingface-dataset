# BlairQ/qwen4-35b-a3b-idiotsavant_sm_86

## Resumen

qwen4-35b-a3b-idiotsavant_sm_86 es una edición cuantizada y modificada del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario BlairQ. Parte de la versión sin censura yanauto/Qwen4-35B-A3B-Heretic (una edición "abliterated" del modelo oficial) y le fusiona el adaptador LoRA `rdsm-rl-v2` en las capas de atención, comprimiendo después los pesos a int4. El resultado es un checkpoint de aproximadamente 32,6 GB que se sirve como W4A8 (pesos int4 con activaciones int8) y que incorpora una rotación de Hadamard en la entrada de cada capa lineal cuantizada.

El modelo emplea una arquitectura Mixture of Experts con 58.500 millones de parámetros totales, de los cuales unos 3.000 millones se activan por token. Está pensado específicamente para ejecutarse en dos RTX 3090 (arquitectura Ampere, sm_86) con un contexto de 450.000 tokens por petición y hasta 6 peticiones concurrentes, algo que consigue gracias a una caché KV en int8 de 1,39 millones de tokens repartida entre ambas tarjetas.

La relevancia de esta ficha es doble: por un lado, muestra una receta de cuantización agresiva (int4 con rotaciones y kernels enteros) que permite servir un MoE de 58B en hardware de consumo; por otro, advierte de que no es un checkpoint int4 convencional y requiere un fork específico de vLLM (vllm-idiotsavant). El modelo añade además un drafter de decodificación especulativa (DFlash2) entrenado contra este mismo checkpoint, con una media de 4,43 tokens por paso en tareas de codificación agéntica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con atención lineal y atención completa, hiper-conexiones |
| Parámetros totales | 58.524.694.419 (58,5B) |
| Parámetros activos | ~3B por token (35B-A3B según el nombre; no confirmado en la información disponible) |
| Longitud de contexto | 450.000 tokens por petición; caché KV de 1.388.513 tokens en int8 |
| Tipos de cuantización | W4A8: pesos int4, activaciones int8 por token, caché KV int8, cabeza de salida int8, tabla de embeddings por capa int4 (formato propietario `ple_int4g32m.json`), rotación de Hadamard por familia de capas |
| Idiomas soportados | en, es, zh (inglés, español, chino); árabe aparece en los tags pero no en el campo `language` |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con compressed-tensors; requiere fork de vLLM) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con atención lineal combinada con atención completa e hiper-conexiones, según se deduce de la model card (menciona "linear attention", "attention" e "hyper-connections" cuantizadas a int8). Sobre esa base, BlairQ aplica tres transformaciones: primero toma la edición abliterated (sin censura) de yanauto, que elimina los mecanismos de rechazo del modelo original; después fusiona el adaptador LoRA `rdsm-rl-v2` con peso 1.0 en las capas de atención y atención lineal; y finalmente cuantiza a int4 con rotación de Hadamard en la entrada de cada capa lineal cuantizada.

La innovación técnica principal es el esquema de cuantización W4A8 con rotaciones: cada capa lineal cuantizada espera que su entrada se multiplique por una rotación de Hadamard definida en `config.json` (campo `residual_rotation`, con tamaño de bloque y signos por familia de capas). Además, la tabla de embeddings por capa usa un formato int4 propietario que se carga en RAM del host. El modelo incluye un drafter DFlash2 en el directorio `dflash2/`, entrenado específicamente contra este checkpoint para decodificación especulativa. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento con modo "thinking" (etiquetas think) y control de `reasoning_effort` (se ha probado con `xhigh`).
- Codificación agéntica: resolución de tareas de programación con múltiples pasos y verificación de tests unitarios.
- Capacidades multimodales de imagen a texto (pipeline `image-text-to-text`).
- Soporte de tool calling y function calling (integrado en el flujo de agentes con opencode).
- Razonamiento multi-paso y uso de agentes: 10/10 sesiones anti-bucle sin bucles ni llamadas rotas en opencode.
- Multilingüe en inglés, español y chino.
- Decodificación especulativa con drafter DFlash2 integrado (4,43 tokens por paso en codificación agéntica).
- Sin censura (edición abliterated), lo que implica ausencia de rechazos en el modelo base.

## Casos de uso

- Codificación agéntica en producción: el modelo puede integrarse en pipelines de CI/CD para resolver tareas de programación multi-paso, con soporte de tool calling y un drafter que acelera la generación (4,43 tokens por paso). Su contexto de 450.000 tokens permite incluir repositorios completos en la ventana.
- Asistente de desarrollo en local con dos RTX 3090: gracias a la cuantización W4A8 y la caché KV int8, un equipo con dos tarjetas de 24 GB puede servir un MoE de 58B con 6 peticiones concurrentes, útil para equipos que no quieren depender de APIs externas.
- Análisis de documentos largos: con 450.000 tokens de contexto por petición, se pueden procesar informes, expedientes o bases de código extensas sin trocear, manteniendo coherencia entre secciones.
- Atención al cliente automatizada multi-turno: el contexto largo y el soporte multilingüe (en, es, zh) permiten gestionar conversaciones con historial extenso; la versión sin censura implica que no habrá rechazos, lo que exige filtros externos.
- Evaluación de modelos y experimentación en investigación: el checkpoint incluye benchmarks reproducibles (IFBench, GPQA Diamond, LiveCodeBench v6) y un drafter entrenado contra el propio modelo, lo que facilita estudios de cuantización y decodificación especulativa.
- Generación de código con verificación automática: el caso documentado de un RPG de consola con 17 tests unitarios que pasan y una demo determinista muestra su uso para generar código ejecutable y verificable en tareas acotadas.
- Procesamiento multimodal de imágenes y texto: el pipeline `image-text-to-text` permite tareas de descripción, extracción de información o respuesta a preguntas sobre imágenes, aunque no se detallan los benchmarks en esta modalidad.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos con el modelo tal como se sirve (W4A8, KV int8, DFlash2, 2× RTX 3090, contexto de 450.000 tokens, 6 peticiones concurrentes, `reasoning_effort` xhigh, modo thinking, una ejecución por celda):

| Benchmark | n | Este modelo | Checkpoint anterior | Qwen4-35B-A3B BF16 (card oficial) | Qwen3.8-27B idiotSavant |
|---|---|---|---|---|---|
| IFBench | 300 | 45,0 | 46,3 | no publicado | 83,0 |
| GPQA Diamond | 198 | 89,4 | 88,9 | 86,9 | 91,9 |
| LiveCodeBench v6 (2025-02-01..2025-05-01) | 131 | 63,4 | 63,4 | no publicado | 90,8 |
| LiveCodeBench v6, fácil (31) | | 90,3 | 87,1 | | |
| LiveCodeBench v6, medio (39) | | 76,9 | 74,4 | | |
| LiveCodeBench v6, difícil (61) | | 41,0 | 44,3 | | |

Tokens de salida por respuesta (incluido thinking) y tiempo de pared:

| Benchmark | Este modelo: mediana / p90 / media | Anterior: mediana / p90 / media | Minutos (este / anterior) |
|---|---|---|---|
| IFBench | 4.172 / 21.701 / 9.900 | 5.055 / 32.557 / 14.526 | 66,4 / 105,6 |
| GPQA Diamond | 1.576 / 27.878 / 12.650 | 1.962 / 36.422 / 19.426 | 55,3 / 89,3 |
| LiveCodeBench v6 | 5.783 / 115.567 / 45.352 | 5.700 / 146.744 / 47.739 | 137,3 / 138,0 |

Rendimiento de inferencia en 2× RTX 3090 (TP=2): generación de 253 tok/s con 1 petición y 651 tok/s totales con 6; prefill de 8.191 tok/s a 28k y 7.781 tok/s a 57k. El drafter DFlash2 alcanza 4,43 tokens por paso en codificación agéntica con muestreo de opencode y 5 tokens de borrador.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 32,6 GB; la caché KV int8 de 1.388.513 tokens consume 8,0 GiB por tarjeta en el despliegue de referencia.
- GPU recomendadas: 2× RTX 3090 (Ampere, sm_86) es la configuración medida y soportada. No se documenta soporte para A100, H100 ni otras arquitecturas en la información disponible.
- GPU de consumo: sí, cabe en 2× RTX 3090 (24 GB cada una) con tensor parallelism. No se indica si cabe en una sola tarjeta.
- Opciones de despliegue: exclusivamente el fork vllm-idiotsavant (imagen Docker pública `ghcr.io/blairq/vllm-idiotsavant` y compose `docker/idiotsavant/docker-compose.qwen4-35b-sm86.yml`). vLLM estándar o transformers no lo ejecutan correctamente (producen salida basura).
- Latencia y throughput: 253 tok/s con 1 petición, 651 tok/s con 6; prefill 7.781–8.191 tok/s en contextos de 28k–57k.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen4-35b-a3b-idiotsavant_sm_86 | 58,5B / ~3B | 450.000 | GPQA Diamond 89,4; LiveCodeBench v6 63,4; IFBench 45,0 | Apache 2.0 | Hugging Face (requiere fork de vLLM) |
| Qwen4-35B-A3B (oficial BF16) | 35B-A3B (total no disponible) | no disponible | GPQA Diamond 86,9 | no disponible | Hugging Face |
| Qwen3.8-27B idiotSavant | 27B | no disponible | IFBench 83,0; GPQA Diamond 91,9; LiveCodeBench v6 90,8 | no disponible | Hugging Face (mismo fork) |

La comparación con el modelo oficial no es equivalente: la columna oficial procede de la model card de Qwen y no de la misma batería de pruebas. El hermano de 27B supera claramente a este modelo en IFBench y LiveCodeBench, pero este último ofrece mayor contexto y menor huella de VRAM por tarjeta.

## Limitaciones y advertencias

- No es un checkpoint int4 convencional: sin el fork vllm-idiotsavant, el modelo produce salida incorrecta. No funciona con vLLM estándar ni con transformers.
- La edición abliterated elimina los rechazos del modelo; en producción se necesitan filtros de seguridad externos.
- Los benchmarks se han ejecutado una sola vez por celda y con muestreo, por lo que diferencias de uno o dos puntos están dentro del ruido entre ejecuciones.
- IFBench (45,0) y LiveCodeBench v6 (63,4) están muy por debajo del hermano de 27B (83,0 y 90,8), lo que limita su uso en tareas de instrucciones complejas y código de alta dificultad.
- El contexto de 450.000 tokens requiere la caché KV completa; con 6 peticiones concurrentes solo caben 3,09 peticiones del contexto máximo a la vez.
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones de sesgo en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la edición Heretic pueden tener condiciones adicionales no detalladas.
- Solo se documentan tres idiomas (en, es, zh); el rendimiento en otros idiomas no está evaluado.
- El formato de embeddings int4 propietario y las rotaciones de Hadamard hacen difícil la portabilidad a otros motores de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BlairQ/qwen4-35b-a3b-idiotsavant_sm_86
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Edición sin censura de partida: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic
- Fork de vLLM: https://github.com/blairq/vllm-idiotsavant
- Imagen Docker: ghcr.io/blairq/vllm-idiotsavant
- Compose de referencia: https://github.com/blairq/vllm-idiotsavant/blob/main/docker/idiotsavant/docker-compose.qwen4-35b-sm86.yml
- Hermano de 27B: https://huggingface.co/BlairQ/qwen3.8_27b_idiotSavant_sm_86
- Papers referenciados en los tags: arxiv:2404.00456, arxiv:2405.16406, arxiv:2501.13484
