# firstStep-forMan/HyperDelta-125M

## Resumen

HyperDelta-125M es un modelo de lenguaje de tipo transformer recurrente latente (denominado por el autor HyperDelta-RT v2.3) desarrollado por firstStep-forMan. Con 123,5 millones de parametros no-embedding (200,7 millones totales con embeddings GPT-2 BPE atados), se entrena sobre 1.000 millones de tokens de HuggingFaceFW/fineweb-edu con una longitud de contexto de 2048. Su propuesta principal es sustituir la atencion cuadratica con RoPE por un mecanismo de atencion lineal con estado recurrente que ofrece coste computacional O(N) estricto y un KV-cache de tamano constante en streaming.

El modelo destaca por un mecanismo de "razonamiento latente silencioso": un dial de profundidad en tiempo de inferencia (T = 1 a 16) que permite escalar el test-time compute sin generar tokens de cadena de pensamiento. Los resultados reportados por el autor muestran que con T=1 el modelo queda por debajo de un GPT-2-125M equivalente, pero a partir de T=2 lo supera de forma monotona, alcanzando mejoras notables en perplejidad con contextos largos (8K). La relevancia actual radica en que explora una alternativa arquitectonica al escalado de contexto y al razonamiento explicito, con licencia MIT y kernels Triton fusionados.

Es importante senalar que el modelo es un experimento de investigacion con cero descargas y cero likes en el momento de la ficha, y que todos los datos de rendimiento proceden de la model card del propio autor sin auditoria externa independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HyperDeltaV23, transformer recurrente con atencion lineal (DeltaNet, H-DeltaScan), sin RoPE |
| Parametros totales | 200.670.767 (con embeddings GPT-2 BPE de 50.257 atados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 en entrenamiento; ventana deslizante de 512 y bloque de workspace de 64 |
| Tipos de cuantizacion | No disponible (checkpoint publicado en fp32) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` (fp32), safetensors no disponible |

## Arquitectura y entrenamiento

HyperDeltaV23 es un transformer recurrente con atencion lineal de estado fijo. Los detalles publicados indican dimension d=1536, 24 cabezas (dh=64), d_ff=4672, un ancho de workspace d_w=1152 con 18 cabezas (dh_w=64) y M=48. El bloque de sliding window es de 512 con ws_block_size y chunk_size de 64. Emplea un kernel Triton fusionado "H-DeltaScan" basado en WY de Schur por bloques, con coste O(N) estricto y KV-cache de tamano constante (O(1) en N) para streaming. No usa RoPE.

El entrenamiento se realizo sobre 1.000.341.504 tokens (969.152 documentos) de fineweb-edu, con seq_len=2048, profundidad latente T en el rango [1..8] (K=1) y un scheduler WSD con lr de 4e-4 a 2e-5. El checkpoint publicado es `chinchilla125m_hyper_delta_v23_L2048_k1_lr4.0e-04_s42_best.pt` (fp32, sha256=fff9de3b492bb4c1). No se menciona uso de RLHF o DPO. La innovacion clave es el dial de profundidad latente en inferencia (T=1 a 16) que incrementa el test-time compute sin generar tokens de cadena de pensamiento, es decir, con etiquetas think desactivadas.

## Capacidades

- Generacion de texto autoregresiva en ingles con contexto de hasta 2048 tokens.
- Razonamiento latente silencioso: el parametro T (1 a 16) escala la profundidad computacional sin emitir token alguno de cadena de pensamiento.
- Test-time compute ajustable en inferencia, con crossover monotono de rendimiento respecto a GPT-2-125M a partir de T=2.
- Manejo de contexto largo con estado recurrente de tamano constante, lo que reduce drasticamente el uso de memoria KV en comparacion con atencion cuadratica.
- Inferencia acelerada mediante kernel Triton fusionado H-DeltaScan en Linux CUDA.
- No se documenta soporte de tool calling, function calling, agentes, capacidades multimodales (vision, audio) ni thinking mode explicito.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Investigacion en arquitecturas lineales: el modelo sirve como caso reproducible (con suite de evaluacion auditada en el repositorio) para estudiar el impacto del test-time compute latente frente a la cadena de pensamiento explicita en modelos de 125M.
- Generacion de texto en streaming de baja memoria: el KV-cache O(1) (5,7 MiB a T=1, 12,8 MiB a T=8 en N=64K segun el autor) lo hace apto para entornos con memoria limitada o secuencias muy largas donde un transformer con atencion cuadratica agotaria la VRAM.
- Prototipado de modelos de contexto largo: con mejora de perplejidad en OOD-8K (29,36 frente a 114,93 de GPT-2-125M en la evaluacion reportada), se emplea en tareas de continuacion de texto sobre documentos extensos dentro de su dominio de entrenamiento.
- Experimentos de eficiencia de atencion: el kernel Triton H-DeltaScan permite comparar prefill y decode frente a FlashAttention-2 en modelos del mismo orden de parametros.
- Base para fine-tuning en tareas especificas del dominio ingles: al ser un modelo de 200M totales con licencia MIT, puede ajustarse en tareas acotadas de clasificacion, resumen o continuacion con recursos modestos.
- Evaluacion comparativa de paradigmas: util como referencia en estudios academicos que contrasten transformers recurrentes, SSM/DeltaNet y transformers clasicos con igual presupuesto de tokens (eventual iso-token de 1,0B).

## Benchmarks y rendimiento

Resultados reportados por el autor (split id_val, S=1, sin violaciones duras segun su auditoria):

| Modelo y profundidad T | FineWeb ID-2K / OOD-4K / OOD-8K PPL | WT-2 word_ppl | LAMBADA PPL / Acc | HS (norm) | PIQA | ARC-e | WG | Media 5 tareas |
|---|---|---|---:|---:|---:|---:|---:|---:|
| GPT-2-125M (12L FA2, T=1) | 33,17 / 56,62 / 114,93 | 68,76 | 807,9 / 15,52% | 27,15% | 59,90% | 45,62% | 52,41% | 40,12% |
| HyperDelta-125M (T=1) | 34,73 / 35,77 / 34,16 | 74,10 | 762,3 / 15,18% | 28,00% | 59,47% | 44,40% | 49,17% | 39,24% |
| HyperDelta-125M (T=2) | 30,75 / 31,79 / 30,28 | 64,21 | 425,6 / 18,36% | 28,46% | 59,25% | 44,87% | 50,43% | 40,27% |
| HyperDelta-125M (T=4) | 29,68 / 30,69 / 29,33 | 61,52 | 334,6 / 19,81% | 28,50% | 59,52% | 44,95% | 49,88% | 40,53% |
| HyperDelta-125M (T=8) | 29,61 / 30,63 / 29,36 | 61,31 | 320,1 / 20,10% | 28,68% | 60,07% | 44,95% | 49,49% | 40,66% |
| HyperDelta-125M (T=16) | 29,74 / 30,77 / 29,54 | 61,58 | 329,6 / 19,58% | 28,63% | 60,17% | 44,65% | 51,22% | 40,85% |

Metrica de eficiencia reportada (N=64K, B=1, bf16, Blackwell SM_120): prefill de 273,6 ms (T=1) frente a 413,2 ms de GPT-2-125M (1,51x mas rapido); decode de 1,65 ms/token (T=1) frente a 3,74 ms/token (2,27x); estado KV de 5,70 MiB (T=1) frente a 2.690,95 MiB (472x menor); VRAM pico de decode de 455,7 MiB frente a 3.278,0 MiB (7,19x menor). El microbenchmark del operador indica que H-DeltaScan es 3,25x mas rapido en forward y 3,30x en forward+backward que FlashAttention-2 a 64K, y 89,9x mas rapido que una implementacion PyTorch WY.

Estos datos no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM para inferencia: el checkpoint en fp32 ocupa aproximadamente 0,8 GB de pesos (repo de 1,1 GB). El pico de decode reportado a 64K es de 455,7 MiB (T=1) a 462,9 MiB (T=8), y el prefill requiere unos 20,86 GiB de VRAM pico segun el autor.
- GPU recomendadas: los benchmarks se ejecutaron en una GPU Blackwell SM_120 (no se especifica el modelo comercial concreto).
- GPU de consumo: cabe en GPUs consumer con al menos 1 GB de VRAM para pesos, pero el prefill de contexto muy largo puede superar los 20 GiB segun los datos reportados.
- Opciones de despliegue: el autor proporciona un repositorio con scripts de carga y evaluacion (`load_model_from_checkpoint`, `GPT2TokenizerAdapter`) y kernel Triton via `LRT_TRITON_SCAN=1` en Linux CUDA. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI; tampoco existen pesos GGUF.
- Latencia y throughput: decode de 1,65 ms/token (T=1), 3,75 ms/token (T=4) y 6,53 ms/token (T=8) a N=64K; prefill de 273,6 ms (T=1), 451,5 ms (T=4) y 691,9 ms (T=8).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HyperDelta-125M | 200,7M totales (123,5M no-emb) | 2048 (entrenamiento); ventana 512 | OOD-8K PPL 29,36 a T=8; decode 1,65 ms/tok a 64K | MIT | Hugging Face, 0 descargas |
| GPT-2-125M (12L FA2) | 125,3M no-emb | 1024 | OOD-8K PPL 114,93; media 5 tareas 40,12% | MIT (variante de referencia reportada) | Modelo de comparacion del autor |
| Huginn-125M (T=8) | No disponible | No disponible | Prefill 1.340,1 ms; decode 10,20 ms/tok | No disponible | Modelo de comparacion del autor |

No se dispone de otros modelos comparables documentados en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos desconocidos: no hay evaluacion de sesgos publicada; el entrenamiento sobre fineweb-edu en ingles puede trasladar los sesgos del corpus.
- Riesgo de alucinacion: no cuantificado; al ser un modelo de 125M con 1,0B tokens de entrenamiento, su capacidad factual es limitada y el riesgo de alucinacion es alto en tareas factuales.
- Idioma: solo ingles; no se documenta capacidad multilingue ni en castellano.
- Contexto: entrenado a 2048; la ventana deslizante de 512 y el bloque de workspace de 64 pueden limitar la recuperacion de informacion en contextos largos pese a los resultados de perplejidad reportados.
- Licencia: MIT permite uso comercial, pero no existe garantia de calidad para produccion.
- Verificacion: todos los benchmarks son autoinformados por el autor (S=1, screening); no hay auditoria externa ni evaluacion independiente. El repositorio tiene 0 descargas y 0 likes en el momento de la ficha.
- Dependencia del kernel Triton: la aceleracion depende de `LRT_TRITON_SCAN=1` y de CUDA en Linux; el rendimiento en CPU no esta documentado.
- No soporta tool calling, agentes ni multimodalidad.
- Estado del proyecto: dos experimentos practicos sobre el repositorio requieren clonar e instalar el codigo del autor; no hay integracion con ecosistemas de despliegue estandar.

## Enlaces

- Hugging Face: https://huggingface.co/firstStep-forMan/HyperDelta-125M
- Repositorio GitHub (codigo, kernel Triton y suite de reproduccion): https://github.com/ljg6861/hyperdelta-rt
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
