# BlairQ/qwen4-35b-a3b-idiotsavant

## Resumen

qwen4-35b-a3b-idiotsavant es una edición cuantizada y modificada del modelo multimodal Qwen4-35B-A3B de Qwen, publicada por el usuario BlairQ. Parte de la edición sin censura yanauto/Qwen4-35B-A3B-Heretic, sobre la que se fusiona un adaptador LoRA denominado rdsm-rl-v2 en las proyecciones de atención y atención lineal. El resultado se comprime a pesos int4 (W4A8) con rotación de Hadamard en la entrada de cada capa lineal cuantizada, y se acompaña de un cabezal de salida int8 y un drafter especulativo DFlash2.

El modelo es un transformer con mezcla de expertos (MoE) de 58.500 millones de parámetros totales, orientado a tareas agénticas de código, razonamiento e imagen-texto. Su principal singularidad es que está optimizado para servir en dos RTX 3090 (arquitectura Ampere, sm_86), con un contexto declarado de 450.000 tokens y una caché KV de 1.388.513 tokens en int8 repartida entre ambas tarjetas.

La relevancia de esta ficha radica en que no es un checkpoint int4 convencional: requiere un fork específico de vLLM (vllm-idiotsavant) para aplicar las rotaciones de entrada y el formato de tabla de embeddings por capa. Sin ese fork, el modelo produce salidas incorrectas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal (Gated DeltaNet) e hiper-conexiones |
| Parametros totales | 58.524.694.419 |
| Parametros activos | no disponible (el nombre indica A3B, pero no se confirma el número activo) |
| Longitud de contexto | 450.000 tokens por petición; 6 peticiones concurrentes |
| Tipos de cuantizacion | W4A8 (int4 pesos GPTQ grupo 128, int8 activaciones por token), caché KV int8, cabezal int8, tabla de embeddings int4g32m |
| Idiomas soportados | en, es, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 34,7 GB; pesos de 32,6 GB / 30,3 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos que incorpora atención lineal Gated DeltaNet, hiper-conexiones e indexación. Sobre la edición abliterada Heretic se fusiona el LoRA rdsm-rl-v2 a peso 1.0 en las proyecciones de atención y atención lineal; los expertos enrutados no se modifican y se reutilizan del checkpoint anterior, verificado byte a byte. El adaptador no está incluido en el repositorio y su entrenamiento no está documentado.

La cuantización emplea GPTQ int4 simétrico con grupo 128 y escalas fp16, aplicando una rotación de Hadamard con semilla en la entrada de cada capa lineal cuantizada (los pesos se almacenan como W·R). La calibración combina tráfico agéntico de código, trayectorias públicas de agentes y chat general. El cabezal de salida se cuantiza a int8 por fila con escalas fp32, la tabla de embeddings por capa (PLE) se convierte a int4 en formato int4g32m desde la release oficial FP8 y se mantiene en RAM del host fijada. El drafter DFlash2 tiene 5 capas, tamaño de bloque 8, lee estados ocultos del modelo objetivo en las capas 19, 23, 27, 31 y 35, y se entrenó contra este checkpoint.

## Capacidades

- Generación de texto y razonamiento con modo thinking (los benchmarks se reportan en configuración `xhigh`).
- Capacidades de imagen-texto (pipeline image-text-to-text).
- Generación de código y tareas de coding agéntico (etiqueta agentic-coding).
- Razonamiento científico y de propósito general (GPQA Diamond, IFBench).
- Soporte multilingüe en inglés, español y chino.
- Decodificación especulativa mediante el drafter DFlash2 (5 tokens de borrador).
- Uso con agentes: la model card reporta 10/10 sesiones anti-bucle en opencode sin llamadas rotas.
- Tool calling / function calling: no confirmado explícitamente en la información disponible.

## Casos de uso

- Coding agéntico en producción: el modelo está calibrado con tráfico de agentes de código y verificado en opencode; puede integrarse en pipelines que ejecutan tareas multi-paso con verificación de tests unitarios, como el caso de RPG de consola con 17 tests superados.
- Asistencia en IDE y autocompletado de larga distancia: con 450.000 tokens de contexto puede mantener ficheros completos y trazas de conversación extensas sin truncar.
- Procesamiento de documentos largos con imagen: el pipeline image-text-to-text permite extraer información de capturas, diagramas o PDFs renderizados junto a texto extenso.
- Razonamiento científico y técnico: orientado a GPQA Diamond e IFBench, útil para responder preguntas de dominio especializado con cadena de pensamiento.
- Despliegue en hardware de gama alta de consumo: al caber en 2× RTX 3090 con 8 GiB de caché KV por tarjeta, es viable para laboratorios con GPUs Ampere de 24 GB.
- Servicio multiusuario con concurrencia moderada: 6 peticiones concurrentes con 650,9 tok/s agregados permiten atender un pequeño equipo interno.
- Generación de contenido sin restricciones de rechazo: al ser una edición abliterada, encaja en escenarios de investigación sobre alineación y en aplicaciones donde los rechazos por defecto son un obstáculo (con las cautelas legales correspondientes).

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| IFBench | 45,0 |
| GPQA Diamond | 89,4 |
| LiveCodeBench v6 | 63,4 (configuración xhigh, thinking) |

Rendimiento de servicio reportado en 2× RTX 3090 (TP=2):

| Métrica | Valor |
|---|---|
| Generación, 1 petición | 253,2 tok/s |
| Generación, 6 peticiones concurrentes | 650,9 tok/s totales |
| Prefill a 28k tokens | 8.191 tok/s |
| Prefill a 57k tokens | 7.781 tok/s |
| Tokens por paso del drafter | 4,43 (coding agéntico, muestreo opencode, 5 tokens de borrador) |

No se han publicado comparaciones directas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM: pesos de 32,6 GB más cabezal int8 de 0,51 GB y drafter de 0,79 GB; caché KV int8 de 8,0 GiB por tarjeta en la configuración de 2× RTX 3090.
- GPU recomendadas: 2× RTX 3090 (sm_86, Ampere) es la configuración objetivo; no se documentan otras.
- Cabe en GPU de consumo: sí, en 2× RTX 3090 con tensor parallelism (TP=2).
- Despliegue: requiere el fork vllm-idiotsavant (https://github.com/blairq/vllm-idiotsavant); se ofrece imagen Docker y fichero compose. No es compatible con vLLM estándar, llama.cpp, Ollama ni TGI sin adaptación.
- Latencia y throughput: ver tabla de benchmarks (253,2 tok/s en una petición, 650,9 tok/s con seis).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| qwen4-35b-a3b-idiotsavant | 58,5 B totales | 450.000 tokens | apache-2.0 | Hugging Face, requiere fork de vLLM |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | no disponible | Hugging Face oficial |
| yanauto/Qwen4-35B-A3B-Heretic | no disponible | no disponible | no disponible | Hugging Face (edición sin censura) |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no se puede establecer una comparación de rendimiento.

## Limitaciones y advertencias

- No es un checkpoint int4 de uso directo: sin el fork vllm-idiotsavant, que aplica las rotaciones de Hadamard y el formato int4g32m, el modelo genera salidas incorrectas.
- El adaptador LoRA rdsm-rl-v2 no está incluido en el repositorio y su entrenamiento no está documentado, lo que limita la reproducibilidad.
- Es una edición abliterada (sin censura): puede producir contenido que otros modelos rechazarían; requiere evaluación de riesgos y cumplimiento normativo antes de uso en producción.
- Riesgo de alucinación no cuantificado en la información disponible.
- Cobertura lingüística limitada a inglés, español y chino.
- Los resultados de agentes (10/10 sesiones, RPG con 17 tests) corresponden a una sola ejecución por caso, sin validación estadística.
- La licencia apache-2.0 se hereda del modelo base, pero las modificaciones (abliteración, LoRA, cuantización) pueden tener implicaciones legales según la jurisdicción.
- El contexto de 450.000 tokens solo es alcanzable con la caché KV configurada; con 6 peticiones concurrentes la ventana efectiva por petición se reduce (3,09 peticiones completas de 450k simultáneas según la model card).

## Enlaces

- Hugging Face: https://huggingface.co/BlairQ/qwen4-35b-a3b-idiotsavant
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Edición sin censura: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic
- Fork de vLLM: https://github.com/blairq/vllm-idiotsavant
- Papers referenciados en los tags: arxiv:2404.00456, arxiv:2405.16406, arxiv:2501.13484
