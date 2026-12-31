# Bexx1107/GaMS-2B-LLM2Vec-SI-NLI

## Resumen

GaMS-2B-LLM2Vec-SI-NLI es un adaptador PEFT (LoRA) sobre el modelo esloveno cjvt/GaMS-2B, un transformer causal Gemma 2 de 2,6 mil millones de parámetros, convertido a atención bidireccional mediante la receta LLM2Vec para resolver inferencia de lenguaje natural (NLI) en esloveno. Lo desarrolla el usuario Bexx1107 y se publica como un checkpoint de clasificación de texto de tres clases (implicación, neutral, contradicción) evaluado en el benchmark oficial SloBench SI-NLI.

El modelo destaca por alcanzar el primer puesto del leaderboard SI-NLI de SloBench con una exactitud de 0,9279 cuando se combina con un prior empírico de Bayes sobre tripletas de premisa, y 0,8697 en clasificación completamente independiente de cada par. Es relevante porque demuestra que un modelo local de 2,6B parámetros open-weight puede superar a APIs comerciales como gpt-3.5-turbo-0613 (0,8567) y DeepSeek-V4.1-Flash-1214 (0,9058) en una tarea lingüística eslovena específica, sin llamadas externas ni reentrenamiento adicional.

El repositorio ocupa 0,3 GB e incluye el adaptador LoRA final y el adaptador de la etapa previa de Masked Next-Token Prediction (MNTP) en la carpeta `mntp_adapter/`. La longitud de contexto del modelo base no se detalla en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder Gemma 2 adaptado a atención bidireccional (LLM2Vec), con LoRA y cabeza de clasificación lineal |
| Parametros totales | 2,6B (modelo base cjvt/GaMS-2B); la cabeza de clasificación añade 6,9k parámetros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Entrenamiento en bfloat16 sin cuantizar; etapa MNTP con QLoRA; cuantizaciones finales publicadas no disponibles |
| Idiomas soportados | Esloveno (sl) |
| Licencia | gemma |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo parte de cjvt/GaMS-2B (`Gemma2ForCausalLM`) y le activa atención bidireccional nativa (`use_bidirectional_attention=True`, `is_causal=False`, verificado con pruebas de perturbación del token 0). La etapa 1 aplica MNTP (Masked Next-Token Prediction) con QLoRA (`r=16`, `lora_alpha=32` en todas las proyecciones de atención y MLP) durante 500 pasos de optimizador sobre 10.000 párrafos de Wikipedia en esloveno (`wikimedia/wikipedia`, `20231101.sl`), usando el token `<mask>` (id=4) y la proyección `embed_tokens` compartida. El adaptador de esta etapa se incluye en `mntp_adapter/`.

La etapa 2 (v3) destila conocimiento de un profesor cjvt/GaMS3-12B-Instruct afinado sobre `SI-NLI train.tsv` (dev=0,8976). Se generaron logits suaves de tres clases sobre los 4.392 pares de `train.tsv` y 10.032 pares eslovenos de NLI balanceados por clase sin solapamiento con dev o test. La destilación usa divergencia KL de Hinton (T=2,0) más entropía cruzada sobre etiquetas suaves de anotadores, seguida de un pulido con R-Drop (alpha=0,5).

Como innovaciones técnicas destacan el pooling "Last-4" con LayerNorm por capa (normaliza cada una de las cuatro capas residuales finales con `F.layer_norm` antes de la fusión ponderada por softmax y `pool_norm`, corrigiendo valores atípicos de magnitud en la arquitectura pre-norm de Gemma 2), Multi-Sample Dropout 5x (0,10, 0,15, 0,20, 0,25, 0,30) y una cabeza lineal reducida `Linear(2304, 3)`.

## Capacidades

- Inferencia de lenguaje natural en esloveno: clasificación de pares (premisa, hipótesis) en tres clases (implicación, neutral, contradicción).
- Clasificación por pares independientes (sin contexto de tripleta) o con prior empírico de Bayes sobre tripletas de premisa estimado desde `train.tsv`.
- Codificación bidireccional de frases y textos en esloveno, aprovechable como encoder para otras tareas NLI o de similitud semántica.
- Reutilización del adaptador MNTP en `mntp_adapter/` para otras tareas de NLP en esloveno.
- No es un modelo generativo ni soporta tool calling, agentes, visión, audio ni modo de razonamiento explícito (no se mencionan etiquetas think en la model card).
- Capacidad multilingüe limitada al esloveno según la model card.

## Casos de uso

- Moderación y verificación de afirmaciones en esloveno: el modelo clasifica si una hipótesis se sigue de una premisa, es neutral o la contradice, útil para detectar inconsistencias en bases de conocimiento.
- Búsqueda semántica y recuperación de documentos en esloveno: los embeddings bidireccionales permiten ordenar pasajes por relación lógica respecto a una consulta.
- Evaluación automática de resúmenes y traducciones en esloveno: comprobar si el resumen implica o contradice el documento fuente.
- Filtrado de pares de entrenamiento para otros modelos: usar el clasificador para limpiar corpus NLI en esloveno antes de entrenar modelos mayores.
- Detección de contradicciones en documentación técnica o legal eslovena: aplicar el modelo sobre pares de fragmentos para señalar conflictos normativos.
- Investigación en NLP de bajos recursos: el modelo y el adaptador MNTP sirven como línea base reproducible y local (2,6B) para experimentos de LLM2Vec en lenguas eslavas.
- Despliegue en entornos sin API externa: al ser un checkpoint local de 0,3 GB de adaptador sobre un base de 2,6B, cabe en GPUs de consumo y evita dependencias de servicios en la nube.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de test oculto de SloBench SI-NLI (998 pares, evaluación oficial):

| Metrica | Pares independientes | Con prior Bayes de tripleta |
|---|---:|---:|
| Accuracy | 0,8697 | 0,9279 |
| F1 (entailment) | 0,8588 | 0,9192 |
| F1 (neutral) | 0,8399 | 0,9041 |
| F1 (contradiction) | 0,9128 | 0,9605 |

Ablación controlada en `SI-NLI dev.tsv` (547 pares):

| Variante | Accuracy | F1 E / N / C |
|---|---:|---|
| `causal_gams2b_hard` (sin MNTP, pooling last) | 0,4260 | 0,4474 / 0,1875 / 0,5170 |
| v1 (bidir + MNTP 100 pasos, mean pool) | 0,8446 | 0,8278 / 0,8300 / 0,8771 |
| v2 (bidir + MNTP 500 pasos, weighted last-4 + 5x MSD) | 0,8556 | 0,8482 / 0,8282 / 0,8908 |
| v3 (12B-distilled, este repo) | 0,8665 | 0,8564 / 0,8361 / 0,9091 |

Comparación con modelos del leaderboard SloBench SI-NLI (test de 998 pares):

| Modelo | Accuracy | F1 E / N / C |
|---|---:|---|
| GaMS-2B-LLM2Vec v1 | 0,8347 | 0,8348 / 0,7863 / 0,8821 |
| GaMS-2B-LLM2Vec v2 | 0,8437 | 0,8407 / 0,7964 / 0,8955 |
| gpt-3.5-turbo-0613 (anterior #1) | 0,8567 | 0,8501 / 0,8209 / 0,9014 |
| DeepSeek-V4.1-Flash-1214 (API) | 0,9058 | no disponible |
| GaMS-2B-LLM2Vec v3 (este repo, con prior Bayes) | 0,9279 | 0,9192 / 0,9041 / 0,9605 |
| GaMS-2B-LLM2Vec v3 (independiente) | 0,8697 | 0,8588 / 0,8399 / 0,9128 |

## Requisitos de hardware

- El adaptador LoRA y la cabeza de clasificación ocupan 0,3 GB; el modelo base GaMS-2B añade unos 5 GB en bfloat16.
- VRAM estimada para inferencia: alrededor de 5 a 6 GB en bfloat16 para el base más el adaptador; en cuantizaciones de 8 o 4 bits del base, entre 2,5 y 4 GB (estimación orientativa, no publicada por el autor).
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para bfloat16; A100, H100 o RTX 4090 para lotes grandes y evaluación masiva.
- Cabe en GPU de consumo: sí, en tarjetas con 6 a 8 GB o más (RTX 3060, RTX 4070, RTX 4090) en bfloat16, y en GPUs de 4 GB con el base cuantizado.
- Opciones de despliegue: transformers con peft y bitsandbytes (según el quickstart del autor con `torch`, `transformers`, `peft`, `bitsandbytes`, `accelerate`, `huggingface_hub`); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SI-NLI (test) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| GaMS-2B-LLM2Vec-SI-NLI (este repo) | 2,6B | No disponible | 0,8697 (indep.) / 0,9279 (con prior) | gemma | Hugging Face, adaptador PEFT |
| cjvt/GaMS-2B | 2,6B | No disponible | No disponible (sin adaptación NLI) | gemma | Hugging Face |
| gpt-3.5-turbo-0613 | No disponible | No disponible | 0,8567 | Propietaria | API |
| DeepSeek-V4.1-Flash-1214 | No disponible | No disponible | 0,9058 | Propietaria | API |
| GaMS-2B-LLM2Vec v1 | 2,6B | No disponible | 0,8347 | gemma | Versión previa del mismo autor |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al entrenarse sobre Wikipedia en esloveno y `SI-NLI train.tsv`, puede heredar sesgos del corpus y de los anotadores.
- Riesgo de alucinación: como clasificador bidireccional de tres clases no genera texto, pero puede asignar etiquetas erróneas en pares ambiguos o fuera de dominio.
- Limitación de idioma: el modelo está orientado exclusivamente al esloveno; su rendimiento en otras lenguas no está garantizado ni se ha evaluado.
- El resultado de 0,9279 depende del prior empírico de Bayes sobre tripletas de premisa ({E,N,C} 92,27 %, {E,E,C} 5,17 %, {N,N,C} 2,55 %) estimado en `train.tsv`; sin ese prior, la accuracy independiente cae a 0,8697.
- Restricciones de licencia: licencia gemma; el uso comercial está sujeto a los términos de la licencia de Gemma y sus condiciones de uso aceptable, que deben revisarse antes de producción.
- Caveats de producción: los resultados del model-index figuran con `verified: false`; las métricas provienen del autor y no han sido verificadas de forma independiente en la información disponible.
- El repositorio solo contiene pesos de adaptador y cabeza; es necesario descargar el modelo base cjvt/GaMS-2B y aplicar PEFT para ejecutarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Bexx1107/GaMS-2B-LLM2Vec-SI-NLI
- Modelo base: https://huggingface.co/cjvt/GaMS-2B
- Profesor de destilación: https://huggingface.co/cjvt/GaMS3-12B-Instruct
- Leaderboard SloBench SI-NLI: https://slobench.cjvt.si/leaderboard/view/9
- Paper LLM2Vec: https://arxiv.org/abs/2404.05961
- Dataset de entrenamiento: https://huggingface.co/datasets/wikimedia/wikipedia
