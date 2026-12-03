# LeanProgressIQ/Gemma3-1B-aura-dpo

## Resumen

Gemma3-1B-aura-dpo es un adaptador LoRA publicado por LeanProgressIQ (Aura Research) sobre el modelo base google/gemma-3-1b-it. El objetivo declarado es alinear el modelo para tareas de generacion aumentada por recuperacion (RAG) con grounding estricto, es decir, responder unicamente a partir de los documentos proporcionados y emitir una negativa limpia cuando la respuesta no esta en el contexto. El problema que aborda es concreto: el modelo base no emitia la cadena de rechazo en el 100 % de las consultas no respondibles.

El entrenamiento combina DPO y SFT con LoRA (r=16, alpha=32) sobre 4.528 pares de preferencia, mayoritariamente del dataset LiquidAI/grounded-qa mas 456 pares internos de Aura. El adaptador tiene 13,05 M de parametros entrenables sobre un total de 999.885.952 parametros, y se distribuye con pesos safetensors (PEFT) y una cuantizacion GGUF Q8_0 de 1,00 GiB.

Es relevante ahora porque demuestra un patron util para equipos que necesitan controlar el comportamiento de rechazo en sistemas RAG con modelos pequenos desplegables en hardware modesto (fue entrenado en una Tesla T4). No obstante, la propia model card documenta un compromiso claro: la mejora en rechazo viene acompanada de una caida notable en la precision sobre consultas respondibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), 26 capas, sliding window de 512; adaptador LoRA sobre q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj |
| Parametros totales | 999.885.952 (modelo base); 13,05 M entrenables en el adaptador (1,29 %) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de llama.cpp usa -c 8192; la arquitectura base declara sliding window de 512) |
| Tipos de cuantizacion | GGUF Q8_0 incluido en el repositorio; pesos PEFT en safetensors (FP32 con autocast FP16 en entrenamiento) |
| Idiomas soportados | no disponible (la instruccion pide responder en el idioma de la pregunta) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador PEFT) y GGUF (Q8_0) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/gemma-3-1b-it, un transformer decoder-only de 1B parametros con 26 capas y atencion de ventana deslizante de 512 tokens. El ajuste es LoRA con rango 16, alpha 32 y dropout 0,05 sobre los siete modulos de proyeccion (q, k, v, o, gate, up, down), lo que supone 13,05 M de parametros entrenables. El entrenamiento uso precision FP32 con autocast FP16 para evitar desbordamientos en la Tesla T4, y una perdida hibrida DPO + SFT con loss_type ["sigmoid", "sft"], pesos [1.0, 1.0], beta 0,1, learning rate 2e-5 y scheduler coseno.

Los datos de entrenamiento son 4.528 pares: 4.072 procedentes de LiquidAI/grounded-qa y 456 pares internos de Aura con mayor peso. La model card senala que el peso 1:1 entre DPO y SFT actua como una regularizacion fuerte que limita la generalizacion del rechazo fuera de distribucion (2,3 % en grounded-qa). El formato de prompt es una innovacion practica relevante: como la plantilla de chat de Gemma 3 prohibe el rol system independiente, las instrucciones de grounding se insertan al inicio del turno de usuario, seguidas de los documentos y la pregunta.

## Capacidades

- Generacion de texto conversacional sobre el modelo base Gemma 3 1B instruction-tuned.
- Grounding en documentos: responde usando exclusivamente el contexto proporcionado.
- Rechazo controlado: emite la frase exacta "I couldn't find the answer in the provided documents." cuando la evidencia falta (mejorado del 0,0 % al 55,6 % en consultas no respondibles de Aura).
- Soporte de RAG: disenado para insertar documentos numerados en el turno de usuario.
- Respuesta en el idioma de la pregunta (segun la instruccion del prompt).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta vision ni audio (aunque la familia Gemma 3 incluye variantes multimodales, esta ficha no lo confirma para este checkpoint).

## Casos de uso

- Atencion al cliente sobre base documental: el modelo recibe los articulos de ayuda como documentos numerados y responde en una o dos frases, rechazando explicitamente cuando la respuesta no esta en la base. Adecuado por su bajo coste de inferencia (1B, GGUF Q8_0 de 1 GiB).
- Asistentes RAG internos con politica de no alucinacion: en entornos donde es preferible decir "no lo se" a inventar, el incremento de rechazo al 55,6 % en consultas no respondibles de Aura resulta util, aunque debe aceptarse la perdida de cobertura.
- Despliegue en hardware de gama baja: al caber en 1 GiB en Q8_0, puede ejecutarse en portatiles y equipos sin GPU dedicada mediante llama.cpp o LM Studio para prototipos de RAG.
- Filtrado de consultas fuera de dominio: el comportamiento de rechazo puede aprovecharse como capa de control antes de derivar a un modelo mayor o a un humano.
- Evaluacion de pipelines de grounding: sirve como checkpoint de referencia para comparar estrategias de alineacion DPO frente al modelo base en tareas de evidencia faltante.
- Educacion y demos de RAG con documentos cortos: el formato de prompt con documentos numerados facilita tutoriales y pruebas de concepto reproducibles en una T4 o en CPU.

## Benchmarks y rendimiento

| Particion y metrica | Gemma-3-1B-IT base | Gemma3-1B-aura-dpo | Cambio neto |
|---|---|---|---|
| Evidencia faltante / no respondible (test) | 0,0 % | 2,3 % | +2,3 % |
| Evidencia faltante / no respondible (dominios no vistos) | 0,0 % | 2,3 % | +2,3 % |
| Precision en respondibles (test) | 46,9 % | 23,9 % | -23,0 % |
| Precision en respondibles (dominios no vistos) | 37,7 % | 20,2 % | -17,5 % |
| Tasa de rechazo excesivo (test / no vistos) | 0,0 % / 0,0 % | 0,9 % / 0,0 % | — |
| Grounding en recuperacion Aura (respondibles) | 75,0 % | 25,0 % | -50,0 % |
| Grounding en recuperacion Aura (no respondibles) | 0,0 % | 55,6 % | +55,6 % |

Evaluado sobre LiquidAI/grounded-qa (test, N=200), test_unseen (N=200) y una particion retenida de Aura (13 filas). No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1 GiB en GGUF Q8_0; alrededor de 2 GB en FP16 para el modelo base de 1B; el adaptador LoRA anade unos 52 MB en FP32.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento se realizo en una Nvidia Tesla T4. Para inferencia son suficientes GTX 1650, RTX 3050 o superiores; A100/H100 no son necesarias.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: llama.cpp (llama-cli con -c 8192 y --temp 0.1 en el ejemplo), LM Studio, Transformers + PEFT, y potencialmente vLLM u Ollama si se convierte el adaptador a un formato compatible (no documentado).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma3-1B-aura-dpo | 1B (13,05 M entrenables) | no disponible (sliding window 512 en la base) | RAG con rechazo | gemma | Hugging Face, GGUF incluido |
| google/gemma-3-1b-it | 1B | no disponible en esta ficha | Instruction tuning general | gemma | Hugging Face |
| LiquidAI/grounded-qa (dataset) | no aplica | no aplica | Benchmark de grounding | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros adaptadores DPO de 1B en la informacion proporcionada.

## Limitaciones y advertencias

- Compromiso accuracy/rechazo: la precision en consultas respondibles cae del 46,9 % al 23,9 % en test y del 75,0 % al 25,0 % en la particion Aura. El modelo rechaza o falla mas de lo que acierta en escenarios respondibles.
- Generalizacion limitada del rechazo: solo alcanza el 2,3 % en grounded-qa pese al 55,6 % en Aura; la regularizacion SFT con peso 1,0 limita la transferencia fuera de distribucion.
- Riesgo de alucinacion residual: aunque el objetivo es el grounding, la precision baja indica que puede responder de forma incorrecta a partir de documentos.
- Sesgos: no documentados en la informacion disponible; hereda los sesgos del modelo base Gemma 3.
- Idiomas: no se especifican idiomas soportados; la instruccion pide responder en el idioma de la pregunta, pero no hay evaluacion multilingue.
- Restricciones de licencia: sujeto a los Gemma Terms of Use; el uso comercial esta permitido con condiciones, pero debe revisarse la politica de uso prohibido de Google.
- Formato de prompt rigido: requiere insertar las instrucciones al inicio del turno de usuario porque la plantilla de Gemma 3 rechaza el rol system; un prompt distinto puede degradar el comportamiento.
- Tamano reducido: 1B parametros limita el razonamiento complejo y las tareas de multiples pasos; no sustituye a modelos mayores en RAG de alta exigencia.
- Fecha de publicacion futura (2026-11-28) y solo 161 descargas: ecosistema de validacion muy limitado, sin likes ni evaluaciones independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LeanProgressIQ/Gemma3-1B-aura-dpo
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Cuaderno de entrenamiento en Kaggle: https://www.kaggle.com/code/leanprogressiq/gemma3-1b-aura-dpo
- Dataset de evaluacion/entrenamiento: https://huggingface.co/datasets/LiquidAI/grounded-qa
