# naiss-se/hemma-qwen4-35b-a3b-v0.8

## Resumen

Hemma Qwen4-35B-A3B v0.8 es un checkpoint de ajuste fino en sueco del modelo base Qwen/Qwen4-35B-A3B (35 000 millones de parametros totales, 3 000 millones activos en arquitectura MoE), desarrollado por NAISS (Suecia) y entrenado en el superordenador Berzelius con GPU NVIDIA H200. El objetivo es adaptar el modelo base a sueco administrativo y legal, en concreto derecho administrativo sueco (*förvaltningsrätt*), y a flujos de tool calling con esquemas JSON en ingles.

La particularidad del entrenamiento es que parte del modelo base sin fase de SFT/DPO, para evitar deriva de distribucion, y aplica RLVR verificable con GRPO y KL ajustada sobre un conjunto de 295 prompts filtrados con DAPO, combinados con un corpus abierto de 28,1 millones de caracteres de derecho administrativo sueco (18 estatutos SFS, 6 proposiciones del Regeringskansliet y 500 sentencias anonimizadas del Tribunal Supremo Administrativo, HFD) y un verificador deterministico de pureza lexica del sueco.

El modelo conserva intactas las 1.466 claves de pesos, incluida la torre de vision multimodal y los 31 tensores de Multi-Token Prediction (`mtp.*`) para decodificacion especulativa nativa en vLLM. La model card indica que v0.8 ha sido superado por v0.9, que recomienda como checkpoint principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B) |
| Parametros totales | 35 000 millones (segun el nombre del modelo y la model card) |
| Parametros activos | 3 000 millones |
| Longitud de contexto | 131 072 tokens (segun el ejemplo de servicio con vLLM `--max-model-len 131072`) |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors; la model card recomienda KV cache en BF16/FP16) |
| Idiomas soportados | Sueco (sv) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (incluye `model-mtp.safetensors` para MTP) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE del base Qwen4-35B-A3B: 35 000 millones de parametros totales con 3 000 millones activos por token, torre de vision multimodal y capacidad de Multi-Token Prediction (31 tensores `mtp.*`). El ajuste se realiza mediante LoRA con GRPO de KL ajustada (`β = 0.15`, `lr = 3e-7`, `lora_r = 8`, `T = 0.6`, `num_generations = 4`, `max_prompt_length = 4096`, `max_completion_length = 1024`), fusionado desde el checkpoint 225. No se emplea SFT ni DPO, lo que segun la model card evita la deriva de distribucion respecto al modelo base.

Los datos de RLVR son 295 prompts no saturados filtrados con DAPO (con tasas de acierto 0/4 y 1/4–3/4 en el modelo base) que combinan el corpus legal abierto con esquemas de herramientas MCP en JSON en ingles y un filtro deterministico de pureza lexica del sueco. El corpus legal (28,1 millones de caracteres, CC0-1.0 / URL 9 §) incluye 18 estatutos SFS, 6 proposiciones del Regeringskansliet y 500 referats del HFD anonimizados y con PII eliminada (0 numeros de identidad suecos, 1 correo redactado, 0 telefonos); se excluyen expresamente sentencias no anonimizadas de tribunales inferiores y decisiones del Ombudsman.

## Capacidades

- Generacion de texto en sueco e ingles, con enfasis en prosa administrativa y legal sueca.
- Razonamiento con modo thinking: la model card menciona etiquetas think y recomienda `max_tokens >= 4096` para que las trazas no trunquen la respuesta final.
- Tool calling y function calling con esquemas JSON en ingles (parser `qwen4` en vLLM, `--enable-auto-tool-choice`).
- Capacidades multimodales heredadas del base: la torre de vision se conserva intacta.
- Decodificacion especulativa nativa mediante los tensores MTP (`model-mtp.safetensors`).
- Capacidades multilingues limitadas a sueco e ingles; la model card reporta que v0.9 elimina fugas de tokens CJK presentes en v0.8.
- Tareas evaluadas en EuroEval sueco: NER (SUC3), resolucion de correferencia (SweReC), comprension lectora (MultiWikiQA-sv), instrucciones (Multi-IFEval-sv), traduccion en-sv (FLORES, WMT24pp), QA de hechos (Swedish-Facts) y tool calling (Multi-BFCL-sv).

## Casos de uso

- Asistencia en tramitacion administrativa publica sueca: el modelo puede redactar y resumir textos de derecho administrativo (*förvaltningsrätt*) apoyandose en su ajuste sobre estatutos SFS y proposiciones, con un MAE de LIX de 0,53 en legibilidad.
- Resumen y analisis de sentencias del HFD: el entrenamiento incluye 500 referats anonimizados del Tribunal Supremo Administrativo, lo que lo hace adecuado para resumir jurisprudencia administrativa en sueco.
- Atencion al ciudadano en organismos publicos: con 131 072 tokens de contexto y tool calling en JSON, puede gestionar conversaciones multi-turno y consultar sistemas internos mediante herramientas MCP.
- Generacion de codigo y automatizacion de pipelines: aunque el foco es el sueco, conserva las capacidades del base Qwen4-35B-A3B y soporta tool calling, por lo que puede integrarse en flujos de agentes con llamadas a funciones.
- Traduccion y adaptacion en-sv en entornos administrativos: los resultados en FLORES-en-sv (chrF4++ 66,15) y WMT24pp-en-sv (chrF4++ 57,88) permiten usarlo en traduccion asistida de documentacion publica.
- Evaluacion de calidad linguistica del sueco: el modelo puede utilizarse como generador de referencia para medir fluidez, legibilidad y pureza lexica en sueco, dado su bajo D_KL frente a sueco humano (0,029–0,040).
- Procesado de documentos con vision: la torre de vision intacta permite extraer informacion de formularios o documentos escaneados en flujos administrativos.
- Despliegue con decodificacion especulativa: los tensores MTP permiten acelerar la inferencia en vLLM en entornos con GPU H200 o similares.

## Benchmarks y rendimiento

Resultados internos publicados en la model card (verificacion en Berzelius H200):

| Benchmark / Metrica | Qwen4-35B Base | hemma-qwen4 v0.5 | hemma-qwen4 v0.8 |
|---|---:|---:|---:|
| StructProxy Composite (13 sondas) | 87,8 % | 86,6 % | 89,1 % (85,7 % en re-ejecucion) |
| LIX MAE (menor es mejor) | 1,30 | 0,93 | 0,53 |
| ADD sintactico (verbo principal sueco) | 100,0 % | 100,0 % | 100,0 % |
| Colacion sueca Å/Ä/Ö | 99,5 % | 100,0 % | 99,5 % |
| Flujo de entropia en prosa (FlatTV → 1,0) | 1,254 | 1,228 | 1,160–1,185 |
| Entropia relativa frente a sueco humano (D_KL) | 0,073 | 0,036 | 0,029–0,040 |
| sv-open-data (RAG Kolada/SCB, 60 items) | — (86,7 % en 30 items) | 81,67 % | 85,0 % (51/60) |
| EuroEval-Quick-SV (n_iter=1) | — | — | swedish-facts 53,13; suc3 79,26; scala-sv 70,59; multi-wiki-qa-sv 68,39 |

Resultados completos en EuroEval sueco para v0.8 (`--generative-type reasoning`):

| Tarea | Metrica | Puntuacion v0.8 |
|---|---|---:|
| RAGTruth-sv | Tasa de alucinacion ↓ | 0,83 % |
| Zebra-Puzzles-Easy-sv | Precision celda / puzzle | 96,68 / 88,91 |
| Multi-IFEval-sv | Precision de instrucciones | 81,63 |
| SUC3 (NER) | Micro-F1 (sin misc) | 77,93 |
| Skolprov | MCC (Acc) | 77,26 (83,75 %) |
| WinoGrande-sv | MCC (Acc) | 75,62 (88,52 %) |
| SweReC | MCC | 74,12 |
| MultiWikiQA-sv | F1 (EM) | 69,41 (44,92) |
| ScaLA-sv | MCC (Macro-F1) | 66,90 (83,19) |
| FLORES-en-sv | chrF4++ / chrF3++ | 66,15 / 63,45 |
| WMT24pp-en-sv | chrF4++ / chrF3++ | 57,88 / 54,94 |
| Swedish-Facts | MCC (Acc) | 47,35 (60,62 %) |
| SweDN | chrF4++ / chrF3++ | 40,77 / 33,81 |
| Multi-BFCL-sv | Precision tool calling | 39,77 |

## Requisitos de hardware

- El repositorio ocupa 163,6 GB en safetensors; la model card no publica cuantizaciones GGUF ni AWQ/GPTQ.
- VRAM estimada para inferencia en BF16: no disponible en la informacion proporcionada (el recuento de parametros no esta verificado y no se debe inferir el tamano de pesos a partir de el).
- GPU de entrenamiento y verificacion: NVIDIA H200 (clúster Berzelius de NAISS).
- No hay datos publicados sobre si cabe en GPU de consumo (RTX 4090, etc.); no disponible.
- Despliegue recomendado: vLLM con `--trust-remote-code --reasoning-parser qwen4 --enable-auto-tool-choice --tool-call-parser qwen4 --max-model-len 131072`.
- La model card recomienda mantener la KV cache en BF16/FP16, usar temperatura <= 0,2 o `min_p = 0,05` para suprimir deslizamientos de tokens raros, y `max_tokens >= 4096` con razonamiento activado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| hemma-qwen4-35b-a3b v0.8 | 35B totales / 3B activos (MoE) | 131 072 | Apache-2.0 | Hugging Face, 275 descargas | Ajuste sueco con RLVR sobre Qwen4-35B-A3B; superado por v0.9 segun la model card |
| hemma-qwen4-35b-a3b v0.9 | 35B totales / 3B activos (MoE) | No disponible | Apache-2.0 (heredada del base) | Hugging Face | Fusiona EuroPolyglot-LoRA 0,35× con router congelado; elimina fugas CJK y mejora ScaLA-sv a 73,39 |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos (MoE) | No disponible | Apache-2.0 | Hugging Face | Modelo base sin ajuste sueco; referencia en las comparativas de la model card |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La model card indica que v0.8 esta superado por v0.9, que recomienda como checkpoint principal; v0.8 presenta 3 fugas de tokens CJK frente a 0 en v0.9.
- Riesgo de alucinacion: la model card reporta una tasa de 0,83 % en RAGTruth-sv, pero el modelo sigue siendo un generador de texto y puede producir afirmaciones legales incorrectas; no debe usarse como sustituto de asesoramiento juridico.
- Sesgos y cobertura: el ajuste se centra en derecho administrativo sueco y tool calling en ingles; el rendimiento en otros dominios o idiomas distintos de sv/en no esta evaluado.
- La pureza lexica del sueco se impone mediante un filtro deterministico durante el entrenamiento, pero la model card recomienda temperatura baja o `min_p` para evitar deslizamientos de tokens raros en produccion.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el corpus legal se distribuye bajo CC0-1.0 / URL 9 § y las sentencias del HFD estan anonimizadas; conviene verificar el cumplimiento en despliegues publicos.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- La torre de vision esta presente en los pesos, pero la model card no documenta evaluaciones multimodales especificas de v0.8.
- El modo de razonamiento requiere `max_tokens >= 4096`; con valores menores las trazas think pueden truncar la respuesta final.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naiss-se/hemma-qwen4-35b-a3b-v0.8
- Checkpoint recomendado v0.9: https://huggingface.co/naiss-se/hemma-qwen4-35b-a3b-v0.9
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Informe tecnico: `paper/hemma_swedish_post_training.pdf` (en el repositorio del modelo)
- Informe tecnico: `paper/kolla_snabbt.pdf` (en el repositorio del modelo)
- Imagen de resultados: `assets/qwen4_v08_benchmark_summary.png` (en el repositorio del modelo)
