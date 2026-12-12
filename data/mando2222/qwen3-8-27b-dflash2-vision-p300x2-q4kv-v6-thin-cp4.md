# mando2222/qwen3.8-27b-dflash2-vision-p300x2-q4kv-v6-thin-cp4

## Resumen

Este repositorio no contiene un modelo entrenado desde cero, sino un *bundle* de despliegue para servir Qwen/Qwen3.8-27B sobre hardware Tenstorrent Blackhole mediante vLLM con decodificación especulativa DFlash. Lo publica el usuario mando2222 y su función es empaquetar código de modelo, plugin, kernels y scripts de instalación para que un clúster de 2 o 4 chips Blackhole (tarjetas p150a o placas p300c) pueda servir el modelo con una API compatible con OpenAI.

El interés práctico está en que traslada la inferencia de un modelo de 27B de parámetros a aceleradores no-GPU (Tenstorrent), con perfiles de servicio predefinidos que ajustan número de usuarios concurrentes, contexto y caché KV según el número de chips visibles. El bundle incluye cuantización KV en q4, decodificación especulativa y soporte de visión en el perfil de 4 chips.

La información disponible es exclusivamente de la model card del autor: no hay datos sobre el entrenamiento del modelo base, benchmarks estándar (MMLU, HumanEval, GSM8K) ni idiomas soportados. El tamaño del repositorio aparece como 0.0 GB, lo que sugiere que los pesos no están alojados aquí, sino que se descargan desde Qwen/Qwen3.8-27B en el primer uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.8-27B; bundle de despliegue sobre Tenstorrent Blackhole con vLLM) |
| Parametros totales | 27B (según nombre del modelo base; no confirmado en la información) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens por petición |
| Tipos de cuantizacion | KV cache en q4 (según identificador `q4kv`); cuantización de pesos no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (los pesos se descargan desde Qwen/Qwen3.8-27B y se convierten en el primer arranque) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna ni el proceso de entrenamiento del modelo base Qwen/Qwen3.8-27B en la documentación proporcionada. El bundle se limita a describir la capa de servicio: inferencia con vLLM sobre Tenstorrent Blackhole, decodificación especulativa DFlash, caché KV cuantizada en q4 y caché de prefijos por bloques de 4.096 tokens.

La innovación técnica documentada es el uso de DFlash como decodificación especulativa, cuyo rendimiento depende de la tasa de aceptación de tokens propuestos y varía entre un 10 % y un 20 % entre ejecuciones. El bundle también incorpora un mecanismo de presupuesto de razonamiento (`TT_THINK_BUDGET`) que cierra la fase de razonamiento tras un número configurable de tokens en peticiones de chat en streaming, y una ruta "plain lane" no especulativa para peticiones con parámetros de muestreo no soportados por DFlash.

## Capacidades

- Generación de texto y razonamiento con parser `qwen3` y esfuerzo de razonamiento `medium` por defecto.
- Tool calling con parser `qwen3_coder`.
- Entrada de imágenes en el perfil de 4 chips: hasta 4 imágenes por petición, redimensionadas a aproximadamente 1 megapíxel (límite del codificador visual: 4.095 parches de 16x16 px).
- Soporte de conversaciones multi-turno con contexto de hasta 262.144 tokens por petición.
- Caché de prefijos: reanuda conversaciones reenviadas o extendidas desde el último bloque cacheado de 4.096 tokens.
- Salida repetible: peticiones greedy y peticiones muestreadas con `seed` fija producen texto idéntico en repeticiones, incluso con otros usuarios siendo servidos.
- API compatible con OpenAI (`/v1/chat/completions`, `/v1/completions`).
- No soporta vídeo.

## Casos de uso

- Atención al cliente automatizada: el perfil de 4 chips admite 8 usuarios concurrentes con 262.144 tokens de contexto cada uno, suficiente para hilos de conversación largos con historial completo y documentos adjuntos.
- Asistentes de código en producción: el soporte de tool calling con parser `qwen3_coder` permite integrar el modelo en pipelines de CI/CD o IDE como backend de un agente que invoca herramientas de compilación, tests y análisis estático.
- Análisis de capturas de pantalla y documentos visuales: el perfil de 4 chips acepta hasta 4 imágenes por petición, útil para extraer información de interfaces de usuario o diagramas, con la limitación de que las imágenes se reducen a cerca de 1 megapíxel.
- Agentes multi-paso con razonamiento acotado: el presupuesto de razonamiento (`TT_THINK_BUDGET`) evita que un agente parezca bloqueado cuando el modelo dedica 15.000-30.000 tokens a razonar antes de llamar a una herramienta.
- Procesamiento por lotes con caché de prefijos: para tareas que comparten un prompt largo (por ejemplo, clasificación de documentos con las mismas instrucciones), la caché de prefijos por bloques de 4.096 tokens evita releer el prompt en cada petición.
- Despliegue en infraestructura no-GPU: organizaciones con tarjetas Tenstorrent p150a o placas p300c pueden servir un modelo de 27B con API OpenAI sin depender de GPUs NVIDIA, con perfiles de 2 o 4 chips según el hardware disponible.
- Evaluación reproducible de respuestas: la repetibilidad con `seed` fija y temperatura 0 facilita pruebas de regresión y comparación de salidas en pipelines de evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card incluye mediciones de throughput con `vllm bench serve` sobre prompts aleatorios con temperatura 0:

| Tokens entrada / salida | Usuarios | 4 chips: tok/s por usuario | 4 chips: tok/s total | 2 chips: tok/s por usuario | 2 chips: tok/s total |
|---|---|---|---|---|---|
| 128 / 128 | 1 | 54,3 | 51,8 | 37,1 | 35,9 |
| 1024 / 128 | 1 | 58,1 | 54,2 | 65,2 | 58,6 |
| 128 / 1024 | 1 | 77,1 | 76,4 | 59,6 | 59,1 |
| 128 / 128 | 4 | 39,9 | 131,6 | 25,9 | 90,0 |
| 1024 / 128 | 4 | 40,4 | 129,1 | 38,1 | 112,8 |
| 128 / 1024 | 4 | 55,2 | 152,6 | 33,1 | 115,9 |
| 128 / 1024 | 8 | 40,9 | 211,8 | no disponible | no disponible |

El throughput de DFlash varía entre un 10 % y un 20 % entre ejecuciones según la tasa de aceptación de tokens propuestos, que depende del prompt.

## Requisitos de hardware

- Hardware específico Tenstorrent: dos placas p300c (4 chips en malla 1x4, FABRIC_1D) para el perfil `p300x2`, o dos tarjetas p150a en malla 1x2 para el perfil `p150x2`.
- No se menciona compatibilidad con GPUs NVIDIA, AMD ni con CPU; el bundle está atado a Blackhole.
- SFPI exactamente 7.78.0 (build 935), en `/opt/tenstorrent/sfpi` o desempaquetado en la ruta interna del bundle; `install.sh` rechaza otras versiones porque una más reciente falla la compilación de kernels.
- uv 0.12.11 (el instalador lo instala dentro del bundle si el host tiene otra versión).
- Memoria: el perfil de 4 chips mantiene una caché KV de 2.127.111 tokens; el de 2 chips, 584.206 tokens. El perfil de 2 chips no tiene memoria suficiente para el codificador visual.
- Arranque: la primera conversión de pesos y compilación de kernels tarda 14,5-21 minutos en 4 chips; con caché caliente, unos 4 minutos en 4 chips y unos 2 minutos en 2 chips.
- Despliegue mediante `tt-model pull` y `tt-model serve`, con selección automática de perfil según el número de chips visibles o manual mediante `--profile` o `TT_MODEL_PROFILE`.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos ni datos de benchmarks que permitan situar este bundle frente a alternativas.

## Limitaciones y advertencias

- Contexto máximo de 262.144 tokens por petición; 8 slots en 4 chips y 4 slots en 2 chips.
- El perfil de 2 chips no acepta imágenes: su DRAM aloja los pesos y una caché KV menor, sin el codificador visual.
- Las imágenes se reducen a aproximadamente 1 megapíxel (por ejemplo, una captura de 1290x2796 se procesa a unos 672x1472) y las peticiones con imagen se prefillan de una en una. No hay soporte de vídeo.
- Un acierto de caché de prefijos requiere al menos 4.096 tokens compartidos y reanuda desde el último bloque de 4.096 tokens.
- Las peticiones de la ruta no especulativa (con `n` > 1, penalizaciones de frecuencia o repetición, `min_p`, `min_tokens`, log-probs, salida estructurada, `logit_bias` o `bad_words`) decodifican en el bucle del host y se ralentizan cuando el host está ocupado.
- El rendimiento de DFlash es variable (10-20 % entre ejecuciones) según la tasa de aceptación.
- Dependencia estricta de la versión de SFPI (7.78.0 build 935); otras versiones rompen la compilación de kernels.
- En esfuerzo de razonamiento medio, el modelo puede gastar 15.000-30.000 tokens razonando antes de responder o llamar a una herramienta, lo que en agentes parece un turno bloqueado; el límite es opcional y está desactivado por defecto.
- No hay información sobre sesgos, riesgo de alucinación ni idiomas del modelo base en la documentación proporcionada.
- Licencia apache-2.0 según los metadatos del repositorio; no se detallan restricciones adicionales de uso comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mando2222/qwen3.8-27b-dflash2-vision-p300x2-q4kv-v6-thin-cp4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
