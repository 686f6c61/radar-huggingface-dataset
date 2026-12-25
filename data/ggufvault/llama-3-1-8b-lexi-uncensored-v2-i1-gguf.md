# ggufvault/Llama-3.1-8B-Lexi-Uncensored-V2-i1-GGUF

## Resumen

Llama-3.1-8B-Lexi-Uncensored-V2-i1-GGUF es la version cuantizada en formato GGUF del modelo Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2, un fine-tuning sin censura de Llama 3.1 8B Instruct. La cuantizacion la ha realizado el usuario ggufvault con llama.cpp usando metodos IQ4_NL e IQ4_XS con proteccion de tensores de salida y embeddings en Q8_0, calibrados con un corpus hibrido propio (bartowski_v6) que mezcla chat, tool calling, codigo y chain-of-thought.

El modelo conserva la arquitectura LlamaForCausalLM de 8.030 millones de parametros y la ventana de contexto de 131.072 tokens del Llama 3.1 original, pero con un ajuste fino orientado a eliminar los rechazos y la censura del modelo base, lo que lo hace relevante para desarrolladores que necesitan respuestas sin restricciones de contenido en despliegue local con Ollama, llama.cpp o LM Studio.

Al tratarse de una cuantizacion, el repo contiene unicamente pesos GGUF (10 GB en total) y no modelos transformers en precision completa; para obtener pesos safetensors hay que acudir al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 8.030.261.312 (8.03B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (i1-GGUF con proteccion Q8_0 en output/embedding); K-quants estandar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) en repo separado |
| Idiomas soportados | No disponible (no declarados en la model card) |
| Licencia | llama3.1 |
| Formato de pesos | GGUF (generado con llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un Llama 3.1 8B Instruct transformado mediante fine-tuning por Orenguteng para eliminar comportamientos de censura y rechazo (el alias "Uncensored" del nombre indica el objetivo del ajuste). Mantiene la arquitectura de transformer decoder-only de Llama 3.1 con 8.03B parametros, GQA, RoPE y una ventana de hasta 131.072 tokens.

La version publicada aqui es una cuantizacion afterward realizada por ggufvault: se aplica cuantizacion no lineal IQ* (IQ4_NL e IQ4_XS) con proteccion de los tensores de salida y embedding en Q8_0, y se calibra con un corpus hibrido denominado bartowski_v6 (compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca) procesado con 40 chunks de 512 tokens (unos 20.480 tokens de calibracion). Esta mezcla estratificada busca preservar calidad en chat multi-turno, tool calling, matematicas y codigo. No consta el proceso de RLHF/DPO especifico del fine-tuning upstream en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en formato Llama 3 (chat template embebido en el GGUF, con soporte de Jinja2 via `--jinja`).
- Tool calling / function calling con el formato JSON estándar de Llama 3.1 (`{"name": ..., "parameters": ...}` intercalado con `<|eom_id|>`); la model card incluye ejemplo de prompt con `Environment: ipython`.
- Razonamiento con chain-of-thought en el corpus de calibracion (gsm8k y OpenHermes).
- Generacion de codigo (el corpus incluye python_code_instructions_18k_alpaca) aunque no hay benchmarks de HumanEval ejecutados sobre la cuantizacion.
- Contexto largo de 128K tokens apto para conversaciones largas y documentos extensos.
- Respuestas sin rechazos por contenido, al ser un modelo fine-tuned "uncensored".
- Capacidad multilingue: no declarada explicitamente; hereda lo que ofrezca el Llama 3.1 base.
- No dispone de vision, audio ni modo de pensamiento nativo.

## Casos de uso

- Atencion al cliente automatizada sin filtros reacios a responder: el contexto de 131.072 tokens permite gestionar conversaciones multi-turno y adjuntar manuales de producto completos; la naturaleza "uncensored" elimina los rechazos cuando el usuario hace preguntas sensibles o ambiguas.
- Generacion de codigo asistida en local: soporta el formato de tool calling de Llama 3.1, por lo que puede integrarse en entornos tipo Ollama para autocompletado y explicacion de codigo sin enviar telemetria a nube.
- Pipelines de analisis de documentos extensos (informes, contratos, expedientes): la ventana de 128K y la cuantizacion IQ4_XS permiten procesar hasta cientos de paginas en una GPU consumer o incluso en CPU con llama.cpp.
- Simulacion de debates y generacion de ficcion creativa: el ajuste sin censura encaja en escenarios donde los refusals del Llama base resultan limitantes.
- Asistente de investigacion personal en portatil: el GGUF ~4-5 GB en IQ4_XS cabe en GPUs de 8-12 GB o en CPU via llama.cpp/Ollama, permitiendo uso offline confidencial.
- Prototipado rapido de agentes multi-paso: el modelo hereda el soporte de herramientas y de razonamiento de Llama 3.1, aunque conviene validar la fiabilidad del tool calling tras la cuantizacion IQ4.
- Evaluacion interna de cuantizaciones: util para comparar calidad IQ4_NL frente a K-quants estandar del repo hermano, al existir ambos con el mismo modelo base y corpus de calibracion.

## Benchmarks y rendimiento

Los unicos datos disponibles son los del modelo base upstream, copiados en la model card (no se han publicado benchmarks especificos de la cuantizacion IQ*):

| Benchmark | Score (modelo base Orenguteng) |
|---|---:|
| IFEval 0-shot (strict) | 77.92 |
| BBH 3-shot (normalized) | 29.69 |
| MATH Lvl 5 4-shot (exact match) | 16.92 |
| GPQA 0-shot (acc_norm) | 4.36 |
| MuSR 0-shot (acc_norm) | 7.77 |
| MMLU-PRO 5-shot (accuracy) | 30.9 |

Estos valores de conocimiento matemático y experto (MATH, GPQA, MuSR) son bajos y sugieren que el fine-tuning "uncensored" ha degradado capacidades de razonamiento respecto al Llama 3.1 Instruct original; IFEval alto indica buen seguimiento de instrucciones basicas.

## Requisitos de hardware

- VRAM estimada para IQ4_XS/IQ4_NL: entre 4,5 y 5,5 GB con la ventana completa de 128K; si se reduce el contexto, alrededor de 4,5 GB para 8K.
- K-quants del repo hermano: Q4_K_M ~4,8 GB, Q5_K_M ~5,5 GB, Q6_K ~6,3 GB, Q8_0 ~8,5 GB (tamaños aproximados estandar para 8B).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090, Tesla T4, L4, A10G; para contexto largo en producción, L40S o A100/H100.
- Cabe en GPUs consumer de 8 GB solo con ventanas cortas (2-4K); con 12 GB o mas se puede trabajar comodamente con 32K y cuantizacion IQ4.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (todos mencionados en la model card); tambien compatible con endpoints transformers que acepten GGUF.
- Para pesos safetensors en produccion con vLLM o TGI habria que usar el modelo base upstream (16 GB en fp16, 8-10 GB en bf16/a8w8).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ggufvault/Llama-3.1-8B-Lexi-Uncensored-V2-i1-GGUF (este) | 8.03B | 128K | llama3.1 | Cuantizacion IQ4_NL/XS, unica edicion del repo |
| ggufvault/Llama-3.1-8B-Lexi-Uncensored-V2-GGUF | 8.03B | 128K | llama3.1 | K-quants estandar Q8_0/Q6_K/Q5_K_M/Q4_K_M del mismo modelo |
| Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2 | 8.03B | 128K | llama3.1 | Modelo base safetensors sin cuantizar |
| Meta-Llama-3.1-8B-Instruct | 8.03B | 128K | llama3.1 | Modelo oficial con alineamiento y rechazos; en los benchmarks reportados del upstream las cifras de razonamiento experto son mas altas |

No se han encontrado en la informacion proporcionada resultados comparativos directos entre este GGUF y otros modelos de la misma categoria (por ejemplo, Mistral 7B Instruct o Qwen2.5 7B), por lo que no disponible a efectos de comparativa de rendimiento.

## Limitaciones y advertencias

- Al ser un fine-tuning "uncensored", el modelo puede producir contenido sensible, ofensivo o dañino; no hay salvaguardas de alineamiento heredadas de Llama 3.1 Instruct.
- Riesgo de alucinacion tipico de los modelos de 8B; en tareas de conocimiento experto los benchmarks upstream (GPQA 4.36, MuSR 7.77, MATH 16.92) son muy bajos.
- La cuantizacion IQ4_NL/IQ4_XS introduce perdida adicional de calidad respecto al modelo en fp16; no se han publicado evaluaciones de esa degradacion.
- Licencia llama3.1: el uso comercial esta permitido, pero obliga a cumplir la Llama 3.1 Community License (atribucion, inclusion del texto de licencia y restricciones para empresas con >700M de usuarios mensuales).
- El modelo hereda el sesgo y los datos de Llama 3.1; no se documenta composicion adicional.
- Idioma: la model card no declara idiomas soportados; el rendimiento fuera de ingles no esta garantizado.
- Aunque la ventana es de 128K, el modelo fue entrenado originalmente con 8K de contexto y extendido a 128K; a longitud maxima la precision puede degradarse.
- No se ha validado el tool calling con el chat template Jinja2 tras la cuantizacion; conviene testear antes de llevarlo a produccion.
- La fecha de corte de conocimiento del template es diciembre de 2023 (fija en el chat template).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ggufvault/Llama-3.1-8B-Lexi-Uncensored-V2-i1-GGUF
- Modelo base: https://huggingface.co/Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2
- Repo hermano con K-quants: https://huggingface.co/ggufvault/Llama-3.1-8B-Lexi-Uncensored-V2-GGUF
- Perfil del autor de la cuantizacion: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
