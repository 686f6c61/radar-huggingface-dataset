# aws3712/Qwen4-35B-A3B-SQUISH-v2

## Resumen

Qwen4-35B-A3B-SQUISH-v2 es una compresión asimétrica de precisión mixta del modelo Qwen/Qwen4-35B-A3B, desarrollada por el usuario aws3712 y publicada bajo licencia Apache 2.0. El modelo base es un backbone híbrido Gated DeltaNet + MoE de 35,04B parámetros, al que se le añade una tabla PLE (n-gram) de 20,48B parámetros en la capa 1; la versión SQUISH reduce el peso total a entre 16,4 y 19,7 GiB según la configuración.

La técnica combina rotación FWHT (Fast Walsh-Hadamard Transform) alineada por bloques, asignación de bits mediante programación lineal convexa (heterosynaptic LP), compensación residual EoRA, embeddings y logits cuantizados (`engram_4b` + `int8_g128`) y tablas PLE empaquetadas en formato `Engram-Pack` con mmap perezoso en CPU. El objetivo es reducir el tamaño del checkpoint manteniendo la fidelidad respecto al modelo BF16 original, medida como divergencia KL.

La relevancia actual radica en que, según los datos del autor, la configuración `v02_sweetspot + Engram-3B` (19,693 GiB) supera a la cuantización `Unsloth UD-IQ1_S` (19,811 GiB) con una reducción de KLD del 18,3% y 0,88 puntos porcentuales menos de flips top-1, lo que sugiere una alternativa competitiva para desplegar modelos MoE grandes en hardware con VRAM limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Gated DeltaNet + MoE con tabla PLE (n-gram) de capa 1 |
| Parametros totales | 35,04B (backbone) + 20,48B (tabla PLE) |
| Parametros activos | No disponible (A3B sugiere ~3B activos, no confirmado en la información) |
| Longitud de contexto | No disponible (el benchmark incluye una categoría "Long-8K") |
| Tipos de cuantizacion | FWHT blockwise, asignación LP convexa, EoRA, `engram_4b`, `int8_g128`, Engram-Pack |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoints PyTorch (carpetas `checkpoints/v02_*`), cargador de referencia `squish/qwen4_loader.py` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea un backbone híbrido que combina capas Gated DeltaNet (una variante de atención lineal con estado recurrente) con capas MoE, más una tabla PLE de n-gramas de 20,48B parámetros en la capa 1. Sobre ese modelo, SQUISH-v2 aplica compresión asimétrica de precisión mixta mediante rotación FWHT alineada por bloques, asignación de bits por programación lineal convexa (heterosynaptic LP), compensación residual EoRA y cuantización de embeddings y logits con los esquemas `engram_4b` e `int8_g128`. Las tablas PLE se almacenan en formato `Engram-Pack` con carga perezosa vía mmap en CPU.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO. Tampoco se documentan innovaciones de decodificación especulativa ni detalles del proceso de calibración más allá de la mención a "13.931 Frozen BF16 Anchor Tokens" usados como ancla de evaluación.

## Capacidades

- Generación de texto en el modelo base (capacidades heredadas de Qwen4-35B-A3B, no detalladas en la información proporcionada).
- Razonamiento y código: el benchmark reporta métricas separadas para "Reasoning" y "Code", lo que indica que el modelo conserva capacidad en ambas áreas tras la compresión.
- Prosa y contexto largo: el benchmark incluye categorías "Prose (WT-2)" y "Long-8K".
- Evaluación en problemas Python: se reportan resultados en 6 problemas HumanEval y 6 MBPP.
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada.
- El modelo no es un modelo de chat afinado de forma explícita según la model card; es una versión comprimida del modelo base.

## Casos de uso

- Despliegue de un MoE de ~35B en GPUs con 24 GB de VRAM: la configuración `v02_ultra + Engram-2.5B` ocupa 16,361 GiB, lo que permite cargar el modelo en una RTX 4090 o A5000 con margen para el contexto, usando el cargador de referencia en PyTorch.
- Evaluación de técnicas de cuantización: investigadores que comparan esquemas de compresión pueden usar SQUISH-v2 como punto de referencia frente a `Unsloth UD-IQ1_S` o `UD-IQ2_XXS`, con métricas KLD y top-1 flip ya publicadas.
- Generación de código en entornos con recursos limitados: el modelo mantiene un PPL de 1,9578 en 12 problemas Python (HumanEval + MBPP) en la configuración `v02_sweetspot + Engram-3B`, adecuado para asistentes de código en local.
- Procesamiento de contexto largo (hasta 8K tokens según el benchmark "Long-8K"): útil para resumen de documentos o análisis de repositorios en máquinas con VRAM moderada.
- Experimentación con arquitecturas híbridas Gated DeltaNet + MoE: el modelo sirve como caso de estudio para quienes investigan atención lineal y mezclas de expertos.
- Prototipado de pipelines de inferencia con carga perezosa: el formato `Engram-Pack` con mmap en CPU permite explorar despliegues donde parte de los pesos residen en RAM y se cargan bajo demanda.
- Benchmarking de fidelidad de compresión: el conjunto de 13.931 tokens ancla BF16 permite reproducir las métricas KLD y comparar configuraciones `sweetspot` frente a `ultra`.

## Benchmarks y rendimiento

| Configuración | Tamaño (GiB) | KLD global [IC 95%] | Top-1 flip % | Reasoning | Code | Prose (WT-2) | Long-8K |
|---|---:|---|---:|---:|---:|---:|---:|
| `v02_ultra + Engram-2.5B` | 16,361 | 0,1288 [0,1210; 0,1378] | 6,47% | 0,1344 | 0,0546 | 0,5089 | 0,0079 |
| `v02_ultra + Engram-3B` | 17,553 | 0,1307 [0,1226; 0,1398] | 6,47% | 0,1402 | 0,0567 | 0,5150 | 0,0079 |
| `v02_sweetspot + Engram-2.5B` | 18,501 | 0,0956 [0,0889; 0,1032] | 5,37% | 0,0863 | 0,0207 | 0,3957 | 0,0054 |
| `v02_sweetspot + Engram-3B` | 19,693 | 0,0938 [0,0872; 0,1011] | 5,35% | 0,0856 | 0,0202 | 0,3881 | 0,0053 |
| `Unsloth UD-IQ1_S` (baseline) | 19,811 | 0,1148 [0,1078; 0,1224] | 6,23% | 0,1074 | 0,0202 | 0,4814 | 0,0054 |
| `Unsloth UD-IQ2_XXS` (baseline) | 21,790 | 0,0835 [0,0780; 0,0889] | 5,15% | 0,0765 | 0,0121 | 0,3483 | 0,0053 |

Datos adicionales reportados por el autor:
- `v02_sweetspot + Engram-3B` (19,693 GiB) mejora a `Unsloth UD-IQ1_S` (19,811 GiB) con dKLD = -0,02102 [-0,02610; -0,01535] (-18,3%) y dFlip = -0,88 pp [-1,23; -0,53].
- `v02_sweetspot + Engram-2.5B` (18,501 GiB) mejora a `Unsloth UD-IQ1_S` con dKLD = -0,01920 [-0,02421; -0,01370] (-16,7%) siendo 1,310 GiB más pequeño.
- En `v02_ultra`, `Engram-2.5B` (0,1288) y `Engram-3B` (0,1307) están empatados dentro del ruido del intervalo de confianza (dKLD = -0,00184 [-0,00373; +0,00012]).
- En 12 problemas Python retenidos (6 HumanEval test + 6 MBPP full/test, 1.449 tokens), `v02_sweetspot + Engram-3B` alcanza 1,9578 PPL (1,2452 HumanEval, 4,2129 MBPP).

No se han publicado resultados de benchmarks estándar (MMLU, GSM8K, etc.) en la información disponible; las métricas anteriores son de fidelidad respecto al ancla BF16.

## Requisitos de hardware

- VRAM estimada: entre 16,4 GiB (`v02_ultra + Engram-2.5B`) y 19,7 GiB (`v02_sweetspot + Engram-3B`) solo para pesos, más overhead de contexto y activaciones.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para las configuraciones más pequeñas.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con las configuraciones `v02_ultra` y `v02_sweetspot` siempre que el contexto sea moderado; en GPUs de 16 GB no cabe.
- Opciones de despliegue: el autor proporciona un cargador de referencia en PyTorch (`squish/qwen4_loader.py`) con carga perezosa de tablas PLE vía mmap en CPU. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: el cargador de referencia rinde aproximadamente 0,25 tok/s en una T4; el autor indica que los kernels fusionados en Triton/CUDA están planificados para `v0.3`.

## Comparativa con modelos similares

| Modelo | Tamaño (GiB) | KLD | Top-1 flip % | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| `Qwen4-35B-A3B-SQUISH-v2` (sweetspot + Engram-3B) | 19,693 | 0,0938 | 5,35% | Apache 2.0 | Hugging Face (aws3712) |
| `Qwen4-35B-A3B-SQUISH-v2` (ultra + Engram-2.5B) | 16,361 | 0,1288 | 6,47% | Apache 2.0 | Hugging Face (aws3712) |
| `Unsloth UD-IQ1_S` (cuantización del mismo base) | 19,811 | 0,1148 | 6,23% | Apache 2.0 (heredada) | Hugging Face (Unsloth) |
| `Unsloth UD-IQ2_XXS` (cuantización del mismo base) | 21,790 | 0,0835 | 5,15% | Apache 2.0 (heredada) | Hugging Face (Unsloth) |

La comparativa se limita a variantes de cuantización del mismo modelo base Qwen4-35B-A3B, ya que no se dispone de datos de modelos de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias

- El modelo es una compresión del modelo base; introduce pérdida de fidelidad medible (KLD entre 0,0938 y 0,1307 según configuración) y flips top-1 del 5,35% al 6,47%.
- La inferencia con el cargador de referencia es muy lenta (~0,25 tok/s en T4); no es apta para producción hasta que se publiquen los kernels Triton/CUDA previstos para `v0.3`.
- No hay integración documentada con motores de inferencia estándar (vLLM, llama.cpp, TGI, Ollama), lo que limita su uso en pipelines existentes.
- El modelo está etiquetado como `v0.2 / Beta 2`; la API y el formato de checkpoints pueden cambiar.
- No se documentan sesgos conocidos ni evaluación multilingüe; los idiomas soportados figuran como no disponibles.
- El riesgo de alucinación no está evaluado de forma específica en la información disponible; las métricas publicadas son de fidelidad al modelo base, no de calidad intrínseca.
- La licencia Apache 2.0 permite uso comercial, pero al ser una modificación de Qwen4-35B-A3B conviene verificar las condiciones del modelo base.
- El tamaño del repo (64,5 GB) incluye múltiples configuraciones de checkpoint (`v0.1` y `v0.2`), por lo que no todo el contenido es necesario para una única inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aws3712/Qwen4-35B-A3B-SQUISH-v2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
