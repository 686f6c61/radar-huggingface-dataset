# abhimanyu12/cellgemma-pairing-qc

## Resumen

LockStep es un adaptador LoRA para el modelo `google/cellgemma-e4b`, desarrollado por el usuario abhimanyu12 (equipo liderado por @Abm32) en el marco de la competición White Circle Halo. Su función es detectar emparejamientos erróneos entre registros de ARN y de proteína de superficie en experimentos CITE-seq (single-cell). Dado un conjunto de 128 características de ARN filtradas de una célula, el adaptador predice los cuartiles de 17 anticuerpos mediante CLR (centered log-ratio) por célula, y un revisor puntúa cada emparejamiento existente por la log-verosimilitud negativa de sus cuartiles observados, inspeccionando el 1 % de filas más sospechosas.

El adaptador se entrenó con Halo 1.3.0 SFT sobre el modelo base CellGemma-e4b, un modelo multimodal especializado en biología celular. La revisión v2 (diciembre de 2026) sustituye los pesos `log1p` top-128 por la variante `impute1600-s44-clr-filtered`, que aplica normalización CLR por célula y filtrado de genes housekeeping (`RPL`/`RPS`/`MT-`), mejorando la transferencia entre donantes y entre librerías sin estadísticas del lote objetivo.

La relevancia del adaptador reside en que resuelve un problema práctico de control de calidad en pipelines de CITE-seq: los emparejamientos erróneos entre ARN y proteína introducen ruido severo en análisis posteriores. El adaptador demuestra mejoras medibles frente al modelo base y a alternativas lineales (ridge, logística) en tres cohortes independientes, con un presupuesto de revisión del 1 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer (base: google/cellgemma-e4b) |
| Parametros totales | no disponible (adaptador LoRA; el repo pesa 0,4 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA PEFT sobre `google/cellgemma-e4b`, con revisión fijada del modelo base (`6212145e0131d3744171739ea5232afc6aaa7c76`). Se entrenó con Halo 1.3.0 SFT durante 1.600 pasos y semilla 44, con `--gene-view filtered` (128 características de ARN tras eliminar housekeeping `RPL`/`RPS`/`MT-` y priorizar marcadores inmunes canónicos) y `--protein-norm clr` (normalización CLR por célula de los 17 anticuerpos).

La innovación principal es el uso de CLR por célula, que elimina la captura de gotas y la dilución del cóctel de anticuerpos a nivel de célula sin estadísticas del lote objetivo y con equivarianza total a la permutación de filas. Esto eleva la transferencia entre donantes (11 donantes retenidos, GSE161918) de 122 a 663 aciertos de 3.006 (5,4× aciertos, 7,5× AP). El adaptador se acompaña de pesos complementarios en `aoarm/` (Universal AO-ARM + Amortized-Null PMI). El scoring con `--score-mode martingale` en `assay.py` permite evaluación tokenless en A100 sin reentrenamiento.

## Capacidades

- Predicción de cuartiles CLR de 17 anticuerpos por célula a partir de 128 características de ARN filtradas.
- Detección de emparejamientos erróneos ARN-proteína en CITE-seq mediante log-verosimilitud negativa de cuartiles.
- Transferencia entre donantes y entre librerías (Next GEM 5′, GSE161918) sin estadísticas del lote objetivo.
- Equivarianza a permutación de filas (100 %).
- Scoring en modo martingale (tokenless, sin reentrenamiento).
- Tarea nativa de perturbación (Tahoe, K562) con baja deriva KL frente al modelo base.
- Pesos complementarios panel-agnósticos en `aoarm/` (Any-Order + Amortized PMI).
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo en la información disponible.

## Casos de uso

- Control de calidad en pipelines CITE-seq: el adaptador puntúa cada emparejamiento ARN-proteína existente y permite al revisor inspeccionar el 1 % de filas más sospechosas, reduciendo el ruido antes de análisis de expresión diferencial.
- Auditoría de datasets públicos: aplicado a cohortes externas (Next GEM 5′, GSE161918) detecta emparejamientos erróneos sin reentrenamiento ni estadísticas del lote, útil para validar datos descargados de repositorios.
- Transferencia entre laboratorios: al ser invariante a la dilución del cóctel de anticuerpos por célula, permite reutilizar el adaptador en datos generados con protocolos distintos al de entrenamiento.
- Priorización de revisión manual: con presupuesto de revisión del 1 %, el equipo puede centrar el esfuerzo humano en las filas con mayor log-verosimilitud negativa.
- Integración en pipelines de single-cell: el adaptador se carga con `peft` y `transformers` sobre CellGemma-e4b, lo que permite incorporarlo a flujos existentes de análisis celular.
- Evaluación de perturbaciones nativas: la baja deriva KL (0,0102 nats en Tahoe, 0,0186 en K562) permite usar el adaptador en tareas de regresión de perturbación sin degradar la fidelidad del modelo base.
- Comparación de métodos de QC: sirve como referencia para comparar adaptadores LoRA frente a métodos lineales (ridge CLR, logística de cuartiles) en tareas de emparejamiento.

## Benchmarks y rendimiento

### Cohorte 1: células fuente retenidas (10x PBMC 5′, 1.652 células, 9 ensayos, 144 plantadas)

| Metodo | Val aciertos (de 480) | Test aciertos (de 144) | Test AP medio | Alertas limpias (de 1.652) |
|---|---:|---:|---:|---:|
| CellGemma base | 3 (0,0127) | 3 | 0,0141 | 30 |
| v1 `log1p` top | 198 (0,4172) | 62 | 0,4307 | 23 |
| Ridge ARN completo → CLR proteína | 223 (0,4689) | 67 | 0,4527 | 19 |
| Logística cuartiles NLL | 211 (0,4435) | 69 | 0,4776 | 17 |
| **Este adaptador** | **214 (0,4608)** | **68** | **0,4832** | **19** |
| **Este adaptador + Ridge CLR** | **232 (0,5141)** | **71** | **0,4999** | **17** |
| `aoarm/` companion | 222 (0,4661) | 67 | 0,4699 | 16 |

Reproducibilidad 3 semillas (s42/s43/s44): Val 217/204/214 (media 211,7, AP 0,4631); Test 69/65/68 (media 67,3, AP 0,4752); +Ridge 69/72/71 (media 70,7, AP 0,4988).

Tarea nativa de perturbación: Tahoe KL 0,0102 nats (86,1 % acuerdo greedy vs base); K562 KL 0,0186 nats (89,7 % acuerdo greedy).

### Cohorte 2: transferencia entre librerías y laboratorios (adaptador congelado)

| Cohorte retenida | v1 `log1p` | **Este adaptador** | `aoarm/` | Híbrido CellGemma puro |
|---|---:|---:|---:|---:|
| Next GEM 5′ (11.715 células, 1.062 plantadas) | 222 raw / 293 ratio (0,2579) | **371 raw / 379 ratio (0,3537)** | 375 raw / 376 ratio (0,3558) | 407 (0,3794) |
| GSE161918 (11 donantes, 33.242 células, 15ch, sin stats objetivo) | 122 (0,0229) | **593 raw / 663 ratio (0,1712)** | 674 raw / 710 ratio (0,1955) | 715 (0,1844) |
| GSE161918 (cuantiles por lane, 0 etiquetas) | 577 raw / 688 ratio (0,1920) | **609 raw / 712 ratio (0,2078)** | 711 raw / 754 ratio (0,2235) | 773 (0,2335) |
| GSE161918 (17ch sensibilidad) | 565 raw / 720 ratio (0,2029) | **665 raw / 765 ratio (0,2274)** | — | 823 (0,2510) |

### Scoring martingale (semillas frescas, diciembre 2026)

| Configuracion | Aciertos (de 144) | AP | Alertas intactas |
|---|---:|---:|---:|
| Semillas canónicas 11, 22, 33 | 73 | 0,5060 | 15 |
| Semillas frescas 101, 202, 303 | 70 | 0,4943 | 15 |
| Total 18 ensayos | 143/288 | — | — |
| Ridge CLR ARN completo | 131 | — | — |
| Logística CLR emparejada | 134 | — | — |
| CellGemma base | 4 | — | — |

Valores p: 0,0002 frente a ridge CLR ARN completo; 0,0203 frente a logística CLR emparejada.

## Requisitos de hardware

- El adaptador LoRA pesa 0,4 GB; requiere cargar el modelo base `google/cellgemma-e4b` completo.
- Evaluación tokenless en A100 documentada en la model card (contenedor `public.ecr.aws/whitecircle/halo:blackwell-1.3.0` o `hopper-1.3.0`).
- Entrenamiento end-to-end reproducido en 1 GPU.
- No se documentan requisitos de VRAM para consumer GPU ni opciones de despliegue con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento (test 144) | Licencia |
|---|---|---|---:|---:|---|
| **LockStep (este adaptador)** | LoRA sobre CellGemma-e4b | no disponible | no disponible | 68 aciertos, AP 0,4832 | Apache 2.0 |
| CellGemma-e4b base | Transformer multimodal biológico | no disponible | no disponible | 3 aciertos, AP 0,0141 | no disponible |
| Ridge CLR ARN completo | Modelo lineal | — | — | 67 aciertos, AP 0,4527 | — |
| Logística cuartiles NLL | Modelo lineal | — | — | 69 aciertos, AP 0,4776 | — |
| `aoarm/` companion | Adaptador panel-agnóstico | no disponible | no disponible | 67 aciertos, AP 0,4699 | Apache 2.0 |

## Limitaciones y advertencias

- El adaptador está especializado en CITE-seq con 128 características de ARN filtradas y 17 anticuerpos; no se documenta su comportamiento fuera de ese esquema.
- Requiere el modelo base `google/cellgemma-e4b` en una revisión concreta; cambios en el base pueden invalidar los pesos.
- Los resultados de transferencia entre cohortes dependen del modo de scoring y de la normalización (CLR, cuantiles por lane); el rendimiento cae en cohortes con protocolos muy distintos (GSE161918: AP 0,1712 frente a 0,4832 en fuente).
- Riesgo de alucinación inherente al modelo base generativo; la puntuación se basa en log-verosimilitud, no en una clasificación calibrada.
- No se documentan sesgos demográficos ni de composición celular; la evaluación se limita a PBMC y líneas celulares (Tahoe, K562).
- Idiomas soportados: no disponibles; el modelo está orientado a datos biológicos, no a texto general.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base CellGemma-e4b puede tener condiciones propias no detalladas en la información disponible.
- El adaptador se distribuye como LoRA; no es un modelo autónomo y no incluye tokenizador propio.

## Enlaces

- Hugging Face: https://huggingface.co/abhimanyu12/cellgemma-pairing-qc
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Dataset de entrenamiento: https://huggingface.co/datasets/abhimanyu12/cellgemma-pairing-qc-data
- Repositorio Halo: https://github.com/whitecircle/halo
- Competición White Circle Halo: no disponible (no se proporciona URL directa)
- Paper: no disponible
- Demo: no disponible
