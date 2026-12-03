# ManniX-ITA/gemma-4-26B-A4B-agentic-GGUF

## Resumen

Gemma-4-26B-A4B-agentic-GGUF es la distribucion en formato GGUF del modelo ManniX-ITA/gemma-4-26B-A4B-agentic, un ajuste fino supervisado (SFT) sobre google/gemma-4-26B-A4B-it orientado a mitigar el bucle repetitivo que aparece en tareas agenticas de larga duracion. El autor, ManniX-ITA, parte de los pesos BF16 del modelo base y los reentrena sobre respuestas regeneradas y libres de bucles del propio modelo, manteniendo arquitectura, tokenizer y plantilla de chat originales.

El modelo es un transformer de tipo mezcla de expertos (MoE) con 25.233.142.046 parametros totales, del que se activan aproximadamente 4.000 millones por token (de ahi la denominacion A4B). Esta especializado en tool calling, razonamiento multi-paso y flujos agenticos, y su licencia Apache 2.0 facilita el uso comercial sin las restricciones de la licencia Gemma original.

La relevancia de esta ficha concreta reside en el proceso de cuantizacion: todos los niveles del repositorio emplean redondeo K-FAC (aproximacion Kronecker-factored de la curvatura) en lugar del `llama-quantize` estandar, lo que reduce el error de cuantizacion entre un 5,5 % y un 24 % segun el nivel, a igual tamano de archivo. El repositorio ocupa 359,8 GB e incluye la escalera completa desde Q8_0 hasta IQ2_XXS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Gemma 4 A4B) |
| Parametros totales | 25.233.142.046 |
| Parametros activos | ~4.000 millones por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ2_XXS (todos con redondeo K-FAC); F16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), F16 en el mismo repositorio |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del Gemma 4 26B A4B: un transformer con capas de mezcla de expertos en las que se activan aproximadamente 4.000 millones de parametros de los 25.233 millones totales por cada token generado. El ajuste fino parte de google/gemma-4-26B-A4B-it y aplica un SFT de recuperacion en BF16 sobre respuestas regeneradas del propio modelo, eliminando los bucles que degradaban las tareas agenticas prolongadas. El entrenamiento combina el dataset propio ManniX-ITA/gemma-4-26B-A4B-agentic-sft y trazas de agentes (hermes-agent-kimi-traces-gemma4-31b, hermes_reasoning_tool_use, hermes-agent-reasoning-traces) con un conjunto amplio de datasets Nemotron de NVIDIA: Agentic-v2, OpenCode-v1, SWE-v2, Competitive-Programming-v2, Instruction-Following-Chat-v1 y v2, Math-v3, Science-v1 y Multilingual-v1.

La innovacion tecnica del repositorio GGUF es el pipeline de cuantizacion K-FAC, implementado con omk-model-optimizer y llama.cpp b12386. Cada tensor MLP (gate_up y down de los expertos enrutados, y gate/up/down densos) se re-redondea mediante GPTQ sobre el bloque de 256 columnas del propio encoder, usando la curvatura factorizada H ≈ G ⊗ A: A es el segundo momento de la entrada y G la Fisher de la etiqueta muestreada en la salida, recogidas sobre 512 ventanas de 2.048 tokens del corpus de entrenamiento excluyendo las posiciones de attention sink. El resultado es una copia byte a byte del archivo estandar con las cargas utiles MLP sustituidas, manteniendo tipos de tensor, tamano y metadatos identicos. La matriz de importancia imatrix.gguf se genera a partir de 258 fragmentos de 16.384 tokens del corpus agentico sft11, por experto. Cada archivo K-FAC se valida contra su gemelo estandar sobre 44 ventanas reservadas (614.086 posiciones del asistente) midiendo KL top-256 y acuerdo top-1 frente al profesor BF16; solo se publica si supera al gemelo. Los factores K-FAC (factors_w512_s2048_g10, 30 capas, 81,7 GB) son publicos para permitir auditoria y reproduccion.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat compatible con el modelo base.
- Tool calling y function calling, reforzado especificamente por los datasets agenticos del entrenamiento.
- Razonamiento multi-paso y flujos agenticos de larga duracion, con mitigacion del bucle repetitivo como objetivo central del ajuste.
- Razonamiento explicito (reasoning traces) segun los datasets hermes_reasoning_tool_use y hermes-agent-reasoning-traces.
- Generacion y edicion de codigo, incluyendo tareas de ingenieria de software (SWE-v2, OpenCode) y programacion competitiva.
- Matematicas (Nemotron-SFT-Math-v3) y ciencia (Nemotron-Science-v1).
- Seguimiento de instrucciones conversacional (Nemotron-Instruction-Following-Chat v1 y v2).
- Capacidad multilingue limitada por el entrenamiento, aunque el modelo solo declara ingles como idioma soportado.
- Variantes con vision en Ollama (tags `vision-`) y decodificacion especulativa con el drafter asistente de Gemma 4 y presupuesto de pensamiento (tags `mtp-` en xOllama).

## Casos de uso

- Agentes autonomos de larga duracion: el ajuste SFT esta disenado para evitar bucles en tareas de muchos pasos, por lo que es adecuado para pipelines donde el modelo encadena decenas de llamadas a herramientas sin repetir acciones.
- Automatizacion de ingenieria de software: con datos de SWE-v2 y OpenCode, puede generar parches, resolver issues y participar en revisiones de codigo integrado en herramientas tipo CLI o CI/CD mediante tool calling.
- Asistente de terminal con function calling: el formato GGUF permite desplegarlo en llama.cpp u Ollama y exponer herramientas del sistema (lectura de ficheros, ejecucion de comandos) con el chat template original.
- Razonamiento matematico y cientifico asistido: los datasets Math-v3 y Science-v1 lo orientan a resolver problemas paso a paso con trazas de razonamiento explicitas.
- Servicio de atencion al cliente con agentes: la ventana de contexto del modelo base (no confirmada en esta ficha) y el soporte conversacional permiten gestionar dialogos multi-turno con derivacion a herramientas internas.
- Despliegue en hardware de consumo: los niveles Q4_K_S (15,75 GB) y Q4_K_M (17,33 GB) caben en GPUs consumer de 24 GB de VRAM, lo que habilita prototipos locales de agentes sin infraestructura de datacenter.
- Evaluacion de cuantizacion: los factores K-FAC publicos y la tabla de KL por nivel permiten reproducir y auditar el impacto de cada cuantizacion en un pipeline de investigacion.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de cuantizacion (KL top-256 frente al profesor BF16 y acuerdo top-1) sobre 44 ventanas reservadas, comparando cada archivo K-FAC con su equivalente de `llama-quantize + imatrix`:

| Nivel | Metodo | Attention | Tamano | bpw | KL llama-quantize | KL K-FAC | Top-1 llama-quantize | Top-1 K-FAC | Delta KL |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | K-FAC | Q8_0 | 26,86 GB | 8,52 | 0,00236 | 0,00223 | 0,9893 | 0,9895 | -5,5 % |
| Q6_K | K-FAC | Q8_0 | 22,91 GB | 7,26 | 0,00280 | 0,00259 | 0,9881 | 0,9887 | -7,5 % |
| Q5_K_M | K-FAC | Q8_0 | 19,54 GB | 6,19 | 0,00419 | 0,00376 | 0,9855 | 0,9863 | -10,3 % |
| Q5_K_S | K-FAC | Q8_0 | 18,40 GB | 5,83 | 0,00456 | 0,00408 | 0,9847 | 0,9858 | -10,5 % |
| Q4_K_M | K-FAC | Q8_0 | 17,33 GB | 5,49 | 0,00798 | 0,00660 | 0,9796 | 0,9815 | -17,3 % |
| Q4_K_S | K-FAC | Q6_K | 15,75 GB | 4,99 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La reduccion de error declarada por el autor para el conjunto de la escalera es del 17-24 % en los niveles bajos.

## Requisitos de hardware

- VRAM estimada para inferencia: Q8_0 requiere unos 27 GB; Q6_K unos 23 GB; Q5_K_M unos 20 GB; Q5_K_S unos 18,5 GB; Q4_K_M unos 17,5 GB; Q4_K_S unos 16 GB. La F16 necesita aproximadamente 50 GB.
- GPU recomendadas: A100 40/80 GB o H100 para Q8_0 y Q6_K con contexto largo; RTX 4090 (24 GB) o RTX A6000 (48 GB) para Q4_K_M y Q5_K_M.
- Cabe en GPU consumer: si, los niveles Q4_K_S y Q4_K_M en tarjetas de 24 GB como la RTX 4090 o la RTX 3090; los niveles Q5 en 24 GB con contexto reducido o descarga parcial a RAM.
- Opciones de despliegue: llama.cpp (b12386 o superior, version usada para la cuantizacion), Ollama mediante el repositorio mannix/gemma4-26b-agentic, y xOllama para las variantes con drafter especulativo y presupuesto de pensamiento.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Al ser un MoE con ~4.000 millones de parametros activos, el coste por token es inferior al de un denso de 25.000 millones, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| gemma-4-26B-A4B-agentic-GGUF (este) | 25,2 B | ~4 B | no disponible | Apache 2.0 | GGUF K-FAC | SFT anti-bucle sobre Gemma 4 |
| google/gemma-4-26B-A4B-it | 25,2 B | ~4 B | no disponible | Licencia Gemma | safetensors | Modelo base sin ajuste agentico |
| ManniX-ITA/gemma-4-26B-A4B-agentic | 25,2 B | ~4 B | no disponible | Apache 2.0 | safetensors BF16 | Pesos originales del ajuste, sin cuantizar |

No se dispone de datos de benchmarks de capacidad que permitan comparar el rendimiento funcional con alternativas de la misma categoria; la comparacion disponible se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- Solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta verificado y puede degradarse respecto al modelo base.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible.
- El ajuste SFT se centra en eliminar bucles agenticos; puede reducir la diversidad de respuestas en tareas creativas o abiertas.
- La longitud de contexto no se especifica en la ficha del repositorio; conviene consultar la del modelo base google/gemma-4-26B-A4B-it antes de disenar flujos con contexto largo.
- El nivel IQ2_XXS es un estudiante entrenado con destilacion consciente de cuantizacion; su fidelidad es inferior a la de los niveles K-FAC superiores y no se recomienda para produccion con tool calling fiable.
- La licencia Apache 2.0 del repositorio debe verificarse frente a las condiciones del modelo base Gemma 4, cuyo uso puede estar sujeto a terminos adicionales de Google.
- El repositorio ocupa 359,8 GB; la descarga completa de la escalera no es practica para la mayoria de entornos, conviene descargar solo el nivel necesario.
- Los datos de rendimiento publicados miden fidelidad de cuantizacion, no calidad de tarea; no sustituyen a una evaluacion propia en el caso de uso objetivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ManniX-ITA/gemma-4-26B-A4B-agentic-GGUF
- Modelo base (pesos BF16): https://huggingface.co/ManniX-ITA/gemma-4-26B-A4B-agentic
- Modelo original de Google: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset SFT del autor: https://huggingface.co/datasets/ManniX-ITA/gemma-4-26B-A4B-agentic-sft
- Trazas de agentes Hermes: https://huggingface.co/datasets/ManniX-ITA/hermes-agent-kimi-traces-gemma4-31b
- Artefactos K-FAC publicos: https://huggingface.co/ManniX-ITA/omk-qad-artifacts-gemma4-agentic/tree/main/26b_agentic_kfac
- Herramienta de cuantizacion: https://github.com/mann1x/omk-model-optimizer
- Documentacion de redondeo K-FAC: https://github.com/mann1x/omk-model-optimizer/blob/omk-main/omk/docs/kfac-rounding.md
- Scripts del modelo: https://github.com/mann1x/omk-model-optimizer/tree/omk-main/omk/models/gemma-4-26b-a4b
- Ollama: https://ollama.com/mannix/gemma4-26b-agentic
- xOllama (drafter especulativo): https://github.com/mann1x/xollama
