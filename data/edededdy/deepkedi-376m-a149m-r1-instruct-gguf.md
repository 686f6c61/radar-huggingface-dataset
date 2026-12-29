# edededdy/DeepKedi-376M-A149M-R1-Instruct-GGUF

## Resumen

DeepKedi-376M-A149M-R1-Instruct-GGUF es la distribucion en formato GGUF de DeepKedi-376M-A149M-R1-Instruct, un modelo de lenguaje pequeno (SLM) desarrollado por el usuario edededdy a partir de cero. Emplea una arquitectura de tipo DeepSeek-V3 con atencion multi-cabeza latente (MLA) y mezcla de expertos (DeepSeekMoE), con 375,68 millones de parametros totales y 149,19 millones activos por token, lo que permite que la mitad de los parametros permanezcan inactivos en cada inferencia.

El modelo pasó por tres fases iterativas de RLVR (refuerzo con recompensa verificable) y Online RFT sobre 216.576 rollouts verificados en 10 dominios, e incorpora etiquetas think y tool call para razonamiento y llamadas a herramientas. Se publica bajo licencia Apache 2.0 con pesos en safetensors en el repositorio base y cinco cuantizaciones GGUF (F32, F16, Q8_0, Q5_0 y Q4_0) compatibles con llama.cpp, LM Studio y Ollama, lo que facilita despliegues en CPU, navegador (WebAssembly) y dispositivos perifericos.

Es relevante ahora por su enfoque de entrenamiento por refuerzo verificado en un presupuesto de parametros muy reducido, con rendimiento que el autor compara con Llama-2-13B en HumanEval (18,90 % Pass@1 en 31/164).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepSeek-V3-style transformer MoE con MLA (multi-head latent attention); arquitectura GGUF `deepseek2`, `leading_dense_block_count = 2` |
| Parametros totales | 375.676.192 (375,68 M) |
| Parametros activos | 149,19 M (MoE) |
| Longitud de contexto | no disponible (la model card menciona vocabulario de 32K BPE, no ventana de contexto) |
| Tipos de cuantizacion | F32, F16, Q8_0, Q5_0, Q4_0 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (variante safetensors en el repo base) |

Tamanos de los ficheros GGUF publicados:

| Fichero | Cuantizacion | Tamano |
|---|---|---:|
| DeepKedi-376M-A149M-R1-Instruct-F32.gguf | F32 | 1.434,2 MiB |
| DeepKedi-376M-A149M-R1-Instruct-F16.gguf | F16 | 718,0 MiB |
| DeepKedi-376M-A149M-R1-Instruct-Q8_0.gguf | Q8_0 | 382,2 MiB |
| DeepKedi-376M-A149M-R1-Instruct-Q5_0.gguf | Q5_0 | 247,9 MiB |
| DeepKedi-376M-A149M-R1-Instruct-Q4_0.gguf | Q4_0 | 203,1 MiB |

## Arquitectura y entrenamiento

El modelo implementa una arquitectura estilo DeepSeek-V3 con dos mecanismos distintivos: atencion multi-cabeza latente (MLA) y mezcla de expertos sin tensores auxiliares (`aux-free MoE`). Los tensores GGUF incorporan la permutacion exacta de RoPE de NeoX a intercalado. El vocabulario es de 32K BPE con pre-tokenizer `qwen2` y separacion de digitos individuales (`\p{N}`), y todos los GGUF embeben merges, plantilla Jinja de chat y tokens especiales `<|im_end|>`, `<|eos|>`, `<|think|>` y `<|tool_call|>`.

El entrenamiento parte de un base de 25B tokens (repo `DeepKedi-376M-A149M-Base`) y se refine con tres fases iterativas de RLVR combinadas con Online RFT, sobre 216.576 rollouts verificados en 10 dominios sin "loopholes". El autor describe el resultado como "Zero Alignment Tax", es decir, la fase de instruccion no degrada los resultados de base (la puntuacion de Open SLM II sube de 24,78 a 25,39).

## Capacidades

- Generacion de texto e instruccion conversacional (pipeline `text-generation`).
- Razonamiento con modo explicito mediante etiquetas think.
- Llamada a herramientas y function calling (`tool-calling`, etiqueta `<|tool_call|>`).
- Razonamiento multi-paso y agentes, segun el entrenamiento con RLVR/RFT.
- Generacion de codigo (evaluado en HumanEval).
- Matematicas y resolucion de tareas de dominios verificables (10 dominios RLVR).
- Multilingue limitado: solo ingles.

## Casos de uso

- Asistente conversacional de bajo coste en dispositivos perifericos: con Q4_0 (~203 MiB) el modelo cabe en moviles, Raspberry Pi o navegadores mediante WebAssembly, gestionando turnos con la plantilla Jinja embebida.
- Prototipado de agentes con tool calling: el modelo emite `<|tool_call|>` y puede integrarse en flujos de razonamiento multi-paso en entornos de desarrollo o educativos.
- Demo interactiva en navegador: el autor enlaza un Space WebAssembly (`edededdy/DeepKedi-cyber-deck`) donde el modelo corre en el cliente sin backend, util para mostrar capacidades de SLM.
- Generacion de codigo en entornos locales: HumanEval de 18,90 % (31/164) permite usarlo como asistente de autocompletado o prueba en IDEs ligeros, sin depender de APIs.
- Educacion y experimentacion con RLVR: al ser un SLM open source entrenado con RLVR y GRPO, sirve para investigar tecnicas de refuerzo verificable en hardware modesto.
- Investigacion sobre arquitecturas MoE + MLA a escala reducida: permite reproducir y depurar el patron DeepSeek-V3 con 375 M parametros y menos de 1 GB de VRAM.
- Servicio de chat offline en LM Studio u Ollama: la model card proporciona comandos directos (`ollama run hf.co/edededdy/...`) para despliegues locales inmediatos.

## Benchmarks y rendimiento

Resultados en `bf16` sobre splits oficiales completos, segun la model card (tabla resumida):

| Benchmark | 376M-Base (25B) | 376M-Instruct v1 | 376M-R1-Instruct |
|---|---:|---:|---:|
| Open SLM II (3-comp / AM3) | 24,78 / 25,53 | 24,87 / 25,44 | 25,39 / 25,86 |
| OpenAI HumanEval (Pass@1, 164) | 18,90 % (31) | 17,07 % (28) | 18,90 % (31/164) |
| HellaSwag (val, 10.042) | 39,69 % | 39,92 % | 40,25 % |
| PIQA (val, 1.838) | 66,05 % | 66,38 % | 66,38 % |
| ARC-Easy (test, 2.376, norm/raw) | 55,64 / 60,27 % | 53,91 / 59,55 % | 55,68 / 60,44 % |
| ARC-Challenge (test, 1.172) | 28,33 % | 29,01 % | 28,92 % |
| SciQ (test, 1.000, norm/raw) | 80,50 / 84,50 % | 79,60 / 84,00 % | 80,10 / 84,20 % |
| MMLU-Cloze (57 subj, 14.042 Q) | 30,05 % | 29,93 % | 30,10 % |
| Live Python Probes (greedy) | 9/9 (100 %) | 9/9 (100 %) | 9/9 (100 %) |
| 10-Domain RLVR Task Score (100 Q) | — | 20,4 % (SFT) | 57,1 % (0,622, 98 % fmt/stop) |

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~0,3 y ~1,4 GB segun cuantizacion (Q4_0 ~203 MiB, Q8_0 ~382 MiB, F16 ~718 MiB, F32 ~1.434 MiB de pesos mas overhead de estado KV).
- GPU recomendadas: cualquier GPU consumer con >= 1 GB de VRAM es suficiente; RTX 4090, A100 o H100 sobran ampliamente. Tambien funciona en CPU (llama.cpp) y en navegador via WebAssembly (`@wllama/wllama@3.8.1`).
- Cabe en cualquier GPU consumer actual e incluso en dispositivos moviles/embebidos con la cuantizacion Q4_0.
- Opciones de despliegue: llama.cpp (`llama-cli -hf ...`), LM Studio, Ollama (`ollama run hf.co/...:Q8_0`), `llama-cpp-python` y WebAssembly (wllama). El repo base (safetensors) soporta transformers nativo.
- Latencia y throughput estimados: no disponible (no hay mediciones publicadas en la informacion).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepKedi-376M-A149M-R1-Instruct-GGUF | 375,68 M totales / 149,19 M activos | no disponible | HumanEval 18,90 %; MMLU-Cloze 30,10 % | Apache 2.0 | Hugging Face (GGUF y safetensors) |
| Llama-2-13B (mencionado por el autor como referencia) | ~13 B | 4.096 | El autor indica que HumanEval supera a este modelo | Llama 2 license | Hugging Face |
| Modelos SLM de ~350-500 M (p. ej. Qwen2.5-0.5B, SmolLM-360M) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

Solo el propio autor ofrece una referencia comparativa explicita (Llama-2-13B en HumanEval); el resto de comparaciones no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Tamano muy reducido (375,68 M parametros): los resultados absolutos son bajos (MMLU-Cloze 30,10 %, ARC-Challenge 28,92 %); no apto para tareas de conocimiento general de alta exigencia.
- Riesgo alto de alucinacion en contextos abiertos dado el presupuesto de parametros y entrenamiento.
- Solo soportado en ingles; no se documenta calidad multilingue.
- Longitud de contexto no especificada en la model card; en produccion habria que verificar el limite real de la plantilla.
- Las etiquetas `<|think|>` y `<|tool_call|>` son `USER_DEFINED` y requieren que el parser del cliente las reconozca; usarlo con plantillas genericas puede romper el formato.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no esta afiliado a DeepSeek pese a replicar su arquitectura; conviene revisar los terminos del autor y del repo base.
- No hay mediciones de latencia/throughput publicadas ni benchmarks independientes fuera de los del propio autor; los resultados son autoinformados.
- El repo base (safetensors) y este GGUF deben usarse con el template Jinja embebido; configuraciones de chat alternativas pueden degradar la calidad.

## Enlaces

- Hugging Face (este repo GGUF): https://huggingface.co/edededdy/DeepKedi-376M-A149M-R1-Instruct-GGUF
- Modelo base (safetensors y transformers): https://huggingface.co/edededdy/DeepKedi-376M-A149M-R1-Instruct
- Repo base annealed (25B tokens): https://huggingface.co/edededdy/DeepKedi-376M-A149M-Base
- Demo en navegador (WebAssembly): https://huggingface.co/spaces/edededdy/DeepKedi-cyber-deck
- Script de exportacion GGUF: https://github.com/EdmundMartin/DeepKedi/blob/main/deepkedi/scripts/export_gguf.py
