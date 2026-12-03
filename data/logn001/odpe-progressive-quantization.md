# Logn001/odpe-progressive-quantization

## Resumen

ODPE (Oscillation-Driven Precision Expansion) es una metodología de cuantización progresiva ascendente publicada por Levon Ginosyan (usuario `Logn001` en Hugging Face). A diferencia del enfoque convencional, que entrena en alta precisión y comprime hacia abajo, ODPE inicializa las neuronas en baja precisión y expande la precisión bajo demanda siguiendo la escala `1 → 2 → 4 → 8 → 16 → 32` bits (FP32). El repositorio incluye el código de entrenamiento en PyTorch y los resultados de un experimento controlado de clasificación NLI bilingüe (ruso e inglés) sobre el dataset `facebook/xnli`.

El modelo entrenado no es un LLM generativo, sino un transformer encoder pequeño para inferencia de lenguaje natural (NLI): `BilingualNLITransformer` con 10.846.723 parámetros totales, `d_model=320`, `n_heads=8`, `d_ff=1280`, 6 capas Pre-LN y tokenizador BPE compartido de 10.000 tokens. La contribución principal es el mecanismo de enrutamiento de precisión por neurona, con bloques de ancho de bits homogéneos, rollback causal y calibración en dos etapas.

Es relevante ahora porque demuestra que es posible reducir el peso lineal a una media de 3,39 bits (9,44× de compresión frente a FP32) sin degradar la precisión de validación en una tarea concreta, lo que abre una vía distinta a la cuantización post-entrenamiento clásica. La licencia es Apache 2.0 y el repositorio ocupa 0,2 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder Pre-LN (`BilingualNLITransformer`), 6 capas, `d_model=320`, `n_heads=8`, `d_ff=1280` |
| Parámetros totales | 10.846.723 (7.578.560 en capas lineales adaptativas, 38 capas lineales) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Progresiva ascendente por neurona: 1, 2, 4, 8, 16 y 32 bits (FP32), con asignación mixta por bloques |
| Idiomas soportados | Ruso (ru) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`state_dict`), repositorio de 0,2 GB; no se indica GGUF ni safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer encoder pequeño orientado a clasificación de pares de frases (NLI), con 6 capas Pre-LN, dimensión 320, 8 cabezas de atención y feed-forward de 1280. El tokenizador es un BPE compartido de 10.000 tokens para ruso e inglés. Sobre esta arquitectura, ODPE introduce un `PrecisionRouter` que monitoriza oscilaciones a nivel de neurona cerca de los umbrales de cuantización (ventana `[-0.1, +0.1]`) y promueve las neuronas inestables a mayor precisión, agrupándolas en bloques contiguos homogéneos de ancho de bits (`reallocate_blocks`) que se recalculan sobre el minibatch actual.

El entrenamiento se articula en ocho épocas con `batch_size=256` sobre 50.000 pares (25k ru + 25k en) de `facebook/xnli`, con `seed=42` e idéntico `state_dict` inicial en las seis variantes comparadas. La versión Adaptive V5 (la más madura) incorpora rollback causal verificado contra entropía cruzada, restauración del mejor checkpoint de la etapa 1 (época 3, 49,44% de validación) con sus bloques de bits exactos, calibración en etapa 2 con `cal_lr=1.2e-4`, `dropout=0.15`, `weight_decay=0.03`, `label_smoothing=0.08`, y comparación RAW vs. EMA (0,99) cada época. El entrenamiento completo se ejecutó en una NVIDIA GeForce RTX 5070 Ti.

## Capacidades

- Clasificación de inferencia de lenguaje natural (NLI) bilingüe ruso-inglés: entailment, neutral y contradiction sobre pares de frases.
- Inferencia con pesos cuantizados de forma mixta: 38,87% de los parámetros lineales en 1 bit, 31,31% en 2 bits, 17,40% en 4 bits, 7,50% en 8 bits, 3,10% en 16 bits y solo 1,82% en FP32 (configuración V5).
- Entrenamiento progresivo con promoción y rollback automático de precisión por neurona.
- Calibración en dos etapas con congelación de estructura de bits en la segunda etapa.
- No soporta generación de texto, tool calling, agentes, visión ni audio.
- Capacidad multilingüe limitada a ruso e inglés.

## Casos de uso

- Clasificación NLI en producción bilingüe ru-en: el modelo puede integrarse como clasificador de pares de frases para moderación o detección de contradicciones en contenidos rusos e ingleses, con un peso lineal de solo 3,06 MB en la configuración V5.
- Despliegue en dispositivos con VRAM limitada: con 3,39 bits medios y 5.310 MB de VRAM pico en entrenamiento, el modelo es viable en GPUs de consumo para inferencia por lotes pequeños.
- Investigación en cuantización progresiva: el repositorio sirve como banco de pruebas reproducible para comparar estrategias de enrutamiento de precisión (V1 a V5) con idéntico `state_dict` inicial.
- Filtrado de pares de traducción: detección de pares ru-en inconsistentes en pipelines de datos mediante la señal de contradicción del clasificador.
- Evaluación de robustez multilingüe: análisis de la brecha ru/en (46,99% vs. 49,24% en época 8 de V5) para estudiar el sesgo de idioma en modelos pequeños.
- Base para experimentos de rollback causal: el código de V5 (`enforce_rollback_in_verify`, `strict_loss_gain_rollback`) puede reutilizarse en otros modelos para estudiar la promoción de precisión justificada.

## Benchmarks y rendimiento

Resultados del experimento controlado de 6 vías sobre `facebook/xnli` (10.020 pares de test), misma arquitectura e inicialización en todas las variantes:

| Métrica | FP32 clásico | Adaptive V1 | Adaptive V2 | Adaptive V3 | Adaptive V4 | Adaptive V5 |
|---|---|---|---|---|---|---|
| Ancho de bits lineal medio | 32,00 | 15,71 | 5,82 | 8,15 | 8,57 | 3,39 |
| Memoria de pesos lineales | 28,91 MB | 14,19 MB (2,04×) | 5,26 MB (5,50×) | 7,37 MB (3,92×) | 7,74 MB (3,73×) | 3,06 MB (9,44×) |
| Precisión de test | 46,85% | 45,12% | 45,87% | 46,75% / 47,95% | 46,83% / 47,24% | 48,11% / 48,76% |
| Test RU / EN (época 8) | 46,19% / 47,50% | 44,07% / 46,17% | 45,37% / 46,37% | 45,71% / 47,78% | 45,99% / 47,66% | 46,99% / 49,24% |
| Test RU / EN (mejor ckpt) | — | — | — | 47,09% / 48,82% | 46,45% / 48,02% | 47,68% / 49,84% |
| Entropía cruzada de test | 2,0297 | 1,8084 | 1,6734 | 1,1599 / 1,0561 | 1,3855 / 1,3095 | 1,1441 / 1,0790 |
| Sonda seen-train (2.000) | 94,60% | 88,65% | 87,20% | 71,20% / 63,70% | 83,50% / 80,50% | 75,50% / 70,75% |
| Validación pico | 49,88% (ép. 4) | 46,77% (ép. 2) | 47,81% (ép. 5) | 47,89% (ép. 4) | 47,95% (ép. 2) | 49,88% (ép. 6 EMA) |
| Tiempo total de entrenamiento | 198,8 s | 682,1 s | 646,8 s | 535,2 s | 589,7 s | 547,5 s |
| VRAM pico | 4.662 MB | 5.049 MB | 5.053 MB | 5.178 MB | 5.262 MB | 5.310 MB |

Asignación final de bits en V5 sobre 7.578.560 parámetros lineales: 1 bit 38,87% (2,95M), 2 bits 31,31% (2,37M), 4 bits 17,40% (1,32M), 8 bits 7,50% (0,57M), 16 bits 3,10% (0,23M), FP32 1,82% (0,14M).

## Requisitos de hardware

- VRAM de inferencia: no disponible de forma explícita; el entrenamiento pico de V5 es de 5.310 MB, por lo que la inferencia por lotes pequeños cabe holgadamente en GPUs de consumo de 8 GB o más.
- GPU de entrenamiento utilizada: NVIDIA GeForce RTX 5070 Ti (16 GB).
- GPUs recomendadas para inferencia: RTX 3060/4060/5070 o superiores; A100/H100 no son necesarias por el tamaño del modelo.
- Cabe en GPU de consumo: sí, con margen amplio incluso en tarjetas de 8 GB.
- Opciones de despliegue: PyTorch nativo (el repositorio no incluye exportación a GGUF, llama.cpp, vLLM, Ollama ni TGI; estos formatos no están soportados de forma directa).
- Latencia y throughput: no disponibles; el tiempo de entrenamiento completo (547,5 s en V5, 8 épocas, 50.000 pares, batch 256) da una referencia aproximada del coste computacional.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión NLI (XNLI test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ODPE Adaptive V5 | 10,85M | No disponible | 48,11% / 48,76% | Apache 2.0 | Hugging Face (`Logn001/odpe-progressive-quantization`) |
| FP32 clásico (misma arquitectura) | 10,85M | No disponible | 46,85% | Apache 2.0 | Incluido en el experimento |
| Modelos NLI multilingües tipo XLM-R base | No disponible en la información | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de modelos externos comparables en la información proporcionada; la comparativa se limita a las variantes internas del propio experimento.

## Limitaciones y advertencias

- El modelo es un clasificador NLI pequeño, no un LLM generativo; no sirve para generación de texto, código ni razonamiento general.
- Cobertura lingüística restringida a ruso e inglés; no hay evidencia de generalización a otros idiomas.
- La precisión de test (48,11% en V5) está cerca del azar para una tarea de tres clases, lo que limita su utilidad práctica en producción sin un modelo mayor o más datos.
- La sonda seen-train cae del 94,60% (FP32) al 75,50% en V5, lo que sugiere menor capacidad de ajuste fino y posible sobreajuste reducido a costa de memorización.
- La versión V4 sufre colapso en la época 1 (44,06% frente a 35,12% en V3) y pierde el pico de validación de la etapa 1 sin restauración de checkpoint; solo V5 corrige estos fallos.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí hay riesgo de clasificaciones erróneas en pares ambiguos.
- La licencia Apache 2.0 permite uso comercial, pero el repositorio no incluye garantías de rendimiento ni artefactos de despliegue listos para producción.
- No se han publicado resultados de benchmarks en la información disponible más allá del experimento interno sobre `facebook/xnli`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Logn001/odpe-progressive-quantization
- Dataset `facebook/xnli`: https://huggingface.co/datasets/facebook/xnli
- Manuscrito científico (`PAPER.md`): referenciado en el repositorio, sin URL directa disponible
- Registro de investigación (`RESEARCH_NOTES.md`): referenciado en el repositorio, sin URL directa disponible
- PyTorch: https://pytorch.org/
