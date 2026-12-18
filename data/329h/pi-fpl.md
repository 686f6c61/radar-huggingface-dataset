# 329H/pi-fpl

## Resumen

πFPL (pi-fpl) es un checkpoint de política robótica de tipo vision-language-action (VLA) publicado por el usuario 329H en Hugging Face. Se trata del checkpoint final con media móvil exponencial (EMA) utilizado como profesor (teacher) para el modelo πLAD. La política acepta una tarea y objetivos numéricos de recompensa para velocidad, aceleración y altura de transporte, lo que permite controlar el comportamiento del robot a partir de consignas cuantitativas o de lenguaje natural.

El modelo no es un LLM generativo al uso, sino una política de control construida sobre la base π₀.₅ de Physical Intelligence (OpenPI). El repositorio incluye los pesos entrenables nativos (adaptadores LoRA y módulos de proyección entrenados), un fichero de configuración de política (`fpl_policy.json`) y las estadísticas de normalización del entrenamiento (`fpl_train_stats.json`). El tamaño total del repositorio es de 14,6 GB, de los cuales la mayor parte corresponde a la conversión opcional a FP32 de la base π₀.₅ (14,47 GB).

Su relevancia radica en que demuestra un enfoque de alineación de preferencias aplicado a robótica: en lugar de ajustar la política con recompensas escalares clásicas, se condiciona la política a objetivos numéricos por eje (velocidad, aceleración, altura), obteniendo una satisfacción de preferencia media de 58,30/100 frente a 14,21/100 con instrucciones directas en inglés sobre un panel de 260 casos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en π₀.₅ de Physical Intelligence (OpenPI) con adaptadores LoRA y módulos de proyección entrenados |
| Parametros totales | No disponible (el repo pesa 14,6 GB; la base π₀.₅ en FP32 ocupa 14,47 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; la base se distribuye en FP32) |
| Idiomas soportados | No disponible (la política acepta instrucciones en inglés según la model card) |
| Licencia | Apache 2.0 (con términos de Gemma aplicables a la base PaliGemma) |
| Formato de pesos | safetensors (`trainable_weights.safetensors`) más JSON de configuración y estadísticas |

## Arquitectura y entrenamiento

La política se construye sobre la base π₀.₅ de Physical Intelligence, distribuida originalmente en `gs://openpi-assets/checkpoints/pi05_base` y convertida aquí a FP32 (14,47 GB). El checkpoint liberado contiene únicamente los pesos entrenables nativos: adaptadores LoRA y módulos de proyección entrenados, junto con `fpl_policy.json` (configuración de la política) y `fpl_train_stats.json` (estadísticas de normalización del entrenamiento). El cargador requiere además la base π₀.₅ convertida en `/data/pi05_base` (SHA-256 `af249ac2ce5dbe4da3a21e25ed1d3b12ca6d65968351bf8ab9b347d882e79f97`) y el tokenizador PaliGemma en `/data/tokenizers/paligemma-3b-pt-224`.

El entrenamiento sigue un esquema de alineación de preferencias con objetivos numéricos por eje (FPL, presumiblemente "preference learning" con objetivos numéricos). La política acepta una tarea y objetivos numéricos de recompensa para velocidad, aceleración y altura de transporte. Tanto la línea base de objetivos numéricos como la de inglés directo utilizaron exactamente estos pesos. No se dispone de información sobre el número de tokens, la composición del dataset de entrenamiento ni sobre el uso de RLHF o DPO en el sentido habitual de LLMs.

## Capacidades

- Control robótico guiado por lenguaje: acepta una descripción de tarea en inglés y objetivos numéricos de recompensa.
- Condicionamiento numérico por eje: velocidad, aceleración y altura de transporte como objetivos cuantitativos (perfiles `fpl-numeric` y `fpl-english`).
- Perfil `fpl-numeric`: objetivos numéricos P5/P95 por eje, con satisfacción de preferencia media de 58,30/100 en el panel de 260 casos de chocolate-pudding.
- Perfil `fpl-english`: instrucciones directas en inglés, con satisfacción de preferencia media de 14,21/100 en el mismo panel.
- Integración con el entorno OpenPI: carga mediante `load_policy`, `make_preprocessor` y `make_postprocessor` del proyecto 329H.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni modo de razonamiento explícito.
- No se documentan capacidades multilingües más allá del inglés.

## Casos de uso

- Manipulación robótica con control de velocidad y aceleración: la política permite fijar objetivos numéricos por eje (P5/P95) para ajustar el perfil dinámico de una tarea de transporte, algo útil en entornos donde los límites de seguridad imponen aceleraciones máximas.
- Transporte de objetos con altura controlada: los objetivos de altura de transporte permiten adaptar la trayectoria a la altura de estanterías, mesas o cintas transportadoras sin reentrenar la política.
- Evaluación de alineación de preferencias en robótica: el checkpoint sirve como profesor para πLAD y como referencia para comparar métodos de condicionamiento (numérico frente a lenguaje directo) sobre el mismo panel de 260 casos.
- Investigación en VLA sobre OpenPI: al compartir la base π₀.₅ con πLAD, permite reproducir experimentos de destilación o ajuste fino con adaptadores LoRA sobre una base común.
- Benchmarking de políticas condicionadas por recompensa: el panel de chocolate-pudding con satisfacción discreta media de 58,30/100 frente a 14,21/100 constituye una referencia cuantitativa para comparar nuevas variantes.
- Integración en pipelines de simulación LIBERO: las etiquetas del repositorio incluyen `libero`, lo que sugiere evaluación en el benchmark LIBERO de manipulación robótica, aunque no se detallan resultados por tarea.
- Control de robots en entornos de laboratorio con GPU: el despliegue requiere CUDA y la base π₀.₅ montada en `/data/pi05_base`, por lo que encaja en estaciones de trabajo con GPU dedicada.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Satisfaccion de preferencia media (panel chocolate-pudding, 260 casos, perfil `fpl-numeric`) | 58,30/100 |
| Satisfaccion de preferencia media (panel chocolate-pudding, 260 casos, perfil `fpl-english`) | 14,21/100 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los datos anteriores son métricas de satisfacción de preferencia específicas del panel de evaluación del proyecto, no benchmarks estándar de LLM.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. La base π₀.₅ en FP32 ocupa 14,47 GB, por lo que se requiere al menos esa cantidad de VRAM más el overhead de los adaptadores LoRA y del tokenizador; en la práctica, una GPU con 24 GB o más es el mínimo razonable.
- GPU recomendadas: no disponibles en la documentación. Por el tamaño de la base (14,47 GB en FP32) y el uso de CUDA (`device="cuda"`), se necesitan GPU de gama alta con al menos 24 GB (A100, H100, RTX 4090 o similares).
- Cabe en GPU de consumo: previsiblemente en RTX 4090 (24 GB) con la base en FP32, aunque no se documenta soporte de cuantización ni requisitos exactos.
- Opciones de despliegue: el cargador nativo del proyecto 329H (`src.fpl_model.policy.load_policy`) sobre CUDA; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que no es un LLM generativo estándar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| πFPL (329H/pi-fpl) | VLA sobre π₀.₅ | No disponible (base 14,47 GB FP32) | No disponible | 58,30/100 en panel chocolate-pudding (perfil numérico) | Apache 2.0 | Hugging Face, requiere base π₀.₅ y tokenizador PaliGemma |
| π₀.₅ base (Physical Intelligence) | VLA | No disponible (14,47 GB FP32) | No disponible | No disponible | No disponible en la información proporcionada | `gs://openpi-assets/checkpoints/pi05_base` y OpenPI |
| πLAD | VLA (destilado de πFPL) | No disponible | No disponible | No disponible | No disponible | Proyecto 329H |

No se dispone de datos suficientes para comparar con otros modelos VLA de la literatura (por ejemplo, OpenVLA o RT-2) en parámetros, contexto o rendimiento, por lo que se indica "no disponible" para esas alternativas.

## Limitaciones y advertencias

- No es un modelo de propósito general: es una política de control robótico, no un LLM; no debe evaluarse con benchmarks de texto.
- Dependencia obligatoria de la base π₀.₅ de Physical Intelligence y del tokenizador PaliGemma (gated), lo que condiciona la reproducibilidad y el despliegue.
- La licencia Apache 2.0 del repositorio convive con los términos de Gemma y la Gemma Prohibited Use Policy aplicables a la base PaliGemma; es necesario revisar ambas antes de uso comercial.
- El rendimiento en el panel chocolate-pudding con perfil `fpl-english` es muy bajo (14,21/100), lo que sugiere que las instrucciones directas en inglés no son un mecanismo fiable de control sin objetivos numéricos.
- No se documentan sesgos, tasas de alucinación ni comportamiento fuera de distribución para tareas robóticas distintas a las evaluadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en diciembre de 2026; se trata de un artefacto de investigación sin validación comunitaria extensa.
- No se documentan requisitos de cuantización ni soporte para despliegue en entornos sin CUDA.
- El uso de la política requiere montar la base en una ruta concreta (`/data/pi05_base`) y el tokenizador en `/data/tokenizers/paligemma-3b-pt-224`, lo que añade fricción operativa.

## Enlaces

- Hugging Face: https://huggingface.co/329H/pi-fpl
- Proyecto 329H (repositorio GitHub): https://github.com/jt701/329H
- OpenPI (Physical Intelligence): https://github.com/Physical-Intelligence/openpi
- Tokenizador PaliGemma: https://huggingface.co/google/paligemma-3b-pt-224
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
