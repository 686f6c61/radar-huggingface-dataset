# idemcore-dev/DeepSeek-V4-Flash-Idemcore-QAT

## Resumen

DeepSeek-V4-Flash-Idemcore-QAT es una cuantizacion QAT (quantization-aware training) publicada por idemcore-dev sobre el modelo base deepseek-ai/DeepSeek-V4-Flash. Su rasgo diferencial no es una mejora de capacidades, sino la reproducibilidad bit a bit: el autor documenta inferencia determinista con 0 ULP (salida identica en tres ejecuciones) sobre AMD Instinct MI300X de 192 GB, junto con recibos criptograficos SHA-256 y un verificador publico offline de los 45 shards de pesos.

El modelo conserva la arquitectura del base: un Mixture-of-Experts hibrido con Compressed Sparse Attention y Hyper-Connections, 43 capas principales mas 1 capa de Multi-Token Prediction, 256 expertos enrutados con top-6 activo y 1 experto compartido. Suma 290,94B parametros totales (284,5B en el LM de 43 capas y 6,44B en la capa MTP) con aproximadamente 13B activos por token.

Es relevante ahora porque propone un marco verificable de pesos abiertos para investigacion no comercial: reduce el pico de VRAM de 148,30 GiB a 125,62 GiB respecto al baseline oficial, a cambio de un incremento de perplejidad de +12,58% en WikiText-2. Ademas, la verificacion cruzada entre fabricantes (AMD frente a NVIDIA) no se reclama, ya que un modelo de 291B en FP8 excede los 80 GB de una H100 individual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts hibrida: Compressed Sparse Attention + Hyper-Connections (`DeepseekV4ForCausalLM`), 43 capas principales + 1 capa MTP, 256 expertos enrutados, top-6 activo + 1 experto compartido, 3 capas con enrutamiento hash |
| Parametros totales | 290,94B (284,5B LM de 43 capas + 6,44B MTP) |
| Parametros activos | ~13B por token |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | QAT; pesos publicados en FP8 (`e4m3` + `ue8m0` con bloques de 128) |
| Idiomas soportados | Ingles, chino, vietnamita y multilingue (etiquetas: en, zh, vi, multilingual) |
| Licencia | MIT (heredada de deepseek-ai/DeepSeek-V4-Flash); publicacion marcada como non-commercial research |
| Formato de pesos | safetensors (45 shards, 69.187 tensores, 292,51 GB) + `config.json` y tokenizador |

## Arquitectura y entrenamiento

El modelo es una derivacion cuantizada del checkpoint `deepseek-ai/DeepSeek-V4-Flash`, revision `60d8d70770c6776ff598c94bb586a859a38244f1`, con `base_model_relation: quantized`. La arquitectura combina atencion dispersa comprimida (Compressed Sparse Attention) con Hyper-Connections en un esquema MoE de 256 expertos enrutados, de los que se activan 6 mas un experto compartido por token; tres capas emplean enrutamiento mediante hash. Se anaden 43 capas de lenguaje y una capa de Multi-Token Prediction de 6,44B parametros.

No se proporcionan detalles sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO. La innovacion documentada se centra en el proceso de cuantizacion y verificacion: QAT derivado del base, empaquetado de pesos FP8 en bloques de 128, y un flujo de repetibilidad 0-ULP. El autor publica un preprint titulado "Idemcore Proof-of-Training: Bit-Identical LLM Training across GPU Vendors, with Live Cross-Vendor Mid-Training Checkpoint Handoff" junto con recibos criptograficos (cadena SHA-256 canonica sobre logits de prefill y decodificacion greedy en cuatro prompts: tecnico en ingles, arquitectura MoE, codigo Python y vietnamita).

## Capacidades

- Generacion de texto autoregresiva con pipeline `text-generation` y libreria `transformers`.
- Razonamiento y generacion de codigo, respaldados por los prompts de verificacion publicados (analisis de arquitectura MoE y ejemplo de SHA-256 en Python).
- Capacidad multilingue en ingles, chino y vietnamita, con evaluacion explicita en vietnamita en los recibos de verificacion.
- Decodificacion greedy determinista bit a bit (0 ULP) en ejecuciones repetidas sobre una misma GPU.
- Multi-Token Prediction mediante capa MTP dedicada, orientada a inferencia especulativa.
- Integridad verificable offline mediante `verification_manifest.json` y Merkle SHA-256 de los 45 shards.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`) y despliegue con librerias Hugging Face.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni uso agente.

## Casos de uso

- Reproduccion academica de resultados de LLM: el modelo permite repetir inferencias con salida identica en tres ejecuciones y comparar recibos SHA-256, lo que es util en articulos que necesiten resultados replicables por terceros.
- Auditoria de integridad de pesos en entornos aislados: el script de verificacion offline compara los hashes de los 45 shards con `verification_manifest.json`, valido para validar descargas en infraestructura sin red.
- Investigacion sobre cuantizacion QAT y cuantizacion FP8: la perplejidad publicada (5,3579 frente a 4,7592 del baseline) sirve como referencia cuantitativa del coste de calidad de la compresion.
- Estudios de reproducibilidad entre ejecuciones y fabricantes: el material permite reproducir el experimento 0-ULP en MI300X y documentar la ausencia de garantia en configuraciones NVIDIA de 80 GB.
- Experimentos de decodificacion especulativa con Multi-Token Prediction: la capa MTP de 6,44B y los ~13B activos hacen viable analizar ganancias de throughput en MoE disperso.
- Evaluacion comparativa de perplejidad: uso del checkpoint como variante comprimida en tablas de WikiText-2 junto al modelo oficial, con datos de VRAM pico medidos.
- Analisis multilingue en chino y vietnamita: prompts bilingues incluidos en los recibos permiten validar el comportamiento multilingue de la version cuantizada.

## Benchmarks y rendimiento

Evaluacion independiente sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`, split test, 32 secuencias x 256 tokens = 8.160 tokens desplazados) en AMD Instinct MI300X 192GB:

| Variante | PPL test WikiText-2 | Delta frente al baseline | VRAM pico | Repetibilidad 0-ULP |
|---|---:|---:|---:|---|
| Baseline oficial `deepseek-ai/DeepSeek-V4-Flash` | 4,7592 | — | 148,30 GiB | — |
| `DeepSeek-V4-Flash-Idemcore-QAT` | 5,3579 | +0,5987 (+12,58%) | 125,62 GiB | PASS (3/3 identicas) |

Recibos publicados: SHA-256 de la cadena de logs canonica en 3 repeticiones `fb177d76e2fca7bff58587f988583b44a4d334d8333558ffe889989d3dd0a8b8` y Merkle SHA-256 de los 45 shards `d7a51cc4589c9a11317e6f218bff8f9c18dd16c0d0b9c7a81bf2e23842c2ffd8`. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 125,62 GiB de pico en verificacion (frente a 148,30 GiB del baseline oficial, 22,68 GiB menos) con los pesos FP8 en memoria.
- GPU recomendadas: AMD Instinct MI300X de 192 GB, unica plataforma donde el autor ha verificado el modelo.
- Consumidor: no cabe en GPU de consumo. El checkpoint tiene 290,94B parametros totales y el repositorio ocupa 94,5 GB en disco; una H100 de 80 GB no permite una instalacion single-GPU de 291B en FP8, segun indica la propia model card.
- Despliegue: libreria `transformers`; el autor no detalla configuraciones con vLLM, TGI, llama.cpp, Ollama ni SGLang.
- Latencia y throughput: no disponibles en la informacion proporcionada. Los recibos cubren solo igualdad bit a bit de logits y tokens greedy, no rendimiento temporal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Dato comparativo |
|---|---|---|---|---|---|
| `deepseek-ai/DeepSeek-V4-Flash` (baseline) | 290,94B totales, ~13B activos | No disponible | MIT | Hugging Face | PPL WikiText-2 4,7592; VRAM pico 148,30 GiB |
| `DeepSeek-V4-Flash-Idemcore-QAT` | 290,94B totales, ~13B activos | No disponible | MIT (uso investigacion no comercial) | Hugging Face (0 descargas, 0 likes) | PPL 5,3579; VRAM pico 125,62 GiB; 0-ULP PASS 3/3 |
| Otros modelos de ~15-30B activos tipo MoE | No disponible | No disponible | No disponible | No disponible | No se aportan alternativas comparables en la informacion |

La unica comparativa con datos es lamisma familia de DeepSeek-V4-Flash: la variante Idemcore intercambia 0,5987 puntos de perplejidad por una reduccion de 22,68 GiB de VRAM y determinismo bit a bit. No hay datos de benchmarks comparativos con modelos de terceros.

## Limitaciones y advertencias

- Degradacion de calidad cuantificable: +12,58% de perplejidad en WikiText-2 frente al baseline; no hay verificacion en benchmarks de generacion que cubran codigo, matematicas o razonamiento.
- Determinismo 0-ULP solo demostrado en AMD Instinct MI300X 192GB; la comparacion cruzada AMD-NVIDIA no se reclama porque una verificacion single-GPU de 291B excede los 80 GB de una H100.
- La model card lleva la etiqueta `non-commercial-research` y el autor restringe la publicacion a investigacion y evaluacion no comercial, aunque la licencia heredada sea MIT; esta ambiguedad debe resolverse antes de un despliegue productivo.
- Evaluacion limitada a 8.160 tokens desplazados de WikiText-2 y a cuatro prompts de verificacion; no es una evaluacion amplia de capacidades.
- Riesgo de alucinacion no cuantificado en la informacion disponible; no se documentan acciones de mitigacion ni ajuste por RLHF/DPO.
- Sesgos conocidos y limitaciones por idioma: no documentados. El soporte de vietnamita solo se comprueba con un prompt de verificacion.
- Longitud de contexto no disponible, lo que impide planificar escenarios de contexto largo; el material no menciona atencion de ventana larga ni limites efectivos.
- Repositorio con 0 descargas y 0 likes en el momento del registro; el ecosistema de soporte (clientes, configuraciones listas, kernels) es practicamente inexistente.
- Requisitos de memoria de triple digito en GiB excluyen estaciones de trabajo convencionales y hacen inviable la inferencia en un unico acelerador de 80 GB.
- El proceso de verificacion depende de `verification_manifest.json` y del script publicado; no se documenta si el tokenizador y `config.json` estan cubiertos por el Merkle.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/idemcore-dev/DeepSeek-V4-Flash-Idemcore-QAT
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash
- Coleccion de pesos abiertos verificables: https://huggingface.co/collections/idemcore-dev/idemcore-verifiable-0-ulp-open-weights-6b34e152d01a649fa489d5d3
- Preprint v1.0 (DOI): https://doi.org/10.5281/zenodo.25773216
- Registro Zenodo: https://zenodo.org/records/25773216
- Verificador publico y recibos criptograficos: https://github.com/idemcore/idemcore-verifier/tree/main/proof-of-training
