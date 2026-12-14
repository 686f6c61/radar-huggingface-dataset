# Bexx1107/GaMS-2B-LLM2Vec-SI-NLI

## Resumen

GaMS-2B-LLM2Vec-SI-NLI es un adaptador LoRA sobre el modelo base esloveno cjvt/GaMS-2B (arquitectura Gemma 2, 2B parametros) adaptado mediante la tecnica LLM2Vec para convertir un modelo causal en un encoder bidireccional, y afinado especificamente para inferencia de lenguaje natural en esloveno (SI-NLI). El modelo resuelve la tarea de clasificacion de pares premisa-hipotesis en tres clases (implicacion, neutral, contradiccion) y lo hace con un rendimiento que supera a GPT-4o y a modelos especializados como SloBERTa o xlm-roberta-large en el benchmark oficial SloBench.

Su relevancia radica en que demuestra que un modelo de 2B parametros, entrenado con QLoRA en una unica GPU de consumo (RTX 2080 Ti de 11 GB), puede liderar un benchmark linguistico de un idioma de bajos recursos como el esloveno, superando a modelos mucho mayores. La receta combina atencion bidireccional nativa, Masked Next-Token Prediction (MNTP), pooling ponderado sobre las ultimas 4 capas, Multi-Sample Dropout, regularizacion R-Drop y etiquetas suaves para modelar la variacion entre anotadores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 2 (Gemma2ForCausalLM) adaptada a bidireccional via LLM2Vec; adaptador LoRA (PEFT) |
| Parametros totales | 2B (modelo base cjvt/GaMS-2B); adaptador LoRA con r=16, lora_alpha=32 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QLoRA 4-bit NF4 para entrenamiento; el adaptador se distribuye en safetensors (pesos LoRA) |
| Idiomas soportados | Esloveno (sl) |
| Licencia | MIT para el adaptador y el codigo; el modelo base GaMS-2B esta sujeto a Gemma Terms of Use |
| Formato de pesos | safetensors (adaptador LoRA) + head_state.pt (cabeza lineal y pesos de capa) |

## Arquitectura y entrenamiento

El modelo parte de cjvt/GaMS-2B, un Gemma 2 de 2B parametros, al que se le habilita atencion bidireccional nativa (use_bidirectional_attention=True, is_causal=False, verificado mediante pruebas de perturbacion del token 0). El entrenamiento se divide en dos fases. En la fase 1 (MNTP) se entrena un QLoRA (r=16, lora_alpha=32, sobre todas las proyecciones de atencion y MLP) durante 500 pasos de optimizador sobre 10.000 parrafos de Wikipedia en esloveno (wikimedia/wikipedia, version 20231101.sl), usando Masked Next-Token Prediction desplazado con el token `<mask>` (id=4) y proyeccion con embed_tokens atado. El adaptador de esta fase se incluye en `mntp_adapter/` para reutilizacion.

En la fase 2 (ajuste fino SI-NLI) se aplica pooling ponderado por softmax aprendible sobre las representaciones medias de las ultimas 4 capas del transformer, Multi-Sample Dropout 5x con tasas 0.10, 0.15, 0.20, 0.25 y 0.30, regularizacion R-Drop con KL simetrica (alpha=0.5) y etiquetas suaves para el 20,9% de pares con desacuerdo entre anotadores (mezcla 0.5 de one-hot dorado y 0.5 de votos empiricos). El checkpoint final se entreno con la receta v2 ganadora sobre train + dev (4.939 pares etiquetados) durante 3 epocas. Todo el entrenamiento se realizo en una unica NVIDIA RTX 2080 Ti (11 GB) con un pico de VRAM inferior a 5,1 GB en QLoRA 4-bit NF4.

## Capacidades

- Clasificacion de inferencia de lenguaje natural (NLI) en esloveno en tres clases: implicacion, neutral y contradiccion.
- Representaciones bidireccionales de frases y pares de texto mediante LLM2Vec.
- Extraccion de embeddings contextuales ponderados por capa (ultimas 4 capas con pesos softmax aprendibles).
- Clasificacion de pares premisa-hipotesis con cabeza lineal de 3 clases.
- Reutilizacion del adaptador MNTP (fase 1) para otras tareas de NLP en esloveno.
- No soporta generacion de texto libre, tool calling, agentes ni vision: es un modelo discriminativo de clasificacion.
- Capacidad multilingue limitada al esloveno.

## Casos de uso

- Evaluacion de coherencia textual en esloveno: el modelo determina si una hipotesis se sigue logicamente de una premisa, util para validar resumenes o parafrasis generadas automaticamente en pipelines de control de calidad editorial.
- Deteccion de contradicciones en bases de conocimiento: comparar afirmaciones extraidas de documentos frente a hechos de referencia para marcar inconsistencias antes de publicar.
- Filtrado de pares de entrenamiento para otros modelos: usar el clasificador para depurar datasets de NLI o QA en esloveno, descartando pares mal etiquetados o contradictorios.
- Sistemas de verificacion de hechos (fact-checking) en esloveno: dado un titular y una evidencia recuperada, clasificar si la evidencia implica, es neutral o contradice el titular.
- Busqueda semantica y reranking: aprovechar las representaciones bidireccionales LLM2Vec para generar embeddings de frases eslovenas y reordenar resultados de recuperacion documental.
- Clasificacion de relaciones entre oraciones en corpus linguisticos: anotar automaticamente pares de oraciones en estudios de linguistica computacional eslovena con un modelo de 2B parametros ejecutable en GPU de consumo.
- Moderacion de contenido basada en consistencia: comprobar si un mensaje de usuario contradice politicas o respuestas previas en un sistema de atencion al cliente en esloveno.

## Benchmarks y rendimiento

| Modelo | Accuracy | Entailment F1 | Neutral F1 | Contradiction F1 |
|---|---:|---:|---:|---:|
| GaMS-2B-LLM2Vec v1 (100 pasos MNTP, mean pool) | 0.8347 | 0.8348 | 0.7863 | 0.8821 |
| GaMS-2B-LLM2Vec v2 (este repo) | 0.8437 | 0.8407 | 0.7964 | 0.8955 |

Ablacion controlada sobre SI-NLI dev.tsv (547 pares):

| Variante | Atencion + MNTP | Pooling | Etiquetas | Accuracy | Macro-F1 |
|---|---|---|---:|---:|---:|
| causal_gams2b_hard | Causal (sin MNTP) | last | Hard 1-hot | 0.4260 | 0.3840 |
| bidir_gams2b_llm2vec_soft (v1) | Bidir + MNTP (100 pasos) | mean | Soft votes | 0.8446 | 0.8449 |
| bidir_gams2b_v2_w4_msd_rdrop0.5 (v2) | Bidir + MNTP (500 pasos) | Weighted Last-4 + 5x MSD | Soft votes + R-Drop | 0.8556 | 0.8557 |

Comparacion en el leaderboard oficial SloBench SI-NLI (998 pares de test ocultos): este modelo obtiene 0.8437 de accuracy, superando a GPT-4o (3-shot, 0.8166), GPT-4 (0.8066), xlm-roberta-large (0.8036), SlovenianGPT (0.7876), Cvetka-27B (0.7756) y SloBERTa (0.7375). Ranking #2 global y #1 entre modelos de pesos abiertos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 5,1 GB en QLoRA 4-bit NF4 (dato del entrenamiento); en fp16 el modelo base de 2B requiere aproximadamente 4-5 GB mas el adaptador.
- GPU recomendadas: NVIDIA RTX 2080 Ti (11 GB) fue suficiente para entrenar; para inferencia bastan GPUs de consumo con 6-8 GB como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: si, incluida RTX 2080 Ti, RTX 3060 y RTX 4060.
- Opciones de despliegue: transformers + peft + bitsandbytes; el repositorio incluye inference.py con funciones load_nli_model y predict_pairs. No se mencionan vLLM, llama.cpp, Ollama ni TGI (el modelo es discriminativo, no generativo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SI-NLI | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GaMS-2B-LLM2Vec-SI-NLI (este) | 2B | no disponible | 0.8437 | MIT (adaptador) / Gemma Terms (base) | Hugging Face |
| GPT-4o (3-shot) | no disponible | no disponible | 0.8166 | propietaria | API OpenAI |
| GPT-4 | no disponible | no disponible | 0.8066 | propietaria | API OpenAI |
| xlm-roberta-large | no disponible | no disponible | 0.8036 | MIT (segun modelo XLM-R) | Hugging Face |
| SloBERTa | no disponible | no disponible | 0.7375 | no disponible | Hugging Face |
| Cvetka-27B | 27B | no disponible | 0.7756 | no disponible | Hugging Face |

## Limitaciones y advertencias

- Modelo especializado exclusivamente en esloveno; no es util para otros idiomas sin reentrenamiento.
- Es un modelo discriminativo de clasificacion NLI, no genera texto ni soporta tool calling, agentes o vision.
- Riesgo de alucinacion no aplica en sentido generativo, pero si puede producir clasificaciones erroneas en pares ambiguos o fuera de dominio.
- El modelo base GaMS-2B esta sujeto a Gemma Terms of Use, por lo que el uso comercial del adaptador debe cumplir esas condiciones ademas de la licencia MIT del adaptador.
- Entrenado con etiquetas suaves para modelar desacuerdo entre anotadores; la cabeza lineal devuelve 3 clases, pero la calibracion en dominios distintos a SI-NLI no esta garantizada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un modelo reciente (creado en diciembre de 2026) sin validacion externa mas alla del leaderboard SloBench.
- No se dispone de informacion sobre longitud de contexto maxima, latencia ni throughput en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Bexx1107/GaMS-2B-LLM2Vec-SI-NLI
- Modelo base GaMS-2B: https://huggingface.co/cjvt/GaMS-2B
- Leaderboard SloBench SI-NLI: https://slobench.cjvt.si/leaderboard/view/9
- Paper LLM2Vec: https://arxiv.org/abs/2404.05961
- Dataset SI-NLI: http://hdl.handle.net/11356/1707
