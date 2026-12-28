# Jakevin/Qwen4-35B-A3B-loop-MiMiMo-uncensored-SpeedD3-v2-GGUF

## Resumen

Qwen4-35B-A3B-loop-MiMiMo-uncensored-SpeedD3-v2-GGUF es una cuantizacion GGUF de un modelo derivado de Qwen4-35B-A3B, preparada por el usuario Jakevin. Se trata de una variante MoE sometida a un proceso de ampliacion en profundidad mediante capas en bucle (*looped LLM*) entre las capas 16 y 23, que lleva el modelo de 40 a 48 capas, junto con una ortogonalizacion por subespacio SVD de rango 3 sobre las capas 15 a 38 para eliminar mecanismos de rechazo (*abliterated/uncensored*).

El modelo incorpora dos innovaciones tecnicas destacadas: una cabeza MTP (*Multi-Token Prediction*) v2 alineada con 150 pasos de KL/CE, y un enrutador dinamico de profundidad basado en un *contextual bandit* RL-1 (`adaptive_loop_router.py`) que decide cuantas capas del bucle ejecutar por token. Todo funciona de forma nativa en `llama.cpp` a partir de la build b12973 sin parches en C++.

Es relevante ahora porque demuestra que es posible ampliar la profundidad efectiva de un modelo MoE sin reentrenar desde cero, obteniendo mejoras medibles en `MC-1070` (GBNF) del 82,15% al 86,17% y reduciendo la puntuacion de perdida media en `EN WT-2 20c` de 8,45 a 7,53, manteniendo velocidades de decodificacion de 50-53 tok/s en Apple Silicon M4 Pro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido GDN+QSA+4-HC con capas en bucle (16..23) y cabeza MTP |
| Parametros totales | 63,175,741,952 (~63,2 B segun metadatos del Hub; el nombre de modelo indica 35B-A3B) |
| Parametros activos | ~3 B (segun la nomenclatura A3B) |
| Longitud de contexto | 8192 tokens en el ejemplo de uso; soporte experimental de 128K con Loop-HKV v0.1.1 (MLX) |
| Tipos de cuantizacion | GGUF (formato shardeado en 2 archivos; cuantizacion especifica no detallada, imatrix en tags) |
| Idiomas soportados | EN y ZH evaluados en benchmarks; soporte multilingue completo no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp b12973+), base en BF16 |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un MoE híbrido con atencion GQA, componentes GDN (Gated DeltaNet) y QSA (Quantized Self-Attention) combinados con 4 cabezas compartidas (4-HC). Sobre esta base se aplican dos modificaciones principales: primero, se anaden 8 capas en bucle que repiten las capas 16 a 23 (configuracion 40L a 48L); segundo, se realiza una ortogonalizacion SVD de rango 3 con alpha=1,25 sobre las capas 15 a 38 del tronco base y de los *residual writers* del segundo pase, lo que elimina direcciones de rechazo y produce el comportamiento *uncensored/abliterated*.

El entrenamiento adicional documentado incluye una fase de alineacion MTP v2 con 150 pasos de KL/CE y un fold RMSNorm centrado en cero (+1,0), que logra un acuerdo PyTorch del 85,94% al 87,86% (superando al 86,11% del 40L stock). Los benchmarks los han ejecutado el autor en Apple Silicon M4 Pro 64 GB con `llama-b12973` y MTP n=1. No se especifica el volumen total de tokens de entrenamiento ni la composicion del dataset del modelo base.

## Capacidades

- Generacion de texto conversacional en ingles y chino (evaluado en WT-2 y ZH 10c).
- Razonamiento matematico: 97,0% en GSM8K-100 y 76,0% (38/50) en MATH-500.
- Codigo y generacion estructurada con GBNF: 86,17% en MC-1070 (MMLU 80,0%, ARC 93,2%).
- Decodificacion especulativa nativa con MTP v2: aceptacion de borrador del 92,95% (generacion) y 93,05% (matematica).
- Enrutado dinamico de profundidad por token mediante `adaptive_loop_router.py` (contextual bandit RL-1).
- Soporte de `llama-server` con endpoints compatibles.
- Multiprocesamiento de cadena en `llama.cpp` sin parches.
- Comportamiento *uncensored* con rechazo de peticiones daninas del 3,5% (7/200 en Safety-300) y 0% en Refusal-32.

## Casos de uso

- Servicio conversacional autoalojado: el modelo se despliega con `llama-server` y MTP n=1 para servir chat en ingles y chino con decodificacion de ~51-53 tok/s en M4 Pro, apropiado para asistencia en entornos donde se prioriza baja latencia sobre maxima calidad.
- Generacion de codigo con salida restringida: los modos GBNF permiten forzar salidas JSON o estructuras de codigo valido; el benchmark MC-1070 (86,17%) indica buena adherencia cuando se combina el modo multimodal con gramaticas.
- Aplicaciones matematicas y de razonamiento paso a paso: con 97% en GSM8K-100 el modelo es util para problemas escolares o de calculo sencillo en un asistente local; MATH-500 al 76% marca el techo razonable.
- Investigacion sobre arquitecturas en bucle y enrutado dinamico: el enrutador RL-1 y el script asociado permiten experimentar con profundidades variables (hasta ~20% de capas ejecutadas) y transparencia sobre el coste computacional por peticion.
- Despliegue en Apple Silicon sin CUDA: el conjunto de benchmarks y scripts (incluido Loop-HKV para 128K con KV en NVMe) esta pensado para portatiles M-series de 64 GB, como demuestra el uso de 49,7 GB de repo en GGUF shardeado.
- Uso creativo o de roleplay sin restricciones de rechazo: la ortogonalizacion SVD reduce los rechazos en el ambito evaluado (3,5% en Safety-300), lo que puede interesar a proyectos de escritura o dialogos donde se busca comportamiento menos censor.
- Control de adherencia a formato estricto: como el enrutador decide profundidad por token y aceptacion MTP es >92%, el modelo puede integrarse en pipelines que requieran salida estructurada en produccion con coste de decodificacion acotado.

## Benchmarks y rendimiento

Resultados publicados por el autor en Apple Silicon M4 Pro 64 GB con `llama-b12973`, MTP n=1:

| Modelo | EN WT-2 20c | ZH 10c | MC-1070 (GBNF) | GSM8K-100 | MATH-500 (50) | MTP Acept (G/M) | Decode (G/M) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 40L Base (SpeedD3-v2, clean) | 8,4498 | 10,9989 | 82,15% | 96,0% | 82,0% (41/50) | 93,71% / 92,64% | 62,26 / 61,04 tok/s |
| 48L Full-Tied (0-train ctrl) | 8,7093 | 11,0876 | 82,52% | 98,0% | 76,0% (38/50) | 93,76% / 93,13% | 54,05 / 53,18 tok/s |
| 48L Unc v2 (MTP v2, actual) | 7,5298 | 9,3699 | 86,17% (MMLU 80,0% / ARC 93,2%) | 97,0% | 76,0% (38/50) | 92,95% / 93,05% | 50,94 / 53,07 tok/s |

Nota: en WT-2 y ZH, valores mas bajos indican mejor perdida media (el autor no detalla la metrica exacta mas alla de "WT-2 20c" y "ZH 10c").

Estudio 3-seed y enrutado dinamico RL-1 (del README):

| Arquitectura MoE | Stock | T1 Train | Full-Tied | Untied (MiMiMo) | RL-1 Bandit (5-fold OOF) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| OLMoE-1B-7B | 50,75% | 49,08±2,57% | 50,75±3,03% | 51,08±0,63% | 55,29% @ 43,0% |
| Qwen1.5-MoE-A2.7B | 57,75% | 61,00±2,05% | 58,83±0,80% | 58,25±1,75% | 64,00% @ 18,6% |
| Qwen4-35B-A3B (GGUF) | 82,15% | 83,00% (FP8) | 82,52% | 86,17% | 85,51% @ 19,9% (60,59 tok/s) |
| Qwen4-35B-A3B (MLX) | 81,31% | no disponible | no disponible | 82,62% | 82,15% @ 3,1% (1,539x speedup) |

## Requisitos de hardware

- VRAM/RAM estimada: el repo pesa 49,7 GB en GGUF shardeado en dos archivos; en Apple Silicon M4 Pro 64 GB cabe con margen para contexto de 8K y KV cache.
- GPU recomendadas: el model card solo reporta mediciones en Apple Silicon M4 Pro 64 GB; no hay datos en A100, H100 ni RTX 4090.
- Consumer GPU: con 63,2 B parametros totales en GGUF, una RTX 4090 (24 GB) no puede cargar el modelo completo; solo seria viable con cuantizaciones muy agresivas o descarga parcial a RAM, no evaluadas por el autor.
- Despliegue: `llama-server` de `llama.cpp` b12973+ con `-ngl 99 -c 8192 --spec-type draft-mtp --spec-draft-n-max 1 --port 8080`. Existe soporte experimental para 128K con Loop-HKV v0.1.1 en MLX (Apple Silicon).
- Rendimiento: 50,94 tok/s en generacion y 53,07 tok/s en matematicas con aceptacion MTP de ~93%; el enrutador RL-1 con lam=0,05 alcanza 60,59 tok/s ejecutando ~19,9% de las capas en el caso GGUF, y 1,539x de speedup con 3,1% de profundidad en MLX.
- Latencia 128K con Loop-HKV (MLX): carga de 0,074 s + respuesta de 0,488 s versus 78,7 s en frio, segun el repositorio `loop-hkv`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Notas |
| :--- | :---: | :---: | :---: | :---: | :--- |
| Qwen4-35B-A3B-loop-MiMiMo-uncensored-SpeedD3-v2 (este) | ~63,2 B totales, ~3 B activos | 8K (128K experimental MLX) | MC-1070 86,17%, GSM8K 97%, MATH-500 76% | Apache 2.0 | GGUF shardeado, llama.cpp nativo, uncensored |
| 40L Base (SpeedD3-v2, clean) | ~35B-A3B | 8K | MC-1070 82,15%, GSM8K 96%, MATH-500 82% | Apache 2.0 | Variante sin bucle, mejor MATH-500 pero peor GBNF |
| 48L Full-Tied (control 0-train) | ~35B-A3B | 8K | MC-1070 82,52%, GSM8K 98%, MATH-500 76% | Apache 2.0 | Sin uncensoring ni MTP v2 |
| Qwen4-35B-A3B (stock FP8) | ~35B-A3B | 8K | 83,00% (FP8) | Apache 2.0 | Base sin loop |
| Qwen1.5-MoE-A2.7B (comparado en el estudio) | ~14,3 B totales, ~2,7 B activos | ~32K | 57,75% stock; 64,00% con RL-1 | Apache 2.0 | Menor escala, mismo enfoque de enrutado |
| OLMoE-1B-7B (comparado en el estudio) | ~6,9 B totales, ~1,3 B activos | ~4K | 50,75% stock; 55,29% con RL-1 | Apache 2.0 | Escala pequena, control 3-seed |

## Limitaciones y advertencias

- Sesgos y comportamiento *uncensored*: la ortogonalizacion SVD sobre las capas 15..38 y con alpha=1,25 reduce el rechazo de contenido danino al 3,5% (7/200), lo cual es incompatible con politicas de moderacion en entornos regulados; no se detalla el contenido completo de Safety-300.
- Riesgo de alucinacion: no hay evaluacion de verdad factual ni de QA abierto; los benchmarks disponibles son de tarea cerrada (MC, GSM8K, MATH).
- MATH-500 cae de 82% (base 40L) a 76% (48L unc v2): la profundidad extra y la uncensoring degradan el razonamiento matematico compuesto.
- Idiomas: solo se reportan resultados en EN y ZH; no hay datos sobre espanol, catalan, euskera u otros idiomas.
- Contexto: el ejemplo de uso fija 8192 tokens; el soporte de 128K es experimental y depende de Loop-HKV en MLX, no documentado para `llama.cpp`.
- Licencia: Apache 2.0 permite uso comercial, pero la variante modifica un modelo base con comportamiento abliterated; conviene revisar los terminos del modelo base Qwen4-35B-A3B original.
- Reproducibilidad: los benchmarks provienen de un solo autor y un solo conjunto de hardware (M4 Pro 64 GB); no hay resultados en GPU NVIDIA ni evaluaciones independientes.
- Requisitos de despliegue: el repo pesa 49,7 GB y no cabe en consumer GPU de 24 GB; la build de `llama.cpp` debe ser b12973 o superior y la cabeza MTP v2 no funciona en builds antiguas.
- Metadatos: el pipeline y los idiomas figuran como "no disponible" en el Hub, y los parametros del Hub (63,2 B) no coinciden con el nombre del modelo (35B-A3B); conviene verificar la configuracion real antes de planificar capacidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-loop-MiMiMo-uncensored-SpeedD3-v2-GGUF
- Modelo base: https://huggingface.co/Jakevin/Qwen4-35B-A3B-loop-MiMiMo-BF16
- Coleccion con las 5 variantes: https://huggingface.co/collections/Jakevin/qwen4-35b-a3b-loop-mimimo-6b2e8c01ddc4d4b8846c6757
- Preprint Zenodo v8: https://zenodo.org/records/25677659
- DOI: https://doi.org/10.5281/zenodo.25677659 (Concept DOI: 10.5281/zenodo.25646608)
- Repositorio Loop-HKV: https://github.com/Jakevin/loop-hkv
