# agu18dec/olens-ablations

## Resumen

OLens ablations for Qwen3.6-27B es una coleccion de estudios controlados de ablation sobre la receta OLens, un conjunto de modulos entrenados para leer el flujo residual (residual stream) de todas las capas del modelo base Qwen3.6-27B y traducir su contenido a texto legible. El autor es agu18dec y el proyecto es una rama del trabajo de referencia publicado en `agu18dec/final_olens`. No es un LLM en sentido estricto: son pesos LoRA y lentes (AR, inverter y politicas RL) que se cargan sobre el 27B congelado para tareas de interpretabilidad.

Cada carpeta del repositorio aisla una variable de la receta (fuente de texto de entrenamiento, objetivo de residual, punto de partida del RL, forma del reward) manteniendo un control emparejado, y publica metricas sobre WorkspaceBench junto a una medida de tasa de alucinacion. El repo ocupa 60,1 GB y contiene checkpoints con `model.safetensors`, un `export.json` con la configuracion exacta de entrenamiento y un cargador autocontenido (`olens.py`). Su relevancia radica en que documenta empiricamente que factores mueven de verdad el rendimiento de una lente de activaciones y cuales son indiferentes, con resultados reproducibles y comparados contra la referencia (0,663 en RL paso 150 y 0,683 en paso 600).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de interpretabilidad sobre un transformer denso congelado (Qwen3.6-27B); la lente consta de reconstructor AR, inverter y politica RL entrenada con GRPO |
| Parametros totales | No disponible para las lentes; el modelo base Qwen3.6-27B tiene 27.000 millones de parametros nominales |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; las lentes leen spans de 1-32 tokens |
| Tipos de cuantizacion | No disponible (se distribuyen pesos en safetensors sin cuantizar; el 27B se carga aparte) |
| Idiomas soportados | No disponibles (los textos de estudio incluyen ingles en FineWeb y WildChat) |
| Licencia | No disponible |
| Formato de pesos | safetensors (`model.safetensors` por carpeta) + `export.json` + cargador `olens.py` |

## Arquitectura y entrenamiento

El objetivo es leer un vector del flujo residual de Qwen3.6-27B en cualquiera de sus 64 capas y emitir el texto que codifica. El entrenamiento tiene tres etapas, todas con LoRA sobre el 27B congelado. Primero, el reconstructor (AR) recibe una marca `[Layer NN]` junto a un span de 1-32 tokens y predice la direccion del residual en el token inmediatamente anterior al span, con perdida `2(1 − cos)` sobre vectores unitarios y activaciones sin blanquear. Segundo, un inverter aprende el mapeo inverso por entropia cruzada: reproduce el span a partir del vector predicho por el AR, inyectado como vector unitario multiplicado por 1000 en un token fijo de un prompt. Tercero, se aplica RL con GRPO sobre residuales verdaderos (64 lecturas por activacion, 8 activaciones por paso, KL 0,005 frente al inverter, lr 5e-5), usando como recompensa la fraccion centrada de varianza explicada `(cos² − ‖μ‖²)/(1 − ‖μ‖²)` calculada por el AR congelado.

Los estudios de ablation cubren cuatro ejes. En fuente de texto, cuatro AR sobre 13,58 millones de ejemplos (respuestas propias de Qwen3.6-27B a WildChat, respuestas originales de WildChat, texto web de FineWeb y continuaciones propias sobre prefijos de FineWeb) muestran que la fuente afecta al ajuste del AR (mejor con respuestas propias, 0,283 de perdida fuera de muestra) pero no al resultado final, donde las cuatro quedan dentro del ruido (0,679-0,691 en RL paso 150). En objetivo del residual, predecir el residual del token siguiente iguala o supera a promediar los ultimos 4 o 16 tokens (perdidas mas bajas pero metas peores) y los desplazamientos de 4 o 16 tokens perjudican. En punto de partida del RL, arrancar desde el modelo base colapsa a readouts vacios con un unico token `<` (0,013), porque el AR asigna near 0,64 de `cos²` a la direccion media de la capa; restar la media dentro del reward recupera el aprendizaje (0,573 con cobertura parcial del juez) y arrancar desde el inverter evita el colapso. Se incluye tambien un estudio de forma del reward.

## Capacidades

- Lectura de activaciones: mapea un vector del flujo residual de cualquier capa (1-64) del modelo base a texto descriptivo.
- Reconstruccion inversa: el inverter genera spans de texto a partir de la representacion del AR.
- Ajuste por RL para alinear los readouts con el residual real (GRPO con recompensa centrada de varianza explicada).
- Ablaciones controladas con configuracion registrada: cada carpeta incluye `export.json` con la configuracion de entrenamiento (fuente de texto, objetivo, arranque de RL, reward).
- No ofrece generacion general, razonamiento, codigo, matematicas, tool calling, agentes ni vision: el proposito es interpretabilidad, no asistencia.
- La receta se aplica sobre Qwen3.6-27B, con 64 capas accesibles como puntos de lectura.

## Casos de uso

- Auditoria de representaciones internas: leer el residual de capas concretas (por ejemplo la 40) durante una consulta para identificar que informacion maneja el modelo antes de responder; el codigo de ejemplo `read(lens, h, layer=40, n=4)` devuelve cuatro readouts para ese estado.
- Deteccion de contenido latente en prompts: dada la pregunta `Who wrote the opera Carmen?`, comprobar si la entidad relevante ya aparece en capas intermedias, util para investigar conocimiento factual y cortocircuitos de razonamiento.
- Investigacion de alucinacion: la metrica acompanante `1 − hallucination rate` permite comparar variantes de la lente y correlacionar readouts con afirmaciones falsas; en los estudios publicados varia entre 0,60 y 0,71 segun la variante.
- Estudiar transferencia de fuente de entrenamiento: replicar el experimento de 13,58 millones de ejemplos cambiando la fuente (chat propio, chat de otros modelos, web) para ver que datos enseñan mejor a un reconstructor de residuales, sabiendo que el resultado tras RL es equivalente.
- Diagnostico de colapso en optimizacion por RL: el estudio `rl_starting_point` sirve de guia practica para detectar y evitar el colapso a readouts vacios cuando la recompensa es coseno crudo, indicando el uso de recompensa centrada o de un inicio caliente desde el inverter.
- Reproducibilidad de metodologia de interpretabilidad: el cargador `olens.py` y los `export.json` permiten reinstanciar exactamente cada condicion (mismo AR de referencia cuando la carpeta no incluye `ar/`), util en revisiones de trabajos previos.

## Benchmarks y rendimiento

Metrica principal: WorkspaceBench (media sobre 23 familias, juez all-Opus, un readout por celda, muestreo propio del benchmark), con `hallucination` expresado como tasa de alucinacion (menor es mejor). Una ejecucion por brazo; desviacion tipica entre ejecuciones ~0,015 e intervalo de confianza al 95% por bootstrap de item ~±0,016. `*` indica media sobre las familias que el juez pudo completar (n/24).

| Estudio | Variante | Resultado RL paso 150 | Alucinacion |
|---|---|---|---|
| Referencia | `final_olens` | 0,663 (paso 600: 0,683) | no disponible |
| Fuente de texto | respuestas propias (WildChat) | 0,686 | 0,67 |
| Fuente de texto | respuestas originales WildChat | 0,691 | 0,62 |
| Fuente de texto | FineWeb | 0,683 | 0,60 |
| Fuente de texto | continuaciones propias sobre FineWeb | 0,679 | 0,64 |
| Objetivo AR | `next_token` | 0,613 | 0,66 |
| Objetivo AR | `mean_last_4` | 0,603 | 0,69 |
| Objetivo AR | `mean_last_16` | 0,612 | 0,69 |
| Objetivo AR | `offset_4` | 0,592 | 0,66 |
| Objetivo AR | `offset_16` | 0,593 | 0,69 |
| Arranque RL | modelo base | 0,013 | no disponible |
| Arranque RL | base con reward log de NLA | 0,013 | no disponible |
| Arranque RL | base con reward centrado | 0,573* (19/24) | 0,71 |
| Arranque RL | inverter paso 123 (antes de RL: 0,500) | 0,601 (300: 0,642) | 0,63 |
| Arranque RL | inverter paso 489 (antes de RL: 0,580) | 0,647 (300: 0,657) | 0,67 |

Perdidas del AR fuera de muestra segun fuente: 0,283 (respuestas propias), 0,329 (WildChat original), 0,374 (FineWeb), 0,367 (continuaciones propias). Perdidas segun objetivo: 0,318 (`next_token`), 0,224 (`mean_last_4`), 0,154 (`mean_last_16`), 0,370 (`offset_4`), 0,396 (`offset_16`). No se publican benchmarks de tipo MMLU, HumanEval o GSM8K porque el artefacto no es un LLM generativo.

## Requisitos de hardware

- Inferencia sobre Qwen3.6-27B congelado: los pesos de las lentes son LoRA y ocupan una fraccion del repo, pero todos los readouts requieren cargar el 27B completo o servirlo aparte; el repo total pesa 60,1 GB porque agrupa multiples condiciones (cada una con su `model.safetensors`).
- VRAM no disponible de forma explicita; para un modelo denso de 27.000 millones en BF16 se necesita aproximadamente 54 GB de pesos, y por tanto una A100 80 GB, H100 80 GB o dos GPU de 24-48 GB con reparto de tensor.
- En GPU de consumo (RTX 4090 de 24 GB) no cabe sin cuantizar el base; con cuantizacion de 4 bits el peso baja a unos 14-16 GB, pero no se documenta soporte de cuantizacion de las lentes.
- Despliegue: no se ofrecen rutas vLLM, llama.cpp, Ollama ni TGI; el unico camino documentado es el cargador `olens.py` con `from_hub`, `load_lens`, `residual` y `read`.
- Latencia y throughput: no disponibles. El pipeline RL menciona 64 lecturas por activacion y 8 activaciones por paso, sin tiempos publicados.

## Comparativa con modelos similares

Este artefacto es un conjunto de lentes de interpretabilidad sobre Qwen3.6-27B, no un LLM; la comparacion mas honesta es con la receta de referencia y con el propio base.

| Modelo | Tipo | Parametros | Contexto | Rendimiento (WorkspaceBench RL150) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `agu18dec/olens-ablations` | Lentes de residual + ablaciones | LoRA sobre 27B | no disponible | 0,592-0,691 segun variante | no disponible | Publico en Hugging Face |
| `agu18dec/final_olens` | Receta de referencia | LoRA sobre 27B | no disponible | 0,663 (0,683 a paso 600) | no disponible | Publico en Hugging Face |
| Qwen/Qwen3.6-27B | LLM base | 27.000 millones | no disponible | no aplica (no es lente) | no disponible | Publico en Hugging Face |
| NLA (recompensa log) | Metodo afrontado | no disponible | no disponible | 0,013 en el estudio de arranque | no disponible | Referenciado en la model card |

## Limitaciones y advertencias

- Riesgo de readouts vacios o degenerados: arrancar RL desde el modelo base produce el token `<` repetido (0,013), porque el AR puntua alto la direccion media de la capa (cos² ~0,64); cualquier recompensa basada en coseno crudo tiene este suelo.
- Dependencia del juez y de la cobertura: parte de las cifras marcadas con `*` proceden de familias que el juez completo (19/24 y 22/24), por lo que no son directamente comparables con las ejecuciones completas.
- Varianza de medicion: una sola ejecucion por brazo, con SD ~0,015 e IC del 95% ~±0,016; las diferencias del estudio de fuente de texto (0,679-0,691) y de objetivo (`next_token` frente a `mean_last_16`) caen en el ruido y no deben interpretarse como ventajas robustas.
- Tasa de alucinacion elevada, incluso en las mejores variantes (0,60-0,71): una fraccion sustancial de los readouts contiene afirmaciones falsas.
- El detector de lectura solo cubre spans de 1-32 tokens y las direcciones de residual del base; no se documenta generalizacion a otros modelos ni a otros formatos de activacion.
- Licencia no especifica: no se puede asumir uso comercial y conviene aclararla antes de cualquier despliegue; el uso queda ademas sujeto a la licencia de Qwen3.6-27B, que no se detalla en la ficha.
- Hardware: exige cargar o servir el 27B; no hay pesos cuantizados ni integracion con servidores de inferencia, lo que complica su uso en entornos con memoria limitada.
- Repo de 60,1 GB: descargar el conjunto completo es costoso; conviene bajar solo la carpeta relevante via `from_hub(..., "<ruta>")`.
- Idiomas: la informacion solo evidencia ingles (WildChat, FineWeb); no hay garantia de lecturas fiables en castellano.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/agu18dec/olens-ablations
- Receta de referencia: https://huggingface.co/agu18dec/final_olens
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Cargador `olens.py` y `export.json`: incluidos en cada carpeta del repositorio
- Otros enlaces (paper, blog, demo): no disponibles
