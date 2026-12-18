# Bexx1107/GaMS-2B-LLM2Vec-SI-NLI

## Resumen

GaMS-2B-LLM2Vec-SI-NLI es un adaptador LoRA sobre el modelo esloveno `cjvt/GaMS-2B` (familia Gemma 2, 2.600 millones de parametros) convertido a atencion bidireccional mediante la metodologia LLM2Vec y ajustado para inferencia de lenguaje natural (NLI) en esloveno. Lo desarrolla el usuario Bexx1107 y resuelve una tarea concreta: clasificar pares premisa-hipotesis en esloveno en las clases entailment, neutral y contradiction.

Su relevancia radica en el resultado declarado por el autor en la prueba oculta de SloBench SI-NLI (998 pares), donde alcanza 0,8697 de accuracy, por encima de modelos mucho mayores como GPT-4, GPT-4o o xlm-roberta-large. El modelo combina adaptacion bidireccional con MNTP, destilacion de conocimiento desde un profesor de 12B y tecnicas de regularizacion como R-Drop y multi-sample dropout, todo con un coste de inferencia de un modelo de 2B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder Gemma 2 adaptado a atencion bidireccional (LLM2Vec), con adaptador LoRA y cabeza lineal de 3 clases |
| Parametros totales | Aproximadamente 2.600 millones (modelo base GaMS-2B); adaptador LoRA r=16, lora_alpha=32 sobre proyecciones de atencion y MLP; cabeza clasificadora de 6.900 parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QLoRA durante el entrenamiento (bitsandbytes); el adaptador se distribuye en safetensors. El modelo base puede cuantizarse con las opciones habituales de Gemma 2 |
| Idiomas soportados | Esloveno (sl) |
| Licencia | Gemma |
| Formato de pesos | safetensors (adaptador PEFT) y `head_state.pt` para la cabeza y los pesos de pooling |

## Arquitectura y entrenamiento

El modelo parte de `cjvt/GaMS-2B` (`Gemma2ForCausalLM`) y activa atencion bidireccional nativa (`use_bidirectional_attention=True`, `is_causal=False`), verificada mediante pruebas de perturbacion del token 0. El entrenamiento se divide en dos fases. La primera es MNTP (Masked Next-Token Prediction) con QLoRA (r=16, lora_alpha=32, todas las proyecciones de atencion y MLP) durante 500 pasos sobre 10.000 parrafos de Wikipedia en esloveno (`wikimedia/wikipedia`, `20231101.sl`), usando el token `<mask>` (id=4) y proyeccion atada de `embed_tokens`. El adaptador de esta fase se incluye en `mntp_adapter/` para reutilizarlo en otras tareas en esloveno.

La segunda fase aplica destilacion de conocimiento desde un profesor `cjvt/GaMS3-12B-Instruct` afinado sobre `SI-NLI train.tsv` (0,8976 en dev). El profesor genero logits suaves de 3 clases sobre los 4.392 pares de entrenamiento y 10.032 pares adicionales equilibrados por clase, sin solapamiento con dev ni test. La destilacion usa divergencia KL de Hinton (T=2.0) mas entropia cruzada sobre etiquetas suaves de anotadores, seguida de un pulido con R-Drop (alpha=0.5). Como innovacion destacable, el pooling combina las ultimas 4 capas residuales con normalizacion `F.layer_norm` por capa antes de la fusion ponderada por softmax y una `pool_norm` final, lo que corrige los valores atipicos de magnitud residual propios de la arquitectura pre-norm de Gemma 2. Se anade multi-sample dropout 5x (0,10 a 0,30).

## Capacidades

- Clasificacion de inferencia de lenguaje natural en esloveno en tres clases: entailment, neutral y contradiction.
- Codificacion bidireccional de pares de frases, adecuada para tareas de similitud y clasificacion de pares.
- Adaptador MNTP reutilizable (`mntp_adapter/`) para otras tareas de NLP en esloveno.
- Entrenamiento con etiquetas suaves y destilacion, lo que permite integrarlo en pipelines con supervision debil.
- No es un modelo generativo en su uso previsto: la cabeza clasificadora sustituye la generacion de texto.
- No dispone de soporte documentado de tool calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada al esloveno segun la model card.

## Casos de uso

- Verificacion de hechos en esloveno: dado un par premisa-hipotesis, el modelo devuelve entailment, neutral o contradiction con F1 de 0,8588, 0,8399 y 0,9128 respectivamente, util para filtrar afirmaciones contra fuentes documentales.
- Moderacion y deteccion de contradicciones en contenidos editoriales: comparar frases de un articulo o de una base de conocimiento para detectar inconsistencias antes de publicar.
- Evaluacion automatica de respuestas: comprobar si la respuesta de un estudiante o de un sistema implica la respuesta de referencia, aprovechando la precision de 0,8697 en el conjunto de SloBench.
- Construccion de datasets de NLI en esloveno: usar el modelo como anotador debil para generar etiquetas suaves en corpus nuevos, reduciendo el coste de anotacion humana.
- Recuperacion semantica y reranking: emplear los embeddings bidireccionales del adaptador MNTP para ordenar documentos candidatos en buscadores en esloveno.
- Clasificacion de pares en pipelines de compliance: detectar si una declaracion de un usuario contradice una politica interna documentada, con inferencia sobre un modelo de 2B desplegable en una sola GPU.
- Investigacion en NLP de bajo recurso: servir como referencia reproducible de adaptacion LLM2Vec con destilacion para idiomas con menos recursos que el ingles.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en el conjunto de test oculto de SloBench SI-NLI (998 pares):

| Modelo | Accuracy | F1 entailment | F1 neutral | F1 contradiction |
|---|---:|---:|---:|---:|
| GaMS-2B-LLM2Vec v1 (100 pasos MNTP, mean pool) | 0,8347 | 0,8348 | 0,7863 | 0,8821 |
| GaMS-2B-LLM2Vec v2 (500 MNTP, W4+R-Drop) | 0,8437 | 0,8407 | 0,7964 | 0,8955 |
| **GaMS-2B-LLM2Vec v3 (destilado 12B, este repo)** | **0,8697** | **0,8588** | **0,8399** | **0,9128** |
| gpt-3.5-turbo-0613 (anterior n.º 1) | 0,8567 | 0,8501 | 0,8209 | 0,9014 |
| GPT-4o 3-shot | 0,8166 | no disponible | no disponible | no disponible |
| GPT-4 | 0,8066 | no disponible | no disponible | no disponible |
| xlm-roberta-large | 0,8036 | no disponible | no disponible | no disponible |
| SlovenianGPT | 0,7876 | no disponible | no disponible | no disponible |
| Cvetka-27B | 0,7756 | no disponible | no disponible | no disponible |
| SloBERTa | 0,7375 | no disponible | no disponible | no disponible |

Ablacion controlada en `SI-NLI dev.tsv` (547 pares):

| Variante | Atencion + MNTP | Pooling / receta | Etiquetas / profesor | Accuracy | F1 E / N / C |
|---|---|---|---|---:|---|
| `causal_gams2b_hard` | Causal (sin MNTP) | `last` | 1-hot duras | 0,4260 | 0,4474 / 0,1875 / 0,5170 |
| `bidir_gams2b_llm2vec_soft` (v1) | Bidir + MNTP (100 pasos) | `mean` | Votos suaves | 0,8446 | 0,8278 / 0,8300 / 0,8771 |
| `bidir_gams2b_v2_w4_msd_rdrop0.5` (v2) | Bidir + MNTP (500 pasos) | Weighted Last-4 + 5x MSD | Votos suaves + R-Drop | 0,8556 | 0,8482 / 0,8282 / 0,8908 |
| **v3 (destilado 12B, este repo)** | **Bidir + MNTP (500 pasos)** | **Per-layer LN Last-4 + `pool_norm` + 5x MSD** | **KD de `GaMS3-12B-Instruct` (0,8976 dev) + suaves + R-Drop** | **0,8665** | **0,8564 / 0,8361 / 0,9091** |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5 a 6 GB en bfloat16 para el modelo base de 2B mas el adaptador; unos 2 a 3 GB en cuantizacion de 4 bits.
- GPU recomendadas: cualquier GPU con 8 GB o mas (RTX 3070, RTX 4060 Ti, RTX 4090) para bfloat16; A100 o H100 solo si se procesan lotes grandes.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bfloat16 y con 4 a 6 GB en cuantizacion de 4 bits.
- Opciones de despliegue: Transformers con PEFT y bitsandbytes (segun el script `inference.py` del repositorio); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que el modelo es un adaptador de clasificacion con cabeza lineal personalizada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SI-NLI | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GaMS-2B-LLM2Vec-SI-NLI (este) | ~2,6B | No disponible | 0,8697 | Gemma | Hugging Face, adaptador PEFT |
| gpt-3.5-turbo-0613 | No disponible | No disponible | 0,8567 | Propietaria | API |
| GPT-4o (3-shot) | No disponible | No disponible | 0,8166 | Propietaria | API |
| xlm-roberta-large | ~560M | 512 tokens (estandar) | 0,8036 | MIT | Hugging Face |
| SloBERTa | ~110M | 512 tokens (estandar) | 0,7375 | No disponible | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al entrenarse sobre Wikipedia en esloveno y datos de NLI, puede heredar los sesgos de esas fuentes.
- Riesgo de alucinacion: el uso previsto es clasificacion, no generacion; aun asi, las etiquetas pueden ser incorrectas en pares ambiguos o fuera de dominio.
- Limitaciones de contexto o idioma: solo esloveno; la longitud maxima de contexto no esta documentada.
- Restricciones de licencia: licencia Gemma, con las condiciones de uso asociadas que deben revisarse antes de un despliegue comercial.
- Caveat de produccion: los resultados de benchmark son declarados por el autor y no estan verificados; el modelo requiere el modelo base `cjvt/GaMS-2B` ademas del adaptador y el archivo `head_state.pt` para funcionar.
- El repositorio pesa 0,3 GB y contiene el adaptador, la cabeza y scripts, no los pesos completos del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bexx1107/GaMS-2B-LLM2Vec-SI-NLI
- Modelo base: https://huggingface.co/cjvt/GaMS-2B
- Profesor de destilacion: https://huggingface.co/cjvt/GaMS3-12B-Instruct
- Leaderboard SloBench SI-NLI: https://slobench.cjvt.si/leaderboard/view/9
- Paper de LLM2Vec: https://arxiv.org/abs/2404.05961
- Dataset de Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
