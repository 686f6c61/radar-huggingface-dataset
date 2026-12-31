# certleech/Qwen4-35B-A3B-CertLeech-GGUF

## Resumen

CertLeech Qwen4-35B-A3B-GGUF es una cuantización vectorial del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario certleech el 28 de diciembre de 2026. Emplea una técnica de cuantización por red de Leech de 24 dimensiones (Λ24, 2,258 bpw) aplicada a los 40 expertos MoE del modelo, sin necesidad de datos de calibración (data-free, sin imatrix), lo que reduce el buffer de pesos en GPU a 10,84 GiB frente a los 64,36 GiB del original en BF16. El modelo base es un MoE de 55.518.065.792 parámetros totales (según metadatos del Hub) con 32.2B de parámetros MoE en expertos.

La relevancia de esta ficha es doble: por un lado, ofrece una alternativa práctica para ejecutar un modelo MoE grande en una única GPU consumer o de gama profesional de 15-16 GiB (Tesla T4, RTX 4060 Ti 16 GB, RTX 4080, etc.); por otro, introduce una técnica de cuantización novedosa que evita el coste de calibrar con un dataset. El runtime necesario no es el llama.cpp estándar, sino un fork denominado llama-certleech v1.0 con tipos GGML nativos 141/142.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen4-35B-A3B, 40 capas MoE, 10.240 expertos); arquitectura transformer no detallada en la informacion disponible |
| Parametros totales | 55.518.065.792 (metadatos Hub); 32.2B en expertos MoE activos del bloque cuantizado |
| Parametros activos | No disponible (el nombre del modelo indica ~3B activos, pero no se detalla en la informacion) |
| Longitud de contexto | 128K verificado en la informacion (pruebas eager CLI 2K–128K; llama-server near-8K) |
| Tipos de cuantizacion | Expertos MoE a 2,258 bpw (Leech Lattice Λ24, 24 dim, data-free); pesos densos en Q8_0; host PLE en Q4_0 (frente a Q2_0 en AtomicChat) |
| Idiomas soportados | en, multilingual (no se detalla la lista completa) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp fork llama-certleech v1.0; tipos GGML nativos 141/142) |

Tamaño del repo: 23,7 GB. Fichero del modelo: `Qwen4-35B-A3B-CertLeech-2.26bpw.gguf` (23.705.349.376 bytes / 23,71 GB).

## Arquitectura y entrenamiento

El modelo es una cuantización del Qwen4-35B-A3B original de Qwen, un transformer MoE. La innovación del cuantizador CertLeech es aplicar una red de Leech Λ24 (retículo de 24 dimensiones) como cuantizador vectorial sobre los pesos de los expertos MoE, alcanzando 2,258 bpw de media sin usar dataset de calibración ni imatrix. Los pesos densos (atención, embeddings, etc.) se mantienen en Q8_0 y el host PLE (parámetros de embeddings posicionales/lingüísticos) en Q4_0.

Según la model card, el proceso cuantiza 40 capas MoE con 10.240 expertos (32,2B de parámetros MoE) y deja el buffer de pesos en GPU en 10,84 GiB, excluyendo el PLE en RAM del host y la caché KV. El runtime requerido es `llama-certleech v1.0`, un fork de `llama.cpp b13702` que introduce los tipos GGML nativos 141 y 142. El modelo base Qwen4-35B-A3B no presenta en la información proporcionada detalles sobre datos de entrenamiento, número de tokens, composición del dataset ni métodos de alineación (RLHF/DPO), por lo que estos datos quedan como no disponibles.

## Capacidades

- Generación de texto conversacional (tag conversational en el Hub).
- Razonamiento matemático (pruebas MATH-500).
- Generación y evaluación de código: MBPP+ 261 y HumanEval+ 64.
- Soporte de contexto largo: hasta 128K verificado en modo eager con CLI; near-8K con `llama-server`.
- Capacidad multilingüe (tag multilingual; no se detalla la lista).
- Ejecución en GPU única de 15–16 GiB con buffer de pesos de 10,84 GiB.
- Compatible con endpoints (tag endpoints_compatible).
- Inferencia en CPU/host para PLE y skip de pesos densos; el PLE se mantiene en RAM del host.
- No se documentan capacidades de visión, audio, tool calling ni modo thinking en la información disponible.

## Casos de uso

- Asistente de programación en local: ejecutar Qwen4-35B-A3B cuantizado en una RTX 4060 Ti 16 GB o Tesla T4 para autocompletado y generación de código, con 128K de contexto para incluir múltiples ficheros en el prompt.
- Evaluación de modelos MoE grandes en hardware de laboratorio: usar el modelo para experimentar con Qwen4 en una única GPU de 15–16 GiB, ahorrando 64,36 GiB de VRAM que exigiría el BF16.
- Servidor OpenAI-compatible para desarrollo: `llama-server` con `./run_16gb_server.sh` expone API compatible con OpenAI y Web UI, útil en entornos de prototipado internos.
- Investigación en cuantización: replicar o comparar métodos data-free (CertLeech Λ24) frente a imatrix (Unsloth UD-IQ1_M, AtomicChat AD-IQ1) usando los ficheros y runtime del proyecto.
- Generación de documentación técnica y resúmenes de repositorios grandes: con 128K de contexto se pueden ingerir ficheros completos y producir resúmenes.
- Razonamiento matemático exploratorio: uso con prompts de MATH-500 (46/64 en evaluación de la tarjeta) para tareas de matemáticas de dificultad media en local, sin API externa.
- Educación y formación en local: despliegues sin internet en aulas o laboratorios con GPU de 16 GB para tareas de programación y conversación multilingüe.
- Integración en pipelines de CI con verificación de código: las pruebas MBPP+ 261 de la tarjeta indican utilidad para generación de funciones y tests, aunque conviene revisar el licenciamiento del fork.

## Benchmarks y rendimiento

Resultados de la model card (mismo binario `llama.cpp b13702`, determinista, temp=0):

| Modelo | Método | Buffer GPU (CUDA0) | Fichero | MBPP+ 261 estricto | C4_300 PPL ↓ | WT2_120 PPL ↓ | MATH-500 (64) ↑ | HumanEval+ (64) ↑ |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| CertLeech 2,26 bpw | Data-free Λ24 | 10,84 GiB | 23,71 GB | 197/261 (75,5%) | 12,29 | 6,93 | 46/64 (raw 52) | 56/64 (raw 57) |
| Unsloth UD-IQ1_M | imatrix Dynamic | 9,35 GiB | 22,35 GB | 200/261 (76,6%) | 11,61 | 6,15 | 45/64 (raw 49) | 55/64 (raw 55) |
| AtomicChat AD-IQ1 | imatrix NoMTP | 13,32 GiB | 20,35 GB | 192/261 (73,6%) | 12,33 | 6,99 | 43/64 (raw 52) | 56/64 (raw 57) |
| Original BF16 | Full precision | 64,36 GiB | 112,81 GB | 190/261 (72,8%) | no disponible | no disponible | no disponible | no disponible |

Intervalos de confianza pareados al 95% frente a CertLeech: Unsloth −1,15 pp [−4,98, +2,30] (p=0,68); AtomicChat +1,92 pp [−1,92, +5,75] (p=0,42); BF16 +2,68 pp [−1,15, +6,51] (p=0,26). La model card aclara que las diferencias no son estadísticamente significativas y que la evaluación BF16 midió solo código.

## Requisitos de hardware

- Buffer de pesos en GPU: 10,84 GiB (expertos + pesos densos Q8_0). PLE en RAM del host (Q4_0) y KV cache fuera del buffer GPU.
- GPU recomendadas: Tesla T4 16 GB (validada oficialmente, sm_75, CUDA 13.0), RTX 4060 Ti 16 GB, RTX 4080, RTX 4070 Ti Super, A4000, L4, H100/A100 (sobran capacidades para este tamaño).
- Cabe en GPU consumer de 16 GB (RTX 4060 Ti 16 GB, RTX 4070 Ti Super, RTX 4080) y en tesla T4 de 15–16 GB con margen de ~5 GiB para KV cache y activaciones. No cabe en GPUs de 8–12 GB.
- Despliegue: `llama.cpp b13702` fork `llama-certleech v1.0` con tipos GGML nativos 141/142 (bundle Linux sm_75 CUDA 13.0 de 67,05 MB o compilación desde código fuente). No es compatible con llama.cpp estándar ni Ollama/vLLM/TGI sin adaptación.
- Latencia y throughput: la model card menciona validaciones en modo eager y `llama-server` (near-8K), pero no publica número de tokens/s ni latencia medible.
- Requiere RAM del host para almacenar el PLE en Q4_0 y el KV cache de 128K, no cuantificado en la información.

## Comparativa con modelos similares

| Modelo | Técnica | Buffer GPU | Tamaño fichero | MBPP+ 261 | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| CertLeech 2,26 bpw (este) | Data-free Λ24 | 10,84 GiB | 23,71 GB | 197/261 | apache-2.0 | HF + runtime llama-certleech |
| Unsloth UD-IQ1_M | imatrix dinámico | 9,35 GiB | 22,35 GB | 200/261 | apache-2.0 (base) | HF |
| AtomicChat AD-IQ1 | imatrix NoMTP | 13,32 GiB | 20,35 GB | 192/261 | apache-2.0 (base) | HF |
| Original BF16 | FP16/BF16 | 64,36 GiB | 112,81 GB | 190/261 | apache-2.0 (base) | HF |

## Limitaciones y advertencias

- Requiere un fork de llama.cpp (`llama-certleech`), lo que complica el despliegue en plataformas estándar (Ollama, vLLM, TGI, LM Studio). En la información no se documentan builds para Windows/macOS ni para CUDA >13.0.
- Perplejidad en texto (C4_300 = 12,29; WT2_120 = 6,93) peor que Unsloth UD-IQ1_M (11,61 y 6,15), compensada parcialmente por mejor MATH-500 y HumanEval+.
- Diferencias de rendimiento no estadísticamente significativas frente a BF16 y frente a Unsloth (CI95 cruza 0).
- Riesgo de alucinación habitual en modelos de 55B cuantizados a 2,26 bpw en los expertos, especialmente en tareas de código y razonamiento largo.
- El PLE en RAM del host puede convertirse en cuello de botella en contextos largos (128K) y en máquinas con poca RAM.
- No se detallan sesgos, cobertura idiomática exacta ni datos de entrenamiento del base Qwen4-35B-A3B; la información disponible es insuficiente para evaluar sesgos.
- Licencia apache-2.0 del modelo base y del cuantizado, sin restricciones comerciales documentadas; revisar términos del fork llama-certleech.
- La model card menciona «etiquetas think» para razonamiento, pero no se aporta documentación sobre el formato exacto exigido por Qwen4.
- No existe documentación de benchmarks de contexto largo (>8K) en modo servidor, solo en CLI eager.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/certleech/Qwen4-35B-A3B-CertLeech-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Informe técnico en alphaXiv: https://www.alphaxiv.org/abs/2612.certleech-data-free-leech-lattice-quantization
- Notebook Colab: https://colab.research.google.com/github/bubble666-ai/llama-certleech/blob/main/notebooks/CertLeech_T4_Colab_Kaggle.ipynb
- Notebook Kaggle: https://www.kaggle.com/kernels/welcome?src=https://github.com/bubble666-ai/llama-certleech/blob/main/notebooks/CertLeech_T4_Colab_Kaggle.ipynb
- Repositorio GitHub: https://github.com/bubble666-ai/llama-certleech
- Release runtime: https://github.com/bubble666-ai/llama-certleech/releases/tag/v1.0
