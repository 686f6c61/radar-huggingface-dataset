# BellXP/IncoherentFeedback

## Resumen

IncoherentFeedback es un repositorio de checkpoints de preentrenamiento y cargadores independientes en PyTorch puro publicados por el autor BellXP (trabajo de Peng Xu y Jiacheng Sun, paper arXiv:2612.31016) bajo licencia Apache-2.0. El repositorio reúne dos familias de modelos de lenguaje de arquitectura MoE (mixture of experts): una suite de 9B con 8.020 millones de parametros totales y 1.240 millones activos, entrenada 134.200 millones de tokens con el tokenizador de DeepSeek-V3, y una suite de 3B-A0.5B con 15 variantes de entre 2.950 y 3.000 millones de parametros totales y 490 millones activos, entrenada 10.000 millones de tokens de FineWeb-Edu por variante con el tokenizador de Llama-7B.

El problema que aborda es tecnico y de investigacion: el desacoplamiento de gradientes en modo comun en los limites de la softmax. Para ello introduce tecnicas como HadaSmooth (una transformacion de Hadamard aplicada a la cabeza del modelo, con H1280 = H20 tensor H64), router-EMA (media movil exponencial del router) y variantes de enrutamiento No-Aux, Switch, Sigmoid+ALF y Top-7 con experto compartido. La relevancia practica esta en que el repositorio incluye resultados de cuantizacion post-entrenamiento (PTQ) W8A8 que muestran una degradacion mucho menor del rendimiento tras cuantizar en las variantes HadaSmooth que en el baseline, ademas de codigo de inferencia que no depende de Megatron-LM ni de Transformer Engine.

El repositorio completo ocupa unos 131 GB (136,9 GB segun Hugging Face), pero cada brazo individual ronda los 5,5 GB, por lo que la descarga selectiva mediante `subfolder` o `allow_patterns` es imprescindible. Dos checkpoints de la suite 3B estan marcados explicitamente como diagnosticos y no deben usarse en despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal MoE (pre-RMSNorm, RoPE en la suite 3B; mHC + MLA en la suite 9B) |
| Parametros totales | 9B: 8,02B (tres brazos); 3B-A0.5B: 2,95B-3,00B (15 brazos) |
| Parametros activos | 9B: 1,24B; 3B-A0.5B: 0,49B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A8 estatica (PTQ) documentada en los resultados; cuantizacion tipo GGUF no disponible |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (cargadores en PyTorch puro: `modeling_mhc_moe.py`, `modeling_3b_moe.py`) |

## Arquitectura y entrenamiento

La suite 9B emplea un backbone MoE con mHC (multi-head con conexion?) y atencion MLA, 8.020 millones de parametros totales y 1.240 millones activos, entrenada durante 134.200 millones de tokens con el tokenizador de DeepSeek-V3 (semilla 1234). Sobre esta base se aislan variantes con HadaSmooth en la cabeza del modelo, transformacion de Hadamard factorizada H1280 = H20 tensor H64, y una variante adicional con la gamma del RMSNorm final congelada. Los brazos HadaSmooth almacenan los pesos W sin transformar y pliegan `W_deploy <= (W_fp32 H_fp32)_bf16` en tiempo de carga, de modo que el coste en tiempo de ejecucion de la transformada de Hadamard es cero.

La suite 3B-A0.5B comprende 15 brazos y modelos de 16 capas Pre-RMSNorm con atencion multi-cabeza de 16 cabezas y QK-RMSNorm, entrenados con 10.000 millones de tokens de FineWeb-Edu por brazo (semilla 42, tokenizador de Llama-7B). Cubre regimenes de enrutamiento No-Aux, experto compartido 1 mas Top-7, Switch Softmax+Aux y Sigmoid+ALF, con y sin router-EMA. Para el calculo se usan tokenizadores existentes (DeepSeek-V3 y Llama-7B) y Python/PyTorch como unico runtime; no consta uso de RLHF ni de DPO en la informacion disponible. Los datasets de entrenamiento incluyen `allenai/dolma3_mix-6T`, `allenai/olmo-mix` y `HuggingFaceFW/fineweb-edu`.

## Capacidades

- Generacion de texto autoregresiva en ingles, tarea principal declarada (`pipeline_tag: text-generation`).
- Modelos MoE con activacion parcial: solo 1,24B (9B) o 0,49B (3B) parametros por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo total.
- Variantes con enrutamiento Softmax, Sigmoid+ALF, Switch y Top-7 con experto compartido.
- Router-EMA que permite plegar la centracion del router en un sesgo estatico fp32 de pre-gating, sin sobrecoste en ejecucion.
- Hoja de ruta de cuantizacion W8A8 estatica y mecanismo SQ sin sobrecoste adicional documentado en los resultados.
- Capacidades de tool calling, agentes, vision o audio: no disponibles en la informacion.

## Casos de uso

- Investigacion academica sobre gradientes en modo comun: reproducir los experimentos de desacoplamiento de gradientes en los limites de la softmax comparando los tres brazos 9B (baseline, hadasmooth, hadasmooth-frozen-gamma) con el mismo dataset y semilla.
- Evaluacion de PTQ W8A8: usar las variantes 9B para medir la degradacion de Avg8 al cuantizar (baseline 49,70% frente a 55,04% con HadaSmooth) y validar estrategias de cuantizacion antes de pasar a modelos mayores.
- Estudio de enrutamiento en MoE: comparar los 15 brazos 3B-A0.5B (No-Aux, Shared+Top-7, Switch, Sigmoid+ALF) midiendo expertos muertos, termino A y perdida de validacion en un mismo presupuesto de 10.000 millones de tokens.
- Desarrollo de cargadores en PyTorch puro: los scripts `modeling_mhc_moe.py` y `modeling_3b_moe.py` sirven como referencia para implementar inferencia sin Megatron-LM ni Transformer Engine.
- Pruebas de reproducibilidad de pretraining a escala reducida: la suite 3B permite iterar rapidamente (brazos de ~5,5 GB, 10.000 millones de tokens) antes de escalar a configuraciones de 9B o mayores.
- Validacion de tecnicas de pliegue de transformadas: medir el efecto de `fold_hadamard` y `fold_router_ema` en la precision numerica y en el rendimiento de inferencia en bfloat16.
- Diagnostico de routers no invariantes a desplazamientos: los checkpoints `sigmoid-alf-*-pinned` permiten reproducir el Proposition 2(iii), demostrando que el fijado por EMA de media cero empeora la perdida en +0,016 nat en routers Sigmoid+ALF.

## Benchmarks y rendimiento

Resultados de la suite 9B (3 brazos, 134.200 millones de tokens; Avg8 promedio de `lambada_openai`, `arc_challenge`, `arc_easy`, `hellaswag`, `winogrande`, `piqa`, `boolq` y `openbookqa` con `lm-evaluation-harness`, `limit=None`):

| Brazo | Val loss | Top-1 L24 | Pico abs(x) | BF16 Avg8 | W8A8 estatica Avg8 | W8A8 + SQ |
|---|---:|---:|---:|---:|---:|---:|
| 9B-baseline | 2,0682 | 0,2837 | 84,8 | 61,58% ± 0,43% | 49,70% ± 0,43% | 59,83% ± 0,43% |
| 9B-hadasmooth | 2,0700 | 0,00526 | 9,97 | 61,28% ± 0,43% | 55,04% ± 0,44% | 60,45% ± 0,43% |
| 9B-hadasmooth-frozen-gamma | 2,0703 | 0,00137 | 8,94 | 61,89% ± 0,43% | 55,07% ± 0,44% | 60,56% ± 0,43% |

Resultados destacados de la suite 3B-A0.5B (4 brazos clave, 10.000 millones de tokens por brazo):

| Subcarpeta | Regimen | Val@9536 | Expertos muertos | Termino A | BF16 Avg8 |
|---|---|---:|---:|---:|---:|
| 3B-moe/noaux-router-ema | No-Aux + Router EMA | 2,2691 | 0,00% | 0,00033 | no evaluado |
| 3B-moe/switch-hadasmooth-router-ema | Switch + HadaSmooth + Router EMA | 2,2699 | 0,00% | 0,00039 | 47,22% ± 0,43% |
| 3B-moe/sigmoid-alf-hadasmooth | Sigmoid+ALF + HadaSmooth | 2,2595 | 0,00% | 0,28367 | 47,92% ± 0,43% |
| 3B-moe/sigmoid-alf-hadasmooth-router-ema-pinned | Solo diagnostico | 2,2753 | 0,00% | 0,00052 | 47,46% ± 0,43% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- La firma de los checkpoints 9B apunta a un consumo minimo de unos 20 GB en bfloat16 (8,02B parametros) y de unos 5-6 GB en bfloat16 para cada brazo 3B-A0.5B, tal como sugiere la indicacion del autor de que un brazo 3B ocupa ~5,5 GB.
- Con cuantizacion W8A8 estatica documentada, la huella de memoria de la suite 9B se reduce aproximadamente a la mitad respecto a bfloat16, si bien la implementacion de inferencia cuantizada no se detalla en la informacion disponible.
- Cabe en GPU de consumo (por ejemplo, RTX 4090 de 24 GB) para los brazos 9B en bfloat16 y para los 3B-A0.5B con holgura; no se han publicado cifras de latencia ni throughput.
- Opciones de despliegue: cargadores propios en PyTorch puro (`modeling_mhc_moe.py`, `modeling_3b_moe.py`) con `torch`, `safetensors` y `transformers`; soporte de vLLM, llama.cpp, Ollama o TGI: no disponible en la informacion.
- La descarga selectiva es obligatoria: `snapshot_download` con `allow_patterns` o `subfolder` por brazo, ya que el repositorio completo pesa ~131 GB.

## Comparativa con modelos similares

No se han publicado comparativas con modelos externos en la informacion disponible. La unica referencia se da dentro del propio repositorio entre variantes, tal como aparece en las tablas de benchmarks.

## Limitaciones y advertencias

- Dos checkpoints de la suite 3B (`3B-moe/sigmoid-alf-*-pinned`) son diagnosticos de la Proposition 2(iii) y no deben usarse en despliegue: el fijado por EMA de media cero empeora la perdida en +0,016 nat en routers Sigmoid+ALF.
- Los modelos solo se han entrenado en ingles; no hay soporte multilingue documentado.
- La cuantizacion W8A8 se ha medido con degradacion notable en el brazo baseline (49,70% frente a 61,58% en bfloat16), por lo que conviene usar las variantes HadaSmooth si se despliega cuantizado.
- Los modelos han sido entrenados con presupuestos de 10.000 y 134.200 millones de tokens, inferiores a los de modelos de produccion; su calidad absoluta es de investigacion, no de servicio.
- No consta informacion sobre sesgos, riesgo de alucinacion cuantificado ni longitud de contexto maxima, por lo que deben considerarse no verificados.
- El repositorio completo son ~131 GB: descargar todo el contenido puede consumir almacenamiento sin necesidad.
- Los checkpoints no incluyen soporte de tool calling ni formatos de cuantizacion tipo GGUF.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BellXP/IncoherentFeedback
- Articulo: https://arxiv.org/abs/2612.31016
- Codigo: https://github.com/BellXP/IncoherentFeedback
- Tokenizador DeepSeek-V3: https://huggingface.co/deepseek-ai/DeepSeek-V3
- Tokenizador Llama-7B: https://huggingface.co/huggyllama/llama-7b
- Datasets: https://huggingface.co/datasets/allenai/dolma3_mix-6T, https://huggingface.co/datasets/allenai/olmo-mix, https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
