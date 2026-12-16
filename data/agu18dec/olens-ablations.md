# agu18dec/olens-ablations

## Resumen

`agu18dec/olens-ablations` es una colección de checkpoints de investigación sobre interpretabilidad mecanicista: lentes de activación (OLens) entrenadas para leer vectores del *residual stream* del modelo base `Qwen/Qwen3.6-27B` y traducirlos a texto legible. No es un modelo generativo en sentido convencional, sino un conjunto de artefactos LoRA (adaptadores) y scripts de carga que permiten inspeccionar qué información codifica una activación interna en cualquiera de las 64 capas del modelo base.

El repositorio agrupa estudios de ablación controlada del recetario OLens publicado en `agu18dec/final_olens`, donde cada checkpoint modifica exactamente una variable respecto a un control emparejado: fuente de texto de entrenamiento del reconstructor, objetivo del residual predicho, punto de partida del RL y forma de la recompensa. El entrenamiento se realiza en tres etapas (reconstructor AR, inversor y RL con GRPO) manteniendo congelado el modelo de 27B.

Su relevancia actual reside en que documenta hallazgos metodológicos concretos sobre cómo entrenar lentes de activación fiables, incluyendo un modo de colapso del RL desde el modelo base (todas las lecturas degeneran al token `<`) que se evita arrancando desde el inversor o centrando la recompensa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA sobre el residual stream de Qwen/Qwen3.6-27B (transformer denso, 64 capas) |
| Parametros totales | No disponible (solo se distribuyen los pesos entrenables; el 27B se carga desde el Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (las lentes leen spans de 1 a 32 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (`model.safetensors` por carpeta) + `export.json` con la configuración exacta de entrenamiento |

## Arquitectura y entrenamiento

Cada OLens se entrena en tres fases sobre el modelo base congelado de 27B, usando LoRA en todas ellas. La primera fase, el reconstructor (AR), recibe una etiqueta `[Layer NN]` junto a un span de texto de 1 a 32 tokens y predice la dirección del residual en el token inmediatamente anterior al span, con pérdida `2(1 − cos)` sobre vectores unitarios y activaciones sin blanquear. La segunda fase, el inversor, aprende el mapeo inverso por entropía cruzada: reproduce un span de texto a partir del vector predicho por el AR, inyectado como vector unitario multiplicado por 1000 en un token de ranura de un prompt fijo. La tercera fase aplica GRPO sobre residuales reales (64 lecturas por activación, 8 activaciones por paso, KL de 0,005 frente al inversor, lr 5e-5) con una recompensa definida como la fracción centrada de varianza explicada, `(cos² − ‖μ‖²)/(1 − ‖μ‖²)`, donde `‖μ‖²` es la proporción de la dirección media de la capa.

Los estudios de ablación cubren cuatro ejes. En `training_text/`, cuatro AR entrenados con 13,58 M de ejemplos de fuentes distintas (respuestas propias de Qwen3.6-27B a turnos de WildChat, respuestas originales de WildChat, texto web de FineWeb y continuaciones propias de prefijos de FineWeb) muestran que la fuente cambia el ajuste del AR (pérdida held-out de 0,283 a 0,374) pero no el resultado final tras RL (0,679–0,691, dentro del ruido). En `ar_target/`, cinco AR con 4,8 M de ejemplos cada uno comparan predecir el residual del token previo al span frente a medias de los últimos 4 o 16 tokens y desplazamientos de 4 o 16 tokens: predecir el siguiente token es igual o mejor (0,613 frente a 0,592–0,612). En `rl_starting_point/`, arrancar el RL desde el modelo base colapsa a 0,013 (todas las lecturas son el token `<`), porque el texto sin contenido hace que el AR prediga la dirección media de la capa, que ya puntúa `cos² ≈ 0,64`; centrar la recompensa o partir del inversor evita el colapso. En `reward_shape/` se sustituye la recompensa manteniendo el resto idéntico.

## Capacidades

- Lectura de activaciones: dado un prompt y una capa (0–63), extrae el residual y produce `n` lecturas textuales de lo que codifica ese vector.
- Carga autocontenida mediante el script `olens.py` incluido en el repositorio (`from_hub`, `load_lens`, `residual`, `read`).
- Evaluación reproducible con WorkspaceBench (media sobre 23 familias, juez Opus, una lectura por celda) y métrica de alucinación definida como `1 − tasa de alucinación`.
- Reproducción exacta de configuraciones: cada carpeta incluye `export.json` con la configuración de entrenamiento.
- No dispone de generación de texto, tool calling, capacidades de agente, visión ni audio: es una herramienta de interpretabilidad, no un asistente.

## Casos de uso

- Auditoría de representaciones internas: cargar una lente de `training_text/web_text` y leer el residual de la capa 40 ante un prompt de dominio para inspeccionar qué concepto codifica el modelo en ese punto, útil en investigación de mecánica interna.
- Depuración de comportamientos indeseados: comparar lecturas en capas intermedias antes y después de un cambio de prompt para localizar en qué capa aparece una representación sesgada o errónea.
- Reproducción de experimentos de interpretabilidad: usar los checkpoints de `ar_target/` como línea base controlada al evaluar una nueva receta de lentes, ya que cada estudio cambia una sola variable.
- Validación de metodologías de RL para lentes: emplear `rl_starting_point/from_base_model` como caso negativo documentado (colapso a 0,013) para verificar que una implementación propia reproduce el mismo fallo y que centrar la recompensa lo corrige.
- Investigación sobre alucinación en lecturas: usar la métrica de alucinación por brazo (0,60–0,71 según estudio) para calibrar cuánto texto inventado produce una lente antes de desplegarla en un análisis.
- Docencia y formación: el quickstart de cuatro líneas permite demostrar en un notebook qué información lleva codificada una capa concreta de un transformer de 27B sin entrenar nada.

## Benchmarks y rendimiento

Resultados de WorkspaceBench (media sobre 23 familias, juez Opus; desviación estándar entre ejecuciones ≈ 0,015; IC bootstrap del 95 % ≈ ±0,016). La lente de referencia puntúa 0,663 en el paso 150 de RL y 0,683 en el paso 600.

| Estudio | Variante | RL paso 150 | Alucinación |
|---|---|---|---|
| `training_text` | `chat_own_replies` | 0,686 | 0,67 |
| `training_text` | `chat_other_model_replies` | 0,691 | 0,62 |
| `training_text` | `web_text` | 0,683 | 0,60 |
| `training_text` | `web_text_own_continuations` | 0,679 | 0,64 |
| `ar_target` | `next_token` | 0,613 | 0,66 |
| `ar_target` | `mean_last_4` | 0,603 | 0,69 |
| `ar_target` | `mean_last_16` | 0,612 | 0,69 |
| `ar_target` | `offset_4` | 0,592 | 0,66 |
| `ar_target` | `offset_16` | 0,593 | 0,69 |
| `rl_starting_point` | `from_base_model` | 0,013 | no disponible |
| `rl_starting_point` | `from_base_model_nla_log_reward` | 0,013 | no disponible |
| `rl_starting_point` | `from_base_model_centred_reward` | 0,573* (19/24) | 0,71 |
| `rl_starting_point` | `from_inverter_step123` | 0,601 | 0,63 |
| `rl_starting_point` | `from_inverter_step489` | 0,647 | 0,67 |
| `rl_starting_point` | referencia (inversor completo) | 0,663 | 0,68 |

El asterisco indica media sobre las familias que el juez pudo completar (n/24). No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 60,1 GB, aunque solo contiene los pesos entrenables de los adaptadores; la inferencia requiere además cargar el modelo base Qwen3.6-27B completo.
- VRAM estimada para el modelo base en fp16: alrededor de 54 GB; en cuantización de 8 bits, unos 27 GB; en 4 bits, unos 14 GB. Los adaptadores LoRA añaden una fracción pequeña de esa cifra.
- GPU recomendadas: A100 80 GB o H100 80 GB para fp16 sin cuantizar; una RTX 4090 (24 GB) solo es viable con cuantización de 8 o 4 bits del base.
- Opciones de despliegue: el repositorio proporciona su propio cargador (`olens.py`) que descarga los adaptadores del Hub y carga el base; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| `agu18dec/olens-ablations` | Lentes de activación (LoRA sobre Qwen3.6-27B) | Solo adaptadores | No disponible | 0,679–0,691 en WorkspaceBench (paso 150) | No disponible |
| `agu18dec/final_olens` | Lentes de activación (receta de referencia) | Solo adaptadores | No disponible | 0,663 (paso 150) / 0,683 (paso 600) | No disponible |
| `Qwen/Qwen3.6-27B` | LLM generativo denso | 27B | No disponible | No disponible | No disponible |

Los dos primeros son artefactos de interpretabilidad y el tercero es el modelo base sobre el que operan, por lo que la comparación directa de rendimiento no aplica. No se dispone de información sobre otras herramientas de lectura de activaciones en la documentación proporcionada.

## Limitaciones y advertencias

- Las lentes leen representaciones; el texto que producen puede ser inexacto. La tasa de alucinación medida oscila entre 0,60 y 0,71 según la variante, es decir, entre el 29 % y el 40 % de afirmaciones falsas.
- El RL desde el modelo base colapsa de forma reproducible a 0,013: cualquier implementación que reproduzca la receta debe partir del inversor o centrar la recompensa.
- La recompensa basada en coseno sin centrar tiene un suelo de `cos² ≈ 0,64` que permite puntuar alto con texto sin contenido; la recompensa logarítmica de NLA colapsa igual.
- El repositorio no declara licencia, idiomas ni cuantizaciones; antes de cualquier uso comercial o redistribución debe consultarse la licencia del modelo base Qwen3.6-27B.
- Los pesos distribuidos no son autónomos: sin el modelo base de 27B no se pueden ejecutar, lo que implica requisitos de memoria muy superiores a los 60,1 GB del repositorio.
- Los resultados de WorkspaceBench provienen de una única ejecución por brazo, con desviación estándar ≈ 0,015 e IC del 95 % ≈ ±0,016, por lo que diferencias menores que ese margen no son significativas.
- Algunas variantes tienen evaluaciones parciales (marcadas con asterisco, p. ej. 19/24 familias), lo que reduce la comparabilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/agu18dec/olens-ablations
- Receta de referencia: https://huggingface.co/agu18dec/final_olens
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
