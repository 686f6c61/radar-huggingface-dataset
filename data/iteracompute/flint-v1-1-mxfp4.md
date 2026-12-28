# IteraCompute/flint-v1.1-MXFP4

## Resumen

IteraCompute/flint-v1.1-MXFP4 es una versión cuantizada en OCP MXFP4 del modelo RecursiveSI/flint-v1.1, un modelo de lenguaje de tipo MoE disperso (sparse MoE) con 39.800 millones de parámetros totales y 2.500 millones activos, diseñado específicamente para tareas de razonamiento, programación y agentes de tipo SWE-agent. Lo desarrolla IteraCompute a partir del modelo base de RecursiveSI, con licencia Apache 2.0, y está pensado para reducir el peso del checkpoint BF16 original (74,11 GiB) hasta 22,24 GiB (-70,0%), permitiendo su despliegue en una única GPU de 32 GB como la RTX 5090.

La arquitectura subyacente es un transformer MoE de 49 capas con atención estándar y mezcla de expertos dispersa, con 150.000 tokens de vocabulario. El proceso de cuantización emplea el formato abierto OCP MXFP4 con bloques de 32 pesos y escalas E8M0 seleccionadas mediante búsqueda MSE de tres candidatos, alcanzando una SQNR media de 19,027 dB. Se preservan en BF16 nativo todos los módulos sensibles: las 49 capas de self-attention, los expertos compartidos, los routers MoE, los embeddings, el lm_head y todas las RMSNorms.

El modelo es relevante ahora porque permite ejecutar un MoE de casi 40.000 millones de parámetros en hardware de consumo de gama alta (RTX 5090 de 32 GB) y en GPUs AMD con ROCm, manteniendo un rendimiento declarado de 76,6% en SWE-bench Verified, 64,5% en Terminal-Bench 2.1 y 91,5% en SWE-bench Pro v2. Está optimizado para vLLM y ofrece compatibilidad con Marlin W4A16 en Ampere y Hopper, además de soporte nativo en Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (sparse MoE), 49 capas, clase FlintForCausalLM |
| Parametros totales | 39,8B |
| Parametros activos | 2,5B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | OCP MXFP4 (w4a16, group_size=32, escalas E8M0), BF16 nativo en modulos sensibles; build hermana NVFP4 disponible |
| Idiomas soportados | Ingles (en), chino (zh), multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (5 shards, 72.836 tensores), libreria vllm; compatible con compressed-tensors |

## Arquitectura y entrenamiento

El modelo base RecursiveSI/flint-v1.1 es un transformer MoE disperso de 49 capas con 39,8B de parámetros totales y 2,5B activos por token, clase FlintForCausalLM, con vocabulario de 150.000 tokens. La arquitectura incluye self-attention estándar con q_norm, k_norm y softmax_offset, expertos compartidos (shared_expert) y routers MoE (mlp.gate) que determinan el enrutamiento disperso. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; estos datos no están disponibles en la información proporcionada.

La innovación técnica destacable de esta ficha es el proceso de cuantización: sobre las 36.102 proyecciones lineales 2D del modelo se aplica OCP MXFP4 con micro-bloques de 32 pesos, buscando entre tres candidatos de escala E8M0 (E_base - 1, E_base, E_base + 1) el que minimiza el error cuadrático medio. El resultado es una SQNR media de 19,027 dB (mínima de 17,35 dB, RMSE aproximado del 11,19%). Se protegen en BF16 nativo todas las capas de self-attention (q, k, v, o proj), los expertos compartidos, los routers MoE, los embeddings de 150K, el lm_head y todas las RMSNorms. El checkpoint ocupa 22,24 GiB (23,88 GB) distribuidos en 18,76 GiB de proyecciones cuantizadas y 3,46 GiB de módulos BF16 preservados, en 5 shards con 72.836 tensores. La cuantización se construyó desde el commit fijado db1fdc0fbffecf3b1df4fa2b0d44b75e5237e469 con validación estructural (validate_artifact.py), SHA256SUMS y quantization-run.json.

## Capacidades

- Generación de texto y conversación multi-turno en inglés, chino y otros idiomas (multilingüe).
- Razonamiento y resolución de problemas complejos, orientado a tareas de tipo reasoning.
- Generación y edición de código, con especialización en tareas de SWE-agent (resolución de issues en repositorios).
- Ejecución de tareas de agente multi-paso en entornos de terminal y línea de comandos (Terminal-Bench).
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible; el pipeline es text-generation y la librería vllm.
- Capacidades de agente y razonamiento multi-paso: sí, según los tags swe-agent y reasoning y los benchmarks SWE-bench y Terminal-Bench.
- Modo de razonamiento extendido (thinking): no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible; el modelo es text-generation.
- Enrutamiento MoE disperso con expertos compartidos, que reduce el coste de inferencia a 2,5B parámetros activos.

## Casos de uso

- Resolución automática de issues en repositorios (SWE-agent): el modelo está entrenado y evaluado para SWE-bench Verified (76,6%) y SWE-bench Pro v2 (91,5%), por lo que puede integrarse en pipelines que reciben un issue de GitHub, exploran el repositorio y generan un parche. Su ventana de contexto no está documentada, pero el diseño de agente multi-paso encaja con flujos de varias iteraciones.
- Automatización de tareas en terminal: con 64,5% en Terminal-Bench 2.1, es adecuado para agentes que ejecutan comandos, interpretan salidas y corrigen errores en entornos shell, por ejemplo en tareas de DevOps o administración de sistemas.
- Asistente de programación en producción: puede integrarse en pipelines de CI/CD para revisión de código, generación de tests o corrección de fallos, con tool calling si el entorno lo soporta y despliegue en vLLM para servir peticiones concurrentes.
- Atención al cliente multilingüe: soporta inglés, chino y otros idiomas, y su naturaleza conversacional permite gestionar diálogos multi-turno; la longitud de contexto no está disponible, por lo que la planificación debe validarse con el modelo base.
- Generación de código en entornos con GPU limitada: al ocupar 22,24 GiB, puede desplegarse en una RTX 5090 de 32 GB o en GPUs AMD con ROCm, lo que permite servir un MoE de 39,8B en infraestructura de consumo o estaciones de trabajo.
- Evaluación y benchmarking de agentes: el checkpoint cuantizado sirve para medir el impacto de MXFP4 frente a BF16 en tareas de SWE-bench y Terminal-Bench, con la build NVFP4 como alternativa de mayor fidelidad en Blackwell.
- Despliegue en clústeres con GPUs Ampere/Hopper: compatible con Marlin W4A16, permite servir el modelo en A100 o H100 con un solo nodo y menor huella de memoria que el BF16 original.

## Benchmarks y rendimiento

Los datos de benchmarks disponibles corresponden al modelo base RecursiveSI/flint-v1.1, no a una evaluación independiente de esta build cuantizada. La model card declara los siguientes resultados del modelo base:

| Benchmark | Resultado (modelo base) |
|---|---|
| SWE-bench Verified | 76,6% |
| Terminal-Bench 2.1 | 64,5% |
| SWE-bench Pro v2 | 91,5% |

No se han publicado resultados de benchmarks específicos de la versión MXFP4 en la información disponible. La fidelidad de la cuantización se reporta como SQNR media de 19,027 dB (mínima 17,35 dB) sobre las proyecciones lineales.

## Requisitos de hardware

- VRAM estimada para inferencia: 22,24 GiB de pesos (23,88 GB) en MXFP4; el BF16 original requiere 74,11 GiB. El espacio adicional para KV cache y activaciones no está documentado.
- GPU recomendadas: 1x RTX 5090 de 32 GB (Blackwell, con Marlin y ROCm), 1x L40S de 48 GB para la build NVFP4, y GPUs Ampere/Hopper (A100/H100) mediante Marlin W4A16; el BF16 requiere 1-2x 80 GB A100/H100 o 2x 48 GB.
- Cabe en GPU de consumo: sí, en RTX 5090 de 32 GB; no se indica compatibilidad con GPUs de 24 GB.
- Opciones de despliegue: vLLM (librería declarada), compressed-tensors, Marlin W4A16 en Ampere/Hopper, soporte nativo en Blackwell y AMD ROCm. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCompute/flint-v1.1-MXFP4 (esta ficha) | 39,8B totales / 2,5B activos | no disponible | SQNR 19,027 dB; base: 76,6% SWE-bench Verified | Apache 2.0 | Hugging Face, vLLM, 22,24 GiB |
| RecursiveSI/flint-v1.1 (BF16) | 39,8B totales / 2,5B activos | no disponible | 76,6% SWE-bench Verified, 64,5% Terminal-Bench 2.1 | Apache 2.0 | Hugging Face, 74,11 GiB |
| IteraCompute/flint-v1.1-NVFP4 | 39,8B totales / 2,5B activos | no disponible | SQNR ~+1,4 dB superior a MXFP4 (group_size=16, escalas FP8-E4M3) | Apache 2.0 | Hugging Face, ~23,3 GiB |

No se dispone de información sobre otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización MXFP4 introduce pérdida de fidelidad: SQNR media de 19,027 dB y RMSE aproximado del 11,19% en las proyecciones lineales, lo que puede degradar tareas sensibles a precisión numérica.
- Los benchmarks declarados (SWE-bench Verified, Terminal-Bench 2.1, SWE-bench Pro v2) corresponden al modelo base BF16; no hay evaluación publicada de esta build cuantizada.
- La longitud de contexto no está documentada, lo que limita la planificación de casos de uso con ventanas largas.
- El soporte de tool calling y function calling no está confirmado explícitamente en la información disponible.
- Los idiomas documentados son inglés, chino y multilingüe; el rendimiento en otros idiomas no está verificado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la build cuantizada deben verificarse contra los términos del repositorio original.
- El despliegue requiere vLLM o compressed-tensors; no se documentan alternativas como llama.cpp u Ollama.
- Riesgo de alucinación y sesgos: no se han publicado análisis específicos en la información disponible.
- El recuento de parámetros está marcado como no verificado en los metadatos de Hugging Face; no se deben inferir tamaños de pesos ni VRAM a partir de él.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/IteraCompute/flint-v1.1-MXFP4
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Build NVFP4 hermana: https://huggingface.co/IteraCompute/flint-v1.1-NVFP4
- Colección de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Sitio de IteraCompute (modelos): https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
