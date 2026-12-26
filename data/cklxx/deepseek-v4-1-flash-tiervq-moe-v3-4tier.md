# cklxx/DeepSeek-V4.1-Flash-TierVQ-MoE-v3-4Tier

## Resumen

DeepSeek-V4.1-Flash-TierVQ-MoE-v3-4Tier es una cuantización experimental del modelo DeepSeek-V4.1-Flash, un transformer MoE de 552.000 millones de parámetros activos de 279,15 GiB en formato nativo MXFP4. El checkpoint lo publica el usuario cklxx (sin vinculación declarada con DeepSeek) y aplica una técnica propia denominada TierVQ-MoE v3: una pirámide estática de cuatro niveles con cuantización vectorial (VQ) Hadamard en 4D y 8D que reduce el peso a 114,43 GiB (2,44x de compresión).

El objetivo es permitir la inferencia del modelo de 552B en hardware mucho más ajustado: una estación de trabajo con 128 GB de memoria unificada o dos GPU H20, sin caché LRU dinámica ni swapping a NVMe. La arquitectura mantiene las 40 capas MoE con un reparto uniforme por capa de 24 expertos "calientes" en MXFP4 nativo, 80 en Warm-2.0b, 136 en Warm-1.5b y 144 en Cold-1.0b, totalmente compatibles con el checkpoint base.

La relevancia actual reside en el uso de destilación offline de 615.000 tokens únicos del profesor exacto (filtrada con n-gramas frente a benchmarks) y en la existencia de un motor de inferencia C++/CUDA SM90 (`ummInfer`). La licencia es MIT, lo que facilita su uso y estudio, aunque el autor no ha publicado información sobre idiomas ni sobre soporte de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas) con pirámide estática de 4 niveles y cuantización vectorial Hadamard 4D/8D; MLA y Hyper-Connections del modelo base |
| Parametros totales | 552B (modelo base) — parámetros activos no disponibles |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4.25b MXFP4 nativo (Hot), 2.00b Hadamard 4D-VQ (Warm-2.0b), 1.50b Hadamard 8D-VQ (Warm-1.5b), 1.00b Hadamard 8D-VQ (Cold-1.0b) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (checkpoint propio con codebooks `tiervq.codebook_{warm20,warm15,cold10}` y tensores `tiervq_tier_order`) |

## Arquitectura y entrenamiento

El checkpoint base DeepSeek-V4.1-Flash es un MoE de 552B parámetros nativo en MXFP4, con bloques de atención MLA y Hyper-Connections. Esta versión no entrena desde cero, sino que aplica un esquema de cuantización estática denominado TierVQ-MoE v3: cada una de las 40 capas MoE ordena sus 384 expertos por distorsión de Fisher de segundo orden intra-capa y los asigna a cuatro niveles fijos. El nivel Hot conserva 24 expertos en MXFP4 4.25b sin modificar; Warm-2.0b cuantiza 80 expertos a 2.00b con VQ Hadamard 4D; Warm-1.5b cuantiza 136 a 1.50b con VQ Hadamard 8D (12 bits empaquetados, codebook de 4096); y Cold-1.0b cuantiza 144 a 1.00b con VQ Hadamard 8D y codebook de 256 entradas. La ordenación por capa se guarda en `layers.{l}.ffn.tiervq_tier_order` como vector `int32` de longitud 384. Los expertos compartidos, MLA, router, Hyper-Connections, RMSNorm y escalas por experto se funden en tensores nativos MXFP8/BF16/F32, por lo que la cuantización solo afecta a los bancos de expertos enrutados.

El ajuste de los niveles se realizó mediante destilación offline sobre 615.000 tokens únicos generados por el profesor exacto de 552B; se filtran 24-gramas frente a los benchmarks para evitar contaminación. Los codebooks son universales por nivel y las `gammas` de los expertos van plegadas en `w2_s`, reduciendo el coste de despliegue. El resultado declarado es una compresión 2,44x (de 279,15 GiB a 114,43 GiB) sin bytes adicionales de caché ni de almacenamiento temporal.

## Capacidades

- Generación de texto y razonamiento complejo heredados del modelo base; no se documentan capacidades específicas adicionales en esta versión.
- Código y matemáticas (el autor evalúa KL en dominios Code, Instruct y Math frente al profesor).
- Tool calling y function calling: no documentado en la información disponible.
- Razonamiento multi-paso y agentes: no documentado; el autor declara resultados en MMLU-500.
- Multilingüe: no disponible.
- Capacidades especiales: cuantización selectiva de expertos por nivel, sin pensar explícitamente; el autor no declara "thinking mode".
- Restricción importante: las tablas opcionales `engram.embed.{weight,scale}` (~203 GB) no se incluyen.

## Casos de uso

- Investigación de cuantización de MoE extremos: el checkpoint documenta la pirámide estática de cuatro niveles y los codebooks 4D/8D, por lo que sirve como material de referencia para estudiar el equilibrio entre tamaño y fidelidad de expertos enrutados.
- Despliegue en workstation de 128 GB de memoria unificada: la compresión a 114,43 GiB permite ejecutar el modelo en una sola máquina con memoria unificada sin caché LRU ni swapping a NVMe.
- Inferencia con 2× H20: el autor declara que el checkpoint cabe en dos GPU H20 de 96 GB, lo que abre el uso del modelo de 552B en infraestructura con menor huella que la requerida por el MXFP4 exacto.
- Benchmarking de robustez de cuantización: las métricas de KL en cuatro dominios (Code, Instruct, Math y WikiText-4K) permiten medir el impacto de la cuantización frente al profesor exacto.
- Evaluación de motores C++/CUDA SM90: el autor ha integrado un motor `ummInfer` (PR #9) que consume este layout; útil para validar kernels específicos de VQ Hadamard.
- Destilación y ajuste de modelos derivados: los codebooks universales y el fondo de expertos cuantizados facilitan experimentos de ajuste ligero (por ejemplo, LoRA sobre el nivel Hot) manteniendo el resto congelado.
- Uso académico en entornos sin clúster de gran tamaño: la licencia MIT y el formato safetensors permiten inspeccionar pesos y reproducir la asignación de niveles.

## Benchmarks y rendimiento

| Modelo | Tamaño | KL 4 dominios ↓ | Top-1 4 dominios ↑ | WikiText-4K PPL ↓ | Code KL ↓ | Instruct KL ↓ | Math KL ↓ | MMLU-500 ↑ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Exact 552B MXFP4 (profesor) | 279,15 GiB | 0,0000 | 100,00% | 2,9657 | 0,0000 | 0,0000 | 0,0000 | 83,60% |
| v1 Static 2-Tier (K=64) | 111,10 GiB | 0,2705 | 81,94% | 3,2860 | 0,2382 | 0,3573 | — | 76,80% |
| v2 Static 3-Tier (164K destil.) | 114,89 GiB | 0,2064 | 84,57% | 3,1736 | 0,1153 | 0,2004 | 0,1609 | 75,00% |
| **v3 Static 4-Tier (615K destil.)** | **114,43 GiB** | **0,1745** | **85,99%** | **3,0708** | **0,0959** | **0,1654** | **0,1371** | **77,80%** |

Según el autor, v3 reduce la KL de 4 dominios en un 15,5% respecto a v2 con 0,46 GiB menos de tamaño, reduce la brecha de WikiText-4K frente al profesor exacto de +0,208 a +0,105 y alcanza el 93,1% del rendimiento MMLU del profesor con el 41,0% del tamaño. Sobre la frontera de Pareto estática (33–279 GiB), 0,1745 KL equivaldría a un modelo sin entrenamiento de ~178 GiB. No hay números adicionales de benchmarks generales (HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 114,43 GiB de pesos en su layout cuantizado, más activaciones y buffers de KV no cuantificados.
- Estación de trabajo con 128 GB de memoria unificada: cabe según el autor, sin LRU ni NVMe.
- 2× H20 (96 GB cada una): compatible según el autor.
- 2× A100 80 GB: 160 GB totales disponibles; el modelo (114,43 GiB más activaciones) requeriría particionado de capas y activaciones ajustadas, no confirmado por el autor.
- H100 80 GB: no cabe en una sola GPU (el checkpoint pesa 114,43 GiB).
- GPU de consumo (RTX 4090 24 GB, etc.): no cabe; sería necesario sharding entre varias tarjetas, swapping o cuantización adicional, y las tablas VQ deben residir en memoria.
- Opciones de despliegue: motor `ummInfer` (C++/CUDA SM90) con el PR #9 del autor. vLLM, llama.cpp, Ollama y TGI no se mencionan en la información disponible para este layout VQ.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Tamaño en disco | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash (exacto) | 552B MoE | no disponible | no disponible | 279,15 GiB (MXFP4) | Profesor; referencia de calidad (MMLU 83,60%) |
| TierVQ-MoE v3 (este) | 552B MoE | no disponible | MIT | 114,43 GiB | MMLU 77,80%; 4 niveles estáticos |
| TierVQ-MoE v2 | 552B MoE | no disponible | MIT | 114,89 GiB | 3 niveles; MMLU 75,00% |
| TierVQ-MoE v1 | 552B MoE | no disponible | MIT | 111,10 GiB | 2 niveles con K=64; MMLU 76,80% |

No se dispone de comparativas con otras cuantizaciones estándar (AWQ, GPTQ, GGUF) del mismo modelo base en la información suministrada.

## Limitaciones y advertencias

- El checkpoint excluye las tablas `engram.embed.{weight,scale}` (~203 GB), por lo que el modelo resultante no reproduce el comportamiento completo de DeepSeek-V4.1-Flash si dichas tablas son necesarias para el prompt o el flujo previsto.
- Pérdida de fidelidad frente al profesor exacto: la brecha de WikiText-4K aumenta +0,105, la KL de 4 dominios es 0,1745 y el MMLU cae 5,80 puntos porcentuales (de 83,60% a 77,80%).
- Dependencia de un layout de pesos no estándar: los tensores `tiervq_*` y los codebooks no son compatibles con cargadores estándar de Hugging Face; se necesita el motor `ummInfer` u otro que implemente la VQ Hadamard 4D/8D.
- La cuantización vectorial introduce aproximaciones no uniformes por experto; la asignación de niveles (por Fisher output distortion) es fija y no se adapta en tiempo de inferencia, lo que penaliza patrones de enrutamiento distintos a los vistos en la destilación.
- La destilación se realizó sobre 615.000 tokens únicos; los dominios no cubiertos en esa mezcla son los más expuestos a degradación (código y matemáticas muestran KL residual de 0,0959 y 0,1371).
- El modelo está publicado por un autor individual y las descargas y los likes son 0 en el momento de la consulta; conviene validar el comportamiento en los casos de uso propios antes de producción.
- Licencia MIT sobre el checkpoint; se debe respetar la licencia del modelo base DeepSeek-V4.1-Flash (no disponible en la información extraída) y cualquier término adicional de DeepSeek al redistribuir o desplegar.
- No hay datos publicados de sesgos, idiomas soportados ni capacidad multilingüe en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/cklxx/DeepSeek-V4.1-Flash-TierVQ-MoE-v3-4Tier
- Repositorio GitHub del autor (TierVQ-MoE): https://github.com/cklxx/tiervq-moe
- Motor de inferencia `ummInfer` (PR #9): https://github.com/thinkseek/ummInfer/pull/9
- Modelo base (referencia): https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
