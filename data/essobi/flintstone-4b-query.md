# essobi/FlintStone-4B-Query

## Resumen

FlintStone-4B-Query es un adaptador LoRA (r=32, 233 MB) sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario essobi dentro del proyecto FlintStone (`data2json/FlintStone`), un suite de generacion de datos sinteticos para pre-entrenamiento. Su tarea es la sintesis de consultas de usuario realistas y autonomo-independientes a partir de un pasaje semilla `<TEXT>` y una tupla de seis ejes de restriccion (`query_type`, `complexity`, `user_profile`, `query_result`, `target_language`, `query_style`).

La relevancia del adaptador radica en que no solo genera consultas respondibles (`positive`, ~80%), sino tambien consultas de rechazo deliberado (`negative`, ~10%), de correccion de premisa falsa (`absurd`, ~5%) y de distractor casi-acertado (`ambiguous`, ~5%), lo que permite construir corpus que ensenan a los modelos a reconocer informacion ausente o contradictoria. Esta disenado para convivir en VRAM con otros cuatro adaptadores LoRA hermanos (Instruct, Reasoning, Answer y Verdict) sobre un unico backbone congelado dentro de vLLM (`--enable-lora --max-loras 5 --max-lora-rank 64`), integrando sintesis de consultas, planificacion de blueprints, razonamiento con etiquetas think y filtrado de calidad en un solo proceso GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5 (Qwen3_5ForConditionalGeneration, con atencion Gated DeltaNet/linear_attn) |
| Parametros totales | Adaptador: r=32, 233 MB; base Qwen/Qwen3.5-4B, ~4B parametros |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 15: en, es, fr, it, de, pl, nl, la, pt, uk, ar, ru, hi, ja, el |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA via PEFT) |

## Arquitectura y entrenamiento

FlintStone-4B-Query es un adaptador LoRA de rango 32 (233 MB) sobre Qwen/Qwen3.5-4B. Los pesos LoRA apuntan a las capas `model.language_model.layers.*` del backbone, concretamente a las proyecciones `self_attn`, `linear_attn` (Gated DeltaNet) y `mlp`. El backbone utiliza la arquitectura `Qwen3_5ForConditionalGeneration`, que combina atencion estandar con atencion lineal del tipo Gated DeltaNet.

El entrenamiento se realizo mediante SFT equilibrado por tarea, seguido de RPO-DPO con grafo dividido (`synth-lora-query-4b-dpo`), con un control estricto contra fugas referenciales al texto fuente (como "according to the article" o "in the text") y una verificacion de cuatro primitivos de grounding: `has_explicit_answer`, `has_false_premise`, `has_near_miss_distractor` y la tipologia de respuestas negativas. En el holdout de 120 ranuras y 4 clases, el adaptador eleva el rendimiento estricto de generacion de consultas del 44,17% del modelo base a un 55,83%, con un aumento de 5,0x en la clase `ambiguous` (de 3,3% a 16,7%) y mejoras en `negative` (de 36,7% a 60,0%) y `absurd` (de 56,7% a 70,0%).

## Capacidades

- Generacion de consultas de usuario realistas y autonomo-independientes a partir de un pasaje semilla y una tupla de restricciones de 6 ejes.
- Sintesis de cuatro clases de consulta: `positive` (respondible), `negative` (rechazo por dato ausente), `absurd` (correccion de premisa falsa) y `ambiguous` (distractor casi-acertado).
- Soporte multilingue en 15 idiomas: ingles, espanol, frances, italiano, aleman, polaco, neerlandes, latin, portugues, ucraniano, arabe, ruso, hindi, japones y griego.
- Control de calidad y grounding en la generacion: el adaptador evita fugas referenciales al texto fuente y mantiene las restricciones de premisa falsa y distractor.
- Convivencia en vLLM con los otros cuatro adaptadores LoRA de la suite FlintStone dentro de un mismo proceso GPU.
- No se especifican capacidades de tool calling ni de agentes en la documentacion disponible para este adaptador.

## Casos de uso

- Generacion de corpus de pre-entrenamiento sintetico: el adaptador produce pares (pasaje, consulta) etiquetados por tipo de respuesta, permitiendo construir datasets que ensenan a los modelos a discriminar entre respuestas correctas y no respondibles.
- Entrenamiento de modelos para deteccion de consultas sin respuesta: las consultas `negative` y `absurd` generadas permiten entrenar sistemas que deben rechazar o corregir premisas falsas en lugar de inventar respuestas.
- Creacion de distracciones casi-acertadas para evaluacion de recuperacion: las consultas `ambiguous` proporcionan casos dificiles para evaluar sistemas RAG que deben identificar cuando un pasaje no responde exactamente a la pregunta.
- Generacion de datos multilingues con control de estilo y perfil de usuario: los ejes `target_language`, `user_profile` y `query_style` permiten sintetizar corpora en 15 idiomas adaptados a distintos registros y niveles tecnicos.
- Aumento de datos para tareas de analisis de documentos: a partir de cualquier texto tecnico, el adaptador genera preguntas plausibles que pueden usarse para evaluar modelos de comprension lectora.
- Integracion en pipelines de datos sinteticos con vLLM: el CLI de FlintStone permite sintetizar lotes completos con los cinco adaptadores, publicando fragmentos Parquet verificados directamente en Hugging Face Hub.
- Produccion de benchmarks de grounding: las consultas generadas y sus etiquetas de clase facilitan la creacion de conjuntos de evaluacion para medir calibracion y abstenccion en modelos generativos.

## Benchmarks y rendimiento

| Metrica | Base Qwen3.5-4B | FlintStone-4B-Query | Mejora |
|---|---|---|---|
| Rendimiento estricto 4 clases (holdout 120 ranuras) | 44,17% | 55,83% | +11,66 puntos |
| Clase `ambiguous` (distractor cercano) | 3,3% | 16,7% | 5,0x |
| Clase `negative` (dato ausente) | 36,7% | 60,0% | +23,3 puntos |
| Clase `absurd` (premisa contradicha) | 56,7% | 70,0% | +13,3 puntos |
| Clase `positive` (respuesta soportada) | 76,7% | 76,7% | igual |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 233 MB. El modelo base Qwen3.5-4B requiere aproximadamente 8 GB en precision bf16; con cuantizacion de 4 bits se puede reducir a unos 2,5-3 GB, aunque no se especifican tipos de cuantizacion soportados.
- GPU recomendadas: el modelo cabe en GPUs de consumo con 8-12 GB de VRAM (RTX 3080, RTX 4070 Ti, RTX 4090); para servir los cinco adaptadores en vLLM se recomienda una GPU con 16 GB o mas (por ejemplo A10, L4, RTX 4090) para mantener el proceso y los adaptadores en memoria.
- Opciones de despliegue: vLLM con `--enable-lora --max-loras 5 --max-lora-rank 64` para la suite completa; carga directa con `transformers` + `peft` usando `Qwen3_5ForConditionalGeneration`; el CLI `flintstone serve --port 8000` facilita el servicio.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FlintStone-4B-Query | ~4B (LoRA r=32 sobre Qwen3.5-4B) | no disponible | Generacion de consultas sinteticas en 15 idiomas | Apache-2.0 | Hugging Face (essobi/FlintStone-4B-Query) |
| FlintStone-4B-Instruct | ~4B (LoRA r=64) | no disponible | Planificacion de blueprints RLVR (participa del mismo backbone) | Apache-2.0 | Hugging Face |
| FlintStone-4B-Reasoning | ~4B (LoRA r=64) | no disponible | Razonamiento estenografico y resolvedor QAG | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | Modelo multimodal/LLM base con Gated DeltaNet | no disponible en la ficha | Hugging Face |

No se dispone de datos comparativos fuera de la propia suite FlintStone; no hay informacion sobre alternativas externas en la documentacion disponible.

## Limitaciones y advertencias

- Se trata de un adaptador LoRA, no de un modelo autonomo: requiere cargar el modelo base Qwen/Qwen3.5-4B junto con el adaptador via PEFT o vLLM.
- El rendimiento en generacion de consultas es del 55,83% de rendimiento estricto en holdout; aun con la mejora de 5x en `ambiguous`, la tasa de acierto total sigue siendo moderada y no es adecuada para aplicaciones donde se exija pureza casi total de etiquetas.
- El adaptador esta entrenado especificamente para la tarea de generacion de consultas con tuplas de restricciones; no es un modelo generalista y su uso fuera de ese contrato (entrada de pasaje + tupla de 6 ejes) degradara el rendimiento.
- Riesgo de alucinacion y sesgos: no se documentan analisis de sesgo ni tasas de alucinacion especificas para este adaptador; los datos sinteticos heredan los sesgos del backbone y de la guia de sintesis.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones de la licencia del modelo base Qwen3.5-4B, que no aparece en la informacion disponible.
- El numero de descargas y likes en Hugging Face es 0 en la fecha de creacion, y el adaptador es muy reciente; no hay validacion independiente de terceros.
- La precisa recomputacion del contrato de entrada (continuing the prefilled JSON `"query": "`) es necesaria para la generacion; no seguir el formato de prefill indicado puede producir salidas mal formadas.
- En el modelo base los pesos LoRA apuntan a `model.language_model.layers.*` con atencion `linear_attn` (Gated DeltaNet), lo que exige una version de transformers/peft compatible con Qwen3_5ForConditionalGeneration.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/essobi/FlintStone-4B-Query
- Coleccion Hugging Face (5 LoRAs + corpus de muestra): https://huggingface.co/collections/essobi/flintstone-5-lora-synthetic-pre-training-data-forge-6b30812b3195a1105bd601c2
- Repositorio GitHub (CLI, Apache-2.0): https://github.com/data2json/FlintStone
- Post de lanzamiento (logprobs.top): https://logprobs.top/2026/12/introducing-flintstone-4b-synthetic-pretraining-forge/
- Corpus de muestra en Hugging Face (CC-BY-4.0): https://huggingface.co/datasets/essobi/FlintStone-Sample-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
