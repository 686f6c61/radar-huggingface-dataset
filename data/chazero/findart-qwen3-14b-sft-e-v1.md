# chazero/findart-qwen3-14b-sft-e-v1

## Resumen

`chazero/findart-qwen3-14b-sft-e-v1` es un adaptador LoRA (QLoRA) entrenado mediante SFT sobre el modelo base `unsloth/Qwen3-14B-unsloth-bnb-4bit`. Lo desarrolla el usuario chazero en el marco del proyecto academico KANT LLM (cuarta edicion, equipo 3), cuyo objetivo es construir un sistema de pregunta-respuesta sobre divulgaciones corporativas coreanas (FinDartBench). No es un modelo completo, sino un conjunto de pesos de adaptador y tokenizador de aproximadamente 0,3 GB que debe combinarse con el modelo base cuantizado en 4 bits.

El problema que aborda es el ajuste fino de un modelo de 14 000 millones de parametros para responder preguntas financieras en coreano sobre documentos tipo DART (equivalente coreano de los registros oficiales de empresas), mejorando la adherencia a las respuestas esperadas frente al modelo base sin ajustar. Segun la model card, el adaptador incrementa la tasa de respuestas completamente correctas del 35,0 % al 50,0 % en el conjunto comun `sft-test-200`, y del 48,9 % al 51,1 % en el conjunto de desarrollo privado de 90 ejemplos.

Es relevante ahora por dos motivos: demuestra un flujo de trabajo reproducible de QLoRA con datos de correccion minima y autodestilacion sobre Qwen3-14B, y publica resultados de evaluacion con una metodologia de anclaje multiple (seis anclas) usando un evaluador LLM. Su licencia Apache 2.0 y su naturaleza de adaptador lo hacen facil de reutilizar, aunque su alcance esta acotado al dominio financiero coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (QLoRA) sobre transformer Qwen3-14B; rango r=16, alpha=32, sin rsLoRA |
| Parametros totales | No disponible (adaptador de ~0,3 GB; el modelo base Qwen3-14B tiene 14 000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (max_seq_length de entrenamiento e inferencia) |
| Tipos de cuantizacion | Entrenamiento en 4 bits NF4 (QLoRA) con BF16; el adaptador se publica en safetensors |
| Idiomas soportados | Coreano (dominio); el modelo base Qwen3 soporta multiples idiomas, pero el adaptador no declara lista oficial |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA estandar sobre el checkpoint `unsloth/Qwen3-14B-unsloth-bnb-4bit` (revision `46105e245750aad3be7fd1d81c21cb03a0e438ed`). Se usa cuantizacion 4 bits NF4 con computo en BF16, rango LoRA 16, alpha 32, `use_rslora=False` y perdida calculada solo sobre los tokens del asistente (Assistant-Only Loss). Los hiperparametros son: tasa de aprendizaje 5e-5 con planificador coseno, `warmup_ratio=0.1`, `weight_decay=0.01`, tamano de lote 1, acumulacion de gradientes 8, `max_seq_length=8192`, semilla 42 y una epoca efectiva (checkpoint-70 de un plan de dos epocas).

El conjunto de entrenamiento consta de 560 ejemplos: 403 de correccion de respuestas erroneas mediante edicion minima (Minimal-Edit) y 157 generados por autodestilacion (Self-distillation). El autor declara fuga cero de huellas entre conjuntos de evaluacion, calibracion y desarrollo. La inferencia se fija con parametros bloqueados: `thinking=False`, `do_sample=False`, `temperature=0`, `max_new_tokens=1024` y `repetition_penalty=1.0`. No se menciona uso de RLHF ni DPO; es SFT puro.

## Capacidades

- Generacion de texto y respuesta a preguntas extractivas y de sintesis sobre divulgaciones corporativas coreanas.
- Razonamiento financiero de dominio acotado: interpretacion de cifras, comparaciones entre periodos y localizacion de datos en documentos.
- Respuesta en modo no thinking (el autor desactiva explicitamente el modo de razonamiento de Qwen3 durante la inferencia).
- Soporte multilingue heredado del modelo base Qwen3-14B, aunque el ajuste esta orientado a coreano.
- No se documenta soporte de tool calling ni function calling especifico del adaptador.
- No se documenta soporte de agentes, vision ni audio.
- Capacidad de autodestilacion como tecnica de generacion de datos (usada en el entrenamiento, no como capacidad de inferencia).

## Casos de uso

- Atencion al cliente en entidades financieras coreanas: el adaptador puede responder consultas sobre datos publicos de empresas (resultados, cambios societarios) apoyandose en la ventana de 8192 tokens para incluir fragmentos largos del documento fuente.
- Extraccion de datos de informes DART: dado un fragmento de divulgacion, el modelo localiza cifras y las devuelve en formato estructurado, util para pipelines de ingesta documental.
- Generacion de resumenes de informes trimestrales: con contexto de 8192 tokens puede condensar secciones de un informe en un resumen en coreano para analistas.
- Control de calidad de respuestas financieras: el adaptador sirve como modelo de referencia para comparar respuestas de sistemas RAG frente a una linea base ajustada.
- Investigacion academica sobre QLoRA: el repositorio documenta hiperparametros, tamano de dataset y metodologia de evaluacion, lo que lo convierte en un caso reproducible para estudiar SFT de bajo coste en dominios especializados.
- Prototipado de asistentes de compliance: para responder preguntas sobre obligaciones de divulgacion de una empresa, con la salvedad de que requiere validacion humana por el riesgo de alucinacion.
- Evaluacion comparativa de modelos coreanos: sirve como punto de comparacion en benchmarks de QA financiero en coreano.

## Benchmarks y rendimiento

La model card reporta evaluacion con un evaluador LLM (`gpt-6.2-sol medium`) y un esquema de seis anclas (`pure_llm`). Los resultados son:

| Conjunto | Modelo | Completamente correctas | Parcialmente correctas | Insuficientes | En espera |
|---|---|---:|---:|---:|---:|
| Dev privado (90) | Baseline (P0) | 44 (48,9 %) | 28 | 18 | 0 |
| Dev privado (90) | Model E 1ep | 46 (51,1 %) | 22 | 22 | 0 |
| `sft-test-200` comun | Baseline (P0) | 70 (35,0 %) | 54 | 76 | 0 |
| `sft-test-200` comun | Model E 1ep | 100 (50,0 %) | 33 | 67 | 0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-14B en 4 bits ocupa aproximadamente 8-9 GB de pesos; con cache KV para 8192 tokens y overhead de PEFT, se recomienda un minimo de 12-16 GB de VRAM.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para despliegue en produccion; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para inferencia en 4 bits.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y, con cuantizacion adicional, en GPUs de 16 GB (RTX 4080, A4000) con margen ajustado.
- Opciones de despliegue: el flujo documentado usa `unsloth` + `peft` en Python/Colab. Para servicio en produccion se puede exportar el adaptador fusionado y servir con vLLM o TGI; llama.cpp y Ollama requieren convertir previamente el adaptador a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `chazero/findart-qwen3-14b-sft-e-v1` | 14 000 M (base) + adaptador LoRA | 8192 | QA financiero coreano (SFT QLoRA) | Apache 2.0 | Hugging Face, 24 descargas |
| Qwen3-14B (base) | 14 000 M | 32 768 (nativo Qwen3) | Modelo generalista multilingue | Apache 2.0 | Hugging Face |
| Qwen3-14B-Instruct | 14 000 M | 32 768 | Modelo generalista con instrucciones | Apache 2.0 | Hugging Face |

La comparacion directa con otros adaptadores de QA financiero coreano no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autonomo: requiere cargar el modelo base `unsloth/Qwen3-14B-unsloth-bnb-4bit` en la revision exacta indicada; usarlo con otra revision puede degradar el rendimiento.
- El conjunto de entrenamiento es muy pequeno (560 ejemplos), lo que limita la generalizacion fuera del dominio de divulgaciones corporativas coreanas.
- Riesgo de alucinacion en cifras financieras: el modelo puede generar datos numericos plausibles pero incorrectos; se requiere verificacion contra el documento fuente.
- El modo thinking esta desactivado por diseno en la configuracion de inferencia; forzar su activacion puede alterar el comportamiento esperado.
- No se declara una lista oficial de idiomas soportados; el ajuste esta orientado a coreano y su rendimiento en castellano no ha sido evaluado.
- La evaluacion se realizo con un evaluador LLM, no con anotacion humana, lo que introduce sesgo del evaluador.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo base Qwen3-14B tiene su propia licencia Apache 2.0.
- El repositorio no incluye los datos de entrenamiento ni los documentos fuente, lo que dificulta la reproducibilidad completa.

## Enlaces

- Hugging Face: https://huggingface.co/chazero/findart-qwen3-14b-sft-e-v1
- Modelo base: https://huggingface.co/unsloth/Qwen3-14B-unsloth-bnb-4bit
- Modelo Qwen3-14B original: https://huggingface.co/Qwen/Qwen3-14B
- Repositorio Unsloth: https://github.com/unslothai/unsloth
- Libreria PEFT: https://github.com/huggingface/peft
