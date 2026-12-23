# Maani/ARN.RNT1.5-9B

## Resumen

ARN.RNT1.5-9B es una redistribución de los pesos de Ornith-1.5-9B publicada por el usuario Maani en Hugging Face. El modelo original lo desarrolla ornith-ai y es un transformer denso de 9.197.093.888 parámetros (unos 9,2 B) diseñado para despliegue eficiente en una sola GPU. La model card indica que Ornith-1.5 parte de Ornith-1.0, construido a su vez sobre Qwen3.5 y Gemma4 con preentrenamiento continuado, mid-training y post-training adicionales.

La propuesta técnica de Ornith-1.5 es un bucle de auto-mejora de extremo a extremo: en lugar de depender de un conjunto fijo de tareas curadas por humanos y de harnesses diseñados manualmente, el sistema genera nuevas tareas de entrenamiento, descubre estrategias para resolverlas y mejora la política mediante aprendizaje por refuerzo. El modelo se distribuye con licencia MIT y en formatos transformers y GGUF (con cuantización imatrix), lo que facilita su integración tanto en pipelines de inferencia en servidor como en entornos locales.

Su relevancia actual radica en que, con solo 9,2 B de parámetros densos, la model card reporta resultados muy altos en tareas de agentes de código (SWE-bench Verified 70,6; Terminal-Bench 2.1 con Terminus-2 46,2), superando a Qwen3.5-9B en esas mismas pruebas y acercándose a modelos MoE de mayor tamaño como Qwen3.6-35B-A3B.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (no disponible el detalle interno; la model card no especifica más allá de "9B dense model") |
| Parámetros totales | 9.197.093.888 (≈9,2 B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF con imatrix (etiqueta del repo); otros niveles de cuantización no disponibles |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) y GGUF |
| Tamaño del repositorio | 16,5 GB |
| Pipeline | text-generation |
| Etiquetas | transformers, gguf, text-generation, endpoints_compatible, imatrix, conversational |

## Arquitectura y entrenamiento

Ornith-1.5-9B es un modelo denso de 9,2 B de parámetros, presentado por el autor como el miembro más ligero de la familia Ornith-1.5, pensado para despliegue en una sola GPU y con una variante cuantizada (Ornith-1.5-9B-Mobile) orientada a dispositivos móviles. La model card no detalla el número de capas, dimensiones ocultas ni la longitud de contexto, por lo que esos datos figuran como no disponibles.

El entrenamiento se describe en dos fases heredadas de Ornith-1.0 (preentrenamiento continuado, mid-training y post-training sobre bases Qwen3.5 y Gemma4) más una extensión de Ornith-1.5 que amplía el bucle de auto-mejora: se optimizan conjuntamente la generación de tareas, la construcción de scaffolds y los rollouts de solución. El modelo genera continuamente nuevas tareas de entrenamiento, descubre estrategias efectivas para resolverlas y mejora su política mediante refuerzo. La model card remite a un blog para los detalles del diseño de tareas, harness y recompensas de rollout. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO de forma explícita.

## Capacidades

- Generación de texto conversacional (etiqueta "conversational" en el Hub).
- Razonamiento y resolución de tareas de agentes de código, con resultados destacados en SWE-bench Verified y Terminal-Bench 2.1.
- Edición y resolución de incidencias en repositorios de software (SWE-bench Pro).
- Uso en entornos de agente de terminal, evaluado con harnesses Terminus-2 y Claude Code.
- Compatibilidad con endpoints (etiqueta endpoints_compatible del Hub).
- Capacidad multilingüe: no disponible (no se documentan idiomas soportados).
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Resolución automática de incidencias en repositorios: el modelo puede recibir un issue y el contexto del repositorio para proponer un parche; su puntuación de 70,6 en SWE-bench Verified lo hace adecuado para pipelines de triaje y corrección de bugs en CI.
- Agentes de terminal y automatización de DevOps: con 46,2 en Terminal-Bench 2.1 (Terminus-2) y 47 con Claude Code, puede ejecutar tareas multi-paso en shells y entornos de línea de comandos.
- Asistente de programación en IDE: al ser un modelo denso de 9,2 B y con variante GGUF, puede ejecutarse en local para autocompletado y refactorización sin depender de la nube.
- Despliegue en dispositivo móvil: la existencia de Ornith-1.5-9B-Mobile cuantizado permite integrar el modelo en aplicaciones de móvil para asistencia conversacional offline.
- Evaluación de parches y revisión de código en pull requests: el modelo puede analizar diffs y señalar riesgos, aprovechando su entrenamiento en tareas de SWE-bench Pro (47,5).
- Generación de tareas y datos sintéticos para entrenamiento: el propio diseño de auto-mejora del modelo sugiere su uso en la generación de tareas y rollouts para otros procesos de RL.
- Chat conversacional de propósito general: la etiqueta "conversational" y la licencia MIT permiten integrarlo en productos de atención al usuario sin restricciones comerciales.

## Benchmarks y rendimiento

Datos reportados en la model card de Ornith-1.5-9B (comparativa con Ornith-1.0-9B, Qwen3.5-9B, Qwen3.6-35B-A3B y Gemma-4-31B):

| Benchmark | Ornith-1.5-9B | Ornith-1.0-9B | Qwen3.5-9B | Qwen3.6-35B-A3B | Gemma-4-31B |
|---|---|---|---|---|---|
| Terminal-Bench 2.1 (Terminus-2) | 46,2 | 43,1 | 21,3 | 52,5 | 42,1 |
| Terminal-Bench 2.1 (Claude Code) | 47 | 40,6 | 18,9 | 49,2 | - |
| SWE-bench Verified | 70,6 | 69,4 | 53,2 | 73,4 | 52 |
| SWE-bench Pro | 47,5 | 42,9 | 31,3 | 49,5 | 35,7 |

La model card incluida en la información proporcionada está truncada tras la fila de SWE-bench Pro, por lo que pueden existir más resultados no recogidos aquí.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 18-20 GB solo para pesos, más overhead de contexto y KV cache; el repositorio ocupa 16,5 GB.
- En cuantización GGUF de 8 bits: en torno a 10 GB de VRAM; en 4 bits: en torno a 5-6 GB (estimaciones basadas en el tamaño de parámetros, no publicadas por el autor).
- GPU recomendadas para fp16: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en fp16 con contexto limitado, y en GPUs de 8-12 GB con cuantización GGUF de 4-8 bits.
- Opciones de despliegue: transformers (formato safetensors), llama.cpp/Ollama/LM Studio mediante los ficheros GGUF con imatrix, y servidores compatibles con endpoints (etiqueta endpoints_compatible). vLLM y TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SWE-bench Verified | Terminal-Bench 2.1 (Terminus-2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ornith-1.5-9B (ARN.RNT1.5-9B) | 9,2 B denso | No disponible | 70,6 | 46,2 | MIT | Hugging Face (transformers + GGUF) |
| Ornith-1.0-9B | 9 B denso (no confirmado) | No disponible | 69,4 | 43,1 | No disponible | Hugging Face (ornith-ai) |
| Qwen3.5-9B | 9 B | No disponible | 53,2 | 21,3 | No disponible | No disponible |
| Qwen3.6-35B-A3B | 35 B totales / 3 B activos (MoE) | No disponible | 73,4 | 52,5 | No disponible | No disponible |
| Gemma-4-31B | 31 B | No disponible | 52 | 42,1 | No disponible | No disponible |

Ornith-1.5-9B supera claramente a Qwen3.5-9B en todas las pruebas de código reportadas y se acerca a Qwen3.6-35B-A3B, un MoE de 35 B totales, con menos de un tercio de los parámetros totales.

## Limitaciones y advertencias

- La model card está truncada en la información disponible; faltan datos de contexto, idiomas y detalles de entrenamiento.
- No se documentan sesgos conocidos ni evaluación de seguridad o alineación.
- Riesgo de alucinación: no evaluado en la información proporcionada; en tareas de código conviene validar los parches generados con tests automáticos.
- Longitud de contexto no disponible, lo que impide garantizar el manejo de repositorios o conversaciones largas.
- Idiomas soportados no disponibles; no se puede asumir un buen rendimiento en castellano sin evaluación previa.
- La licencia MIT permite uso comercial sin restricciones, pero el modelo es una redistribución de terceros (Maani) de pesos de ornith-ai; conviene verificar la procedencia y la integridad de los ficheros antes de usarlos en producción.
- El repositorio pesa 16,5 GB y mezcla safetensors y GGUF; verificar qué ficheros se descargan para evitar consumos innecesarios de disco y ancho de banda.
- Los benchmarks provienen del autor del modelo original y no de una evaluación independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Maani/ARN.RNT1.5-9B
- Repositorio de origen (GGUF): https://huggingface.co/ornith-ai/Ornith-1.5-9B-GGUF
- Licencia: https://huggingface.co/ornith-ai/Ornith-1.5-9B/blob/main/LICENSE
- Blog de Ornith-1.5: https://ornith.ai/ornith_1_5.html
