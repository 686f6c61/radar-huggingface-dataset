# ljhunt/nla-qwen36-27b-p4-ablated-ft

## Resumen

El modelo `ljhunt/nla-qwen36-27b-p4-ablated-ft` es un conjunto de pesos de tipo "explainer" (AV) derivados de un experimento de investigación sobre interpretabilidad mecanicista, no un modelo de lenguaje de propósito general. Se construye a partir del explainer final de RL (paso 1.000) del proyecto `ljhunt/nla-qwen36-27b-p3-control3`, que a su vez se apoya en una base Qwen3.6 de 27.000 millones de parámetros. El autor lo publica como parte de la "fase 4" de un estudio denominado "ablated NLA", orientado a analizar cómo afecta el ajuste fino a la capacidad de un explainer de describir activaciones internas.

La particularidad de esta ficha es que los pesos publicados corresponden únicamente al explainer (AV), no al reconstructor (AR). El reconstructor empleado es el final de RL de Control3, que no se ha modificado. El ajuste fino se realizó con pérdida SFT, tasa de aprendizaje 2e-5, tamaño de lote 256 y semilla 3, sobre las propias explicaciones del modelo de 100.000 activaciones del pool de RL. El repositorio contiene tres variantes: `ft_drop_coreword` (94.820 activaciones sin palabra de evaluación/prueba "core", 370 pasos), `ft_drop_coreword_b` (réplica del mismo entrenamiento) y `ft_all` (99.990 activaciones, control de ajuste fino, 390 pasos).

Por su naturaleza, no es un modelo destinado a despliegue en producción ni a tareas generativas convencionales. Su relevancia es exclusivamente de investigación: permite reproducir y auditar un experimento de interpretabilidad sobre representaciones internas de un LLM de 27B. El tamaño del repositorio (161,4 GB) es coherente con pesos en precisión completa o bf16 de un modelo de ese orden.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.6-27B); pesos publicados = explainer (AV) del sistema NLA |
| Parametros totales | 27.000 millones (heredados de la base Qwen3.6-27B; no confirmado en la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; cuantizaciones no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer denso de la familia Qwen3.6 con 27.000 millones de parámetros, aunque la model card no detalla capas, cabezas ni dimensión oculta. Lo que se publica no es el modelo base completo, sino los pesos del explainer (AV) de un sistema de dos componentes (explainer AV y reconstructor AR) propio del proyecto NLA. El explainer toma activaciones internas y produce descripciones textuales; el reconstructor intenta recuperar la activación a partir de esa descripción.

El entrenamiento de esta fase 4 parte del explainer final de RL (paso 1.000) de `nla-qwen36-27b-p3-control3` y aplica un único pase de ajuste fino supervisado (SFT) con tasa 2e-5, lote 256 y semilla 3, sobre las explicaciones que el propio modelo generó para 100.000 activaciones del pool de RL. Se generan tres checkpoints: dos con el subconjunto de 94.820 activaciones cuya explicación no contenía la palabra "core" (uno de ellos réplica, `ft_drop_coreword_b`) y uno con las 99.990 activaciones completas como control (`ft_all`). No se aplica RLHF ni DPO en esta fase; el reconstructor AR no se reentrena.

## Capacidades

- Generación de explicaciones textuales de activaciones internas de un LLM de 27B (función propia del explainer AV).
- Reconstrucción de activaciones internas a partir de texto, únicamente en combinación con el reconstructor AR de Control3 (no incluido en este repo).
- Ajuste fino reproducible: el repositorio permite replicar el experimento con las tres variantes y la semilla documentada.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües: no disponibles.
- No es un modelo de chat ni de instrucciones; no se ha validado para generación libre.

## Casos de uso

- Reproducción de experimentos de interpretabilidad: cargar los pesos AV junto con el reconstructor AR de Control3 para replicar las métricas de la fase 4 descritas en `PHASE4_ABLATED_NLA.md`.
- Auditoría de sesgos en explicaciones: comparar `ft_drop_coreword` con `ft_all` para medir cómo la eliminación de la palabra "core" en el conjunto de entrenamiento altera las descripciones generadas.
- Estudio de estabilidad del ajuste fino: usar `ft_drop_coreword` y su réplica `ft_drop_coreword_b` para cuantificar la varianza entre ejecuciones con la misma semilla y datos.
- Investigación sobre fidelidad de explicaciones: evaluar si el explainer ajustado sigue produciendo descripciones que el reconstructor AR puede invertir con precisión comparable al modelo de RL original.
- Análisis de contaminación de vocabulario: examinar el efecto de palabras de evaluación en las explicaciones, un problema típico en pipelines de evaluación automática de interpretabilidad.
- Docencia e investigación académica: material de partida para cursos o artículos sobre NLA (natural language autoencoders) y sobre metodología de ablaciones controladas en modelos de 27B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a `eval_awareness_poison/PHASE4_ABLATED_NLA.md` del repositorio del proyecto para resultados y método, pero no incluye cifras en la propia ficha.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 161,4 GB, lo que sugiere pesos en bf16/fp16 de un modelo de 27B (aproximadamente 54 GB en bf16 para 27B, más posibles copias u optimizadores; el tamaño exacto de cada checkpoint no se detalla). Para inferencia en bf16 se necesitan del orden de 54-60 GB de VRAM; en fp32, más de 100 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para bf16. Una RTX 4090 (24 GB) no permite cargar el modelo en bf16; requeriría cuantización a 8 o 4 bits, no publicada.
- Cabe en GPU de consumo: no en su forma actual; solo con cuantización externa no oficial.
- Opciones de despliegue: no se documentan; al ser pesos de investigación sin pipeline definido, se requeriría integración manual con transformers o vLLM. llama.cpp/Ollama no tienen GGUF publicado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nla-qwen36-27b-p4-ablated-ft | 27B (base) | no disponible | Explainer AV para interpretabilidad | no disponible | Hugging Face (repo de investigación) |
| nla-qwen36-27b-p3-control3 | 27B (base) | no disponible | Explainer + reconstructor de referencia | no disponible | Hugging Face |
| Qwen3.6-27B (base) | 27B | no disponible | LLM generativo general | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparables entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de propósito general: no debe usarse para generación de texto, chat, código ni tareas de usuario final.
- Los pesos publicados son solo del explainer (AV); sin el reconstructor AR de Control3 el sistema está incompleto.
- Licencia no especificada: no hay autorización explícita para uso comercial; debe contactarse con el autor antes de cualquier uso productivo.
- Idiomas y contexto no documentados; no se puede garantizar comportamiento multilingüe.
- Riesgo de sobreajuste al conjunto de 100.000 activaciones del pool de RL; las explicaciones pueden no generalizar a activaciones fuera de distribución.
- El experimento de ablación elimina la palabra "core" del conjunto de entrenamiento, lo que puede introducir un sesgo deliberado en las explicaciones que no refleja el comportamiento del modelo original.
- Sin benchmarks publicados en la ficha; cualquier afirmación de rendimiento requiere consultar el documento `PHASE4_ABLATED_NLA.md`.
- Fecha de creación futura (2026-12-04) y cero descargas/likes: repositorio muy reciente y sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/ljhunt/nla-qwen36-27b-p4-ablated-ft
- Modelo precedente (Control3): https://huggingface.co/ljhunt/nla-qwen36-27b-p3-control3
- Documento de método y resultados: `eval_awareness_poison/PHASE4_ABLATED_NLA.md` en el repositorio del proyecto (no se proporciona URL directa en la información disponible).
