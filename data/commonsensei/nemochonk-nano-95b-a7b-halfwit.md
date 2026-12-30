# commonsensei/NemoChonk-Nano-95B-A7B-HalfWit

## Resumen

NemoChonk-Nano-95B-A7B-HalfWit es un adaptador PEFT de tipo LoRA publicado por el usuario commonsensei sobre el modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un modelo Mistral de arquitectura MoE con 95B de parámetros totales y 7B activos. El adaptador se creó mediante weight-space programming: una actualización en forma cerrada de rango 1 (W + uv^T) aplicada únicamente a `mlp.shared_experts.w2` en 11 de las 40 capas del modelo base, sin ningún paso de gradiente ni entrenamiento convencional. El artefacto completo ocupa 156,7 KB y deja intactos todos los expertos enrutados, los pesos de atención/SSM y 29 de las 40 capas (0 % ΔW).

El problema que resuelve es la verbosidad excesiva en la fase de razonamiento: el modelo base tiende a entrar en bucles de autoverificación y "dream-building" que disparan el consumo de tokens. HalfWit reduce el número de tokens de salida en un factor de 2,43× en Terminal-Bench 2.1 manteniendo una fidelidad top-1 del 99,0 % (KL de 0,0067 nats) tras la etiqueta think y conservando la aceptación nativa de decodificación especulativa MTP. Incluye un script `patch_nemochonk_mlx.py` para aplicar el adaptador sobre checkpoints MLX cuantizados o BF16 en aproximadamente 3 segundos.

Es relevante porque demuestra una técnica de ajuste de bajo coste computacional (kilobytes de adaptador, sin entrenamiento) que mejora el rendimiento agéntico en tareas de terminal, código y uso de herramientas, y porque su formato permite integrarlo en flujos de despliegue local en Apple Silicon sin re-descargar pesos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE tipo Mistral (base model), adaptador PEFT/LoRA de rango 1 sobre `mlp.shared_experts.w2` |
| Parámetros totales | 95B (modelo base; el adaptador pesa 156,7 KB) |
| Parámetros activos | 7B (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible para el adaptador; el script de parcheo admite checkpoints MLX en oQ3e, 4-bit, 8-bit y BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT); script Python para MLX (`patch_nemochonk_mlx.py`) |
| Librería | peft |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview |
| Pipeline | text-generation |
| Tamaño del repositorio | 0,0 GB (reportado por Hugging Face) |

## Arquitectura y entrenamiento

El adaptador se construye sobre un modelo base Mistral de tipo Mixture of Experts con 95B de parámetros totales y 7B activos, que según la model card incorpora capas de atención/SSM y decodificación especulativa MTP (multi-token prediction). HalfWit no entrena pesos: aplica una actualización de rango 1 en forma cerrada (W + uv^T) sobre el módulo `mlp.shared_experts.w2` en 11 de las 40 capas, lo que supone un 0 % de modificación en el resto de la red (todos los expertos enrutados, pesos de atención/SSM y 29 de las 40 capas permanecen bit-exactos). No hay pasos de gradiente, RLHF ni DPO documentados en la información proporcionada.

La innovación técnica principal es el uso de weight-space programming para corregir patrones de razonamiento verbosos sin reentrenamiento: la actualización de rango 1 actúa como un sesgo direccional en los expertos compartidos que suprime los bucles de autoverificación y "dream-building" (por ejemplo, el bucle de 16K tokens en el turno 3 reportado en el modelo stock). La model card reporta una fidelidad top-1 post-etiqueta think del 99,0 % (KL de 0,0067 nats) y compatibilidad total con la aceptación nativa de decodificación especulativa MTP. El parcheo sobre MLX se aplica en unos 3 segundos mediante hardlinks a los shards existentes, con un espacio extra en disco prácticamente nulo.

## Capacidades

- Generación de texto con modo de razonamiento (etiquetas think) más conciso que el modelo base.
- Razonamiento agéntico multi-turno y multi-paso, con corrección de bucles de sobre-verificación.
- Uso de herramientas y function calling: la model card reporta 41/41 llamadas válidas en la tarea A1 (agente multi-turno).
- Tareas de ingeniería de software y terminal: edición de código, ejecución de comandos shell, depuración.
- Tareas de administración de sistemas y operaciones de ficheros (recuperación de WAL de bases de datos, certificados, ramas de Git).
- Ciencia de datos y procesamiento de datos (inferencia de modelos, resumen de logs por rangos de fecha).
- Matemáticas y computación científica (cálculo de autovalores máximos, modernización de stacks científicos).
- Análisis forense de logs extensos (43K tokens en la tarea L1).
- Soporte multilingüe: no disponible (la model card no lo documenta).
- Capacidad de visión: el entorno de evaluación usa `skip_vision_encoder=true`, lo que sugiere que el modelo base tiene encoder de visión, pero el adaptador no documenta capacidades de visión.

## Casos de uso

- Agente de terminal autónomo en producción: el adaptador reduce el consumo de tokens 2,43× y el tiempo de pared 1,74× en Terminal-Bench 2.1 (50,5 min frente a 87,9 min), lo que evita timeouts en entornos con límite de 900 s y hardware local de ~50–56 tok/s. Es adecuado porque corrige los bucles de sobre-verificación que causan los timeouts.
- Automatización de operaciones de bases de datos y recuperación de ficheros: en `db-wal-recovery` HalfWit resuelve 7/7 pruebas en 3,9K tokens (1,7 min), frente al stock que agota el timeout con 0/7 tras quemar 39,3K tokens; útil para pipelines de recuperación en entornos limitados.
- Generación y modernización de código en CI/CD: con 63/64 aserciones pytest superadas frente a 54/64 del stock y 2,43× menos tokens, encaja en pipelines donde el coste de salida y la latencia importan; la tarea `cobol-modernization` reduce tokens de 37,7K a 11,2K.
- Agente multi-turno con herramientas (function calling): 14/14 evaluaciones y 41/41 llamadas válidas en la tarea A1, frente a 3/14 del stock; adecuado para asistentes que encadenan consultas a APIs y ejecución de comandos.
- Análisis forense de logs extensos: procesa 43K tokens en 3,4K tokens de salida (6,18× más eficiente que el stock, 21,0K); útil para correlación de incidentes en entornos de seguridad.
- Despliegue local en Apple Silicon: el script `patch_nemochonk_mlx.py` permite aplicar el adaptador sobre checkpoints MLX oQ3e/4-bit/8-bit/BF16 en ~3 s con hardlinks, lo que hace viable actualizar un modelo de 95B en un Mac sin re-descargar pesos.
- Cálculo científico y matemático: 27/27 aserciones en `largest-eigenval` con 12,3K tokens; adecuado para tutorías o automatización de scripts numéricos aunque en esta tarea el stock consume menos tokens (10,6K).

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluación secuencial en Apple M2 Max 64 GB, `harbor 0.32.0`, `terminus-2` con `effort=high`, `temp=0.7`, `max_turns=60`, `oMLX 0.8.10.dev1`, ~50–56 tok/s):

| Suite | HalfWit | Stock | Ratio de tokens |
|---|---:|---:|---:|
| Terminal-Bench 2.1 (10 categorías) | 9/10 (90,0 %) · 76,7K · 50,5 min | 8/10 (80,0 %) · 186,6K · 87,9 min | 2,43× |
| Aserciones pytest en TB 2.1 | 63/64 (98,4 %) | 54/64 (84,4 %) | — |
| Hard Coding & Agentic Core 4 (F1, F2, B1, B2) | 0,870 · 53,8K | 0,750 · 226,4K | 4,21× |
| Rust C2 (WAL + OOM Compactor) | 12/12 ×2 · 4,2K | — · 35,6K | 8,48× |
| L1 (forense de logs 43K tokens) | 6/6 ×2 · 3,4K | — · 21,0K | 6,18× |
| A1 (agente multi-turno con herramientas) | 14/14 ×2 · 41/41 llamadas válidas | 3/14 | — |

Nota de la model card: los timeouts de pared locales de 900 s penalizan al stock en hardware a 50–56 tok/s; en hardware H100/B200 a 200+ tok/s la reducción de 2,43× se traduce en ~-59 % de latencia y coste de salida facturado. También se reportan 99,0 % de fidelidad top-1 (KL 0,0067 nats) y 0 % de modificación de pesos en expertos enrutados, atención/SSM y 29 de las 40 capas.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador aislado; para el modelo base MoE de 95B activando 7B, se requieren aproximadamente 40–50 GB en BF16 en GPU (estimación no documentada en la ficha); con cuantización MLX oQ3e el uso baja sustancialmente, aunque la model card no da cifras.
- GPU recomendadas: la evaluación publicada usa Apple M2 Max 64 GB con ~75 % de offload asíncrono de MoE; la model card menciona H100/B200 como entornos donde el stock alcanza 200+ tok/s.
- ¿Cabe en GPU de consumo?: no hay datos; por el tamaño del modelo base (95B totales) no cabe en una única RTX 4090 a 24 GB sin cuantización agresiva y offload, y la ficha no lo confirma.
- Opciones de despliegue: PEFT sobre el modelo base en PyTorch; MLX mediante `patch_nemochonk_mlx.py` sobre checkpoints cuantizados (oQ3e, 4-bit, 8-bit) o BF16; oMLX 0.8.10.dev1 con Lightning MTP y offload asíncrono de MoE.
- Latencia y throughput estimados: ~50–56 tok/s en Apple M2 Max 64 GB con oMLX y `skip_vision_encoder=true`; 200+ tok/s citados para H100/B200; reducción de tiempo de pared de 87,9 min a 50,5 min en el conjunto de 10 tareas de TB 2.1.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento comparable | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-HalfWit | 95B totales / 7B activos (base) | no disponible | TB 2.1: 9/10 · 76,7K tokens; Core 4: 0,870 | Apache 2.0 | Hugging Face (adaptador PEFT, 0 descargas) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (stock) | 95B / 7B | no disponible | TB 2.1: 8/10 · 186,6K tokens; Core 4: 0,750 | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoría MoE (p. ej. otros Mistral MoE de 7B activos) | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa publicada es frente al modelo base stock, sobre el que HalfWit mejora +10 puntos en Terminal-Bench 2.1 y reduce tokens 2,43×. No se ha encontrado en la búsqueda web ningún modelo comparable adicional (la búsqueda solo devolvió un perfil de LinkedIn no relacionado).

## Limitaciones y advertencias

- El adaptador es de 156,7 KB y solo se ha evaluado frente a su modelo base; no se ha probado sobre otros modelos Mistral ni sobre versiones posteriores del base.
- La mayoría de los benchmarks se ejecutaron en Apple M2 Max con oMLX y `skip_vision_encoder=true`; el rendimiento en GPU datacenter (H100/B200) solo se infiere, no se reporta directamente.
- El tamaño del repositorio es 0,0 GB y las descargas/likes son 0; no hay validación independiente por parte de terceros.
- Riesgo de alucinación: no documentado; el modelo base conserva 99,0 % de fidelidad top-1 tras la etiqueta think, pero no hay mediciones de alucinación.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible (la model card no especifica idiomas).
- Contexto: no disponible (no se documenta la longitud máxima de contexto).
- Restricciones de licencia: Apache 2.0 en el adaptador; el modelo base es Apache 2.0 según la etiqueta, pero conviene verificar las condiciones del repo `mistralai/NemoChonk-Nano-95B-A7B-Preview`.
- El adaptador modifica 11 de 40 capas; aunque el 0 % ΔW en el resto reduce el riesgo de deriva, no hay auditoría pública de efectos secundarios en tareas fuera de los benchmarks publicados.
- La técnica es sensible al checkpoint: requiere el script de parcheo MLX y un modelo base compatible; el parcheo por hardlinks no agrega un fichero de pesos separado si se aplica en local.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/commonsensei/NemoChonk-Nano-95B-A7B-HalfWit
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Script de parcheo MLX citado en la model card: `patch_nemochonk_mlx.py` (incluido en el repositorio)
- Visualizador interactivo citado en la model card: `space/index.html` (incluido en el repositorio)
- Suite de evaluación citada: `terminal-bench/terminal-bench-2-1` (no se ha encontrado URL directa en la información disponible)
- Búsqueda web: solo se devolvió un perfil de LinkedIn no relacionado (https://fr.linkedin.com/in/kave-moloudi-5b4938b3), sin utilidad para esta ficha.
