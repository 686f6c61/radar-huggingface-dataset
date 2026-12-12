# flintglass/GPT-OSS-20B-PrismVerify-Clean

## Resumen

GPT-OSS-20B-PrismVerify-Clean es un ajuste fino (fine-tune) del modelo `openai/gpt-oss-20b` desarrollado por Flintglass Labs, especializado en deteccion de alucinaciones y verificacion de fidelidad (faithfulness) en respuestas generadas dentro de pipelines de generacion aumentada por recuperacion (RAG). El modelo toma como base la arquitectura MoE de GPT-OSS-20B (20.914.757.184 parametros totales, aproximadamente 3.6B activos) y se entrena mediante RLVR con GRPO on-policy exclusivamente sobre el corpus sintetico propio `flintglass/PrismVerify-Clean-Corpus`, compuesto por 4.000 pares contrafactuales (8.000 filas) en 14 dominios, con un 40% de QA financiero/numerico.

La relevancia del modelo radica en su proposito acotado: dado un contexto recuperado y una respuesta candidata, el modelo clasifica si la respuesta es fiel al contexto o si contiene una alucinacion. Segun la model card, el ajuste mejora la precision por pares del 94,80% al 97,80% respecto al modelo base en un conjunto de test de 500 pares, a costa de un ligero aumento de la tasa de falsos positivos (del 1,20% al 1,40%) y de un mayor consumo de tokens (de 126,7 a 177,9 de media).

Se distribuye bajo licencia Apache-2.0, con pesos en safetensors (BF16 fusionado) y cuantizaciones GGUF (Q4_K_M, Q5_K_M, Q8_0) en un repositorio separado. El modelo solo declara soporte para ingles y esta pensado como componente de verificacion dentro de sistemas RAG, no como modelo generativo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (heredada de openai/gpt-oss-20b) |
| Parametros totales | 20.914.757.184 |
| Parametros activos | ~3.6B (segun model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos fusionados); GGUF Q4_K_M, Q5_K_M, Q8_0 en repo separado |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors; GGUF (repo aparte) |

## Arquitectura y entrenamiento

El modelo parte de `openai/gpt-oss-20b`, un transformer con mezcla de expertos (MoE) de aproximadamente 21B parametros totales y unos 3.6B activos por token. El ajuste fino se realiza con RLVR (Reinforcement Learning with Verifiable Rewards) mediante GRPO on-policy, entrenando exclusivamente sobre el corpus sintetico `flintglass/PrismVerify-Clean-Corpus`: 4.000 pares contrafactuales y 8.000 filas repartidas en 14 dominios, con cerca de un 40% de preguntas y respuestas de tipo financiero/numerico. La model card declara explicitamente que no se emplean datasets de terceros como RAGTruth, Yelp, MS MARCO, HaluEval u OpenDialKG, lo que convierte a esta version en el reemplazo 100% Apache-2.0 de la release anterior retirada `GPT-OSS-20B-PrismVerify`.

La seleccion del checkpoint se hizo estrictamente sobre el split de validacion (400 pares, 800 filas), eligiendo el paso 20 con una precision por pares de validacion del 97,00%. La evaluacion del modelo base y del modelo entrenado se realizo con decodificacion Harmony identica (temperatura 0.0, `max_tokens=512`, `reasoning_effort="low"`). El modelo utiliza las etiquetas think propias de la familia GPT-OSS para el razonamiento interno. El conjunto de test (500 pares, 1.000 filas en 4 dominios disjuntos, incluidos 209 pares de QA financiero/numerico) comparte el mismo pipeline de generacion sintetica que train y validacion, lo que el autor declara como posible sesgo de distribucion.

## Capacidades

- Verificacion de fidelidad: clasifica si una respuesta candidata es fiel al contexto recuperado o contiene una alucinacion.
- Deteccion de alucinaciones en respuestas RAG, con etiquetado de tres clases segun la model card.
- Razonamiento con etiquetas think (modo de razonamiento de la familia GPT-OSS, con `reasoning_effort` configurable).
- Analisis de QA financiero y numerico: comparacion de cifras y afirmaciones contra el contexto fuente.
- Generacion de texto conversacional (pipeline `text-generation`).
- Capacidad multilingue limitada al ingles segun la model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Verificacion en pipelines RAG: tras recuperar documentos y generar una respuesta, el modelo recibe contexto y respuesta y emite un juicio de fidelidad, permitiendo descartar o regenerar respuestas no fundamentadas antes de mostrarlas al usuario.
- Control de calidad en atencion al cliente automatizada: integrado como paso de validacion entre el generador y el cliente final, filtra respuestas que contradicen la base de conocimiento o el historial recuperado.
- Auditoria de respuestas financieras: con un 40% del entrenamiento centrado en QA financiero/numerico y una mejora de +5,26 puntos en precision por pares en FinQA, es adecuado para verificar cifras y afirmaciones numericas en informes o asistentes financieros.
- Evaluacion automatica de datasets: clasificar pares contexto-respuesta para medir la tasa de fidelidad de un corpus o de las salidas de otro modelo, como metrica complementaria a evaluaciones humanas.
- Guardrail en produccion para asistentes documentales: desplegado junto al generador, actua como filtro de alucinaciones con una tasa de falsos positivos declarada del 1,40% sobre respuestas fieles, lo que limita el bloqueo indebido de respuestas correctas.
- Investigacion en RLVR y verificacion: al ser un fine-tune GRPO con receta y corpus publicos bajo Apache-2.0, sirve como referencia reproducible para estudiar el efecto del RLVR en tareas de verificacion.
- Moderacion de contenido generado en entornos regulados: la licencia Apache-2.0 y la ausencia de datasets de terceros facilitan su adopcion en organizaciones con requisitos estrictos de procedencia de datos.

## Benchmarks y rendimiento

Resultados declarados en la model card sobre el conjunto de test (500 pares, 1.000 filas, 4 dominios disjuntos), con decodificacion Harmony identica (`temperature=0.0`, `max_tokens=512`, `reasoning_effort="low"`):

| Modelo | Precision por pares | F1 alucinacion | FPR | Precision 3 clases | FinQA por pares | FPR FinQA | Tokens medios |
|---|---:|---:|---:|---:|---:|---:|---:|
| `openai/gpt-oss-20b` (base) | 94,80% | 97,36% | 1,20% | 94,30% | 91,39% | 1,44% | 126,7 |
| `GPT-OSS-20B-PrismVerify-Clean` | 97,80% | 98,90% | 1,40% | 98,70% | 96,65% | 1,91% | 177,9 |
| Delta vs base | +3,00 pts | +1,54 pts | +0,20 pts | +4,40 pts | +5,26 pts | +0,47 pts | +51,2 |

Baselines de referencia guardados por el autor (medidos con `max_tokens=384` y prompt no Harmony, por lo que no son estrictamente comparables):

| Modelo de referencia | Precision por pares | F1 alucinacion | FPR | Precision 3 clases | FinQA por pares |
|---|---:|---:|---:|---:|---:|
| `openai/gpt-oss-120b` | 98,40% | 99,20% | 1,20% | 98,90% | 98,56% |
| `qwen/qwen3.6-35b-a3b` | 97,20% | 98,60% | 1,40% | 98,30% | 95,69% |
| `google/gemma-4-31b-it` | 97,00% | 98,49% | 1,00% | 97,00% | 93,78% |
| `qwen/qwen3.8-27b` | 96,40% | 98,20% | 2,00% | 97,70% | 94,74% |
| `deepseek/deepseek-v3.2` | 88,20% | 93,74% | 1,80% | 90,90% | 76,56% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 42,8 GB en BF16, por lo que la inferencia en BF16 requiere aproximadamente 42-45 GB de VRAM. Con GGUF Q8_0 se reduce a unos 22-24 GB; con Q5_K_M a unos 14-16 GB; con Q4_K_M a unos 12-13 GB.
- GPU recomendadas: A100 80GB o H100 para BF16 sin cuantizar; A100 40GB o L40S 48GB para BF16 con margen ajustado; RTX 4090 (24 GB) suficiente para Q8_0 o Q5_K_M.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 (24 GB) y RTX 4080 (16 GB) con Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp y Ollama mediante los GGUF del repo `flintglass/GPT-OSS-20B-PrismVerify-Clean-GGUF`; vLLM y TGI para pesos safetensors (verificar soporte de la arquitectura GPT-OSS en la version correspondiente).
- Latencia y throughput: no disponibles en la informacion proporcionada. La model card reporta un consumo medio de 177,9 tokens por par verificado con `max_tokens=512`, dato util para estimar coste por verificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision por pares (test del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `GPT-OSS-20B-PrismVerify-Clean` | ~21B totales / ~3.6B activos | no disponible | 97,80% | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| `openai/gpt-oss-20b` (base) | ~21B totales / ~3.6B activos | no disponible | 94,80% | Apache-2.0 | Hugging Face |
| `openai/gpt-oss-120b` | ~120B (MoE) | no disponible | 98,40% (ref. `max=384`) | Apache-2.0 | Hugging Face / OpenRouter |
| `google/gemma-4-31b-it` | ~31B | no disponible | 97,00% (ref. `max=384`) | no disponible | OpenRouter (referencia del autor) |

La comparacion con `gpt-oss-120b` y `gemma-4-31b-it` procede de baselines medidos por el autor con `max_tokens=384` y prompt no Harmony, por lo que no son directamente equiparables a los resultados del modelo a `max_tokens=512`. No se dispone de comparativas con verificadores de alucinaciones dedicados de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgo de distribucion sintetica: train, validacion y test comparten el mismo pipeline de generacion sintetica, por lo que el rendimiento en datos reales de RAG puede diferir del reportado.
- Solo ingles: la model card declara unicamente el idioma `en`; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- Aumento de falsos positivos: la tasa de FPR sube del 1,20% al 1,40% respecto al base, lo que implica bloquear ocasionalmente respuestas fieles.
- Mayor coste en tokens: 177,9 tokens medios frente a 126,7 del base (+51,2), con impacto directo en latencia y coste por verificacion.
- Riesgo de alucinacion del propio verificador: es un modelo generativo que emite un juicio; sus etiquetas no deben tratarse como verdad absoluta sin calibracion en el dominio de despliegue.
- Contexto maximo: no disponible en la informacion proporcionada; conviene validar la longitud de contexto efectiva antes de usarlo con documentos largos.
- Uso comercial: la licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento fuera de la distribucion de entrenamiento.
- Procedencia: el modelo declara cero datasets de terceros, pero el corpus es sintetico y generado por un pipeline propio no auditado de forma independiente.
- Metricas no estandar: no hay resultados en benchmarks generales (MMLU, HumanEval, GSM8K) que permitan situar el modelo fuera de la tarea de verificacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/GPT-OSS-20B-PrismVerify-Clean
- Cuantizaciones GGUF: https://huggingface.co/flintglass/GPT-OSS-20B-PrismVerify-Clean-GGUF
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismVerify-Clean-Corpus
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
