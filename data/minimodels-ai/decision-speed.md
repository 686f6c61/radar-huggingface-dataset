# minimodels-ai/decision-speed

## Resumen

`minimodels-ai/decision-speed` es un modelo de decisión tipada de 31.273.088.876 parámetros (31,27 B) con pesos en BF16, orientado a clasificación de texto y evaluación de decisiones estructuradas mediante tres tipos de salida: `choice`, `noul` y `score`. Lo publica el usuario `minimodels-ai` con licencia Apache-2.0 y está etiquetado como familia `gemma4` dentro del ecosistema `transformers`, con pipeline `text-classification` y soporte de entrada imagen-texto según los tags del Hub.

Su rasgo diferencial es que opera en una sola pasada y con `0` tokens de salida: no genera texto autocompletado, sino que expone una cabecera de lectura lineal (`readout.safetensors`, FP32) sobre las representaciones del modelo para producir decisiones estructuradas. Se sirve mediante el motor C++20 con compilación anticipada a CUDA denominado Skyfall 1.1.37, en binario único y sin proxy de Python, con las opciones `--decision-head-readout` y `--noul-gate`.

El modelo procede de una fusión de cuatro checkpoints (`MachinePulseAI/karpo-decision-31B`, `utopia-lab/utopia-r2-v1`, `minimodels-ai/minimodels-fusion` y `minimodels-ai/fusion-v1.1`) y se publica el 28 de diciembre de 2026. Es relevante para despliegues de evaluación de decisiones en producción porque elimina la latencia de decodificación autoregresiva y permite exponer un endpoint HTTP compatible con `/v1/systemone` con coste de salida nulo en tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia gemma4 con 60 capas de decodificador y cabecera de lectura lineal anclada en FP32; admite entrada imagen-texto según los tags del Hub |
| Parametros totales | 31.273.088.876 (31,27 B) |
| Parametros activos | no disponible (no se declara arquitectura MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; los pesos publicados están en BF16 y la cabecera de lectura en FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 62,8 GB con 39 archivos y `SHA256SUMS`) |

## Arquitectura y entrenamiento

El modelo es el resultado de una fusión en cascada de cuatro modelos base, documentada en la model card con identificadores de commit concretos. En primer lugar, `KU_BF16` se obtiene mediante un barrido SLERP a lo largo de 60 capas con `alpha` decreciente de `0.70` a `0.35` entre `MachinePulseAI/karpo-decision-31B@b8e6fd74` y `utopia-lab/utopia-r2-v1@ee021e64`. En segundo lugar, `F11_BF16` combina `minimodels-ai/minimodels-fusion@4d58c591` con una fusión LoRA WiSE-FT de `alpha=0.75` sobre `minimodels-ai/fusion-v1.1@11caa80f`, cubriendo 410 de 410 pares. El checkpoint final `a050_BF16` promedia al 50 % ambos resultados (`0.50 * KU_BF16 + 0.50 * F11_BF16`) en las 410 proyecciones del decodificador.

La capa de decisión es una cabecera lineal FP32 anclada (`readout.safetensors`, identificador `ro_3a`, `sha256: 021cc16296a9826fd0f2cc08e15bbb00328707134a49c9ce772bc4f89f74c6e0`). La calibración se define en `configs/calibration.json` con el modo de puntuación `mean` de Skyfall y temperaturas `T = {choice: 1.0, noul: 1.8, score: 1.0}`. El script `entrypoint.sh` activa por defecto la puerta `--noul-gate` con umbral `0.801` para la puntuación de abstención Sí/No de JevBench O1S; para obtener probabilidades Sí/No brutas tras temperatura debe pasarse `--no-noul-gate`. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Decisión tipada en una sola pasada con tres tipos de salida: `choice` (elección entre opciones), `noul` (abstención o evaluación Sí/No) y `score` (puntuación).
- Inferencia con `0` tokens de salida generados, lo que evita la decodificación autoregresiva y reduce la latencia a una pasada de forward.
- Evaluación multi-pregunta por petición: el endpoint `POST /v1/systemone` admite un objeto `questions` con varias consultas tipadas en una misma llamada.
- Clasificación de texto y evaluación de criterios estructurados sobre un estado textual dado (`state` + `questions`).
- Entrada multimodal imagen-texto según el tag `image-text-to-text` del Hub (no se detallan modalidades adicionales).
- Capacidades multilingües: no disponible (el campo de idiomas no está informado).
- Soporte de tool calling y de agentes multi-paso: no disponible en la documentación publicada.
- Integración con el motor Skyfall 1.1.37 en C++20 con CUDA anticipado, en binario único y sin proxy Python.

## Casos de uso

- Evaluación automática de cumplimiento de SLA: el modelo recibe un estado textual (por ejemplo, «el límite de SLA de AZ-3 es 32 min/trimestre; el Q4 fue de 24,5 min») y una pregunta de tipo `noul` con instrucciones y criterios, y devuelve una decisión Sí/No calibrada con la puerta `--noul-gate` en 0,801. Es adecuado porque la tarea es una decisión binaria puntuada, no una generación abierta.
- Enrutado de tickets y solicitudes: se envía el texto del ticket como `state` y un conjunto de preguntas de tipo `choice` para clasificar categoría o prioridad en una sola pasada de 0 tokens de salida, con latencia de cientos de milisegundos.
- Puntuación de candidatos o respuestas en pipelines de evaluación: la salida `score` permite ordenar alternativas sin generar texto, lo que simplifica la integración en sistemas de ranking o filtrado.
- Abstención controlada en asistentes: el tipo `noul` con umbral configurable permite que el sistema decline responder cuando la confianza no alcanza el umbral, reduciendo respuestas no fundamentadas en flujos sensibles.
- Validación de reglas de negocio en tiempo de petición: el endpoint `/v1/systemone` admite varias preguntas por llamada (verificado con 3 preguntas en 166,55 ms y 348 tokens de entrada), útil para comprobar varias condiciones de una política en una única petición HTTP.
- Servicio de decisión aislado en red: el despliegue con Docker `--network none` y `HF_HUB_OFFLINE=1` sobre `nvidia/cuda:12.8.1-cudnn-runtime-ubuntu24.04` permite operar el modelo en entornos sin salida a internet, con arranque en frío de 34,30 s hasta `/health`.
- Control de calidad en pipelines de datos: uso del tipo `choice` para etiquetar o aceptar/rechazar registros de forma determinista y reproducible, con calibración de temperatura explícita por tipo de decisión.

## Benchmarks y rendimiento

Los datos publicados corresponden a una verificación «cleanroom» sobre una RTX PRO 6000 Blackwell de 96 GiB con Skyfall 1.1.37 en binario único, descarga sin autenticar de 62,79 GB en 39 archivos con `SHA256SUMS` verificado.

| Metrica | Valor |
|---|---|
| Descarga / arranque en frio hasta `/health` | 61,49 s / 34,30 s |
| VRAM usada (`nvidia-smi`) | 60.163 MiB sobre 96 GiB |
| Latencia bruta `p50` / `p95` / `max` (`n = 654`) | 103,20 / 1186,26 / 3915,21 ms |
| `p50` ajustado (`2x + 0,15 s`) | 0,3564 s (techo 1,2330 s) |
| Tokens medios (entrada / salida) | 917,3 / 0,0 |
| Coste estimado por 1k | 0,05487 USD (techo 0,06460 USD) |
| Errores HTTP / timeouts `>=10 s` | 0 / 0 |
| `POST /v1/systemone` con 3 preguntas | 200 OK, 166,55 ms, 348 tokens de entrada, 0 de salida |
| JevBench Open-231 / Sealed-600 Replica (`I_open` / `I_sealed`) | 88,03 / 70,15 |
| `Cal_total` / `Capability` (`noul_abstention`: 0,0 %) | 94,42 / 86,75 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 60.163 MiB medidos con pesos BF16 y cabecera FP32 sobre una RTX PRO 6000 Blackwell de 96 GiB; el repositorio ocupa 62,8 GB en disco. No hay datos de cuantización alternativa, por lo que no se puede estimar VRAM para formatos reducidos.
- GPU recomendadas: RTX PRO 6000 Blackwell (verificada). Cualquier GPU con al menos 64 GB de VRAM efectiva es el mínimo razonable dado el consumo medido; no hay verificación publicada en A100, H100 ni otras.
- GPU de consumo: no cabe en tarjetas de consumo actuales (RTX 4090 con 24 GB, RTX 5090 con 32 GB) en BF16, ya que el modelo requiere cerca de 60 GB de VRAM. No se han publicado variantes cuantizadas que cambien esta conclusión.
- Opciones de despliegue: Skyfall 1.1.37 en binario único C++20 con CUDA AOT, ejecutable mediante `docker run --gpus all --network none -p 8000:8000` o directamente con `PORT=8000 ./entrypoint.sh`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: `p50` bruto de 103,20 ms y `p95` de 1186,26 ms sobre 654 observaciones; `p50` ajustado de 0,3564 s; arranque en frío de 34,30 s hasta `/health`; cero timeouts superiores a 10 s.

## Comparativa con modelos similares

No se dispone de datos de otros modelos de decisión tipada de 31 B en la información proporcionada, por lo que la comparación cuantitativa no está disponible. A modo de referencia estructural, se comparan el checkpoint base y los componentes de la fusión:

| Modelo | Parametros | Contexto | Licencia | Relacion con decision-speed |
|---|---|---|---|---|
| `minimodels-ai/decision-speed` | 31,27 B | no disponible | Apache-2.0 | Modelo final con cabecera de decisión FP32 y calibración propia |
| `MachinePulseAI/karpo-decision-31B` | no disponible | no disponible | no disponible | Componente de `KU_BF16` (SLERP `alpha` 0,70 a 0,35) |
| `utopia-lab/utopia-r2-v1` | no disponible | no disponible | no disponible | Componente de `KU_BF16` |
| `minimodels-ai/minimodels-fusion` | no disponible | no disponible | no disponible | Componente de `F11_BF16` |
| `minimodels-ai/fusion-v1.1` | no disponible | no disponible | no disponible | Fusionado por LoRA WiSE-FT (`alpha=0.75`) en `F11_BF16` |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la model card no documenta análisis de sesgo ni composición del dataset de entrenamiento.
- Riesgo de alucinación: el modelo no genera texto y produce decisiones estructuradas, por lo que el riesgo se traslada a falsos positivos y negativos en `choice`, `noul` y `score`; la calibración depende de temperaturas fijas (`noul: 1.8`, resto `1.0`) y del umbral de la puerta `0.801`, que deben validarse en el dominio de uso.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están informados, por lo que no se puede garantizar un comportamiento fiable fuera de entradas cortas ni en idiomas distintos del usado en la evaluación.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificación con atribución y aviso de cambios; los checkpoints de origen de la fusión no declaran su licencia en la información disponible, conviene verificarla antes de redistribuir.
- Dependencia de un runtime específico: el servicio documentado depende de Skyfall 1.1.37 en binario único con CUDA 12.8.1; no hay ruta de despliegue documentada con servidores estándar de `transformers`, vLLM o llama.cpp.
- Etiquetas think: la model card no menciona etiquetas think ni modo de razonamiento explícito; el modelo opera en una sola pasada con cero tokens de salida.
- Coste y huella: 62,8 GB de repositorio y unos 60 GB de VRAM en BF16 excluyen el despliegue en GPU de consumo, y no se han publicado cuantizaciones que lo reduzcan.
- Madurez: el repositorio registra 0 descargas y 0 «likes» en el momento de la consulta, con fecha de publicación el mismo día, por lo que la validación externa es inexistente.
- Diferencia entre Open y Sealed de JevBench: la puntuación cae de 88,03 a 70,15 entre réplica abierta y sellada, lo que indica una brecha de generalización a tener en cuenta en entornos no vistos.

## Enlaces

- Hugging Face: https://huggingface.co/minimodels-ai/decision-speed
- Modelo base 1: https://huggingface.co/MachinePulseAI/karpo-decision-31B
- Modelo base 2: https://huggingface.co/utopia-lab/utopia-r2-v1
- Modelo base 3: https://huggingface.co/minimodels-ai/minimodels-fusion
- Modelo base 4: https://huggingface.co/minimodels-ai/fusion-v1.1
