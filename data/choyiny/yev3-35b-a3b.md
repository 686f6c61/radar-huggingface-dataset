# choyiny/yev3-35b-a3b

## Resumen

yev3-35b-a3b es un modelo de decisión "System One" publicado por el usuario choyiny, construido como un adaptador LoRA sobre el modelo base Qwen/Qwen4-35B-A3B-FP8 (licencia Apache-2.0). Se trata de un modelo de mezcla de expertos (MoE) de aproximadamente 35.000 millones de parámetros totales, de los cuales unos 3.000 millones están activos por token. Su propósito es recibir un estado (texto de contexto), una pregunta y entre 2 y 10 opciones, y devolver en un único forward pass una probabilidad calibrada para cada opción, leída directamente de los logits de las letras A–J.

El modelo es relevante porque aborda la toma de decisiones como tarea de clasificación calibrada en lugar de generación libre, lo que permite obtener distribuciones de probabilidad bien calibradas (ECE de 0,040 en DecideBench v2.0) con una sola pasada y sin cadenas de razonamiento extensas. Está pensado para ejecutarse en hardware propio: los pesos fusionados ocupan unos 57 GB y caben en una única GPU de 80 GB.

La ficha se basa en la información publicada en la model card y en el model-index del repositorio; los datos no declarados se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas de atención lineal y hyper-connections (familia Qwen4); adaptador LoRA sobre el modelo base |
| Parametros totales | ~35B (según model card; recuento no verificado) |
| Parametros activos | ~3B por token |
| Longitud de contexto | 16.385 tokens (valor configurado en el ejemplo de servicio con `--max-model-len 16385`) |
| Tipos de cuantizacion | FP8 block-wise en los expertos enrutados; bf16 en el resto de capas; el adaptador LoRA se entrena y fusiona en bf16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (pesos fusionados en la raíz del repo; adaptador LoRA en `adapter/`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE de unos 35B parámetros con aproximadamente 3B activos por token, que combina capas de atención estándar con capas de atención lineal y proyecciones de hyper-connection. Sobre la versión FP8 del base (`Qwen/Qwen4-35B-A3B-FP8`) se entrenó un LoRA con rango 64, alpha 128 y dropout 0,05 aplicado a las proyecciones de atención, atención lineal, expertos compartidos y hyper-connections (604 módulos en total). Los expertos enrutados permanecen congelados en FP8 de Qwen, byte a byte, y el adaptador se fusiona únicamente en las capas bf16.

El entrenamiento consistió en 1 época con tasa de aprendizaje 1e-4 sobre 80.730 filas (102,5 millones de tokens), 3.997 pasos y 19,2 horas en una RTX PRO 6000. Es exactamente el mismo conjunto de datos, receta e hiperparámetros que yev2; solo cambió el modelo base. Además, se ajustaron temperaturas por tipo de pregunta en `calibration.json` para calibrar las probabilidades de salida. La lectura de probabilidades se realiza sobre los logits de las letras A–J en un único forward pass, sin generación autoregresiva de la respuesta.

## Capacidades

- Clasificación de decisiones con probabilidades calibradas: recibe un estado, una pregunta y de 2 a 10 opciones, y devuelve una probabilidad por opción leída de los logits A–J.
- Calibración explícita mediante temperaturas por tipo de pregunta (`calibration.json`), con ECE de 0,040 en DecideBench v2.0.
- Consistencia ante reordenación de opciones: 98,3% de respuestas idénticas al reordenar las opciones en el conjunto de desarrollo.
- Modo "System One": decisión en una sola pasada, sin cadena de razonamiento ni generación de texto intermedia.
- Soporte de preguntas de tipo `noul` (sin opciones) según el ejemplo de la API `/v1/systemone`.
- API compatible con OpenAI (`/v1/chat/completions`) además del endpoint específico `/v1/systemone`.
- Capacidad de clasificación y toma de decisiones multietiqueta mediante el campo `questions` de la API.
- No se declaran capacidades de visión, audio, tool calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Enrutamiento de tickets de soporte: dado el texto de un mensaje y una lista de categorías (facturación, técnico, devoluciones, etc.), el modelo devuelve una probabilidad calibrada por categoría en un solo forward pass, lo que permite umbralizar y escalar a revisión humana los casos con baja confianza.
- Control de calidad en pipelines de decisión automatizada: con ECE de 0,040, las probabilidades pueden usarse directamente para establecer umbrales de aceptación automática frente a revisión manual sin recalibración adicional.
- Clasificación de solicitudes con opciones múltiples: escenarios con entre 2 y 10 alternativas (por ejemplo, asignación de prioridad o selección de cola) donde la consistencia ante reordenación (98,3%) evita sesgos por el orden de presentación.
- Decisiones de liberación (release gating): el modelo obtiene un 68% en las 50 decisiones de release-gating de DecideBench v2.0, por lo que puede usarse como primer filtro en revisiones de despliegue, con revisión humana en los casos dudosos.
- Evaluación de políticas y cuestionarios: preguntas cerradas con opciones discretas donde se necesita una distribución de probabilidad en lugar de una respuesta categórica única.
- Servicio self-hosted de clasificación a escala: con 8,2 req/s y p50 de 0,43 s en una RTX PRO 6000, es adecuado para volúmenes medios de decisiones en infraestructura propia (coste estimado de 114 dólares por millón de decisiones en AWS g7e.2xlarge on-demand).
- Filtrado previo en pipelines de agentes: usar el modelo como clasificador rápido de intención o siguiente acción antes de invocar un modelo generativo mayor.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en DecideBench v2.0 test (450 ítems, con ejemplos resueltos):

| Benchmark | yev2-35b-a3b | yev3-35b-a3b |
|---|---:|---:|
| DecideBench v2.0 test, accuracy | 88,0 | 90,7 |
| DecideBench v2.0 test, pair accuracy | 78,2 | 82,7 |
| DecideBench v2.0 test, ECE (15 bins) | 0,058 | 0,040 |
| DecideBench v2.0 test, release-gating decisions (50) | 52 | 68 |

El intervalo de confianza al 95% para la accuracy de yev3 en DecideBench v2 es 87,6–93,3. Según la model card, el modelo ocupa el 8.º puesto entre modelos de decisión en el leaderboard de DecideBench v2 y el 2.º entre los que se ejecutan en hardware propio.

Conjunto de desarrollo (3.963 filas retenidas del entrenamiento):

| Métrica | yev2 | yev3 |
|---|---:|---:|
| Accuracy | 97,0 | 98,0 |
| Group accuracy | 93,4 | 96,9 |
| ECE | 0,017 | 0,017 |
| Misma respuesta al reordenar opciones | 98,9% | 98,3% |

Rendimiento y coste en DecideBench v2 con una NVIDIA RTX PRO 6000 Blackwell (96 GB), vLLM nightly (`vllm/vllm-openai:qwen4`, commit `f247de7`) tras `yev serve`, 4 peticiones en vuelo:

| Modelo | p50 | p95 | Throughput | Coste por 1M de decisiones |
|---|---:|---:|---:|---:|
| yev3-35b-a3b | 0,43 s | 0,91 s | 8,2 req/s | 114 $ |
| yev2-35b-a3b (bf16, vLLM 0.31) | 0,38 s | 0,72 s | 9,7 req/s | 95 $ |

El coste se calcula como tiempo de GPU en reloj de pared a 3,36 $/hora (AWS g7e.2xlarge on-demand) dividido entre el número de decisiones. Los prompts de DecideBench promedian unos 3.300 tokens. JevBench, DynaBench y DecideBench v1 no se ejecutaron para yev3.

## Requisitos de hardware

- Pesos del checkpoint fusionado: 57 GB (expertos en FP8, resto en bf16).
- VRAM estimada: todos los parámetros de 35B deben residir en GPU; el cómputo por token es el de un modelo de ~3B. Cabe en una GPU de 80 GB (H100, RTX PRO 6000).
- vLLM mantiene además la tabla de embeddings n-gram de Qwen4 en memoria de host (unos 20 GB).
- No cabe en GPU de consumo (RTX 4090 de 24 GB u similares) con los pesos publicados; no se documentan cuantizaciones GGUF o de menor precisión.
- Despliegue recomendado con vLLM 0.36 o superior (build nightly `vllm/vllm-openai:qwen4` o `pip install -U vllm --extra-index-url https://wheels.vllm.ai/nightly`), con `--trust-remote-code` por el tokenizador de Qwen4 y `--max-num-seqs 64` para acotar el estado por secuencia de las capas de atención lineal.
- Alternativa con transformers ≥ 5.26 mediante `yev serve` sin sidecar o el script `inference_example.py`; `--adapter` carga el base FP8 más el LoRA.
- La primera arrancada compila kernels FlashInfer en JIT y puede superar el timeout de 600 s de vLLM; se recomienda `VLLM_ENGINE_READY_TIMEOUT_S=3600`.
- Latencia y throughput medidos: p50 0,43 s, p95 0,91 s, 8,2 req/s con 4 peticiones en vuelo en una RTX PRO 6000.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | DecideBench v2 accuracy | Licencia | Disponibilidad |
|---|---|---|---|---:|---|
| yev3-35b-a3b | ~35B totales / ~3B activos (MoE) | 16.385 tokens | 90,7 | Apache-2.0 | Pesos abiertos en Hugging Face |
| yev2-35b-a3b | ~35B totales / ~3B activos (MoE) | no disponible | 88,0 | Apache-2.0 | Pesos abiertos en Hugging Face |
| Gemini Decision 1 | no disponible | no disponible | 68% en release-gating (nivel similar a yev3) | no disponible | Servicio propietario |
| Drex Max | no disponible | no disponible | 74% en release-gating | no disponible | no disponible |

Según la model card, yev3 ocupa el 8.º puesto en el leaderboard de DecideBench v2 y el 2.º entre los modelos ejecutables en hardware propio; en release-gating iguala a Gemini Decision 1 y queda por detrás de Drex Max (74%). No se dispone de datos de parámetros, contexto ni licencia de los modelos propietarios comparados.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; no se documenta rendimiento en otros idiomas.
- Diseñado exclusivamente para decisiones con 2–10 opciones discretas (letras A–J); no es un modelo generativo generalista y no debe usarse para texto libre.
- Los resultados de benchmarks son declarados por el autor y están marcados como no verificados (`verified: false`); el intervalo de confianza del 95% en DecideBench v2 (87,6–93,3) implica una incertidumbre de varios puntos.
- JevBench, DynaBench y DecideBench v1 no se evaluaron para yev3, por lo que no hay evidencia de generalización fuera de DecideBench v2 y del conjunto de desarrollo.
- Riesgo de alucinación en el sentido de que las probabilidades de las opciones pueden ser incorrectas si el estado o la pregunta quedan fuera de la distribución de entrenamiento; la calibración por temperaturas se ajustó sobre un conjunto concreto y puede degradarse con dominios distintos.
- Dependencia de versiones nightly de vLLM (0.36 o superior) y de `--trust-remote-code` por el tokenizador remoto de Qwen4; la primera arrancada requiere compilación JIT de FlashInfer.
- Requiere una GPU de 80 GB o superior para los pesos publicados; no hay cuantizaciones alternativas documentadas para hardware de consumo.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B-FP8 y el adaptador deben cumplir también sus respectivas condiciones; no se detallan restricciones adicionales en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; el modelo es reciente (creado el 15 de diciembre de 2026) y carece de validación independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/choyiny/yev3-35b-a3b
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Versión anterior: https://huggingface.co/choyiny/yev2-35b-a3b
- Repositorio de la herramienta de servicio: https://github.com/xyspacedev/yev
- Dataset de evaluación: https://huggingface.co/datasets/choyiny/decidebench
- Índice de wheels nightly de vLLM: https://wheels.vllm.ai/nightly
