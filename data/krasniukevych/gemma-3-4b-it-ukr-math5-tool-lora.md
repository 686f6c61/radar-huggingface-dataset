# krasniukevych/gemma-3-4b-it-ukr-math5-tool-lora

## Resumen

El modelo `krasniukevych/gemma-3-4b-it-ukr-math5-tool-lora` es un adaptador LoRA (Low-Rank Adaptation) desarrollado por el usuario krasniukevych sobre el modelo base `google/gemma-3-4b-it`. Su proposito es resolver problemas de matematicas de quinto curso de primaria en ucraniano mediante un enfoque de uso de herramientas (tool use): el modelo genera un plan breve y codigo Python, y la respuesta final se obtiene al ejecutar dicho codigo y leer la variable `answer`.

El adaptador se entrena con 1383 ejemplos verificados procedentes del conjunto Kmit Math 5 (licencia CC BY 4.0) y de tareas sinteticas generadas para corregir errores sistematicos detectados en la version anterior (v1). Segun la model card, la version 2 alcanza una precision de 0.998 en validacion interna y 0.995 en el leaderboard publico de Kaggle, frente al 0.983 del modelo base con el mejor prompt de tool use.

Es relevante para desarrolladores que necesiten un modelo ligero (4B parametros) especializado en razonamiento matematico escolar en ucraniano con verificacion mediante ejecucion de codigo, desplegable en hardware modesto y con un adaptador de apenas 0.3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) con adaptador LoRA sobre proyecciones de atencion y MLP |
| Parametros totales | 4B (modelo base); adaptador LoRA de rango 16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento uso max_seq_len 1024) |
| Tipos de cuantizacion | no disponible (adaptador en safetensors; el modelo base admite cuantizacion estandar de Gemma 3) |
| Idiomas soportados | ucraniano (uk); el modelo base Gemma 3 es multilingue |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-3-4b-it`, un transformer decoder-only denso de 4B parametros. El LoRA tiene rango 16, alpha 16, dropout 0, y se inserta en las proyecciones de atencion y MLP de la parte linguistica del modelo. El entrenamiento se realizo con Unsloth y PEFT sobre una unica GPU NVIDIA T4 (Kaggle) en float16, durante 2.0 epocas, con learning rate 0.0002, scheduler cosine, warmup del 5%, batch efectivo de 16, AdamW de 8 bits y longitud maxima de secuencia de 1024 tokens. La perdida se calculo unicamente sobre la respuesta del modelo.

Los datos de entrenamiento constan de 1126 problemas de `train.csv` del concurso Kmit Math 5 (excluyendo 400 de validacion) mas 275 tareas sinteticas anadidas en la version 2. Las soluciones fueron generadas por la propia Gemma-3-4B-it con un prompt largo de tool use, ejecutadas y filtradas para conservar solo aquellas cuyo resultado coincidia con la respuesta de referencia. La version 2 incorpora tareas sinteticas dirigidas a dos tipos de error sistematico de la v1 (parte fraccionaria de un numero mixto y division de un natural entre 10/100/1000 cuyo resultado es una fraccion propia), ademas de tareas de contraste. En total, 1383 ejemplos verificados. En los ejemplos de entrenamiento se emplea un prompt corto sin reglas ni ejemplos.

## Capacidades

- Generacion de planes breves de resolucion y codigo Python para problemas matematicos escolares.
- Razonamiento matematico de nivel de quinto curso: fracciones, numeros mixtos, decimales, divisiones por 10/100/1000, redondeo escolar.
- Uso de herramientas (tool use): la respuesta se extrae de la variable `answer` tras ejecutar el codigo generado.
- Entorno de ejecucion previsto con `Fraction`, `Decimal`, `gcd`, `lcm` y `round_half_up(x, step)`.
- Capacidad multilingue heredada del modelo base Gemma 3, aunque el adaptador esta especializado en ucraniano.
- No se documentan capacidades de vision, audio, agentes multi-paso ni function calling generico en la informacion disponible.

## Casos de uso

- Correccion automatica de ejercicios de matematicas de quinto curso en ucraniano: el modelo genera codigo verificable y la respuesta se obtiene por ejecucion, lo que permite auditar el resultado paso a paso.
- Tutoria educativa con verificacion: integrado en una plataforma de aprendizaje, el modelo propone un plan y codigo que el sistema ejecuta para validar la solucion antes de mostrarla al alumno.
- Generacion de bancos de ejercicios resueltos: el modelo puede producir soluciones en formato plan + codigo para ampliar datasets de entrenamiento o evaluacion en ucraniano.
- Evaluacion de modelos matematicos: sirve como referencia especializada para comparar el rendimiento de modelos generales en tareas de matematicas escolares ucranianas.
- Pipeline de investigacion en tool use: al separar razonamiento y ejecucion, facilita el estudio de tecnicas de verificacion por codigo en modelos pequenos (4B).
- Despliegue en entornos con recursos limitados: al ser un adaptador sobre un modelo de 4B, puede ejecutarse en GPUs de consumo y en entornos como Kaggle T4, adecuado para prototipos y demos educativas.
- Preprocesamiento de problemas matematicos: normalizacion y resolucion de enunciados en ucraniano dentro de flujos de datos educativos.

## Benchmarks y rendimiento

Datos de la model card (validacion interna de 400 problemas, estratificada por habilidad, seed 42):

| Modelo | Precision |
|---|---|
| Gemma-3-4B-it, prompt corto | 0.120 |
| Gemma-3-4B-it, mejor prompt (tool use v3) | 0.983 |
| Gemma-3-4B-it + LoRA v1 | 0.993 |
| Gemma-3-4B-it + LoRA v2 (este adaptador) | 0.998 |

Prueba sintetica separada (tareas no vistas en entrenamiento):

| Tipo de tarea | LoRA v1 | LoRA v2 |
|---|---|---|
| Parte fraccionaria de numero mixto | 0.05 | 1.00 |
| Natural : 10/100/1000 | 0.30 | 0.97 |
| Parte entera | 1.00 | 1.00 |
| Decimal x o : 10/100/1000 | 1.00 | 1.00 |

Leaderboard publico de Kaggle: v1 — 0.981, v2 — 0.995.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 4B en float16 requiere aproximadamente 8-10 GB; en cuantizacion de 4 bits puede ajustarse a unos 3-4 GB. El adaptador LoRA anade un coste marginal (0.3 GB en disco).
- GPU recomendadas: NVIDIA T4 (usada en el entrenamiento), RTX 3090/4090, A100, H100. Cabe en GPUs de consumo con al menos 8 GB de VRAM en float16 o 4-6 GB en cuantizacion.
- Opciones de despliegue: PEFT con Transformers para cargar el adaptador; llama.cpp u Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF; vLLM y TGI para servir el modelo fusionado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-3-4b-it-ukr-math5-tool-lora (este) | 4B + LoRA | no disponible | 0.998 en validacion interna; 0.995 en Kaggle | gemma | Hugging Face |
| google/gemma-3-4b-it | 4B | no disponible | 0.983 con mejor prompt tool use en la misma tarea | gemma | Hugging Face |
| LoRA v1 (mismo autor) | 4B + LoRA | no disponible | 0.993 en validacion; 0.981 en Kaggle | gemma | Hugging Face |

No se dispone de datos de otros modelos comparables especializados en matematicas escolares en ucraniano en la informacion proporcionada.

## Limitaciones y advertencias

- Especializado exclusivamente en matematicas de quinto curso en ucraniano; su rendimiento fuera de ese dominio o idioma no esta documentado.
- Depende de un entorno de ejecucion con `Fraction`, `Decimal`, `gcd`, `lcm` y `round_half_up`; sin ese entorno la respuesta no puede obtenerse.
- Los datos de entrenamiento fueron generados por el propio modelo base, lo que puede introducir sesgos o errores sistematicos no detectados.
- Riesgo de alucinacion en enunciados ambiguos o fuera de distribucion; la verificacion por ejecucion mitiga pero no elimina el problema.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de Google para Gemma; es necesario revisarlos antes de un despliegue en produccion.
- Solo 28 descargas y 0 likes en el momento de la consulta; no hay validacion externa independiente de los resultados reportados.
- El adaptador se entreno con max_seq_len 1024; enunciados mas largos pueden degradar el rendimiento.
- No se documentan capacidades de vision, audio ni agentes multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/krasniukevych/gemma-3-4b-it-ukr-math5-tool-lora
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Dataset Kmit Math 5 (CC BY 4.0): no disponible enlace directo en la informacion proporcionada
- Leaderboard de Kaggle: no disponible enlace directo en la informacion proporcionada
- Unsloth: no disponible enlace directo en la informacion proporcionada
- PEFT: no disponible enlace directo en la informacion proporcionada
