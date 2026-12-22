# CairnLab/motif-rust-3b

## Resumen

Motif-Rust-3B es un modelo especializado en generacion de codigo Rust desarrollado por Cairn Artificial Intelligence (CairnLab) a partir de Qwen/Qwen2.5-Coder-3B-Instruct. Se trata de un ajuste fino orientado a un dominio muy concreto: la generacion de codigo Rust seguro, compilable y limpio de avisos de Clippy, verificado mediante compilador real (rustc y clippy-driver). El modelo se post-entrena con SFT sobre Strandset-Rust-v1 y despues con RLVR (aprendizaje por refuerzo con recompensa verificable) usando tecnicas como Dr.GRPO, DAPO y MGPO con un esquema de mascara de alta entropia 80/20.

Su relevancia radica en que demuestra que un modelo de 3B parametros puede superar a modelos mas grandes en una tarea estrecha cuando se aplica verificacion por compilador en el bucle de entrenamiento. Ademas, esta disenado para ejecutarse integramente en GPU de consumo con 4 GB de VRAM (cuantizacion Q4_K_M de 1,80 GiB), lo que lo hace atractivo para entornos locales de desarrollo. La licencia heredada es qwen-research, de uso exclusivamente no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-Coder-3B-Instruct) |
| Parametros totales | aproximadamente 3B (modelo base Qwen2.5-Coder-3B-Instruct; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la model card menciona KV cache Q8_0 a 8K) |
| Tipos de cuantizacion | GGUF (Q4_K_M, Q6_K, Q8_0 mencionados); safetensors en FP16 |
| Idiomas soportados | en (ingles) |
| Licencia | qwen-research (no comercial, heredada del modelo base) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-Coder-3B-Instruct, un transformer decoder-only de aproximadamente 3B parametros. Sobre esa base se aplica un post-entrenamiento en dos fases. La fase A consiste en SFT supervisado con datos curados de Rust seguro del dataset Strandset-Rust-v1, con una particion 100% ciega respecto a las 156 tareas de evaluacion de MultiPL-E. La fase B aplica RLVR (Reinforcement Learning with Verifiable Rewards) con un bucle que incluye el compilador: las recompensas se calculan verificando que el codigo generado compile con rustc y pase clippy-driver sin avisos y sin bloques unsafe. Las tecnicas de optimizacion empleadas son Dr.GRPO, DAPO y MGPO, junto con una mascara de alta entropia 80/20.

Una innovacion destacable es la verificacion por compilador en el bucle de entrenamiento, que penaliza explicitamente codigo que no compila o que genera avisos de Clippy, y la restriccion de cero unsafe. El autor publica tambien un post-mortem (CAIRN-TR-2026-03B) documentando un ablation negativo (v2) en el que la compresion de dominio degrada el razonamiento general, lo que delimita el envelope de capacidad estrecha del modelo. Se verifica paridad de tokenizacion 3/3 byte a byte entre Hugging Face y llama.cpp.

## Capacidades

- Generacion de codigo Rust: funciones, estructuras, traits y logica de sistemas con enfasis en Rust seguro (sin unsafe).
- Compilacion garantizada en la mayoria de casos: 100% Compile@1 en el split ciego [0..29] de MultiPL-E humaneval-rs y 88,5% en el conjunto completo de 156 tareas.
- Limpieza de Clippy: 100% ClippyClean@1 en el split ciego y 81,4% en el conjunto completo.
- Razonamiento de sistemas y borrow checker: reduccion de errores del borrow checker del 23,8% al 4,8% en la suite propia de sistemas.
- Generacion de texto conversacional en ingles (pipeline text-generation, conversational).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Autocompletado y generacion de funciones Rust en el editor: el modelo produce codigo que compila en el 88,5% de los casos del conjunto completo y sin avisos de Clippy en el 81,4%, lo que reduce el ciclo de correccion manual en IDE.
- Migracion de codigo C/C++ o Python a Rust seguro: el modelo evita bloques unsafe y respeta las reglas del borrow checker, adecuado para reescrituras incrementales de modulos pequenos.
- Generacion de tests unitarios en Rust: dado que el modelo genera codigo compilable y limpio de Clippy, puede producir tests que se integran directamente en el pipeline de CI sin ajustes.
- Revision automatizada de PRs en Rust: el modelo puede generar sugerencias de correccion enfocadas en errores de compilacion y avisos de Clippy, aprovechando su entrenamiento con verificacion por compilador.
- Asistente local en portatiles con 4 GB de VRAM: con cuantizacion Q4_K_M (1,80 GiB) y KV cache Q8_0 a 8K (153 MiB), cabe en GPUs de consumo como la RTX 3050m, permitiendo desarrollo offline sin enviar codigo a la nube.
- Generacion de codigo para sistemas embebidos o utilidades de linea de comandos en Rust: el enfasis en Rust seguro y sin dependencias innecesarias encaja con proyectos de sistemas de bajo nivel.
- Educacion y formacion en Rust: el modelo puede servir como tutor local que genera ejemplos compilables y sin avisos, util en entornos sin conexion.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente). Evaluacion con rustc 1.100.1 y clippy 0.1.100, temperatura 0,0 y sin reparaciones.

**MultiPL-E humaneval-rs (N = 156, split ciego [0..29] y conjunto completo):**

| Modelo | Full 156 Pass@1 | Full 156 Compile@1 | Full 156 ClippyClean | Blind [0..29] Pass@1 | Blind [0..29] Compile@1 | Dev [30..45] Pass@1 | [46..155] Pass@1 | Toks medios |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen2.5-Coder-3B-Instruct (base) | 61,5% | 85,9% | 71,8% | 76,7% | 86,7% | 68,8% | 56,4% | 109,2 |
| Motif-Rust-3B (Stage A SFT) | 63,5% | 82,0% | 77,6% | 86,7% | 96,7% | 81,2% | 54,5% | 75,1 |
| Motif-Rust-3B (Stage B RLVR, release) | 68,6% | 88,5% | 81,4% | 86,7% | 100,0% | 81,2% | 61,8% | 79,4 |

**Suite propia Cairn Rust Systems & Borrow-Checker (N = 21, ciega):**

| Modelo (FP16) | MultiPL-E [0..29] Pass@1 | Systems Compile@1 | Systems ClippyClean@1 | Systems BC Err% | Systems Pass@1 | Systems Pass@1+R1 | Toks medios |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen2.5-Coder-3B-Instruct (base) | 76,7% | 28,6% | 9,5% | 23,8% | 19,1% | 23,8% | 283,3 |
| Motif-Rust-3B (Stage A SFT) | 86,7% | 52,4% | 23,8% | 4,8% | 9,5% | 23,8% | 245,9 |
| Motif-Rust-3B v1 (release) | 86,7% | 57,1% | 38,1% | 4,8% | 9,5% | 23,8% | 242,6 |
| Motif-Rust-3B v2 (ablation, no promocionado) | 83,3% | 47,6% | 23,8% | 14,3% | 14,3% | 19,1% | 250,0 |

**Benchmark externo SYSUSELab/RustEvo2 (N = 50, RTX 3050m 4 GB, rustc 1.98):**

| Cuantizacion | N | Compile@1 | Raw Pass@1 | Pass@1+R1 | BC Err% | Toks medios |
|---|---:|---:|---:|---:|---:|---:|
| Motif-Rust-3B v1 (Q6_K, 2,36 GiB) | 50 | 74,0% | 66,0% | 74,0% | no disponible en el fragmento | no disponible en el fragmento |

Comparativa en el split ciego MultiPL-E [0..29] en FP16 declarada por el autor: Qwen3.5-2B = 46,7%, MiniCPM5-2B = 63,3%, Qwen3.5-4B = 63,3%, Qwen2.5-Coder-3B base = 76,7%, Motif-Rust-3B = 86,7% Pass@1 y 100,0% Compile@1/ClippyClean.

## Requisitos de hardware

- VRAM estimada: Q4_K_M de 1,80 GiB mas KV cache Q8_0 a 8K de 153 MiB; aproximadamente 2 GiB en total. Con Q6_K, 2,36 GiB de pesos.
- GPU recomendadas: RTX 3050m de 4 GB (verificada por el autor en RustEvo2), cualquier GPU de consumo con 4 GB o mas de VRAM.
- Cabe en GPU de consumo: si, en portatiles con 4 GB de VRAM.
- Opciones de despliegue: llama.cpp (con paridad de tokenizacion verificada 3/3 byte a byte), Ollama y Hugging Face Transformers; el tag gguf indica soporte de formato GGUF. No se documenta soporte explicito de vLLM o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MultiPL-E [0..29] Pass@1 (ciego) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Motif-Rust-3B | ~3B | no disponible (KV a 8K) | 86,7% | qwen-research (no comercial) | Hugging Face, GGUF |
| Qwen2.5-Coder-3B-Instruct (base) | ~3B | no disponible | 76,7% | qwen-research | Hugging Face |
| Qwen3.5-4B | ~4B | no disponible | 63,3% | no disponible | no disponible |
| MiniCPM5-2B | ~2B | no disponible | 63,3% | no disponible | no disponible |
| Qwen3.5-2B | ~2B | no disponible | 46,7% | no disponible | no disponible |

Motif-Rust-3B supera al modelo base en 10 puntos en el split ciego y en 7,1 puntos en el conjunto completo, con menor numero de tokens generados (79,4 frente a 109,2). La comparativa se limita a tareas de Rust; en razonamiento general el modelo puede degradarse respecto al base segun el post-mortem del autor.

## Limitaciones y advertencias

- Licencia qwen-research: uso exclusivamente no comercial; hereda las restricciones de Qwen2.5-Coder-3B-Instruct.
- Especializacion estrecha: el post-mortem del autor (CAIRN-TR-2026-03B) documenta que la compresion de dominio degrada el razonamiento general; no es adecuado como modelo de proposito general.
- Solo ingles: la model card declara unicamente el idioma en; no hay soporte multilingue documentado.
- Riesgo de alucinacion: como todo modelo de codigo, puede generar APIs inexistentes o firmas incorrectas; la verificacion con compilador en produccion es recomendable.
- Pass@1 en el conjunto completo de 156 tareas es 68,6%, inferior al 86,7% del split ciego, lo que sugiere sobreajuste o dificultad en tareas fuera de la distribucion de entrenamiento.
- El split [46..155] se uso para RLVR, por lo que las metricas en ese subconjunto no son completamente ciegas.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- No se documenta soporte de tool calling, agentes ni vision, lo que limita su uso en pipelines agenticos.
- El contexto maximo no esta especificado en la informacion disponible; la referencia a KV cache a 8K sugiere un contexto de al menos 8K pero no lo confirma.

## Enlaces

- Hugging Face: https://huggingface.co/CairnLab/motif-rust-3b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct/blob/main/LICENSE
- Informe tecnico CAIRN-TR-2026-03: https://github.com/Cairn-Artificial-intelligence/cairn-motif-rust/blob/main/REPORT.md
- Post-mortem CAIRN-TR-2026-03B: https://github.com/Cairn-Artificial-intelligence/cairn-motif-rust/blob/main/POSTMORTEM_PAPER.md
- Repositorio de codigo y verificador (Apache-2.0): https://github.com/Cairn-Artificial-intelligence/cairn-motif-rust
- Web de Cairn Artificial Intelligence: https://cairnlab.cv
- Dataset Strandset-Rust-v1: https://huggingface.co/datasets/Fortytwo-Network/Strandset-Rust-v1
- Dataset MultiPL-E: https://huggingface.co/datasets/nuprl/MultiPL-E
- Dataset cairn-verifiable-eval-traces: https://huggingface.co/datasets/CairnLab/cairn-verifiable-eval-traces
