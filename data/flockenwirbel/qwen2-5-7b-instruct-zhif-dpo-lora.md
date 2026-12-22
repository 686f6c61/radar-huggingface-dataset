# Flockenwirbel/Qwen2.5-7B-Instruct-ZhIF-DPO-LoRA

## Resumen

Qwen2.5-7B-Instruct-ZhIF-DPO-LoRA es un adaptador LoRA de 4 bits entrenado mediante DPO on-policy sobre el modelo base Qwen/Qwen2.5-7B-Instruct, publicado por el usuario Flockenwirbel. Su objetivo es mejorar el seguimiento de instrucciones con restricciones verificables en chino (formato, estructura, prohibiciones léxicas o numéricas), un caso de uso donde los modelos generalistas suelen fallar de forma sistemática.

El adaptador se entrena sin anotación humana y sin modelo profesor: los pares de preferencia (chosen, rejected) se generan automáticamente a partir de n=4 candidatos autogenerados por prompt y se puntúan con comprobadores deterministas en Python. El resultado es un checkpoint de 0,1 GB (solo pesos LoRA) que, tras fusionarse con el modelo base, mejora de forma medible las métricas de instrucciones verificables en chino respecto al modelo original.

Es relevante porque demuestra que el DPO on-policy con recompensas programáticas puede superar al SFT autogenerado en tareas de instruction-following estricto, con ganancias estadísticamente significativas (intervalos de confianza bootstrap de 2 semillas) y sin coste de etiquetado humano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (r=16, alpha=32) sobre q/k/v/o/gate/up/down |
| Parametros totales | 7B en el modelo base; el adaptador LoRA ocupa 0,1 GB en el repositorio |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | Adaptador entrenado en QLoRA de 4 bits; el checkpoint publicado es LoRA en safetensors; el modelo base admite cuantizacion estandar (no detallada) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere cargar el modelo base Qwen/Qwen2.5-7B-Instruct |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen2.5-7B-Instruct, un transformer decoder-only de 7.000 millones de parametros. El entrenamiento usa DPO on-policy con `trl.DPOTrainer`, beta=0,1, learning rate 5e-5, una epoca y semilla 43. Se emplean 691 prompts de resultado mixto, con un par (strict_pass, strict_fail) por prompt. La configuración LoRA es r=16, alpha=32, aplicada a las proyecciones q/k/v/o y a las capas gate/up/down del MLP.

La innovación metodológica es la construccion automatica de preferencias: para cada prompt se generan n=4 candidatos con el propio modelo y se evaluan con comprobadores deterministas de restricciones verificables en Python (estructura de párrafos, prefijos obligatorios, prohibicion de dígitos, etc.). Los candidatos que pasan y fallan forman el par de preferencia, sin intervencion humana ni modelo profesor mas fuerte. El pipeline es reproducible y esta publicado en el repositorio yzqddb/ann26-project (rama fix/v2-pipeline).

## Capacidades

- Generacion de texto conversacional en chino e ingles con plantilla de chat de Qwen2.5.
- Seguimiento estricto de instrucciones con restricciones verificables: numero exacto de párrafos, prefijos obligatorios, prohibicion de caracteres o dígitos, formato estructurado.
- Razonamiento y matematicas basicas (GSM8K evaluado en 76,5 flex).
- Instruction-following en ingles medido con IFEval (72,64 strict / 75,60 loose en este checkpoint).
- Generacion determinista (temperature=0) para evaluacion reproducible.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion proporcionada.

## Casos de uso

- Generacion de contenido con formato contractual: el adaptador fuerza numero de párrafos, prefijos y prohibiciones léxicas, util para plantillas legales o editoriales donde el formato es requisito de aceptacion.
- Evaluacion y filtrado de respuestas en pipelines de datos sinteticos: al mejorar el cumplimiento de restricciones verificables, sirve como generador en bucles de autoetiquetado con checkers en Python.
- Chatbot de atencion al cliente en chino con respuestas sujetas a reglas (longitud, estructura, vocabulario prohibido) sin necesidad de postprocesado complejo.
- Generacion de descripciones de producto o fichas tecnicas con campos obligatorios y formato fijo, donde el incumplimiento se detecta automaticamente.
- Investigacion en alignment: checkpoint de referencia para comparar DPO on-policy frente a SFT autogenerado en tareas de restricciones verificables.
- Educacion y tutoria en chino: respuestas estructuradas en pasos o párrafos con reglas explícitas de formato.
- Generacion de resúmenes o informes con restricciones de estilo (sin cifras, con encabezados obligatorios) para entornos donde el cumplimiento es auditable.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluados tras fusion en CPU bf16 con vLLM a temperature=0 y lm-eval-harness):

| Modelo | zh-test v1.1 (n=240) Strict / Loose | zh-test-ood (n=300) Strict / Loose | IFEval EN (n=541) Strict / Loose | GSM8K (n=200, flex) |
|---|---:|---:|---:|---:|
| Qwen2.5-7B-Instruct (E0) | 84,58 / 91,67 | 48,33 / 71,67 | 72,64 / 74,31 | 75,5 |
| SFT autogenerado sin filtrar (E5_v2) | 82,71 / 91,25 | 48,00 / 73,33 | 71,26 / 72,92 | 75,5 |
| SFT autogenerado filtrado (E2_v2) | 88,54 / 94,79 | 55,00 / 76,17 | 71,26 / 73,38 | 76,5 |
| SFT hard-prompt (E2_hard) | 89,58 / 95,42 | 58,00 / 75,67 | 71,72 / 74,31 | — |
| DPO on-policy (E_DPO, media 2 semillas) | 91,88 / 96,67 | 64,00 / 80,50 | 71,54 / 74,86 | 76,5 |
| Este checkpoint (e_dpo_s43) | 93,33 / 97,08 | 65,33 / 80,33 | 72,64 / 75,60 | — |

Intervalos de confianza bootstrap al 95% (20k remuestreos, 2 semillas): E_DPO - E0 gana +7,29 pt strict en zh-test v1.1 [+3,12, +11,67] y +15,67 pt strict en zh-test-ood [+11,00, +20,50]. Frente a E2_v2, +3,33 pt [+0,62, +6,25] y +9,00 pt [+4,83, +13,33].

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA añade un coste minimo; el modelo base en bf16 requiere aproximadamente 15-16 GB de VRAM. En cuantizacion 4 bits (GPTQ/AWQ/GGUF Q4) baja a unos 5-6 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S para produccion; RTX 4090 (24 GB) suficiente para bf16 con margen justo.
- Consumer GPU: cabe en RTX 4090 en bf16; en RTX 3090/4080 (16-24 GB) con cuantizacion 4 bits; en GPUs de 8-12 GB solo con cuantizacion agresiva o descarga a CPU.
- Despliegue: vLLM (usado en la evaluacion tras fusion del adaptador), transformers + peft para cargar el adaptador directamente, llama.cpp/Ollama si se fusiona y convierte a GGUF, TGI no documentado en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Qwen2.5-7B + LoRA DPO) | 7B + LoRA | No disponible | zh-test v1.1 strict 93,33; OOD 65,33 | Apache 2.0 | Hugging Face, adaptador PEFT |
| Qwen2.5-7B-Instruct (base) | 7B | No disponible | zh-test v1.1 strict 84,58; OOD 48,33 | Apache 2.0 | Hugging Face |
| SFT autogenerado filtrado (E2_v2) | 7B + LoRA | No disponible | zh-test v1.1 strict 88,54; OOD 55,00 | Apache 2.0 | Repositorio del proyecto |
| SFT hard-prompt (E2_hard) | 7B + LoRA | No disponible | zh-test v1.1 strict 89,58; OOD 58,00 | Apache 2.0 | Repositorio del proyecto |

## Limitaciones y advertencias

- El adaptador esta especializado en restricciones verificables en chino; su ventaja puede no trasladarse a tareas generales de conversacion o a otros idiomas distintos de zh/en.
- El checkpoint publicado (semilla 43) es una unica semilla; las cifras de la fila E_DPO son media de 2 semillas, por lo que este checkpoint concreto puede estar ligeramente por encima de la media.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de terceros.
- No se documentan evaluaciones de sesgo, toxicidad ni tasas de alucinacion.
- Requiere cargar el modelo base Qwen2.5-7B-Instruct y fusionar o aplicar el adaptador; no es un modelo autonomo.
- La licencia Apache 2.0 del adaptador hereda las condiciones del modelo base; verificar obligaciones de atribucion en uso comercial.
- No hay informacion sobre longitud de contexto efectiva tras el ajuste ni sobre degradacion en contextos largos.
- Los benchmarks de IFEval en ingles muestran una mejora marginal (72,64 frente a 72,64 strict del base), por lo que el beneficio se concentra en chino.

## Enlaces

- Hugging Face: https://huggingface.co/Flockenwirbel/Qwen2.5-7B-Instruct-ZhIF-DPO-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio de codigo y reproducibilidad: https://github.com/yzqddb/ann26-project (rama fix/v2-pipeline)
