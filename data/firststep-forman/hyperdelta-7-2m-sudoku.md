# firstStep-forMan/HyperDelta-7.2M-Sudoku

## Resumen

HyperDelta-7.2M-Sudoku es un modelo de razonamiento latente especializado en la resolución de Sudoku de dificultad extrema, desarrollado por firstStep-forMan bajo la arquitectura propietaria `HyperDeltaV23` (HyperDelta-RT v2.3). Con solo 7,20 millones de parametros, resuelve el 91,50% del conjunto de evaluacion oficial de `sapientinc/sudoku-extreme` (N=10.000) sin generar ni un solo token de cadena de pensamiento y sin aplicar reglas de Sudoku en tiempo de inferencia.

El modelo combina un transformer recurrente con un mecanismo de escaneo 2D alternante por filas y columnas (`grid_2d_hw = (9, 9)`), razonamiento latente iterativo con halting adaptativo y un proceso de auto-mejora denominado Latent AlphaZero Bounded RSI que, partiendo de solo 1.000 etiquetas en la Round 0 (74,98%), alcanza el 91,50% tras seis rondas de auto-juego no etiquetado.

Su relevancia radica en la eficiencia: supera a HRM (27M, 55,0%) con 3,75 veces menos parametros y se acerca a TRM (7M, 87,4%) con un consumo de computo muy inferior (507,7 GF frente a los 824,4 GF de la Round 0). Es un caso de estudio de razonamiento latente aplicado a satisfaccion de restricciones, publicado con codigo de reproduccion en un solo comando y preprint en arXiv.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `HyperDeltaV23` (transformer recurrente con escaneo 2D alternante fila/columna, `grid_2d_hw = (9, 9)`) |
| Parametros totales | 7.203.628 (`7.199.404` sin embeddings) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`, etiqueta de idioma de la model card) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`consolidation_best.pt`, `round0_strict1k_base_best.pt`) |
| Libreria | pytorch |
| Hugging Face | `firstStep-forMan/HyperDelta-7.2M-Sudoku` |
| Datasets | `sapientinc/sudoku-extreme` |
| Tamano del repositorio | 0,2 GB |

Dimensiones internas: `d=384, H=8, d_ff=1024, d_w=288, H_w=6, M=20, W_loc=96`. Checkpoint principal: `consolidation_best.pt` (27,52 MiB, EMA 0,999, sha256 `1ee1797aabe3ed56`). Checkpoint base: `round0_strict1k_base_best.pt` (137,63 MiB, sha256 `8c2914e20ddbc753`).

## Arquitectura y entrenamiento

La arquitectura es un transformer recurrente de tipo HyperDelta-RT v2.3 que opera en espacio latente y no emite tokens intermedios. Incluye un escaneo bidimensional dual alternante de filas y columnas sobre la rejilla 9x9, con 20 iteraciones latentes maximas (`M=20`) y supervision profunda latente carry-forward (`N_sup = 8 x T_cyc = 4`). El halting es adaptativo y 100% no supervisado (`dT = 16`, `T_max = 256`, umbral de probabilidad minima por celda `>= 0.98` y dos tableros `argmax` consecutivos sin cambios).

El entrenamiento se divide en dos regimenes. La Round 0 parte de 1.000 rompecabezas etiquetados de `train.csv` con aumento de datos (`[AUG]`, solo entrenamiento), EMA 0,999 y seleccion estricta sobre `id_val` (N=500), logrando 74,98% con `K=16`. La fase de Latent AlphaZero Bounded RSI consolida 23.948 rompecabezas auto-resueltos sin etiquetas (filas `>= 7,001` de `train.csv`, con la columna de respuesta sin leer), verificado el 100% de validez de 27 unidades durante el entrenamiento y con cero solapamiento exacto, `D_4`+digito o isomorfismo contra todos los splits protegidos y las 422.786 filas de `test.csv`. Se realizan 10.000 pasos DDP (`lr = 1.5e-4 -> 1.0e-5`, seleccion por `id_val_loss` en el paso 8.000).

## Capacidades

- Resolucion de Sudoku de dificultad extrema con rejilla completa de 81 celdas, sin usar reglas de Sudoku en tiempo de inferencia.
- Razonamiento latente puro con cero tokens de cadena de pensamiento (etiquetas think ausentes: el modelo nunca las emite).
- Computo adaptativo en tiempo de inferencia (test-time compute): el numero de iteraciones latentes se ajusta por ejemplo segun su dificultad.
- Halting adaptativo no supervisado: decide cuando detener el razonamiento sin comprobaciones de reglas ni acceso a etiquetas.
- Escalado configurable por `K` (numero de iteraciones) con compromiso precision/computo: `K=2, K=4, K=8, K=16`.
- Auto-mejora mediante self-play sin etiquetas (bounded RSI).
- No soporta tool calling, function calling, agentes multi-paso, vision, audio ni otras modalidades distintas del Sudoku.

## Casos de uso

- Investigacion en razonamiento latente: punto de partida reproduble (un comando, `scripts/reproduce_sudoku_sota.py`) para estudiar transformers recurrentes frente a modelos con cadena de pensamiento explicita en satisfaccion de restricciones.
- Evaluacion de test-time compute: permite comparar configuraciones `K=2..16` y politicas de halting adaptativo para cuantificar la relacion entre iteraciones latentes y exactitud.
- Benchmarking de eficiencia computacional: con 7,20M de parametros y 507,7 GF en la mejor configuracion, sirve como referencia de bajo coste frente a modelos generativos de API (Claude 3.7, DeepSeek-R1, o3-mini, que obtienen 0,0% en el benchmark).
- Estudio de aprendizaje con pocas etiquetas: demuestra una mejora de +16,52 pp partiendo de 1.000 etiquetas y auto-juego sin etiquetas, util para disenar pipelines de datos sinteticos verificados.
- Didactica y reproduccion en equipos academicos: el repository de 0,2 GB y los checkpoints de 27,52 MiB permiten ejecutar experimentos en hardware modesto.
- Verificacion de validez de restricciones: la tasa de validez 27-unit alcanza el 100% (coincide con `exact_match`), lo que permite usarlo como referencia para comprobar soluciones generadas por otros sistemas.

## Benchmarks y rendimiento

Evaluacion oficial sobre el CSV completo `N = 10.000` (`split_hash = e364f44834c2`), 44,92% de dificultad extrema `r20+`, con 0 CoT y 0 reglas en test:

| Modelo / regimen | EM 81/81 | r0 | r1-19 | r20+ | Avg T | Avg FLOPs |
|---|---:|---:|---:|---:|---|---:|
| Claude 3.7 / DeepSeek-R1 / o3-mini (referencia publicada) | 0,0% | — | — | — | — | — |
| Std-13M [AUG] (control, N=2k) | 0,00% | — | — | — | 1 | 2,1 GF |
| Huginn-13M [AUG] (control, N=2k) | 47,45% | 98,4% | 45,1% | 31,2% | 64 | 72,7 GF |
| HRM 27M (referencia publicada, 1k estricta) | 55,0% | — | — | — | — | — |
| HyperDelta-7.2M Round 0 (1k estricta, Adapt K=16) | 74,98% | 99,15% | 73,71% | 68,54% | 40,5 / 116,1 / 128,7 (avg 111,0) | 824,4 GF |
| TRM 7M (referencia publicada, 1k estricta, 422k full) | 87,4% | — | — | — | — | — |
| HyperDelta-7.2M RSI R6 (Fast K=2, T=32) | 70,02% | 99,72% | 67,00% | 63,45% | 32,0 (fijo) | 29,9 GF |
| HyperDelta-7.2M RSI R6 (Adapt K=2) | 86,91% | 99,93% | 85,50% | 84,11% | 33,5 / 82,4 / 87,3 (avg 77,7) | 73,5 GF |
| HyperDelta-7.2M RSI R6 (Adapt K=4) | 88,58% | 99,93% | 87,33% | 86,15% | 33,4 / 78,8 / 82,8 (avg 74,2) | 138,9 GF |
| HyperDelta-7.2M RSI R6 (Adapt K=8) | 90,12% | 99,93% | 88,99% | 88,07% | 33,5 / 75,1 / 79,0 (avg 71,0) | 264,2 GF |
| **HyperDelta-7.2M RSI R6 (Adapt K=16)** | **91,50%** | **100,0%** | **90,58%** | **89,67%** | **33,4 / 72,4 / 75,8 (avg 68,4)** | **507,7 GF** |

Progresion ronda a ronda (`N = 2.000`, `split_hash = 1587f058e1df`):

| Ronda | Pool verificado | `id_val` (N=500) | Fast K=2 | Adapt K=16 | Avg T (N=2k) | Oficial N=10.000 |
|---|---:|---:|---:|---:|---:|---:|
| R0 (1k estricta) | 1.000 | 63,60% | 43,90% | 73,70% | 113,8 | 74,98% |
| R1 (+2.922 SP) | 3.922 | 65,00% | 59,25% | 81,45% | 90,4 | — |
| R2 (+5.037 SP) | 8.959 | 65,60% | 62,25% | 84,05% | 83,2 | — |
| R3 (+5.165 SP) | 14.124 | 67,20% | 64,60% | 87,10% | 78,7 | 89,05% |
| R6 (consolidado) | 23.948 SP | — | — | — | — | 91,50% |

## Requisitos de hardware

- Checkpoint principal de 27,52 MiB (`consolidation_best.pt`) y base de 137,63 MiB: caben holgadamente en GPUs de consumo, incluso en tarjetas con 4 GB o menos de VRAM.
- VRAM estimada: el modelo de 7,20M de parametros en FP32 ocupa del orden de decenas de MB; el coste dominante es el estado latente y el bucle iterativo, no los pesos. No se publican cifras de VRAM.
- GPU recomendadas: no disponibles de forma explicita; el modelo es pequeno y se ejecuta en RTX 4090, A100, H100 o cualquier GPU CUDA compatible. No es necesario hardware de datacenter.
- Cabe en GPU de consumo: si, por el tamano del checkoint (0,2 GB de repositorio completo).
- Opciones de despliegue: PyTorch como libreria nativa; el autor publica un script de reproduccion de un solo comando (`scripts/reproduce_sudoku_sota.py`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. Como referencia de computo, las configuraciones van de 29,9 GF (Fast K=2) a 507,7 GF (Adapt K=16) por inferencia, con un `Avg T` de 32 a 111 iteraciones latentes.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | EM Oficial N=10.000 | Etiquetas de entrenamiento | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|---|
| HyperDelta-7.2M RSI R6 | 7,20M | Transformer recurrente latente + RSI | 91,50% (Adapt K=16) | 1.000 etiquetadas + 23.948 SP | MIT | Pesos en HF, codigo en GitHub |
| HyperDelta-7.2M Round 0 | 7,20M | Transformer recurrente latente | 74,98% | 1.000 estrictas | MIT | Pesos en HF |
| TRM (Jolicoeur-Martineau, 2025) | 7M | Transformer recurrente | 87,4% | 1k estricta (full 422k) | No disponible | No disponible en la informacion |
| HRM (Wang et al., 2025) | 27M | Hierarchical Reasoning Model | 55,0% | 1k estricta | No disponible | No disponible en la informacion |
| Huginn-13M | 13M | Transformer recurrente denso 81x81 | 47,45% (control, N=2k) | — | No disponible | No disponible en la informacion |
| Claude 3.7 / DeepSeek-R1 / o3-mini | no disponible | LLM generalistas con CoT | 0,0% | — | Propietarias | APIs de pago |

## Limitaciones y advertencias

- Especializacion estrecha: el modelo solo resuelve Sudoku; no es un LLM de proposito general ni genera texto libre.
- El benchmark oficial compara EM exacto 81/81 y no la calidad parcial de soluciones: un tablero incorrecto puntua cero.
- Riesgo de alucinacion estructural: a pesar de la tasa de validez 27-unit del 100% declarada en test, no hay garantia formal de solucion unica en tableros fuera de distribucion.
- Docencia de idioma: la model card solo declara ingles; no se documentan capacidades multilingues.
- Dependencia de la arquitectura propietaria: requiere el codigo de `HyperDeltaV23` (repo GitHub), no soportado por herramientas estandar como vLLM u Ollama.
- Las cifras de RSI (91,50%) se obtuvieron con halting adaptativo no supervisado y configuraciones `K` especificas: no se deben extrapolar a otros valores de `K` o `T`.
- No hay datos de latencia ni desde un unico GPU concreto, y no se especifica la GPU empleada en las evaluaciones publicadas.
- Licencia MIT favorable para uso comercial, pero sin garantias de idoneidad en produccion.
- El modelo se publico el 29 de diciembre de 2026 con 0 descargas y 0 likes: no existe validacion independiente de las cifras declaradas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/firstStep-forMan/HyperDelta-7.2M-Sudoku
- Código y reproducción: https://github.com/ljg6861/hyperdelta-rt
- Script de reproducción: `scripts/reproduce_sudoku_sota.py` (en el repositorio anterior)
- Dataset: https://huggingface.co/datasets/sapientinc/sudoku-extreme
- Preprint arXiv: no disponible (el autor menciona un preprint, sin enlace en la informacion proporcionada)
- Demos: no disponible
