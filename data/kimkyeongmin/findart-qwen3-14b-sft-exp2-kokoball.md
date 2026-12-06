# Kimkyeongmin/findart-qwen3-14b-sft-exp2-kokoball

## Resumen

findart-qwen3-14b-sft-exp2-kokoball es un adaptador LoRA (QLoRA) de tipo PEFT construido sobre el modelo base Qwen3-14B, en su variante ya cuantizada a 4 bits de Unsloth (`unsloth/Qwen3-14B-unsloth-bnb-4bit`). Lo desarrolla el usuario Kimkyeongmin y esta especializado en una tarea concreta de control de calidad: responder preguntas del conjunto de evaluacion interno `findart-qa` (variante `kokoball-eval`). No es un modelo de proposito general, sino un ajuste fino supervisado (SFT) orientado a mejorar la precision de respuestas sobre ese dominio de evaluacion.

El adaptador se entreno con QLoRA sobre un conjunto de datos muy pequeno (`sft_train_v2.jsonl`, 267 ejemplos, de los cuales 179 son correcciones de respuestas incorrectas y 88 son respuestas correctas), durante 2 epocas y 68 pasos en una GPU NVIDIA L4. El resultado publicado por el autor es una mejora de 15 puntos porcentuales en la puntuacion del conjunto de desarrollo (de 40/100 del modelo base a 55/100), medida tanto con un juez hibrido como con un juez LLM puro.

Es relevante como ejemplo de flujo de trabajo de ajuste fino ligero y reproducible: el autor documenta hiperparametros, hashes SHA-256 del dataset y de los pesos, contrato de inferencia exacto (greedy, thinking desactivado, `max_new_tokens=1024`, `max_seq_length=8192`) y las puntuaciones antes y despues del ajuste. Su utilidad practica esta acotada al dominio `findart-qa`; no debe confundirse con un modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3-14B; LoRA `r=16`, `lora_alpha=32`, `lora_dropout=0`, `all-linear` |
| Parametros totales | No disponible (el adaptador pesa 245,1 MB; el modelo base Qwen3-14B tiene 14 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (`max_seq_length=8192` en el contrato de inferencia) |
| Tipos de cuantizacion | Base cargado en 4 bits (bnb-4bit via Unsloth); el adaptador se distribuye en safetensors |
| Idiomas soportados | No disponible (la model card esta en coreano y el dataset de ajuste es coreano, pero no se declara oficialmente) |
| Licencia | No disponible |
| Formato de pesos | `adapter_model.safetensors` (PEFT); requiere el modelo base `unsloth/Qwen3-14B-unsloth-bnb-4bit` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-14B, un transformer decoder-only de la familia Qwen3. El ajuste emplea QLoRA: el modelo base se carga cuantizado a 4 bits (variante Unsloth bnb-4bit) y se entrenan modulos LoRA de rango 16 con `lora_alpha=32`, sin dropout y aplicados a todas las capas lineales (`all-linear`). El entrenamiento se realizo en una NVIDIA L4 durante 53,3 minutos (3199,1 s), con 2 epocas y 68 pasos, alcanzando una `training_loss` final de 0,36644.

El dataset de SFT (`sft_train_v2.jsonl`) contiene 267 ejemplos: 179 corresponden a respuestas incorrectas del modelo base que fueron corregidas y 88 a respuestas correctas conservadas. El autor publica el SHA-256 del dataset (`5bc08127...c7e22c`) y de los pesos (`14a3cc87...abeb3c`) para trazabilidad. No se menciona uso de RLHF, DPO ni tecnicas adicionales mas alla del SFT supervisado. El contrato de inferencia fija decodificacion greedy (`do_sample=False`), `enable_thinking=False`, `max_new_tokens=1024` y `max_seq_length=8192`.

## Capacidades

- Generacion de texto y respuesta a preguntas dentro del dominio `findart-qa` (evaluacion `kokoball-eval`).
- Razonamiento de un solo paso en modo no-thinking: el contrato de inferencia desactiva explicitamente el modo thinking de Qwen3.
- Especializacion en correccion de errores: el dataset de entrenamiento esta compuesto mayoritariamente por respuestas erroneas del base reformuladas como respuestas correctas.
- Hereda del modelo base Qwen3-14B las capacidades generales de generacion, codigo y matematicas, aunque el ajuste no las refuerza y puede degradarlas fuera del dominio.
- Soporte de tool calling / function calling: no documentado en la model card; se heredaria del base sin garantia tras el ajuste.
- Soporte de agentes y razonamiento multi-paso: no documentado; el modo thinking esta desactivado por contrato.
- Capacidades multilingues: no declaradas; el dataset de ajuste es coreano.
- Capacidades especiales (vision, audio): no disponibles; Qwen3-14B es solo texto.

## Casos de uso

- Evaluacion de calidad de respuestas en el dominio findart-qa: el adaptador sirve como referencia para medir la mejora de un pipeline de QA tras un ajuste fino ligero, comparando contra el modelo base con el mismo contrato de inferencia.
- Correccion de respuestas erroneas en un sistema de QA existente: dado que 179 de los 267 ejemplos de entrenamiento son correcciones, el adaptador puede usarse para reescribir respuestas incorrectas de un modelo base en el mismo dominio.
- Prototipado rapido de ajuste fino con QLoRA: sirve como plantilla reproducible (hiperparametros, hashes, contrato de inferencia) para equipos que quieran validar un ciclo SFT completo en una sola GPU L4.
- Benchmark interno de jueces automaticos: el autor reporta puntuaciones con juez hibrido y juez LLM puro, por lo que el adaptador puede emplearse como caso de prueba para calibrar sistemas de evaluacion automatica.
- Despliegue de bajo coste en entornos con GPU modesta: al ser un adaptador sobre base 4-bit, se puede montar en una GPU de gama media para inferencia greedy a 8192 tokens de contexto.
- Investigacion sobre sobreajuste en datasets pequenos: con solo 267 ejemplos y 2 epocas, el adaptador es un caso util para estudiar la relacion entre tamano de dataset, epocas y ganancia medida en dev.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el conjunto de desarrollo SFT Dev 100, con decodificacion greedy y thinking desactivado:

| Evaluador | Modelo base | Adaptador | Diferencia |
|---|---|---|---|
| Juez hibrido | 40/100 (40,0 %) | 55/100 (55,0 %) | +15,0 pp (+18 victorias, -3 derrotas) |
| Juez LLM puro (6 anclas) | 40/100 (40,0 %) | 55/100 (55,0 %) | +15,0 pp (+18 victorias, -3 derrotas) |

No se han publicado resultados en benchmarks publicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La `training_loss` final reportada es 0,36644.

## Requisitos de hardware

- VRAM estimada: el modelo base Qwen3-14B en 4 bits ocupa aproximadamente 8-9 GB de pesos; sumando el adaptador (245 MB) y el contexto de 8192 tokens, se estiman entre 12 y 16 GB de VRAM para inferencia greedy.
- GPU recomendadas: NVIDIA L4 (usada en el entrenamiento), RTX 4090 (24 GB), A100 y H100 para mayor throughput o contextos mas largos.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas (RTX 4080, 4090, A6000) usando la variante 4-bit del base.
- Opciones de despliegue: el contrato documentado usa `unsloth.FastLanguageModel` con `load_in_4bit=True` y `PeftModel.from_pretrained`. Tambien es viable exportar el adaptador fusionado y servirlo con vLLM o TGI; llama.cpp y Ollama requeririan conversion a GGUF del modelo fusionado.
- Latencia y throughput: no disponibles en la informacion proporcionada. El entrenamiento completo (68 pasos, 2 epocas) tardo 3199,1 s en una L4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| findart-qwen3-14b-sft-exp2-kokoball | 14B (base) + adaptador LoRA | 8192 | SFT QLoRA sobre dominio findart-qa | No disponible | Hugging Face (0 descargas) |
| Qwen3-14B (base) | 14B | 32768 (tipico en Qwen3) | Modelo generalista | Apache 2.0 (segun Qwen3) | Hugging Face, ampliamente disponible |
| unsloth/Qwen3-14B-unsloth-bnb-4bit | 14B cuantizado 4-bit | El del base | Base cuantizado para fine-tuning | La del base | Hugging Face |

La comparativa con alternativas de la misma categoria (adaptadores SFT especializados en QA coreano) no esta disponible en la informacion proporcionada. Frente al base, la diferencia medible es la ganancia de +15 pp en el dev interno, a costa de un ajuste muy especifico y sin benchmarks publicos.

## Limitaciones y advertencias

- Dataset de entrenamiento muy pequeno (267 ejemplos) y solo 2 epocas: riesgo alto de sobreajuste al conjunto `findart-qa` y de degradacion en tareas generales.
- Las puntuaciones de 55/100 se miden en un dev interno con jueces automaticos, no en benchmarks estandar; no son comparables con resultados publicos de otros modelos.
- El modo thinking esta desactivado por contrato (`enable_thinking=False`); no se ha evaluado el comportamiento con thinking activado.
- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor y verificar la licencia del modelo base Qwen3-14B.
- Idiomas no declarados oficialmente; el dataset de ajuste es coreano, por lo que el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion heredado del base y potencialmente amplificado por el ajuste en un dominio estrecho.
- Sesgos conocidos: no documentados en la model card.
- El adaptador depende de una revision concreta del base (`46105e24...`); usar otra revision puede alterar los resultados.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kimkyeongmin/findart-qwen3-14b-sft-exp2-kokoball
- Modelo base: https://huggingface.co/unsloth/Qwen3-14B-unsloth-bnb-4bit
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Documentacion de PEFT: https://huggingface.co/docs/peft
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
