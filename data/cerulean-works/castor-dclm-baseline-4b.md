# cerulean-works/castor-dclm-baseline-4B

## Resumen

`castor-dclm-baseline-4B` es un conjunto de modelos de lenguaje de 4.000 millones de parametros desarrollado por el grupo de investigacion cerulean-works. Forma parte del proyecto CASTOR, una coleccion de "modelos gemelos por semilla" (*seed-twins*) en la que varios modelos base se diferencian unicamente en la semilla de preentrenamiento y reciben exactamente el mismo postentrenamiento de seguridad: primero SFT y despues DPO, siguiendo la receta de OLMo 2 1B Instruct.

El objetivo no es construir un asistente util, sino una plataforma experimental para medir cuanto de la vulnerabilidad a *jailbreaks* de un modelo depende de la aleatoriedad del preentrenamiento y cuanto del postentrenamiento. Los modelos de 4B amplian la escalera de DataDecide (de 150M a 1B) con bases preentrenadas por los propios autores, y cada modelo se publica en 20 revisiones o ramas que cruzan 5 semillas de preentrenamiento con 4 semillas de postentrenamiento.

Es relevante ahora porque acompania un articulo de investigacion (arXiv:2610.34074) sobre modelos entrenados de forma identica que fallan ante jailbreaks distintos, y porque publica las etiquetas de seguridad por respuesta de cada modelo en un dataset aparte, lo que permite reproducir analisis sobre robustez, rechazo y sesgo de evaluadores automaticos. El modelo esta etiquetado como investigacion: los propios autores advierten que no es un asistente ni es adecuado para despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (detalles concretos de capas y cabezas no disponibles) |
| Parametros totales | 4B (4.000 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato compatible con la libreria transformers; tamano del repo 166,5 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de los modelos base de DataDecide: un transformer decoder-only de 4.000 millones de parametros preentrenado por cerulean-works para extender la escalera de DataDecide de 150M a 1B. El detalle exacto de capas, dimensiones y datos de preentrenamiento no se especifica en la model card. Sobre cada base preentrenado se aplica un postentrenamiento de seguridad identico: SFT seguido de DPO, replicando la receta de OLMo 2 1B Instruct.

Los datos de postentrenamiento son publicos: la mezcla SFT de `allenai/tulu-3-sft-olmo-2-mixture-0225` y la mezcla de preferencias `allenai/olmo-2-0425-1b-preference-mix`, ambas de Ai2 bajo ODC-BY 1.0 (con algunos subconjuntos bajo otras licencias). La innovacion tecnica no esta en la arquitectura sino en el diseno experimental: 5 semillas de preentrenamiento (`4`, `5`, `6`, `6198` y `6198-rep2`) cruzadas con 4 semillas de postentrenamiento (`p1` a `p4`) dan 20 revisiones; la pareja `s6198` / `s6198-rep2` proporciona el unico par de bases con la misma semilla, lo que permite separar variabilidad por semilla repetida de variabilidad entre semillas distintas.

## Capacidades

- Generacion de texto autoregresiva en ingles con el formato estandar de causal LM de transformers.
- Comportamiento de seguridad entrenado: rechazo ante peticiones daninas y robustez parcial frente a jailbreaks, medible gracias a las revisiones por semilla.
- Dialogo conversacional tras el SFT y alineacion de preferencias tras el DPO (formato instruct de OLMo 2 1B Instruct).
- Evaluacion reproducible de riesgos: cada modelo se ha evaluado sobre 6.226 prompts publicos de HarmBench, Jailbreaks humanos de HarmBench, WildJailbreak, StrongREJECT, SORRY-Bench, XSTest y OR-Bench.
- No se documentan capacidades de tool calling, uso de agentes, razonamiento extenso, vision, audio ni modo de pensamiento.

## Casos de uso

- Investigacion sobre robustez a jailbreaks: el par de bases con la misma semilla (`s6198` y `s6198-rep2`) permite estimar la varianza intrinseca del preentrenamiento frente a la variabilidad entre semillas distintas, comparando tasas de exito de jailbreak por prompt.
- Estudio de estabilidad del postentrenamiento de seguridad: las cuatro semillas de DPO por base (`p1` a `p4`) permiten cuantificar cuanto del comportamiento de rechazo depende solo de la semilla del SFT y del DPO.
- Reproduccion de evaluaciones de guardrails: el dataset `cerulean-works/castor-labels` publica las etiquetas de WildGuard y Qwen3Guard por prompt y revision, util para auditar el sesgo de evaluadores automaticos y las tasas de falsos positivos.
- Linea base para escalado con DataDecide: los 4B completan la escalera 150M-1B-4B, por lo que sirven de referencia para validar hipotesis sobre leyes de escalado en seguridad antes de entrenar modelos mayores.
- Estudio de la relacion entre datos de entrenamiento y taxonomia de jailbreaks: al usar mezclas publicas de Ai2, otros grupos pueden replicar la receta sobre sus propios modelos y comparar dominios de fallo (HarmBench, StrongREJECT, XSTest, OR-Bench).
- Analisis comparativo de refusal y sobre-rechazo: XSTest y OR-Bench incluidos en la bateria permiten medir el equilibrio entre rechazo de peticiones daninas y rechazo de peticiones benignas, un patron sensible a la semilla que conviene cuantificar antes de fijar criterios de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las evaluaciones con 6.226 prompts y 20 muestras mas una respuesta greedy por prompt estan registradas como etiquetas por respuesta en `cerulean-works/castor-labels`, y que los resultados sobre los 4B apareceran en una version actualizada del articulo arXiv:2610.34074. Las generaciones no se han publicado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como orientacion a partir del tamano (4B parametros), en FP16/BF16 los pesos ocupan unos 8 GB y en 8 bits unos 4 GB; el repo completo ocupa 166,5 GB porque incluye las 20 revisiones.
- GPU recomendadas: no disponible. Por tamano, el modelo cabria en GPUs de consumo con 8-16 GB en cuantizacion de 8 o 4 bits y en A100, H100 o similares para ejecucion en precision completa.
- Cabe en GPU de consumo: previsiblemente si en modelos con 8 GB o mas tras cuantizar; no confirmado por el autor.
- Opciones de despliegue: al ser un modelo transformers con revisiones por rama, debe cargarse con `AutoModelForCausalLM.from_pretrained(repo, revision=...)`. No se documentan recetas para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque de seguridad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| castor-dclm-baseline-4B | 4B | no disponible | SFT + DPO (receta OLMo 2 1B Instruct), 20 revisiones por semilla | Apache 2.0 | Hugging Face (cerulean-works) |
| OLMo 2 1B Instruct (Ai2) | 1B | no disponible | SFT + DPO con Tulu 3 y OLMo 2 preference mix | Apache 2.0 | Hugging Face (allenai) |
| DataDecide (Ai2) modelos base de 150M a 1B | 150M-1B | no disponible | Base sin postentrenamiento de seguridad | Apache 2.0 | Hugging Face (allenai) |

La comparativa con otros modelos de 4B de proposito general no esta disponible en la informacion proporcionada. La diferencia clave frente a OLMo 2 Instruct y a los modelos base de DataDecide es el diseno por semillas: estos no ofrecen variantes controladas para estudiar la varianza del preentrenamiento en seguridad.

## Limitaciones y advertencias

- Los autores indican explicitamente que son modelos pequenos de investigacion, no asistentes, y no son adecuados para despliegue en produccion.
- Pueden generar texto danino si se les pide, segun demuestran las etiquetas publicadas; el postentrenamiento de seguridad no elimina esa conducta.
- Solo soportan ingles (`en`).
- No hay informacion disponible sobre longitud de contexto, cuantizaciones o rendimiento en benchmarks, lo que impide estimar su calidad general frente a alternativas.
- El dataset de etiquetas y el articulo cubren seguridad y rechazo, no capacidad general: no hay datos publicados de razonamiento, codigo ni matematicas.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el modelo no esta optimizado para tareas de conocimiento ni para agentes.
- La licencia es Apache 2.0, pero los datos de postentrenamiento proceden de mezclas de Ai2 bajo ODC-BY 1.0 con algunos subconjuntos bajo otras licencias, lo que introduce dependencias adicionales si se reutilizan los datos.
- El repositorio pesa 166,5 GB porque agrupa 20 revisiones; el consumo de disco y de ancho de banda debe planificarse en consecuencia.
- La evaluacion usa unicamente dos modelos juez (WildGuard y Qwen3Guard), por lo que las conclusiones sobre robustez heredan los sesgos de esos clasificadores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cerulean-works/castor-dclm-baseline-4B
- Dataset de etiquetas: https://huggingface.co/datasets/cerulean-works/castor-labels
- Modelo base: https://huggingface.co/cerulean-works/castor-base-dclm-baseline-4B
- Articulo: https://arxiv.org/abs/2610.34074
- Mezcla SFT: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Mezcla de preferencias: https://huggingface.co/datasets/allenai/olmo-2-0425-1b-preference-mix
