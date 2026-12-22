# mikan-919/galois-02

## Resumen

Galois-02 es un modelo de lenguaje de tipo experimental desarrollado por el usuario mikan-919, publicado bajo el identificador `mikan-919/galois-02`. Se trata de un transformer causal con arquitectura Mixture-of-Experts (MoE) de dos niveles, disenado sin tokenizer: procesa directamente bytes UTF-8 en crudo mediante un DFA de 8 estados (RFC-3629) y un pelador de salida nibble-DFA de 16x16. El modelo tiene 262,28 millones de parametros unicos, 134,35 millones activos en modo denso y 327,51 millones efectivos con un bucle dinamico de R=3.

La propuesta tecnica combina un modulo `ByteWing` (procesamiento byte-level con puente de copia exacta U-MES-KV de 128 slots), un `WordTrunk` MoE con 1 experto compartido y 14 enrutados con Top-2, y un modulo `JointSparseEngram` de 33,55 millones de parametros dispersos O(1) que anade memoria de n-gramas a nivel de palabra y byte. El entrenamiento se realizo integramente en Rust sin dependencias y CUDA personalizado sobre una unica GPU de consumo RTX 5060 Ti de 16 GB.

Es relevante como hito arquitectonico y de sistemas reproducible: demuestra un pipeline tokenizer-free completo con eficiencia Chinchilla declarada de 2,54x en FLOPs a escala mini-8m y 1,66x en FLOPs a escala base-145m. Sin embargo, el propio autor advierte que el preentrenamiento se detuvo pronto (621,66 MiB vistos, ~5% del presupuesto Chinchilla optimo), por lo que el conocimiento factual del mundo no esta memorizado de forma fiable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal MoE de dos niveles: ByteWing (byte-level, DFA UTF-8) + WordTrunk (1 compartido + 14 enrutados Top-2) + JointSparseEngram |
| Parametros totales | 262.279.075 (262,28M unicos) |
| Parametros activos | 134,35M densos; 327,51M efectivos con R=3 |
| Longitud de contexto | no disponible (se menciona ventana U-MES-KV de 128 slots y skip-grams hasta N=10, sin longitud total declarada) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16 segun la model card) |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint nativo `.galois02.ckpt` + `.engram` companion) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal con tres componentes diferenciados. El primero, `ByteWing`, es un sistema de corte causal autosincronizante que combina un DFA UTF-8 de 8 estados (RFC-3629) con un cortador de fronteras de palabra basado en FNV-1a rodante; procesa 1,0 B/step y aproximadamente 3,6-4,2 B/word sin deriva de fase, con equivalencia exacta entre prefill teacher-forced y streaming byte a byte. El segundo, `WordTrunk`, es un FFN MoE grueso con 1 experto compartido y 14 enrutados con Top-2, usando sesgo de afinidad sigmoide para balanceo de carga sin perdida auxiliar (aux-loss-free) y RC-Muon por experto. El tercero, `JointSparseEngram-34M`, anade 33,55M de parametros dispersos O(1) con dos escalas temporales: `WordEngram` (4 x 131.072 x 32, incluyendo skip-grams causales para particulas japonesas en posiciones W-3 y W-1) y `ByteEngram` de horizonte largo (N = 3, 5, 7, 10), con gating sigmoide por producto punto y SparseAdam deduplicado en GPU.

El entrenamiento se ejecuto en tres fases. La fase 1 (pretrain + cooldown WSD) alcanzo 79.573 pasos con 621,66 MiB vistos y una perdida de validacion BPB de 1,21779 (1,14155 con R=3 frente a 1,29758 con R=1). La fase 2 (SFT con mascara de respuesta) hizo 600 pasos con B=16 y lr=1,6e-4 sobre `llm-jp/magpie-sft-v1.0`, logrando 0,96499 Resp Val BPB. La fase 3 (DPO normalizado por longitud) hizo 120 pasos con 8 pares por paso y beta=0,12, obteniendo 0,83304 Chosen Val BPB. Los datos de entrenamiento provienen integramente de fuentes abiertas (`HuggingFaceFW/fineweb-2`, `wikipedia-ja` CC-BY-SA-3.0, codigo abierto y `llm-jp/magpie-sft-v1.0`), con 0,0% de datos sinteticos de LLM cerrados. Una innovacion destacable es la curriculum de bucle dinamico `[2, 2, 3, 2] -> [2, 3] -> [3]`, que elimina R=1 para evitar el colapso por atajo de un solo bucle.

## Capacidades

- Generacion de texto autoregresiva en japones e ingles a nivel de byte, sin tokenizer.
- Estructura conversacional japonesa: genera formas corteses `です・ます`, listas Markdown y delimitadores de parada `<|end|>`.
- Razonamiento multi-paso mediante bucle dinamico (hasta R=3 pasos internos por token).
- Memoria de n-gramas y skip-grams a nivel de palabra y byte via JointSparseEngram, con gating dependiente del contexto.
- Copia exacta de contexto cercano a traves del puente U-MES-KV de 128 slots con retardo (m' <= M - 2).
- Capacidad de continuacion de texto en modo base y de respuesta conversacional en modo chat (SFT + DPO).
- No se documenta soporte de tool calling, function calling, vision, audio ni agentes multi-paso externos.
- No se documenta modo thinking explicito ni etiquetas think.

## Casos de uso

- Investigacion arquitectonica reproducible: el modelo sirve como banco de pruebas para estudiar el impacto de tokenizer-free byte-level frente a BPE, MoE aux-loss-free y bucles dinamicos en modelos pequenos. Su codigo Rust/CUDA abierto permite replicar cada componente en una GPU de consumo.
- Experimentos de eficiencia Chinchilla: util para validar tecnicas de ahorro de FLOPs (2,54x en mini-8m, 1,66x en base-145m) y comparar curvas de perdida frente a baselines densos de igual escala.
- Generacion de texto en japones con estructura formal: el modelo produce respuestas corteses con `です・ます` y listas Markdown, adecuado para prototipos de generacion de plantillas o borradores en japones donde no se requiere conocimiento factual.
- Estudio de mecanismos de memoria dispersa: JointSparseEngram con skip-grams para particulas japonesas permite investigar como la memoria O(1) de n-gramas afecta a la perplejidad en idiomas con morfologia aglutinante.
- Evaluacion de DPO anti-bucle: los pares de preferencia de tres regimenes (anti-loop, relevancia al prompt, parada `<|end|>`) sirven como caso de estudio para alineacion en modelos pequenos.
- Prototipado de inferencia byte-level en streaming: la equivalencia exacta entre prefill y streaming byte a byte lo hace util para validar pipelines de decodificacion incremental sin tokenizer.
- Docencia y divulgacion: el modelo y su engine `galois-rs` permiten ilustrar un stack completo (DFA UTF-8, MoE, SparseAdam, RC-Muon) en un unico repositorio.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| Val BPB (Stage-1, R=3) | 1,14155 | vs. R=1: 1,29758; R=2: 1,14260 |
| Val BPB (Stage-1, R=1) | 1,29758 | colapso por atajo de un bucle |
| Resp Val BPB (Stage-2 SFT) | 0,96499 | 600 pasos, B=16, lr=1,6e-4 |
| Chosen Val BPB (Stage-3 DPO) | 0,83304 | 120 pasos, 8 pares/step, beta=0,12 |
| Eficiencia Chinchilla (FLOPs) | 2,54x @ mini-8m; 1,66x @ base-145m | frente a baselines densos iso-escala |
| Eficiencia wall-clock | 1,16x @ base-145m | GPU unica |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las metricas reportadas son de perplejidad (BPB) y eficiencia de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 5,6 GB y los pesos se publican en BF16, por lo que la inferencia completa requiere aproximadamente 5-6 GB de VRAM. Con cuantizacion a 8 bits o 4 bits (no publicada oficialmente) podria reducirse a ~2-3 GB.
- GPU recomendadas: el autor entreno en una RTX 5060 Ti de 16 GB; para inferencia son suficientes GPUs consumer con 8 GB o mas (RTX 3060 8GB, RTX 4060, RTX 4090). GPUs de datacenter (A100, H100) no son necesarias.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 8 GB de VRAM en BF16.
- Opciones de despliegue: el engine oficial es `galois-rs` (Rust + CUDA, binario `galois_02_runner` con subcomandos `chat` y `sample`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. El modelo procesa 1,0 B/step en streaming byte a byte; con `--best-of 8` en modo chat el coste se multiplica por 8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Galois-02 | 262,28M totales / 134,35M activos | no disponible | Byte-level tokenizer-free + MoE + SparseEngram | Apache-2.0 | Hugging Face + GitHub |
| Galois-01 | no disponible | no disponible | Predecesor de la misma linea | no disponible | Hugging Face |
| Galois-00 | no disponible | no disponible | Predecesor de la misma linea | no disponible | Hugging Face |

No se dispone de datos de modelos comparables de terceros en la informacion proporcionada. La comparativa mas directa es con los predecesores de la propia linea Galois (galois-00 y galois-01), de los que no se detallan parametros ni metricas en la model card.

## Limitaciones y advertencias

- Conocimiento factual no fiable: el preentrenamiento se detuvo en 621,66 MiB vistos (~5% del presupuesto Chinchilla optimo para 262,3M de parametros), por lo que preguntas enciclopedicas o de conocimiento del mundo no estan memorizadas de forma fiable. El autor lo describe explicitamente como hito arquitectonico y de sistemas, no como asistente factual.
- Riesgo de alucinacion elevado en tareas de conocimiento: al no haber memorizado hechos, el modelo puede generar contenido plausible pero incorrecto.
- Sesgos conocidos: no documentados en la model card; al entrenarse sobre fineweb-2, wikipedia-ja y codigo abierto, heredara los sesgos de esas fuentes.
- Limitaciones de idioma: solo japones e ingles; no se garantiza calidad en otros idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero los datos de entrenamiento incluyen `wikipedia-ja` CC-BY-SA-3.0, lo que puede requerir atribucion segun el uso.
- Caveat de produccion: el modelo es una preview (`base-145m` Preview) con solo 37 descargas y 0 likes; el engine `galois-rs` requiere compilacion propia con `cargo build --release --features cuda`. No hay soporte documentado en servidores de inferencia estandar (vLLM, TGI, llama.cpp).
- Dependencia de checkpoint companion: el modo chat requiere adjuntar el archivo `.engram` de JointSparseEngram-34M; sin el, el comportamiento puede degradarse.
- Parada de generacion: depende del delimitador `<|end|>` aprendido en DPO; fuera de distribucion puede no detenerse correctamente.

## Enlaces

- Hugging Face: https://huggingface.co/mikan-919/galois-02
- Repositorio de codigo: https://github.com/mikan-919/galois
- Predecesor galois-00: https://huggingface.co/mikan-919/galois-00
- Predecesor galois-01: https://huggingface.co/mikan-919/galois-01
- Paper RC-Muon (Zenodo): https://doi.org/10.5281/zenodo.25423793
- Dataset SFT: https://huggingface.co/datasets/llm-jp/magpie-sft-v1.0
- Dataset pretrain: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
