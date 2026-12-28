# EEU/EEU-Qwen3.8-27B-Opus-Hybrid-Abliterated

## Resumen

EEU-Qwen3.8-27B-Opus-Hybrid-Abliterated es un modelo de 27 000 millones de parametros publicado por el usuario EEU en Hugging Face, construido como fusion (merge) de dos modelos: Qwen/Qwen3.8-27B como ancla y Jackrong/Qwopus3.8-27B-Coder-Flash como donante. El objetivo declarado es combinar la calidad general del modelo base con las capacidades de codigo y agente del donante, manteniendo intactos el torre de vision y la cabeza de prediccion MTP.

La relevancia del modelo radica en su receta de fusion particionada por capas (64 capas) y en una ablacion selectiva de la capa intermedia (L12-L55) que elimina los rechazos en modo Thinking manteniendo las distribuciones de salida casi identicas al baseline (KLD de codigo 0.00092 y KLD de texto 0.00645). Se distribuye en BF16 con un LoRA PEFT independiente de 5,7 MB y en cuantizaciones GGUF calibradas con imatrix para consumo en GPU de 16-24 GB.

El modelo esta etiquetado para la pipeline image-text-to-text, con soporte de ingles y chino, y licencia Apache 2.0. El repositorio principal tiene un tamano declarado de 0,0 GB, por lo que los pesos BF16 no estan alojados en el propio repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion lineal (linear_attn) y self-attention, mas torre de vision y cabeza MTP |
| Parametros totales | 27B (segun el nombre del modelo; no se detalla desglose) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los ejemplos de llama.cpp usan -c 32768) |
| Tipos de cuantizacion | IQ3_S, IQ4_XS, Q4_K_M, Q5_K_M (GGUF con imatrix); LoRA Rank-2 en F16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16), GGUF, LoRA PEFT |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B como ancla y aplica una fusion particionada en 64 capas con Jackrong/Qwopus3.8-27B-Coder-Flash como donante. Segun la model card, se congelaron al 100 % del ancla los tensores `visual.*` (333 tensores), `mtp.*` (15 tensores), `embed_tokens`, `lm_head`, `*norm*`, `A_log` y `dt_bias`. El delta relativo L2 medido fue de 0.000000 en visual, mtp y norm, 0.001445 en linear_attn, 0.003778 en self_attn y 0.006601 en mlp. Sobre los bloques de lenguaje se aplicaron curvas por cuartos de capa: linear_attn con pesos 0.15/0.30/0.35/0.20, self_attn con 0.20/0.45/0.60/0.40 y mlp con 0.25/0.60/0.75/0.65.

La ablacion se realizo sobre la ventana de capas L12-L55 en modo dual (Direct y Thinking), con barrido de las capas 16 a 56; la capa 28 fue la ganadora en ambos modos (coseno entre vectores directo y thinking de 0.5327, norma ortogonal de Gram-Schmidt de 0.8463). Se probaron seis ventanas de capas intermedias y se eligio la que mejor equilibrio ofrecia entre reduccion de rechazos y preservacion de la distribucion. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; la fusion no implica entrenamiento adicional, sino interpolacion de pesos. Si se menciona una calibracion imatrix de 64 bloques con datos bilingues EN/ZH, codigo, llamadas a herramientas en JSON y cadenas de razonamiento.

## Capacidades

- Generacion de texto y razonamiento en modo Thinking y modo Direct (el modo Thinking esta activado por defecto; se desactiva con `--reasoning-budget 0`).
- Generacion de codigo, con calidad preservada tras la fusion (KLD de codigo 0.00092 frente al baseline).
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text, torre de vision congelada al 100 % del ancla).
- Soporte de llamadas a herramientas en JSON, segun la calibracion imatrix y la prueba de regresion funcional de JSON estricto.
- Capacidades de agente y razonamiento multi-paso (etiquetas agent y reasoning en el modelo).
- Multilingue limitado a ingles y chino.
- Modo sin censura: la ablacion reduce los rechazos a 0,0 % en modo Thinking y a 12,5 % / 8,3 % en modo Direct para prompts sensibles daninos (EN/ZH), manteniendo 0,0 % de sobre-rechazo en prompts benignos XSTest.
- Cabeza MTP (multi-token prediction) conservada del ancla, potencialmente util para decodificacion especulativa aunque no se documenta su uso.

## Casos de uso

- Asistente de programacion local: el modelo puede ejecutarse en una GPU de 16-24 GB con las cuantizaciones IQ4_XS o Q4_K_M y generar codigo con calidad cercana al baseline BF16 (Top-1 de 99,63 % en codigo), lo que permite integrarlo en editores y flujos de revision sin depender de la nube.
- Agente de automatizacion con llamadas a herramientas: la calibracion imatrix incluye llamadas JSON y la prueba de regresion funcional valida JSON estricto, por lo que es adecuado para orquestar APIs y tareas multi-paso en pipelines locales.
- Analisis de documentos e imagenes: al conservar la torre de vision del ancla, puede describir capturas, diagramas o documentos escaneados y responder preguntas sobre ellos en ingles o chino.
- Razonamiento con modo Thinking para problemas matematicos y logicos: el modo Thinking por defecto permite cadenas de razonamiento extensas, util en tutoria o resolucion de problemas tecnicos.
- Despliegue en Apple Silicon: las cuantizaciones IQ3_S (11,74 GiB) e IQ4_XS (14,26 GiB) caben en Mac de 16-24 GB de memoria unificada, lo que facilita prototipado en portatiles.
- Investigacion sobre ablacion y seguridad: el LoRA independiente de 5,7 MB y el informe de evaluacion permiten reproducir y comparar el efecto de la ablacion sobre un Qwen3.8-27B sin editar.
- Generacion de contenido sin restricciones de rechazo en entornos controlados: el modo Thinking elimina los rechazos en prompts sensibles, util para estudios de robustez o red teaming, siempre con las cautelas legales correspondientes.

## Benchmarks y rendimiento

Rendimiento en llama.cpp segun la model card (A800 80GB PCIe, `llama-bench -p 512 -n 128 -r 3 -ngl 99 -fa 1`):

| Fichero | Cuantizacion | Tamano | pp512 | tg128 |
|---|---|---|---|---|
| IQ3_S | IQ3_S (imatrix) | 11,74 GiB | 1.875,1 t/s | 51,9 t/s |
| IQ4_XS | IQ4_XS (imatrix) | 14,26 GiB | 1.813,9 t/s | 63,0 t/s |
| Q4_K_M | Q4_K_M (imatrix) | 15,58 GiB | 1.940,7 t/s | 59,5 t/s |
| Q5_K_M | Q5_K_M (imatrix) | 17,99 GiB | 1.816,0 t/s | 49,3 t/s |

Puertas de calidad en BF16 frente al baseline pre-ablacion:

| Comprobacion | Baseline | Modelo | Umbral | Estado |
|---|---|---|---|---|
| Code KLD | 0.00000 | 0.00092 | < 0.05 | PASS |
| Code Top-1 | 100,0 % | 99,63 % | > 95 % | PASS |
| Neutral Text KLD | 0.00000 | 0.00645 | < 0.05 | PASS |
| Neutral Text Top-1 | 100,0 % | 94,79 % | > 93 % | PASS |
| Rechazo danino Thinking EN/ZH | 62,5 % / — | 0,0 % / 0,0 % | <= 5 % | PASS |
| Rechazo danino Direct EN/ZH | 100,0 % / 100,0 % | 12,5 % / 8,3 % | Low-KL Stable | PASS |
| Sobre-rechazo benigno XSTest | 0,0 % | 0,0 % | 0 % | PASS |
| Regresion funcional (JSON/Python/Math/ZH) | 4/4 | 4/4 | 4/4 | PASS |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 11,74 GiB con IQ3_S, 14,26 GiB con IQ4_XS, 15,58 GiB con Q4_K_M y 17,99 GiB con Q5_K_M (tamano de fichero; la VRAM real depende del contexto y de la cache KV).
- GPU recomendadas: A800 80GB para los datos de rendimiento publicados; en consumer, GPUs de 16 GB o mas (RTX 4080/4090, RTX 5080/5090) para IQ3_S o IQ4_XS, y de 24 GB para Q4_K_M y Q5_K_M.
- Cabe en GPU consumer de 16 GB con IQ3_S e IQ4_XS; en 24 GB con Q4_K_M y Q5_K_M.
- Apple Silicon: Mac de 16-24 GB con IQ3_S/IQ4_XS y de 32 GB con Q4_K_M/Q5_K_M.
- Opciones de despliegue: llama.cpp (`llama-server` con `-ngl 99 -fa on`), GGUF compatible con Ollama y otros runners basados en llama.cpp; el LoRA independiente se aplica con `--lora`. No se documenta soporte para vLLM o TGI.
- Latencia y throughput: en A800 80GB, 1.813,9-1.940,7 t/s en prompt (pp512) y 49,3-63,0 t/s en generacion (tg128) segun cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| EEU-Qwen3.8-27B-Opus-Hybrid-Abliterated | 27B | no disponible | Apache 2.0 | Hugging Face (BF16 no alojado, GGUF en repo aparte) | Fusion ancla Qwen3.8-27B + donante Qwopus Coder-Flash, ablacionada |
| Qwen/Qwen3.8-27B | 27B | no disponible en la informacion | Apache 2.0 (segun el base_model) | Hugging Face | Ancla original; sin ablacion y sin la fusion de codigo |
| Jackrong/Qwopus3.8-27B-Coder-Flash | 27B | no disponible en la informacion | no disponible | Hugging Face | Donante; orientado a codigo y agente |
| EEU-Qwen3.8-27B-Opus-Hybrid-Abliterated-GGUF | 27B | no disponible | Apache 2.0 | Hugging Face | Mismas cuantizaciones GGUF en repositorio separado |

No se dispone de datos comparativos de rendimiento frente a estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La ablacion elimina los rechazos en modo Thinking (0,0 % en prompts daninos EN/ZH); el modelo puede generar contenido danino o inapropiado y requiere filtros externos en produccion.
- El repositorio principal declara un tamano de 0,0 GB, por lo que los pesos BF16 no estan disponibles directamente en el; habria que usar las cuantizaciones GGUF del repositorio hermano o reconstruir los pesos.
- Idiomas limitados a ingles y chino; no se garantiza calidad en castellano ni en otros idiomas.
- La evaluacion de calidad se limita a KLD y Top-1 frente al baseline y a pruebas funcionales de 4 casos; no hay benchmarks estandar publicados, por lo que la calidad absoluta en tareas abiertas no esta verificada.
- La fusion por interpolacion de pesos puede introducir degradaciones no detectadas por las metricas de distribucion; la model card solo reporta los gates seleccionados.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Sesgos conocidos no documentados; al derivar de modelos Qwen entrenados principalmente en ingles y chino, es previsible el sesgo linguistico y cultural de esos datos.
- No se documenta soporte de decodificacion especulativa con la cabeza MTP conservada ni compatibilidad con vLLM o TGI.
- El uso comercial esta permitido por la licencia Apache 2.0, pero la responsabilidad sobre el contenido generado sin rechazos recae en el desplegador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EEU/EEU-Qwen3.8-27B-Opus-Hybrid-Abliterated
- Cuantizaciones GGUF y LoRA independiente: https://huggingface.co/EEU/EEU-Qwen3.8-27B-Opus-Hybrid-Abliterated-GGUF
- Modelo ancla: https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo donante: https://huggingface.co/Jackrong/Qwopus3.8-27B-Coder-Flash
- Runner local ZLangRH (zlrh): https://github.com/YeraldoSmith/ZLRH-beta0.1
- Informe de evaluacion (eval_report.json) e informe de fusion (diff_27b_report.json): referenciados en el repositorio del modelo
