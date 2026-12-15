# crymfox/laya-router-opencode-go-frugal

## Resumen

`laya-router-opencode-go-frugal` es un modelo de enrutamiento (router) desarrollado por el usuario crymfox, afinado sobre el checkpoint multilingüe de Laya (`convaiinnovations/laya-multilingual`, encoder `jhu-clsp/mmBERT-base`). Su única tarea es, dado un prompt de usuario, elegir uno de entre 12 modelos del catálogo de OpenCode Go que debería responderlo. A diferencia de su hermano `laya-router-opencode-go` (enfoque capability-first, 27 opciones), este checkpoint aplica una política *allowance-first*: reequilibra las etiquetas según el consumo de cuota (precio de entrada dividido por el límite mensual por cada 1M de tokens), de modo que el trabajo cotidiano recaiga en modelos baratos y los modelos premium solo se elijan cuando una categoría crítica en capacidades lo justifica.

El modelo tiene 321.908.998 parámetros, un tamaño de repositorio de 0,7 GB y se distribuye en formato safetensors bajo licencia Apache 2.0. Está pensado para planes de suscripción con cuota limitada (OpenCode Go), donde el presupuesto real es la asignación mensual y no el precio por token. El enrutamiento se ejecuta en local mediante el servidor HTTP de Laya, sin servicio alojado, y sirve como pieza de un motor de decisión más amplio (el repositorio Laya de NandhaKishorM).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base `jhu-clsp/mmBERT-base`) con cabeza de clasificación K-way (12 opciones) |
| Parametros totales | 321.908.998 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la cabeza de 12 opciones se renderiza en 250 tokens; `head_max_len=256`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (el checkpoint base es multilingüe: `laya-multilingual`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | `convaiinnovations/laya-multilingual` (rev. `d271d5625fc09acfb6e28398584275fdbec9134`, 2026-12-02) y `jhu-clsp/mmBERT-base` |
| Libreria | laya |
| Tamano del repo | 0,7 GB |

## Arquitectura y entrenamiento

El modelo es un fine-tune completo (full fine-tune) del checkpoint multilingüe de Laya, cuyo encoder es `jhu-clsp/mmBERT-base` (ModernBERT, 322M parámetros, licencia MIT). La tarea es una elección K-way sobre un catálogo fijo de 12 modelos de OpenCode Go. El entrenamiento se realizó con `laya-train`, función de pérdida RLCD, 24 épocas, sobre un conjunto de 606 filas y 23 categorías generado por un profesor (teacher) con la pregunta de 12 opciones (`questions.json`, `head_max_len=256`). El entrenamiento se llevó a cabo en Kaggle gratuito con 2×T4 (2026-12-06).

La innovación principal es la política de etiquetas *allowance-first*: las etiquetas se reequilibran según el *burn* (precio de entrada dividido por el límite mensual, por cada 1M de tokens), de forma que el trabajo diario (chat, extracción, correo, resúmenes, creatividad, traducción, triaje, código simple, devops, logs, frontend) se asigna a modelos baratos (≤ 0,0075/M), mientras que los modelos premium aparecen solo cuando una categoría crítica en capacidades los justifica. La tabla de niveles incluye cheap (`hy4-flash`, `deepseek-v4.1-flash`, `glm-5.3-flash`, `mimo-v2.6-flash`, `qwen3.7-plus`, `minimax-m3.1-flash`, `qwen3.8-flash`), workhorse (`glm-5.3`, 0,007/M), mid (`minimax-m3`, 0,005/M; `hy4`, 0,0139/M) y premium (`deepseek-v4-pro`, 0,044/M, solo para auditorías de seguridad difíciles).

## Capacidades

- Enrutamiento de prompts: dada una consulta, selecciona uno de los 12 modelos del catálogo de OpenCode Go.
- Clasificación K-way con cabeza entrenada específicamente para la pregunta de 12 opciones (`questions.json`).
- Política *allowance-first*: optimiza el consumo de cuota mensual en lugar del precio por token.
- Soporte multilingüe heredado del checkpoint base `laya-multilingual` (idiomas concretos no disponibles).
- Ejecución en local mediante el servidor HTTP de Laya (`POST /v1/systemone`), sin servicio alojado.
- Integración con el plugin Hermes `laya-router` para la gestión de sesiones pegajosas y el control de cambios normalizado por cuota (la lógica de cambio vive en el plugin, no en el checkpoint).
- No dispone de generación de texto, visión, audio ni tool calling: es un clasificador de enrutamiento, no un modelo generativo.

## Casos de uso

- Enrutamiento de prompts en planes de suscripción con cuota limitada: el modelo decide qué modelo de OpenCode Go responde a cada consulta minimizando el *burn* (consumo de cuota), lo que permite mantener el gasto dentro del límite mensual sin degradar las tareas críticas.
- Atención al cliente y triaje de tickets: los prompts cotidianos (correo, resúmenes, extracción, traducción) se enrutan a modelos baratos, reservando los premium para casos que lo requieran.
- Pipelines de desarrollo asistido: las consultas de código simple, devops, logs y frontend se asignan a modelos cheap, mientras que revisiones de diseño a escala de repositorio o depuración entre servicios se enrutan a `minimax-m3` o `hy4`.
- Auditorías de seguridad: las consultas de auditoría de seguridad difíciles se enrutan al modelo premium `deepseek-v4-pro` (0,044/M), donde el coste se justifica por la criticidad de la tarea.
- Despliegue local en entornos con recursos limitados: con 322M parámetros y 0,7 GB, el checkpoint puede servirse en una GPU consumer (el autor reporta decisiones de 243–353 ms en una GTX 1050) mediante el servidor HTTP de Laya.
- Evaluación y control de deriva: el repositorio Laya incluye un comprobador de deriva (drift checker) y un script de aceptación consciente del coste que permiten validar el comportamiento del router en producción.
- Investigación sobre enrutamiento coste-consciente: el checkpoint sirve como referencia para estudiar políticas de selección de modelo basadas en cuota frente a políticas capability-first.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Exactitud de elección (167 filas held-out) | 0,8024 (ECE 0,0951) |
| Exactitud del checkpoint base zero-shot (mismas etiquetas) | ~0,2156 |
| Línea base aleatoria (1/12) | 0,083 |
| Burn medio por 1M de tokens | 0,00731 |
| Burn medio del router capability-first (mismos 167 estados) | 0,03036 |
| Reducción de burn | 4,16× |
| Comprobación en vivo contra el profesor (29 prompts) | 23/29 (79,3%) |
| Latencia de decisión (GTX 1050) | 243–353 ms |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 321.908.998 parámetros y 0,7 GB de repositorio, la inferencia en fp16 requiere aproximadamente 0,65 GB de pesos más overhead, por lo que cabe holgadamente en GPUs consumer.
- GPU recomendadas: el autor reporta funcionamiento en una GTX 1050 con decisiones de 243–353 ms; el entrenamiento se realizó en 2×T4 (Kaggle).
- Cabe en GPU consumer: sí, en GPUs con al menos ~1 GB de VRAM libre (GTX 1050 y superiores).
- Opciones de despliegue: servidor HTTP de Laya (`laya-serve`, `POST /v1/systemone`), con el stack compose del repositorio Laya y la variable `LAYA_EXTRA_MODELS` para registrar el checkpoint. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 243–353 ms por decisión en GTX 1050 (dato del autor); throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `crymfox/laya-router-opencode-go-frugal` | 321.908.998 | no disponible | Allowance-first, 12 opciones | Apache 2.0 | Hugging Face |
| `crymfox/laya-router-opencode-go` | no disponible | no disponible | Capability-first, 27 opciones | no disponible | Hugging Face |
| `convaiinnovations/laya-multilingual` | no disponible | no disponible | Checkpoint base multilingüe | no disponible | Hugging Face |
| `jhu-clsp/mmBERT-base` | 322M | no disponible | Encoder ModernBERT base | MIT | Hugging Face |

El hermano `laya-router-opencode-go` optimiza la adecuación de capacidades sin considerar el precio (27 opciones), mientras que este checkpoint optimiza el consumo de cuota (12 opciones) y reduce el burn 4,16× en la misma evaluación. El checkpoint base `laya-multilingual` obtiene ~0,2156 zero-shot frente al 0,8024 del fine-tune, lo que muestra la ganancia del ajuste específico de enrutamiento.

## Limitaciones y advertencias

- `hy3` salió del catálogo en vivo el 2026-12-07, después del entrenamiento: sigue siendo una opción muerta en este checkpoint. Debe filtrarse en tiempo de servicio (el plugin Hermes `laya-router` lo veta automáticamente mediante su tabla de costes) o reentrenar sin él. El autor planea un checkpoint sucesor sin `hy3`.
- Debe servirse únicamente con el `questions.json` incluido (12 opciones): los marcadores de opción del checkpoint están entrenados para exactamente esa pregunta; una lista de opciones distinta degrada las decisiones de forma silenciosa.
- La economía de cambios (sesiones pegajosas, control de cambios normalizado por cuota) vive en el plugin Hermes (`routing/hermes-laya-router` del repositorio Laya), no en este checkpoint.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de enrutamiento incorrecto si el prompt queda fuera de la distribución de entrenamiento (606 filas, 23 categorías).
- Sesgos conocidos: no disponibles.
- Limitaciones de idioma: el checkpoint base es multilingüe, pero no se detallan los idiomas soportados ni la cobertura del conjunto de entrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base `jhu-clsp/mmBERT-base` es MIT y `convaiinnovations/laya-multilingual` tiene licencia no disponible; conviene verificar la compatibilidad antes de producción.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica que no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/crymfox/laya-router-opencode-go-frugal
- Router hermano (capability-first): https://huggingface.co/crymfox/laya-router-opencode-go
- Modelo base: https://huggingface.co/convaiinnovations/laya-multilingual
- Checkpoint Laya: https://huggingface.co/convaiinnovations/laya
- Encoder base: https://huggingface.co/jhu-clsp/mmBERT-base
- Repositorio Laya: https://github.com/NandhaKishorM/laya
