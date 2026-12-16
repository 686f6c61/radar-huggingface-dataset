# Aitherium/AitherApex-552B-1214-MixedImatrix-Full384

## Resumen

AitherApex-552B-1214-MixedImatrix-Full384 es una compresion cuantizada de precision mixta del modelo DeepSeek-V4.1-Flash-1214 (arquitectura MoE de 552B parametros), publicada por Aitherium en formato GGUF. El objetivo es reducir el peso del modelo original (~1.100 GB en BF16) hasta 249,56 GB sin podar ningun experto enrutado (384/384 por capa), manteniendo una calidad util para despliegue local sobre hardware con 64 GB de RAM y streaming NVMe.

La cuantizacion combina expertos enrutados en tres precisiones (35.383 en PTQ1_0 a 1,125 bpw, 9.219 en PTQ2_0 a 2,125 bpw y 1.478 en MXFP4 sin perdida a 4,25 bpw) seleccionados mediante imatrix y un problema de mochila multiple (MCKP), junto con tablas Engram en IQ4_NL (110,60 GB). El repo esta pensado para el servidor nativo en Rust `awzeal-d` con motor de slabs CUDA/NVMe.

Su relevancia radica en que ofrece una alternativa de bajo peso a las cuantizaciones vectoriales de Unsloth, priorizando kernels `dp4a` y streaming determinista en lugar de KLD minimo absoluto. El autor reconoce que Unsloth UD-IQ1_M obtiene mejor KLD (0,1093 frente a 0,2748) al mismo tamano, aunque esta variante prioriza compatibilidad de hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) derivada de DeepSeek-V4.1-Flash-1214 |
| Parametros totales | 552B (denominacion del modelo; no se detalla desglose en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | PTQ1_0 (1,125 bpw), PTQ2_0 zero-balanced (2,125 bpw), MXFP4 (4,25 bpw), IQ4_NL (tablas Engram), formato contenedor TYPE_LB2_BIN v3 |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | GGUF (shards part-00..part-08 y part-00..part-02) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, un transformer MoE con 384 expertos enrutados por capa. Esta publicacion no entrena un modelo nuevo, sino que aplica una cuantizacion post-entrenamiento (PTQ) con seleccion por imatrix: cada experto se asigna a PTQ1_0, PTQ2_0 o MXFP4 mediante un problema de mochila multiple (MCKP) guiado por importancia de pesos. El resultado se empaqueta en el contenedor `TYPE_LB2_BIN` v3 con la bandera `LB2_FLAG_MIXED_FMT`.

La innovacion tecnica principal es el "zero-balanced PTQ2_0": la version v1 mapeaba aproximadamente el 11,5% de los ceros exactos nativos de MXFP4 a `+1`, generando un sesgo DC de rango 1 de 60x y un KLD de 3,26. La v2 corrige esto con hashing determinista `{-1, +1}` y ponderacion imatrix con amortiguacion `sqrt`, reduciendo el KLD un 40,3% frente a PTQ1_0 puro. Las tablas Engram en IQ4_NL (110,60 GB) sustituyen a Q8_0 (208,90 GB) con una diferencia de KLD de +0,00018, estadisticamente indistinguible dentro del error estandar de ±0,0085. No se detallan datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento y respuesta a instrucciones heredados del modelo base DeepSeek-V4.1-Flash-1214.
- Soporte de tool calling y function calling: no confirmado en la model card; depende del modelo base.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente.
- Capacidades multilingues limitadas a en y zh segun los metadatos.
- Capacidades especiales (vision, audio, thinking mode): no disponibles en la informacion proporcionada.
- Ejecucion con streaming de tablas Engram via `pread`/mmap sin consumo de VRAM.

## Casos de uso

- Despliegue local en estaciones con 64 GB de RAM y NVMe: el modelo esta disenado para el servidor `awzeal-d`, que streamea las tablas Engram (110,60 GB) desde disco sin cargarlas en VRAM, permitiendo ejecutar un MoE de 552B en hardware de consumo o workstation.
- Inferencia en ingles y chino en entornos con presupuesto de VRAM reducido: la mezcla PTQ1_0/PTQ2_0/MXFP4 reduce el peso a 249,56 GB, viable en configuraciones con GPU de 24-48 GB mas offload a RAM/NVMe.
- Evaluacion comparativa de tecnicas de cuantizacion: el repo publica KLD, PPL y Top-1 frente a BF16 y frente a Unsloth UD-IQ1_M/S, util como referencia para investigacion en compresion de MoE.
- Prototipado de pipelines de generacion de texto con modelos frontera de bajo coste: al mantener los 384 expertos sin poda, conserva la cobertura de capacidades del modelo base a cambio de mayor KLD.
- Integracion en servidores Rust personalizados: la combinacion `awzeal-d` + slabs CUDA/NVMe esta pensada para entornos donde se controla el stack de inferencia y se prioriza determinismo y compatibilidad `dp4a` sobre calidad maxima.
- Benchmarking de kernels `dp4a` y formatos PTQ1_0/PTQ2_0: el formato `TYPE_LB2_BIN` v3 con `LB2_FLAG_MIXED_FMT` sirve como banco de pruebas para desarrolladores de kernels CUDA.

## Benchmarks y rendimiento

Evaluado sobre `eval_corpus.txt` (2.040 tokens puntuados en 8 chunks de 512 tokens, temperatura 0,0, softmax completo sobre vocabulario de 129.280 tokens) frente a BF16 sin perdida en 1x NVIDIA H100 80GB SXM5:

| Modelo / Cuantizacion | Tamano en disco | KLD (media ± SE) | PPL (delta vs BF16) | Top-1 | Top-5 | NaNs |
|---|---:|---:|---:|---:|---:|---:|
| BF16 Teacher (DeepSeek-V4.1-Flash-1214) | ~1.100 GB | 0,0000 | 5,5072 (+0,000) | 100,00% | 100,00% | 0 |
| Unsloth UD-IQ1_M (referencia externa) | 250,4 GB | 0,1093 | 5,76 (+0,25) | 87,45% | — | 0 |
| Unsloth UD-IQ1_S (referencia externa) | ~217 GB | 0,1437 | 5,97 (+0,46) | 84,46% | — | 0 |
| AitherApex-552B-1214-MixedImatrix-Full384 + IQ4_NL Engram (este repo) | 249,56 GB | 0,2748 ± 0,0085 | 6,4583 (+0,951) | 80,25% | 95,98% | 0 |
| AitherApex-552B-1214-MixedImatrix-Full384 + Q8_0 Engram (ablacion) | 347,86 GB | 0,2747 ± 0,0084 | 6,4530 (+0,946) | 79,85% | 96,23% | 0 |
| AitherApex-552B-1214-PTQ1_0-Full384 + Q8_0 Engram (version previa) | 337,27 GB | 0,4603 | 7,757 (+2,250) | 70,64% | — | 0 |

Mejoras declaradas frente a PTQ1_0 puro: KLD -40,3%, delta de PPL -57,7% y Top-1 +9,61 puntos, con 87,7 GB menos de disco. El autor reconoce que Unsloth UD-IQ1_M mantiene mejor KLD por bit.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el diseno contempla 0 VRAM para las tablas Engram (streaming via `pread`/mmap) y streaming de slabs desde NVMe para el backbone.
- RAM: el tag del repo indica 64 GB de RAM como objetivo.
- Almacenamiento: 249,56 GB de disco para los tres artefactos GGUF (Stage0 104,05 GB, Stage1 34,91 GB, Engram 110,60 GB).
- GPU recomendadas: el benchmark se ejecuto en 1x NVIDIA H100 80GB SXM5; no se especifican otras GPU compatibles.
- Cabe en GPU de consumo: no confirmado; el diseno depende de offload a RAM/NVMe.
- Opciones de despliegue: servidor nativo Rust `awzeal-d` con motor de slabs CUDA/NVMe (`Aitherium/awzeal-core`). Compatibilidad con llama.cpp, vLLM, Ollama o TGI: no confirmada en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD vs BF16 | Tamano disco | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| AitherApex-552B-1214-MixedImatrix-Full384 (este repo) | 552B MoE | no disponible | 0,2748 | 249,56 GB | MIT | Hugging Face (repo Aitherium) |
| AitherApex-552B-1214-MixedV3-Hadamard (v3.1) | 552B MoE | no disponible | 0,0884 | 249,43 GB | MIT | Hugging Face (repo Aitherium) |
| Unsloth UD-IQ1_M (sobre DeepSeek-V4.1-Flash-1214) | 552B MoE | no disponible | 0,1093 | 250,4 GB | MIT (heredada) | Hugging Face (Unsloth) |
| Unsloth UD-IQ1_S (sobre DeepSeek-V4.1-Flash-1214) | 552B MoE | no disponible | 0,1437 | ~217 GB | MIT (heredada) | Hugging Face (Unsloth) |

La version v3.1 del propio autor (MixedV3-Hadamard) reduce el KLD un 67,8% frente a este repo (0,2748 a 0,0884) al mismo tamano en disco, con rotacion Hadamard H_128 y 10.704 expertos MXFP4 sin perdida.

## Limitaciones y advertencias

- Calidad inferior a Unsloth UD-IQ1_M en KLD (0,2748 frente a 0,1093) y Top-1 (80,25% frente a 87,45%) al mismo tamano en disco; el autor lo atribuye a priorizar kernels `dp4a` y streaming determinista.
- Existe una version v3.1 del propio autor con KLD 67,8% menor al mismo peso, por lo que este repo esta superado por su propia iteracion posterior.
- Aviso de re-descarga: descargas de Stage0/Stage1 anteriores al 2026-12-16 01:30 UTC deben volver a descargarse y verificarse contra `SHA256SUMS.txt` por el sesgo de la v1.
- Idiomas limitados a en y zh; no se declara soporte para castellano.
- Longitud de contexto no especificada en la model card.
- Despliegue dependiente del servidor propietario `awzeal-d`; no se confirma compatibilidad con llama.cpp, vLLM, Ollama o TGI.
- Requiere 249,56 GB de almacenamiento y 64 GB de RAM; no apto para portatiles o estaciones sin NVMe rapido.
- Riesgo de alucinacion y sesgos del modelo base no documentados en la model card.
- Licencia MIT heredada del modelo base; uso comercial permitido segun la licencia, pero sin garantias de calidad tras la cuantizacion agresiva a 1,125 bpw en el 77% de los expertos.

## Enlaces

- Repo Hugging Face: https://huggingface.co/Aitherium/AitherApex-552B-1214-MixedImatrix-Full384
- Version v3.1 (MixedV3-Hadamard): https://huggingface.co/Aitherium/AitherApex-552B-1214-MixedV3-Hadamard
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Servidor y motor de slabs: https://github.com/Aitherium/awzeal-core
