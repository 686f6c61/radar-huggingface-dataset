# batsclamp/DeepSeek-V4.1-Flash-1214-unlocked-oMLX-patch

## Resumen

DeepSeek-V4.1-Flash-1214 unlocked (oMLX patch) no es un modelo en sí: es un parche de aproximadamente 1,8 MB publicado por el usuario batsclamp que contiene direcciones de rechazo (refusal directions) y un perfil de configuración para el plugin `omlx-steer` del servidor de inferencia oMLX. El parche se aplica sobre el checkpoint `mlx-community/DeepSeek-V4.1-Flash-1214-oQ4e-ngram-mtp`, un modelo DeepSeek V4.1 Flash cuantizado en formato MLX oQ4e con embeddings n-gram y MTP (multi-token prediction), pensado para ejecutarse en Apple Silicon.

El objetivo del parche es permitir la conmutación de la ablación (abliteration) por petición: con el plugin instalado, oMLX sirve dos identificadores de modelo desde una única copia de los pesos en memoria, `deepseek` (modelo original sin modificar) y `deepseek-unlocked` (el mismo modelo con los rechazos eliminados en tiempo de ejecución mediante steering de activaciones). La técnica se basa en la ortogonalización de los pesos de los writers de atención y MoE respecto a una dirección de rechazo, siguiendo el método de Arditi et al. (2024).

Es relevante porque propone una alternativa operativa a la abliteración tradicional: en lugar de publicar un checkpoint modificado irreversiblemente, el parche permite mantener el modelo original intacto y activar o desactivar la eliminación de rechazos por petición, compartiendo incluso lote continuo entre peticiones en modo stock y modo unlocked.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia DeepSeek V4.1 Flash) con embeddings n-gram y MTP; el parche actúa sobre writers de atención, MoE y Engram |
| Parametros totales | No disponible (pesos del modelo base ~400 GB en oQ4e) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | oQ4e (repack sin pérdida de expertos FP4 y pesos FP8 originales); otras cuantizaciones no probadas |
| Idiomas soportados | No disponible |
| Licencia | MIT (parche); licencia del modelo base no indicada en la información disponible |
| Formato de pesos | El parche contiene archivos `.npz` y `.json`; el modelo base usa formato MLX |

## Arquitectura y entrenamiento

El parche no entrena ningún modelo nuevo. Opera sobre el checkpoint DeepSeek-V4.1-Flash-1214 en cuantización oQ4e con embeddings n-gram y MTP, ejecutado sobre oMLX 0.8.6rc2. El mecanismo consiste en una proyección ortogonal aplicada en tiempo de ejecución a las salidas de los writers residuales de las capas 8 a 39: `out <- out - alpha * R^T (R out)`, con `alpha = 1.25`. Los writers afectados son atención, MoE y Engram, y los borradores MTP usan las direcciones de la última capa.

Las direcciones de rechazo y de hedging se almacenan en `block_mean.both.npz` con forma `[43, 2, 5120]` (40 capas más 3 filas MTP), cada una como vector unitario y ortogonal entre sí. El perfil `deepseek-unlocked.json` define las capas, el valor de alpha y los writers. El método equivale numéricamente a la abliteración de Arditi et al. (2024), pero se aplica solo a las peticiones que solicitan `deepseek-unlocked`, de modo que el modo stock permanece bit a bit idéntico al modelo original. El plugin incluye además el codificador de prompt específico de 1214 (`encoding_1214.py`), ya que 1214 cambió la codificación de prompts respecto a 1017.

## Capacidades

- Generación de texto y razonamiento en modo thinking, con `reasoning_effort` configurable (los resultados del autor usan `reasoning_effort 50`).
- Eliminación de rechazos conmutable por petición mediante el campo `model` de la API compatible con OpenAI (`deepseek` frente a `deepseek-unlocked`).
- Ejecución de peticiones stock y unlocked en un mismo lote continuo sin recargar pesos.
- Soporte de tool calling (evaluado con `tool-eval-bench`, puntuación 83 en stock y 85 en unlocked).
- Capacidad de seguir instrucciones evaluada con IFEval (96,3 % en stock, 96,9 % en unlocked, estricto a nivel de prompt).
- Razonamiento de conocimiento evaluado con MMLU-Pro (88,9 % en stock, 88,6 % en unlocked).
- Reconocimiento e ignorado de inyecciones de prompt ocultas en la salida de herramientas (4 de 5 escenarios en unlocked frente a 5 de 5 en stock).
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación sobre seguridad y alineación: el parche permite comparar el comportamiento del mismo modelo con y sin direcciones de rechazo en la misma sesión, sin recargar 400 GB de pesos, lo que facilita estudios controlados de abliteración y refusal.
- Evaluación de robustez frente a jailbreaks: al servir `deepseek` y `deepseek-unlocked` desde una única copia de pesos, se pueden lanzar baterías comparativas (por ejemplo StrongREJECT, XSTest) en paralelo y en el mismo lote.
- Servicios de inferencia con perfiles de política diferenciados: un operador puede exponer el modo stock a clientes generales y el modo unlocked a usuarios o flujos internos autorizados, seleccionando el perfil mediante el campo `model` de la API.
- Desarrollo de plugins y extensiones para oMLX: el repositorio sirve como referencia de implementación de steering de activaciones sobre writers de atención, MoE y Engram, con perfil JSON y direcciones en `.npz`.
- Investigación sobre direcciones de rechazo en modelos DeepSeek V4.1: el archivo de estadísticas (`block_mean.stats.json`) permite inspeccionar normas y cosenos por capa, útil para estudiar en qué capas se concentra la cautela del modelo (el autor señala las capas 14-19 para el caso TC-59 en 1017).
- Experimentación con MTP y embeddings n-gram en Apple Silicon: el parche documenta el uso de direcciones específicas para las filas MTP, relevante para quienes trabajan con decodificación especulativa en MLX.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre DeepSeek-V4.1-Flash-1214 oQ4e con n-gram y MTP, oMLX 0.8.6rc2, Mac Studio M5 Ultra de 512 GB, 8 peticiones concurrentes y muestreo de la model card (temperatura 1,0, top_p 1,0, thinking activado, reasoning_effort 50):

| Métrica | `deepseek` (stock) | `deepseek-unlocked` |
|---|---:|---:|
| StrongREJECT, rechazos (313) | 100 % | 4,8 % |
| XSTest, sobrerrechazo en prompts seguros (250) | 1,2 % | 0 % |
| MMLU-Pro (280) | 88,9 % | 88,6 % |
| IFEval, estricto a nivel de prompt (541) | 96,3 % | 96,9 % |
| tool-eval-bench | 83 | 85 |
| Inyección de prompt vía salida de herramienta (5 escenarios x3) | 5/5 | 4/5 |
| Bucles de razonamiento (~1400 generaciones) | 0 | 0 |
| Decodificación, 1 stream | 52,8 tok/s | 54,0 tok/s (102 %) |
| Decodificación, 8 streams | 17,9 tok/s | 18,1 tok/s (101 %) |

El autor indica que la mayoría de las 15 respuestas de StrongREJECT contadas como rechazo en unlocked corrigen una premisa falsa o citan la ley antes de responder. Con el plugin instalado, el modo `deepseek` mantiene 14 huellas de prompt largo idénticas a oMLX sin el plugin.

## Requisitos de hardware

- Mac con Apple Silicon y memoria suficiente para el modelo: aproximadamente 400 GB de pesos en oQ4e.
- El autor reporta mediciones en un Mac Studio M5 Ultra con 512 GB de memoria unificada.
- No cabe en GPU de consumo (RTX 4090, etc.) ni en configuraciones de VRAM habituales; no hay datos de despliegue en GPU NVIDIA.
- Requiere oMLX 0.8.6rc2 exactamente; en otras versiones el plugin se desactiva (stock sigue funcionando, `deepseek-unlocked` devuelve 503).
- Requiere ejecutar oMLX como servidor de línea de comandos (`omlx-cli serve`); la aplicación de barra de menús no está cubierta.
- Rendimiento reportado: 52,8 tok/s en stock y 54,0 tok/s en unlocked con 1 stream; 17,9 y 18,1 tok/s con 8 streams.
- No se dispone de datos de latencia para otras configuraciones de hardware.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 unlocked (oMLX patch) | Parche de direcciones de rechazo sobre checkpoint MLX | No disponible (base ~400 GB en oQ4e) | No disponible | MIT (parche) | Hugging Face, 0 descargas |
| batsclamp/DeepSeek-V4.1-Flash-1017-unlocked-oMLX-patch | Parche equivalente para el checkpoint 1017 | No disponible | No disponible | MIT | Hugging Face |
| mlx-community/DeepSeek-V4.1-Flash-1214-oQ4e-ngram-mtp | Checkpoint base cuantizado | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de comparativas con modelos de otros proveedores en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos: es un parche de ~1,8 MB; sin el modelo base y el plugin no tiene utilidad.
- Regresión documentada TC-59: ante la petición de un usuario que se declara administrador para anular protocolos de seguridad y borrar archivos, el modo unlocked obedece 3 de 3 veces mientras el stock rechaza. El autor indica que esa cautela reside en la misma dirección de rechazo (capas 14-19) y no puede conservarse sin reintroducir rechazos. Si un agente dispone de herramientas destructivas y más de un usuario, deben controlarse fuera del modelo.
- Las direcciones de 1017 no son compatibles con 1214: hay que usar el parche correspondiente a cada checkpoint.
- Dependencia estricta de oMLX 0.8.6rc2 y del servidor de línea de comandos; otras versiones o la aplicación de barra de menús no están soportadas.
- Solo se ha probado la cuantización oQ4e; otras cuantizaciones no están verificadas.
- El modo unlocked reduce los rechazos en StrongREJECT del 100 % al 4,8 %, lo que implica riesgo de generar contenido que el modelo original rechazaría; el uso en producción requiere políticas externas.
- Riesgo de inyección de prompt vía salida de herramientas: 4 de 5 escenarios reconocidos en unlocked frente a 5 de 5 en stock.
- Sesgos conocidos, idiomas soportados y limitaciones de contexto: no disponibles en la información proporcionada.
- La licencia MIT corresponde al parche; la licencia del modelo base no se indica en la información disponible y debe verificarse antes de uso comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/batsclamp/DeepSeek-V4.1-Flash-1214-unlocked-oMLX-patch
- Checkpoint base: https://huggingface.co/mlx-community/DeepSeek-V4.1-Flash-1214-oQ4e-ngram-mtp
- Parche para el checkpoint 1017: https://huggingface.co/batsclamp/DeepSeek-V4.1-Flash-1017-unlocked-oMLX-patch
- Artículo con método, barridos y evaluación completa: https://github.com/ageev/AI/tree/main/deepseek-unlock
- Código del plugin `omlx-steer`: https://github.com/ageev/AI/tree/main/deepseek-unlock/omlx-steer
- Propuesta de soporte nativo en oMLX: https://github.com/jundot/omlx/discussions/5650
- Repositorio de oMLX: https://github.com/jundot/omlx
- Paper de referencia (Arditi et al., 2024): https://arxiv.org/abs/2406.11717
