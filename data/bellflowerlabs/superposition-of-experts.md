# BellflowerLabs/superposition-of-experts

## Resumen

Superposition of Experts (SoE) es una arquitectura de mezcla de expertos (MoE) que sustituye la asignacion convencional de una MLP independiente por experto por una unica MLP compartida por capa, representando cada experto como una mascara binaria de neuronas solapadas. El modelo de referencia, `bellflower-soe-v1`, lo desarrolla Bellflower Labs (Breeana Bellflower) y se publica como material reproducible del articulo "Superposition of Experts: Training Overlapping Neuron Masks for Faster Decode" (diciembre de 2026). El checkpoint principal es un transformer denso de 12 capas y 130,04M de parametros, con `D = 512` y `H = 8.192` en la MLP, ReLU simple y router FP32 sin sesgo que selecciona dos de los 16 expertos por token.

La relevancia del trabajo es de eficiencia en decodificacion autoregresiva: en lugar de multiplicar el footprint de memoria, el modelo anade solo 98.304 pesos de router (+0,076%) y 192 KiB de mascaras empaquetadas en bits, y omite entre el 42% y el 72% de las neuronas de la MLP durante el decode con batch uno. El repositorio incluye cinco variantes con el mismo backbone inicial (semilla 171), el mismo orden de datos (1.082.130.432 tokens de FineWeb-Edu, 16.512 actualizaciones) y los mismos hiperparametros, lo que permite aislar el efecto de las mascaras.

Se trata de un artefacto de investigacion, no de un modelo listo para produccion: contexto corto, solo ingles, tokenizador propio y una unica GPU de referencia (RTX 3080 Laptop). Su valor esta en la metodologia y en las "receipts" de resultados, no en el rendimiento absoluto frente a modelos frontera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 12 capas con MLP compartida tipo SoE (16 expertos como mascaras binarias solapadas, router FP32 sin sesgo, top-2) |
| Parametros totales | 130,04M densos (backbone); +98.304 pesos de router (+0,076%) por checkpoint SoE |
| Parametros activos | 27,6% (learned15), 43,6% (learned25), 57,6% (learned35) y 43,8% (static25) de las neuronas de la MLP |
| Longitud de contexto | 512 tokens (evaluacion de decode); no se documenta contexto maximo de entrenamiento |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16 y routers FP32; no se documentan recetas GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT (Copyright 2026 Breeana Bellflower / Bellflower Labs) |
| Formato de pesos | `safetensors` (BF16 backbone, FP32 routers, mascaras `uint8` empaquetadas en bits); tokenizador `tiktoken` sin pickle |

## Arquitectura y entrenamiento

SoE mantiene una sola MLP por capa (`D = 512`, `H = 8.192`, ReLU) y define 16 expertos como mascaras binarias de neuronas que se solapan parcialmente. Para cada token, un router FP32 sin sesgo elige dos expertos y activa la union booleana de sus mascaras; el coste adicional es de 98.304 pesos de router y 192 KiB de mascaras empaquetadas. El repositorio publica cinco checkpoints con el mismo backbone inicial (semilla 171), el mismo flujo de datos (1.082.130.432 tokens de FineWeb-Edu en 16.512 actualizaciones) y los mismos hiperparametros: `dense` (8.192 neuronas por experto, 100% de union activa), `learned15` (1.229 neuronas, 27,6%), `learned25` (2.048, 43,6%), `learned35` (2.867, 57,6%) y `static25` (2.048, 43,8%, mascara aleatoria congelada como control). Cada checkpoint SoE anade menos de 0,6 MiB al fichero denso de 248,03 MiB (248,60 MiB por checkpoint).

El entrenamiento no documenta fases de RLHF ni DPO: es preentrenamiento de modelado de lenguaje sobre FineWeb-Edu, con los mismos datos y orden en todas las variantes para permitir comparaciones pareadas. La innovacion tecnica es el proveedor de decode disperso en Triton para batch uno, que materializa la union de mascaras y omite neuronas en tiempo de ejecucion; el paquete incluye ademas un forward de referencia denso con mascaras portables. Los checkpoints son de inferencia unicamente: se excluyen el estado del optimizador y las puntuaciones de mascara usadas en entrenamiento.

## Capacidades

- Generacion de texto autoregresiva en ingles sobre un tokenizador `tiktoken` propio.
- Razonamiento basico de sentido comun y QA de opcion multiple, evaluado en ARC-Challenge, ARC-Easy y OpenBookQA.
- Decodificacion dispersa con Triton en CUDA para batch uno, con omision de neuronas de la MLP en tiempo de ejecucion.
- Forward denso de referencia con mascaras portables, util para validacion y para entornos sin Triton.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- No se documenta capacidad multilingue: solo ingles.
- No se documentan modos de pensamiento, vision ni audio.

## Casos de uso

- Investigacion sobre esparsidad en MoE: el repositorio permite reproducir la comparacion pareada entre `dense`, `learned15`, `learned25`, `learned35` y `static25` con identico backbone y datos, aislando el efecto de las mascaras sobre NLL y benchmarks.
- Estudio de eficiencia en decode: medir la ganancia de 1,31x a 1,58x en decode de 512 tokens con batch uno en una RTX 3080 Laptop y analizar el equilibrio entre velocidad y perplexidad.
- Prototipado de kernels Triton: el proveedor de decode disperso sirve como referencia para implementar uniones de mascaras y saltos de neuronas en otros modelos.
- Docencia y divulgacion: un modelo de 130M con paquete autocontenido, tokenizador sin pickle y verificacion incluida es adecuado para explicar MoE, esparsidad y evaluacion no inferioridad en cursos de ML.
- Validacion de metodologia de evaluacion: los guardrails predefinidos (cota superior unilateral del 95% del ratio NLL < 1,05 y cota inferior > -5,0 pp en los tres benchmarks de QA) son un ejemplo replicable de diseno experimental.
- Pruebas de integracion de infraestructura: cargar el bundle con `nanochat.soe_release`, alternar forward denso y disperso en un mismo proceso y verificar `verification.json` en pipelines de CI.
- Baseline para experimentos de compresion: comparar tecnicas de poda o cuantizacion contra las mascaras aprendidas de SoE en un modelo de escala pequena.

## Benchmarks y rendimiento

Evaluacion en la actualizacion 16.512 sobre 49.354.172 tokens retenidos de FineWeb-Edu, los 4.048 items oficiales de test de ARC-Challenge (1.172), ARC-Easy (2.376) y OpenBookQA (500), y decode pareado de batch uno a 512 tokens de contexto en una NVIDIA GeForce RTX 3080 Laptop GPU.

| Directorio | Modelo | Neuronas por experto | Union activa | NLL retenido (vs. denso) | Perplejidad | ARC-C | ARC-E | OBQA | Decode 512 tok (disperso/denso) | Aceleracion |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `dense/` | Baseline denso | 8.192 | 100% | 3,4309 | 30,90 | 23,29% (273) | 40,03% (951) | 26,00% (130) | 1,000x | 1,00x |
| `learned15/` | Learned 15% | 1.229 | 27,6% | 3,4754 (+1,30%) | 32,31 | 23,29% (273) | 38,85% (923) | 27,80% (139) | 0,633x (-36,7%) | 1,58x |
| `learned25/` | Learned 25% | 2.048 | 43,6% | 3,4535 (+0,66%) | 31,61 | 22,87% (268) | 40,03% (951) | 27,20% (136) | 0,678x (-32,2%) | 1,47x |
| `static25/` | Static 25% | 2.048 | 43,8% | 3,4505 (+0,57%) | 31,52 | 23,38% (274) | 39,98% (950) | 28,20% (141) | 0,682x (-31,8%) | 1,47x |
| `learned35/` | Learned 35% | 2.867 | 57,6% | 3,4446 (+0,40%) | 31,33 | 23,29% (273) | 38,72% (920) | 28,00% (140) | 0,765x (-23,5%) | 1,31x |

Todas las variantes SoE cumplen los guardrails de no inferioridad predefinidos: cota superior unilateral del 95% del ratio NLL por debajo de 1,05 y cota inferior unilateral del 95% superior a -5,0 pp en los tres benchmarks de QA. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero denso ocupa 248,03 MiB y cada checkpoint SoE 248,60 MiB en BF16/FP32; con overhead de runtime, cabe holgadamente en GPUs de 4 GB o menos.
- GPU recomendadas: cualquier GPU CUDA compatible con Triton para el decode disperso; la medicion oficial se realizo en una NVIDIA GeForce RTX 3080 Laptop GPU. El forward denso de referencia funciona en CPU o CUDA.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (GTX 1060 6 GB, RTX 2060, RTX 3060, RTX 4090) y en iGPUs con suficiente memoria unificada para el forward denso.
- Opciones de despliegue: paquete propio `nanochat.soe_release` con PyTorch y Triton; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en decode de batch uno a 512 tokens sobre RTX 3080 Laptop, los checkpoints SoE logran entre 1,31x y 1,58x de aceleracion frente al denso, con el maximo en `learned15` (1,58x) y el minimo en `learned35` (1,31x). No se publican cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque de esparsidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bellflower-soe-v1` (learned25) | 130,04M densos, 43,6% de MLP activa | 512 tokens evaluados | 16 expertos como mascaras binarias solapadas sobre una MLP compartida | MIT | Hugging Face, Zenodo, GitHub |
| `karpathy/nanochat` | ~130M (backbone de referencia) | No disponible | Transformer denso sin MoE | MIT | GitHub |
| MoE clasico con MLP por experto | Variable | Variable | Un MLP independiente por experto, top-k | Variable | Variable |

La comparacion directa con modelos frontera no es significativa por escala y por contexto. El control interno mas relevante es `static25` frente a `learned25`: con practicamente la misma union activa (43,8% frente a 43,6%) y el mismo coste de decode (1,47x en ambos), las mascaras aprendidas no superan de forma clara a las aleatorias congeladas en NLL (3,4535 frente a 3,4505) ni en los benchmarks de QA, lo que sugiere que a esta escala la seleccion de neuronas aporta poco sobre una mascara aleatoria de igual densidad.

## Limitaciones y advertencias

- Modelo de investigacion a escala de 130M: el rendimiento absoluto en QA (23,29% en ARC-C, 40,03% en ARC-E, 26,00% en OBQA para el denso) esta lejos de modelos utiles en produccion.
- Solo ingles; no se documenta soporte multilingue ni evaluacion fuera de FineWeb-Edu.
- Contexto evaluado de solo 512 tokens; no se documenta la longitud maxima de entrenamiento ni el comportamiento mas alla de esa ventana.
- Riesgo de alucinacion propio de un modelo de lenguaje pequeno preentrenado sin alineacion (sin RLHF ni DPO documentados).
- Sesgos inheritos del corpus FineWeb-Edu, filtrado para contenido educativo, sin analisis de sesgo publicado.
- Las mascaras aprendidas no superan de forma consistente al control aleatorio `static25` a igual densidad, lo que limita la conclusion de que el aprendizaje de mascaras sea la causa de la ganancia.
- La aceleracion se mide solo en batch uno, decode de 512 tokens y una RTX 3080 Laptop; no hay datos de throughput en batch mayor ni en otras GPU.
- El paquete es de inferencia unicamente: no incluye estado del optimizador ni puntuaciones de mascara, por lo que no se puede reanudar el entrenamiento desde estos checkpoints.
- El tokenizador es propio (`tokenizer.tiktoken`), no compatible con tokenizadores de modelos establecidos; requiere usar el loader incluido.
- Licencia MIT permite uso comercial, pero el modelo no esta validado para produccion y el autor no ofrece garantias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BellflowerLabs/superposition-of-experts
- DOI en Zenodo: https://doi.org/10.5281/zenodo.24729989
- Repositorio de investigacion (paper, codigo y receipts): https://github.com/Bellflower-Labs/Research/tree/main/superposition-of-experts
- PDF del articulo: https://github.com/Bellflower-Labs/Research/blob/main/superposition-of-experts/paper/superposition_of_experts.pdf
- Dataset de entrenamiento (FineWeb-Edu): https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Replay de datos usado: https://huggingface.co/datasets/karpathy/fineweb-edu-100b-shuffle
- Codigo upstream nanochat: https://github.com/karpathy/nanochat/tree/ccf4b7f9bf91a250aa398a0cecab270bcea56050
