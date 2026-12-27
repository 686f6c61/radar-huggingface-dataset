# easyminnn/dexbench-11task-net-pt40k-roi-crop-v2-lr04-actrep4s-tl01-tlr2-preserve-s4-bs64-60k

## Resumen

`dexbench-11task-net-pt40k-roi-crop-v2-lr04-actrep4s-tl01-tlr2-preserve-s4-bs64-60k` es un checkpoint de pesos finales entrenados con pesos EMA (iteracion 60000) por el usuario `easyminnn`. El nombre y la ruta de entrenamiento (`cosmos3-tactile-wam/dexbench/dexbench_11task_net...`) indican que se trata de una politica de robótica manipulativa entrenada en un framework tipo Cosmos 3 con datos de DexBench (11 tareas) y presumiblemente con observaciones táctiles ("tactile-wam", ROI crop y "actrep" como abreviaturas de una variante de acción/representación).

El repositorio ocupa 32,0 GB y contiene únicamente los pesos de la política final en bf16 serializados en formato torch DCP, sin estado del optimizador. No se han publicado métricas, licencia, idiomas ni especificaciones formales de arquitectura, por lo que cualquier detalle técnico adicional debe considerarse no disponible a partir de la información proporcionada.

Su relevancia es limitada y muy específica: se trata de un artefacto de investigación reproducible (se referencian el código de entrenamiento, el commit exacto y los ficheros de configuración) útil para quien quiera inspeccionar o reproducir una política de manipulación entrenada en un entorno de 11 tareas, no de un modelo de propósito general listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (por ruta de entrenamiento, presumiblemente política de manipulación robótica sobre framework Cosmos 3 con observaciones táctiles; no formalizado en la model card) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos suministrados en bf16 en torch DCP; no se publican GGUF ni otras cuantizaciones) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje; el repo no declara idiomas) |
| Licencia | No disponible |
| Formato de pesos | torch DCP en bf16 (`iter_000060000/model`, EMA policy weights); no incluye estado del optimizador |

Metadatos adicionales del repositorio:

| Campo | Valor |
|---|---|
| ID de Hugging Face | easyminnn/dexbench-11task-net-pt40k-roi-crop-v2-lr04-actrep4s-tl01-tlr2-preserve-s4-bs64-60k |
| Tamano del repositorio | 32,0 GB |
| Fecha de creacion | 2026-12-27T15:56:37.000Z |
| Fecha de actualizacion | 2026-12-27T16:07:36.000Z |
| Descargas | 0 |
| Likes | 0 |
| Pipeline | No disponible |
| Tags | region:us |

## Arquitectura y entrenamiento

La model card no describe la arquitectura. Por los nombres de la ruta (`cosmos3-tactile-wam/dexbench`) y del checkpoint se deduce que se trata de una política entrenada dentro del framework Cosmos 3, asociada a un benchmark de manipulación con destreza ("dexbench") con 11 tareas, con incorporación de información táctil ("tactile-wam") e incremento de resolución mediante recorte de regiones de interés ("roi crop").

Los hiperparámetros se codifican en el nombre del experimento: `pt40k` (pretrain/step de 40.000 iteraciones), `lr04` (learning rate 0,4), `actrep4s` (repetición de acción de 4 pasos), `tl01` (posible recorte de truncamiento/relación temporal), `tlr2` (learning rate específico de algún componente), `preserve` (preservación parcial de pesos/componentes), `s4` (una variante o etapa designada s4) y `bs64` (tamaño de lote 64). El entrenamiento finaliza en la iteración 60.000, con pesos EMA escritos por `FinalEMAWeights`, sin estado del optimizador.

La configuración completa se encuentra en `config.yaml` y el comando de lanzamiento en `launch_info.yaml`, ambos integrantes del repositorio. No se menciona número de tokens ni composición del dataset, ni uso de RLHF/DPO, ni enumeración explícita de los 11 conjuntos de la tarea DexBench. La referencia de código es `github.com/jiminlx/cosmos-framework` en el commit `39c20abe1595772496787cd43f01dc77b3f0e737`, con un único cambio sin confirmar en el momento de la subida.

## Capacidades

- Política de manipulación robótica entrenada sobre 11 tareas de DexBench, presumiblemente en un entorno simulado o con datos reales de destreza (no se aclara cuál).
- Uso de observaciones táctiles (`tactile-wam`) además de la información de cámara/visual, con recorte de regiones de interés (`roi crop`) para aumentar la resolución efectiva de la entrada.
- Salida de acciones (no texto), con "actrep4s" sugiriendo un esquema de repetición de acción de 4 pasos.
- No se documentan capacidades de lenguaje, razonamiento textual, tool calling, agents ni multilingüismo: no es un modelo de lenguaje.
- No se registra ningún "thinking mode" ni etiquetas think en la model card.

## Casos de uso

- Reproducción de experimentos de robótica: descargar el checkpoint y ejecutarlo con el commit exacto del framework indica la ruta y los ficheros YAML para reproducir la iteración 60.000 y comparar con otras variantes del barrido de hiperparámetros.
- Análisis de barrido de hiperparámetros: comparar este experimento (lr04, bs64, roi crop v2, actrep4s) con otras ejecuciones del mismo barrido para estudiar cómo afectan `lr`, `bs` y el recorte de ROI al éxito de las 11 tareas.
- Evaluación de políticas con integración táctil: usar el modelo como referencia de baseline táctil contra políticas puramente visuales en el benchmark DexBench.
- Estudio de EMA frente a pesos finales: como el checkpoint contiene EMA y no estado del optimizador, sirve para medir el efecto de EMA en políticas de manipulación de destreza.
- Investigación sobre representaciones de acción: las configuraciones `actrep4s` y `tl01` permiten comparar distintas representaciones temporales de la acción sin reentrenar desde cero.
- Reentrenamiento o ajuste fino: los pesos bf16 en DCP son compatibles con las utilidades de carga del framework, por lo que pueden usarse como punto de partida para ajuste en tareas adicionales o con datos táctiles nuevos.
- Auditoría interna de modelos robóticos: inspeccionar 32 GB de pesos y el código asociado para analizar tamaño real, formatos y configuración del pipeline antes de su despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Aunque el nombre del experimento lo asocia a las 11 tareas de DexBench, la model card no incluye tasas de éxito ni comparativas numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 32,0 GB, un tamaño coherente con pesos bf16 (16 bits por parámetro) de una red de miles de millones de parámetros; el tamaño exacto y por tanto la VRAM de inferencia exacta no se declaran.
- GPU recomendadas: no disponibles en la documentación; por el tamaño del checkpoint, una GPU con 40-80 GB de memoria (A100/H100/L40S) es la opción razonable para cargarlo completo en bf16.
- Encaje en GPU de consumo: no se asegura. Una RTX 4090 de 24 GB no contiene el repositorio completo tal cual, y no se publican cuantizaciones (GGUF, int8, etc.) para reducir el requisito.
- Opciones de despliegue: solo se documenta la carga desde DCP mediante el framework Cosmos 3. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La model card no referencia ni compara con otras políticas de manipulación (por ejemplo, políticas de DexBench, Octo, OpenVLA u otros modelos de acción robótica), y no se dispone de datos de benchmark que permitan establecer una comparación rigurosa.

| Modelo | Parametros | Contexto | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| easyminnn/dexbench-11task-net-pt40k-roi-crop-v2-... | No disponible | No disponible | No disponible | No publicado | Repo de HF de 32,0 GB |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Ausencia de licencia: el repositorio no declara licencia, por lo que no hay autorización explícita para uso comercial ni redistribución; debe contactarse con el autor.
- Solo incluye pesos EMA de la política final: no hay estado del optimizador, con lo que no se puede reanudar el entrenamiento sin reconstruirlo.
- Código no fijado completamente al checkpoint: el autor indica un cambio sin confirmar en el repositorio de código en el momento de la subida, lo que podría comprometer la reproducción exacta.
- Es un artefacto de investigación sin documentación de arquitectura, datos ni métricas; no hay evidencia publicada de rendimiento en las 11 tareas.
- No es un modelo de lenguaje ni de propósito general: no se debe esperar generación de texto, razonamiento ni soporte multilingüe.
- Riesgo de sobreajuste y de generalización limitada al conjunto de tareas DexBench concreto.
- El total de 32,0 GB y la falta de cuantizaciones dificultan el despliegue en entornos con menos memoria.
- No hay número de descargas ni likes publicados; el modelo no ha sido validado por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/easyminnn/dexbench-11task-net-pt40k-roi-crop-v2-lr04-actrep4s-tl01-tlr2-preserve-s4-bs64-60k
- Repositorio de código: https://github.com/jiminlx/cosmos-framework (commit `39c20abe1595772496787cd43f01dc77b3f0e737`)
