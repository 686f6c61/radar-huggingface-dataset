# Monita108/libero_6task

## Resumen

`Monita108/libero_6task` es un repositorio de peso ligero de investigacion para el benchmark de manipulacion robotica LIBERO. Desarrollado por el usuario Monita108, no contiene un modelo monolítico nuevo, sino un conjunto de seis deltas de parámetros visuales ("visual donors") extraídos en el paso 2.000 de seis entrenamientos independientes del baseline OpenVLA-OFT sobre las tareas globales 3, 10, 20, 29, 32 y 34 de LIBERO.

El modelo base es `RLinf/RLinf-OpenVLAOFT-LIBERO-130`, un fine-tuning de OpenVLA-OFT sobre LIBERO publicado por RLinf y marcado MIT. El repositorio incluye el baseline congelado completo en el directorio `baseline` y, en `visual_deltas`, los increments FP32 de la columna visual de cada uno de los seis entrenamientos. Para reconstruir un "donor", se suma el delta correspondiente a cada parámetro del backbone visual en FP32 y se cargan sin cambios el resto de capas del baseline.

Su relevancia es metodológica: facilita análisis de checkpoint arithmetic, transferencia entre tareas LIBERO, merging de backbones visuales y estudio de cómo evolucionan los parámetros visuales en RL/IL sobre robótica. La licencia del propio repositorio no está declarada de forma explícita en la metadata, mientras que el modelo base se indica como MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OpenVLA-OFT (vision-language-action) con backbone visual de tipo ViT y columna visual parametrizada; el repositorio almacena deltas sobre el baseline |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 para los deltas visuales; cuantizaciones del baseline no disponibles |
| Idiomas soportados | no disponibles |
| Licencia | no disponible en este repo (el modelo base RLinf-OpenVLAOFT-LIBERO-130 se indica como MIT) |
| Formato de pesos | safetensors (deltas FP32 en `visual_deltas`, baseline en `baseline`), manifiesto en `checkpoint_manifest.json` |

## Arquitectura y entrenamiento

El repo no entrena un modelo nuevo, sino que materializa los deltas de seis fine-tunings independientes. La arquitectura subyacente es la de OpenVLA-OFT: un VLA que combina un codificador visual tipo ViT con un modelo de lenguaje y una cabeza de acción, condicionando la generación de trayectorias robóticas en tareas de manipulación LIBERO. El baseline congelado corresponde a `RLinf/RLinf-OpenVLAOFT-LIBERO-130`, un checkpoint de RLinf.

Los deltas se extrajeron en el paso 2.000 de cada entrenamiento sobre las tareas globales 3, 10, 20, 29, 32 y 34. Cada checkpoint almacena, mapeados por nombre, los incrementos FP32 de los parámetros del backbone visual; la reconstrucción del donor se hace sumando el incremento al parámetro correspondiente del baseline en FP32 y cargando sin modificar todas las demás capas. El directorio `visual_deltas` contiene seis ficheros (uno por tarea) y `checkpoint_manifest.json` documenta tamaños exactos y hashes SHA-256. No se proporciona información sobre el dataset de entrenamiento, número de tokens, composición, ni sobre uso de RLHF/DPO (no aplica en un pipeline robótico de este tipo).

## Capacidades

- Generación de acciones robóticas de manipulación para las seis tareas LIBERO globales 3, 10, 20, 29, 32 y 34 a partir del estado visual y el objetivo.
- Reconstrucción programática de donantes ("visual donors") mediante suma en FP32 de deltas al baseline visual.
- Análisis de evolución de parámetros visuales entre tareas (checkpoint arithmetic).
- Integración con pipelines existentes de OpenVLA-OFT y RLinf (mismo esquema de nombres de parámetros).
- Verificación de integridad mediante `checkpoint_manifest.json` con SHA-256.
- No dispone de generación de texto general, tool calling, agentes, capacidades multilingües, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Estudio de checkpoint arithmetic en VLAs: sumar o interpolar deltas visuales FP32 entre tareas LIBERO para analizar transferencia o interferencia entre tareas, algo útil cuando se diseña merging de modelos robóticos.
- Reconstrucción controlada de un donor: además del baseline completo, generar el checkpoint de una tarea concreta (por ejemplo, la tarea 20) en FP32 para reproducir experimentalmente el efecto del fine-tuning visual en esa tarea.
- Análisis de deriva de parámetros visuales: cuantificar la magnitud y localización de los increments FP32 por capa a lo largo de seis tareas y seis checkpoints, para diagramar qué capas del ViT cambian más.
- Benchmark LIBERO en reproducibilidad: utilizar los deltas junto al baseline para reproducir exactamente resultados intermedios (paso 2.000) en un entorno de evaluación controlado tipo SimplerEnv/Robosuite/LIBERO.
- Pipeline de merging experimental: aplicar algoritmos de task arithmetic (TIES, DARE, suma simple) sobre los seis deltas y evaluar si el modelo combinado mantiene competencia en el conjunto de tareas globales.
- Auditoría de integridad de checkpoints: usar `checkpoint_manifest.json` para validar SHA-256 y tamaños tras la descarga desde Hugging Face en un entorno industrial o de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del repo es de 110,7 GB (incluyendo baseline y seis deltas FP32), lo que refleja la suma de todos los artefactos, no la memoria de inferencia.
- El baseline OpenVLA-OFT completo con backbone ViT más LLM requiere, según el tamaño exacto del modelo base (no detallado en la información proporcionada), múltiples GPUs de datacenter en FP16/BF16; no se puede concretar sin la cifra de parámetros totales.
- GPUs recomendadas: no disponible explícitamente. Por el tamaño típico de OpenVLA-OFT, se asume hardware tipo A100/H100 para inferencia y entrenamiento, pero este dato no está corroborado por la información proporcionada.
- Cabe en consumer GPU: no disponible la confirmación; los deltas FP32 en disco son compatibles en memoria de sistema, pero la reconstrucción y ejecución del modelo completo no se garantiza en GPUs de consumo sin cuantización.
- Opciones de despliegue: el formato `safetensors` es compatible con pipeline de Hugging Face Transformers, vLLM podría no soportar la cabeza de acción vision-language-action sin adaptación, y llama.cpp/Ollama no están indicados como soportados (no disponible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|
| `Monita108/libero_6task` | Deltas visuales FP32 sobre baseline OpenVLA-OFT | no disponible (base MIT) | Hugging Face, 0 descargas, 0 likes | Enfoque en análisis de checkpoints, no modelo para producción |
| `RLinf/RLinf-OpenVLAOFT-LIBERO-130` | Checkpoint VLA completo sobre LIBERO | MIT | Hugging Face | Modelo base congelado del que derivan los deltas |
| OpenVLA / OpenVLA-OFT (variantes oficiales) | VLA para manipulación | MIT (OpenVLA) | Hugging Face, repos públicos | Alternativas canónicas; no son donantes de checkpoints |

## Limitaciones y advertencias

- El repositorio no es un modelo listo para usar: requiere reconstrucción explícita (suma FP32) para generar cada donor.
- La licencia del propio repo no está declarada; aunque el modelo base sea MIT, conviene verificar la del baseline antes de uso comercial.
- No se declaran idiomas, contexto, pipeline ni benchmarks del modelo; cualquier evaluación de rendimiento debe hacerse en LIBERO.
- No hay garantía de que la suma FP32 de los deltas reproduzca exactamente el checkpoint del paso 2.000 si existen capas no visuales modificadas no registradas en el repo.
- Riesgo de alucinación en robótica se traduce en acciones incorrectas o no convergentes; no hay evaluación de seguridad publicada.
- Sesgos: no hay análisis publicado de sesgos del dataset LIBERO ni de la composición del entrenamiento.
- Es un repo de investigación con 0 descargas y 0 likes; su soporte y mantenimiento no están garantizados.
- No se documenta la compatibilidad con pipelines de producción (vLLM, TGI, etc.) ni latencia en tiempo real, algo crítico en robótica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Monita108/libero_6task
- Modelo base en Hugging Face: https://huggingface.co/RLinf/RLinf-OpenVLAOFT-LIBERO-130
- Referencia a LIBERO (benchmark): no disponible en la información proporcionada
- Referencia a OpenVLA-OFT (paper/código): no disponible en la información proporcionada
- Demo o blog del autor: no disponible en la información proporcionada
