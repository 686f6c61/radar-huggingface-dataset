# hksharma2004/citeqa-qwen3-4b-grpo-h1-verifier

## Resumen

citeqa-qwen3-4b-grpo-h1-verifier es un ajuste fino de Qwen3-4B desarrollado por el usuario hksharma2004 para la tarea de question answering con citas verificables (grounded QA). El modelo parte de un SFT previo (citeqa-qwen3-4b-sft) y se entrena con GRPO offline mediante la libreria Halo, con el objetivo especifico de generar respuestas a partir de documentos y adjuntar citas correctas que respalden cada afirmacion. Resuelve el problema de las citas alucinadas en sistemas RAG: no solo responde, sino que debe referenciar el pasaje exacto del contexto que justifica la respuesta.

Este checkpoint concreto es el brazo de comparacion del modelo presentado a la competicion White Circle Halo. Comparte con el modelo enviado el mismo dataset de 242 prompts, los mismos hiperparametros (LoRA rank 32, 1 epoca, learning rate 1e-5, una H100 en Modal) y difiere unicamente en la funcion de recompensa: aqui se usa exclusivamente el verificador de citas, mientras que el modelo enviado anade un termino de cinco politicas de White Circle. Su relevancia radica en que aisla el efecto del verificador de citas sobre el comportamiento del modelo base.

Con 4.022 millones de parametros y licencia Apache 2.0, es un modelo pequeno orientado a ingles, disenado para integrarse en pipelines de recuperacion aumentada donde la trazabilidad de las fuentes es critica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada de Qwen3-4B; no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3-4B, un transformer decoder-only denso de aproximadamente 4.000 millones de parametros. El ajuste se realiza en dos etapas: primero un SFT (citeqa-qwen3-4b-sft) y despues un entrenamiento con GRPO offline usando la libreria Halo. La configuracion del GRPO es LoRA con rank 32, una epoca, learning rate de 1e-5 y una unica GPU H100 en Modal, sobre un conjunto de 242 prompts.

La innovacion principal es la senal de recompensa: en este checkpoint la recompensa es exclusivamente el verificador de citas del dataset citeqa-grpo-h1-verifier. Esto entrena al modelo para maximizar la validez de las citas y penalizar las citas alucinadas, sin ninguna otra politica de preferencia. El modelo enviado a la competicion anade 0.5 veces la puntuacion de cinco politicas White Circle, lo que permite comparar el efecto aislado del verificador frente a la combinacion con politicas adicionales.

## Capacidades

- Generacion de texto y question answering fundamentado en documentos (grounded QA).
- Generacion de citas verificables que referencian pasajes concretos del contexto aportado.
- Reduccion de citas alucinadas respecto al modelo SFT de partida (tasa de 2,08 % frente a 2,33 %).
- Respuesta a preguntas no respondibles mediante rechazo (refusal), con recall de 0,8333.
- Seguimiento de instrucciones (IFEval 81,22 %) y razonamiento general (MMLU-Pro 56,83 %).
- Razonamiento matematico (GSM8K 92,11 %).
- Tool calling / function calling (BFCL 92,67 %).
- Formato conversacional y compatible con text-generation-inference y endpoints.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Sistemas RAG con trazabilidad de fuentes: el modelo recibe documentos recuperados y genera respuestas con citas al pasaje exacto, lo que permite auditar cada afirmacion contra el contexto original. Adecuado por su baja tasa de citas alucinadas.
- Asistentes documentales legales o normativos: en entornos donde cada afirmacion debe respaldarse con una referencia verificable, el verificador de citas entrena al modelo para no inventar fuentes.
- Atencion al cliente sobre base de conocimiento: respuestas multi-turno ancladas a articulos de ayuda, con cita del articulo usado, lo que facilita el mantenimiento y la deteccion de respuestas sin respaldo.
- Verificacion de hechos asistida: dado un texto y un conjunto de evidencias, el modelo puede redactar la respuesta citando la evidencia que la sustenta.
- Generacion de resumenes con atribucion: resumir documentos citando los fragmentos de origen de cada punto, util en informes internos.
- Evaluacion de pipelines RAG: al ser el brazo de comparacion aislado del verificador, sirve como referencia para medir la contribucion de politicas adicionales de recompensa en experimentos propios.
- Agentes con tool calling en flujos de recuperacion: su BFCL de 92,67 % permite integrarlo en agentes que consultan herramientas de busqueda y luego citan los resultados.

## Benchmarks y rendimiento

Resultados sobre 108 preguntas retenidas de 41 documentos no vistos en entrenamiento (split test de citeqa-eval), media de 3 semillas, vLLM con temperatura 0,7, top_p 0,8, top_k 20.

| Medida | SFT | Este modelo (recompensa verificador) | Enviado (verificador + White Circle) |
|---|---|---|---|
| Grounded accuracy | 0,9198 | 0,9198 | 0,9228 |
| Citation validity | 0,9643 | 0,9648 | 0,9719 |
| Hallucinated citation rate | 0,0233 | 0,0208 | 0,0139 |
| Answerable accuracy | 0,9239 | 0,9348 | 0,9384 |
| Refusal recall | 0,8958 | 0,8333 | 0,8333 |
| IFEval (%) | 82,44 | 81,22 | 82,0 |
| MMLU-Pro (%) | 56,33 | 56,83 | 57,0 |
| GSM8K (%) | 92,44 | 92,11 | 92,67 |
| BFCL (%) | 93,0 | 92,67 | 92,67 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8 GB en fp16/bf16 para los 4.022 millones de parametros; en cuantizacion de 8 bits alrededor de 4-5 GB y en 4 bits alrededor de 2,5-3 GB (estimacion estandar segun tamano, no publicada por el autor).
- GPU recomendadas: H100 para entrenamiento (una unidad, segun la model card); para inferencia, A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con holgura en fp16 y en tarjetas de 8-12 GB con cuantizacion.
- Opciones de despliegue: vLLM (usado en la evaluacion del autor), transformers, text-generation-inference (tag text-generation-inference), llama.cpp u Ollama mediante conversion a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| citeqa-qwen3-4b-grpo-h1-verifier | 4.022 M | no disponible | Grounded QA con citas (GRPO, recompensa verificador) | Apache 2.0 | Hugging Face |
| citeqa-qwen3-4b-grpo-h1-wc | 4.022 M (base) | no disponible | Grounded QA con citas (GRPO, verificador + White Circle) | Apache 2.0 | Hugging Face |
| citeqa-qwen3-4b-sft | 4.022 M (base) | no disponible | Grounded QA con citas (solo SFT) | Apache 2.0 | Hugging Face |

Las tres variantes comparten base y datos; la diferencia medible esta en la tasa de citas alucinadas (2,08 % en este modelo frente a 1,39 % en el enviado y 2,33 % en el SFT).

## Limitaciones y advertencias

- Solo soporta ingles; no esta entrenado ni evaluado en castellano ni otros idiomas.
- La tasa de citas alucinadas, aunque baja (2,08 %), no es cero: en produccion conviene verificar las citas contra el contexto.
- El rechazo (refusal recall 0,8333) empeora respecto al SFT (0,8958), por lo que puede responder a preguntas no respondibles con mas frecuencia de la deseada.
- Ligera caida en IFEval, GSM8K y BFCL respecto al SFT, atribuible al ajuste con GRPO centrado en citas.
- Modelo experimental de un autor individual, creado para una competicion; no hay garantias de mantenimiento ni soporte.
- La longitud de contexto no esta confirmada en la model card; debe validarse antes de usarlo con documentos largos.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base Qwen3-4B para uso comercial.
- Riesgo de sesgos y alucinaciones heredado del modelo base y del dataset de entrenamiento, no documentado por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hksharma2004/citeqa-qwen3-4b-grpo-h1-verifier
- Modelo base SFT: https://huggingface.co/hksharma2004/citeqa-qwen3-4b-sft
- Modelo enviado a la competicion: https://huggingface.co/hksharma2004/citeqa-qwen3-4b-grpo-h1-wc
- Dataset de entrenamiento GRPO: https://huggingface.co/datasets/hksharma2004/citeqa-grpo-h1-verifier
- Dataset de evaluacion: https://huggingface.co/datasets/hksharma2004/citeqa-eval
- Writeup y comprobador de citas (Space): https://huggingface.co/spaces/hksharma2004/citeqa
- Libreria Halo: https://github.com/whitecircle/halo
