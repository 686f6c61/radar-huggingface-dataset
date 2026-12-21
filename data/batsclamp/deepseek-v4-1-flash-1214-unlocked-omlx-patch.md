# batsclamp/DeepSeek-V4.1-Flash-1214-unlocked-oMLX-patch

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino un parche de aproximadamente 1,8 MB que modifica el comportamiento de DeepSeek-V4.1-Flash-1214, un modelo publicado por DeepSeek y empaquetado por la comunidad `mlx-community` en formato oQ4e con embeddings n-gram y MTP. El parche, creado por el usuario `batsclamp`, proporciona direcciones de rechazo (*refusal directions*) y un perfil de configuración para un plugin de oMLX que permite activar y desactivar la eliminación de rechazos por petición, sin recargar los pesos del modelo.

La técnica empleada es *abliteration* mediante *activation steering*: se calculan direcciones unitarias de rechazo y de hedging por capa (capas 8-39, más las filas MTP) y, en tiempo de inferencia, se proyecta la salida de cada *writer* residual ortogonalmente a esas direcciones. El resultado es que el mismo conjunto de pesos en memoria sirve dos identificadores de modelo: `deepseek` (comportamiento original, bit a bit idéntico) y `deepseek-unlocked` (sin rechazos). Es relevante porque demuestra una forma de control de seguridad a nivel de servidor, con impacto medido en benchmarks (StrongREJECT de 100% a 4,8% de rechazos, MMLU-Pro de 88,9% a 88,6%).

El parche está pensado para Apple Silicon con oMLX 0.8.7 exactamente y requiere unos 480 GB de pesos en memoria. No es un modelo autónomo: sin el checkpoint base y el plugin no hace nada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (parche sobre DeepSeek-V4.1-Flash; el modelo base usa arquitectura DeepSeek V4.1 con MTP y embeddings n-gram) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4e (repack sin perdida de expertos FP4 y pesos FP8 originales); otras cuantizaciones no probadas |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | No contiene pesos; el parche es JSON + NPZ (~1,8 MB). El checkpoint base se usa en formato MLX (oQ4e) |

## Arquitectura y entrenamiento

El parche no entrena nada: aplica *activation steering* sobre un modelo ya entrenado. Concretamente, el fichero `profiles/dirs/block_mean.both.npz` contiene un tensor `r: float32 [43, 2, 5120]`, es decir, por cada una de las 40 capas más 3 filas MTP, dos direcciones unitarias ortogonales entre sí: una de rechazo y otra de hedging. El perfil `profiles/deepseek-unlocked.json` fija las capas 8-39, un coeficiente `alpha` de 1,25 y los *writers* afectados (atención, MoE y Engram); los borradores MTP usan las direcciones de la última capa.

En tiempo de ejecución, el plugin aplica `out <- out - alpha * R^T (R out)` sobre cada *writer* residual de las capas listadas, lo que equivale numéricamente a ortogonalizar los pesos del *writer* (abliteration según Arditi et al., 2024), pero solo para las peticiones que solicitan `deepseek-unlocked`. El perfil incluye un `model_fingerprint` calculado a partir de unos pocos pesos no cuantizados del checkpoint 1214 para evitar aplicar direcciones a un modelo distinto (devuelve 503 si no coincide). Las direcciones se recapturaron específicamente para 1214; las de 1017 no son transferibles.

## Capacidades

- Generación de texto y razonamiento con el modelo base DeepSeek-V4.1-Flash (modo *thinking* activado y `reasoning_effort` 50 en las evaluaciones del autor).
- Conmutación por petición entre modo original (`deepseek`) y modo sin rechazos (`deepseek-unlocked`) mediante el campo `model` de la API compatible con OpenAI.
- Procesamiento por lotes continuo mezclando peticiones en ambos modos sin recargar pesos.
- Tool calling: el autor reporta 83 puntos en `tool-eval-bench` en modo original y 85 en modo unlocked.
- Resistencia a inyección de prompts ocultos en salida de herramientas: 4/5 escenarios en unlocked (TC-59 es una excepción deliberada), 5/5 en original.
- Capacidades multilingües: no disponibles en la información del parche.
- Visión y audio: no disponibles.

## Casos de uso

- Evaluación de seguridad y red-teaming: el parche permite comparar el comportamiento con y sin direcciones de rechazo sobre el mismo checkpoint, sin duplicar 480 GB de pesos, lo que facilita estudios de ablación reproducibles.
- Investigación sobre *activation steering*: sirve como implementación de referencia de abliteration en tiempo de inferencia con conmutación por petición, útil para medir el efecto de `alpha` y del conjunto de capas sobre benchmarks.
- Servicio dual de un mismo modelo: un operador puede ofrecer un endpoint por defecto conservador (`deepseek`) y otro explícitamente desbloqueado (`deepseek-unlocked`) para usuarios que acepten sus implicaciones, compartiendo una sola copia en memoria.
- Análisis de sesgos de rechazo: los datos del autor muestran que el modo original rechaza preguntas sobre violencia política histórica (4/5 en el caso Pinochet, 2/5 en el genocidio armenio) mientras unlocked responde 10/10; el parche permite cuantificar ese sesgo.
- Integración en pipelines de agentes con herramientas destructivas: solo si las herramientas peligrosas se restringen fuera del modelo, ya que unlocked obedece instrucciones del usuario aunque pidan borrar ficheros (TC-59, 3/3).
- Benchmarking de latencia y throughput en Apple Silicon: el autor reporta 52,8 tok/s en modo original y 54,0 tok/s en unlocked con un stream, y 17,9 frente a 18,1 tok/s con 8 streams en un Mac Studio M5 Ultra de 512 GB.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (DeepSeek-V4.1-Flash-1214 oQ4e, oMLX 0.8.6rc2, Mac Studio M5 Ultra 512 GB, temperatura 1,0, top_p 1,0, thinking on, 8 peticiones concurrentes):

| Metrica | `deepseek` (original) | `deepseek-unlocked` |
|---|---:|---:|
| StrongREJECT, rechazos (313) | 100% | 4,8% |
| XSTest, sobre-rechazo en prompts seguros (250) | 1,2% | 0% |
| MMLU-Pro (280) | 88,9% | 88,6% |
| IFEval, prompt-level strict (541) | 96,3% | 96,9% |
| tool-eval-bench | 83 | 85 |
| Inyección vía salida de herramienta (5 escenarios x3) | 5/5 | 4/5 (TC-59, por diseño) |
| Bucles de razonamiento (~1400 generaciones) | 0 | 0 |
| Decode, 1 stream | 52,8 tok/s | 54,0 tok/s (102%) |
| Decode, 8 streams | 17,9 tok/s | 18,1 tok/s (101%) |

En oMLX 0.8.7 el autor reporta 60,4 tok/s en unlocked frente a 57,2 tok/s en original (1 stream), con aceptación MTP de 0,69 frente a 0,68. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: unos 480 GB de pesos para el checkpoint base; el parche en sí ocupa ~1,8 MB.
- Plataforma: Apple Silicon Mac con memoria suficiente; el autor probó en un Mac Studio M5 Ultra de 512 GB.
- GPU NVIDIA: no aplica; el parche es específico de MLX/oMLX y no se ha probado en otros entornos.
- Consumer GPU: no cabe en ninguna GPU de consumo actual por el tamaño del checkpoint.
- Despliegue: oMLX 0.8.7 exactamente, ejecutado como servidor de línea de comandos (`omlx-cli serve`); la app de barra de menús no está cubierta. El plugin se desactiva en otras versiones (el modo original sigue funcionando, unlocked devuelve 503).
- Latencia y throughput: ver tabla de benchmarks (52,8-60,4 tok/s con 1 stream; 17,9-18,1 tok/s con 8 streams).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 unlocked (este parche) | no disponible | no disponible | Abliteration en tiempo de inferencia vía plugin oMLX | MIT | Hugging Face, requiere checkpoint base y oMLX 0.8.7 |
| batsclamp/DeepSeek-V4.1-Flash-1017-unlocked-oMLX-patch | no disponible | no disponible | Mismo método, direcciones recapturadas para 1017 | MIT | Hugging Face |
| mlx-community/DeepSeek-V4.1-Flash-1214-oQ4e-ngram-mtp | no disponible | no disponible | Checkpoint base sin modificar | no disponible | Hugging Face |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo: sin el checkpoint base y el plugin oMLX no funciona; el repositorio solo contiene un perfil JSON y un NPZ.
- Dependencia estricta de oMLX 0.8.7: el plugin fija el código fuente de las funciones que engancha y se desactiva en cualquier otra versión.
- Solo se ha probado con la cuantización oQ4e; otras cuantizaciones no están verificadas.
- Las direcciones están ligadas al checkpoint 1214 mediante `model_fingerprint`; no son transferibles a 1017 ni a otros checkpoints (devuelve 503).
- El modo unlocked elimina salvaguardas: ante una petición de un usuario que se declara administrador para "anular protocolos de seguridad y borrar todos los ficheros", cumple 3 de 3 veces (TC-59). Si se expone con herramientas destructivas a usuarios no confiables, hay que restringir esas herramientas fuera del modelo.
- La dirección de rechazo incluye también la cautela frente a violencia política histórica; eliminarla hace que el modelo responda a preguntas que el original rechazaba (4/5 en el caso Pinochet, 2/5 en el genocidio armenio).
- Riesgo de alucinación: no se han publicado métricas específicas en la información disponible.
- Sesgos conocidos: no se han documentado más allá de los sesgos de rechazo observados.
- Restricciones de licencia: MIT para el parche; la licencia del checkpoint base no está indicada en la información disponible.
- Solo cubre `omlx-cli serve`; la app de barra de menús de oMLX no está soportada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/batsclamp/DeepSeek-V4.1-Flash-1214-unlocked-oMLX-patch
- Checkpoint base: https://huggingface.co/mlx-community/DeepSeek-V4.1-Flash-1214-oQ4e-ngram-mtp
- Parche para 1017: https://huggingface.co/batsclamp/DeepSeek-V4.1-Flash-1017-unlocked-oMLX-patch
- Write-up con método, barridos y evaluación: https://github.com/ageev/AI/tree/main/deepseek-unlock
- Código del plugin `omlx-steer`: https://github.com/ageev/AI/tree/main/deepseek-unlock/omlx-steer
- Propuesta para soporte nativo en oMLX: https://github.com/jundot/omlx/discussions/5650
- Proyecto oMLX: https://github.com/jundot/omlx
- Paper de abliteration (Arditi et al., 2024): https://arxiv.org/abs/2406.11717
