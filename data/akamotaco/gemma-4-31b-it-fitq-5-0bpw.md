# akamotaco/gemma-4-31B-it-FITQ-5.0bpw

## Resumen

Gemma 4 31B-it FITQ 5.0 bpw es una cuantización del modelo multimodal denso `google/gemma-4-31B-it` de Google, publicada por el usuario akamotaco bajo licencia Apache 2.0. Emplea el formato FITQ (Fewest-Instruction Trellis Quantization) 1.0, una técnica de cuantización con asignación de precisión mixta guiada por matrices hessianas, orientada a preservar la calidad del modelo original a 5.0 bits por peso. El checkpoint resultante ocupa 21,737 GB en un único contenedor `model.fitq` y mantiene la ventana de contexto nativa de 256K tokens del modelo base.

El modelo base es un transformer denso multimodal de 60 capas con 31 mil millones de parámetros, que combina 50 capas de atención deslizante con 10 capas de atención global (esquema `k_eq_v`), e incorpora una torre de visión para tareas image-text-to-text. Esta versión cuantizada conserva dicha torre de visión en INT8 y está diseñada para ser compatible con tensor parallelism nativo en configuraciones TP=1, TP=2 y TP=4, lo que permite repartir los pesos de texto en dos GPU de 16 o 20 GB (aproximadamente 9,84 GiB por GPU).

La relevancia de esta ficha radica en que ofrece una alternativa de despliegue de bajo consumo de memoria para un modelo de 31B con contexto largo y capacidades multimodales, sin renunciar de forma significativa a la fidelidad respecto al BF16 original según las métricas de divergencia KL publicadas por el autor. No obstante, se trata de un checkpoint con cero descargas y cero likes en el momento de la consulta, y su librería (`fitq`) es específica del formato, lo que condiciona su integración en stacks convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (60 capas; 50 de atención deslizante + 10 de atención global, `k_eq_v`) |
| Parametros totales | 31B (modelo base) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 256K tokens nativos |
| Tipos de cuantizacion | FITQ 1.0 a 5.0 bpw; visión en INT8 (`int8row`); mezcla de tensores `t3p5`, `t4`, `t5`, `t6`, `plain8`, `exact`, `signs` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor único `model.fitq` (librería `fitq`), con `config.json`, `generation_config.json`, `processor_config` |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 60 capas con 31B parámetros y arquitectura multimodal image-text-to-text. La atención se distribuye en 50 capas de atención deslizante y 10 capas de atención global, con un esquema `k_eq_v` (claves y valores compartidos) que reduce el coste de memoria del KV cache en contextos largos. La ventana de contexto nativa es de 256K tokens. La torre de visión forma parte del grafo y se conserva en esta cuantización con 356 tensores en INT8.

La cuantización se realizó con el conversor oficial `fitq` sobre los pesos BF16 del modelo original, empleando `--bpw 5.0 --quality max --vision int8 --tp-safe 4 --effort 2x`. El proceso usa calibración con un corpus empaquetado de seis dominios (`chat`, `code`, `math`, `multilingual`, `structured`, `tools`; 256 filas × 2.048 tokens = 524.288 tokens) y asignación de precisión mixta guiada por Hessianos bidireccionales (`H_in` + `H_out`) más el Hessiano de la cabeza de salida. El reparto resultante sobre 1.430 tensores es: 409 `packed` (14 en `t3p5`, 67 en `t4`, 170 en `t5`, 158 en `t6`), 2 `plain8`, 192 `int8row`, 586 `exact` y 241 `signs`. La opción `--tp-safe 4` limita los bloques de rotación de Hadamard en proyecciones con sharding por columna para que el tensor parallelism no los corte. La verificación `fitq verify` reporta 1.430 tensores correctos, 5.147.872 escalas FP16 finitas y cero re-ejecuciones por truncamiento del codificador.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 256K tokens.
- Razonamiento y matemáticas, con alta fidelidad de cuantización en el dominio `math` (Top-1 del 98,67% en modo A8).
- Generación de código, con Top-1 del 92,80% (A8) y 94,56% (A16) en el dominio `code`.
- Comprensión de imágenes y respuesta image-text-to-text gracias a la torre de visión INT8 incluida.
- Soporte de tool calling y function calling, con Top-1 del 96,27% (A8) en el dominio `tools`.
- Capacidades multilingües (el corpus de calibración incluye un dominio `multilingual`, aunque no se detallan los idiomas concretos).
- Salidas estructuradas (JSON, formatos tabulares) con Top-1 del 88,39% (A8) en el dominio `structured`.
- Compatibilidad con tensor parallelism en TP=1, TP=2 y TP=4.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno largas apoyándose en la ventana de 256K tokens y en la torre de visión para adjuntos de imagen, con un coste de memoria reducido a unos 19,7 GiB de pesos de texto.
- Generación de código en producción: el dominio `code` mantiene un Top-1 del 92,80% en A8, y el soporte de tool calling permite integrarlo en pipelines de CI/CD para autocompletado, revisión de parches o generación de tests.
- Análisis de documentos con imágenes: al conservar la torre de visión en INT8, puede procesar capturas, diagramas o formularios escaneados junto con texto largo en una sola pasada.
- Asistentes con salida estructurada: útil para extracción de entidades y generación de JSON validable, aunque el dominio `structured` muestra la mayor desviación de perplejidad (+9,93% en A8), por lo que conviene validar el esquema en producción.
- Razonamiento matemático y tutoría: el dominio `math` presenta la menor divergencia KL (0,0116 en A8) y cero flips de alta confianza, lo que lo hace adecuado para resolución de problemas paso a paso.
- Despliegue en hardware de gama alta para consumo: al caber en una sola GPU de 24–32 GB o en sistemas de memoria unificada, permite servir un modelo de 31B multimodal en estaciones de trabajo.
- Servicio multi-GPU con tensor parallelism: con `--tp-safe 4` puede repartirse en 2× 16 GB o 2× 20 GB (aproximadamente 9,84 GiB por GPU) manteniendo el contexto completo de 256K.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica métricas de fidelidad de cuantización frente al BF16 original sobre un conjunto held-out de seis dominios (48 documentos, 33.087 tokens puntuados, 19.477 tokens de alta confianza con p ≥ 0,90, acumulación FP32):

| Modo | KL media | KL macro | KL mediana | Rev KL | Top-1 | Top-5 | Flips HC | ΔPPL vs orig |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| FITQ 5.0 bpw, A8 | 0,2678 | 0,2290 | 0,1169 | 0,2591 | 88,65% | 97,41% | 1,46% (285) | +0,86% |
| FITQ 5.0 bpw, A16 | 0,1834 | 0,1649 | 0,0566 | 0,1792 | 90,49% | 98,24% | 0,94% (183) | −0,22% |

Desglose por dominio en modo A8:

| Dominio | Documentos | Tokens puntuados | KL media | Top-1 | Flips HC | ΔPPL |
|---|---:|---:|---:|---:|---:|---:|
| `chat` | 8 | 8.931 | 0,3794 | 82,50% | 1,55% (63) | −1,33% |
| `code` | 8 | 5.513 | 0,1752 | 92,80% | 1,22% (51) | −6,62% |
| `math` | 8 | 6.415 | 0,0116 | 98,67% | 0,00% (0) | −0,74% |
| `multilingual` | 8 | 6.093 | 0,5264 | 80,75% | 4,18% (110) | +6,89% |
| `structured` | 8 | 3.910 | 0,2731 | 88,39% | 2,17% (51) | +9,93% |
| `tools` | 8 | 2.225 | 0,0705 | 96,27% | 0,56% (10) | +2,38% |

## Requisitos de hardware

- VRAM estimada: 21,737 GB de contenedor total (20,24 GiB en disco); 19,684 GiB de pesos de texto en GPU.
- Configuración recomendada: una sola GPU de 24–32 GB o superior; también válido en sistemas de memoria unificada.
- Multi-GPU: TP=2 en 2× 16 GB o 2× 20 GB (aproximadamente 9,84 GiB de pesos de texto por GPU), con margen para el contexto de 256K.
- GPU empleada en la conversión: NVIDIA RTX PRO 6000 Blackwell (96 GB VRAM); no se especifican otras GPU probadas.
- Cabe en GPU de consumo: sí, en modelos con 24 GB o más (por ejemplo, RTX 4090 de 24 GB) siempre que se ajuste el uso de contexto y el KV cache.
- Opciones de despliegue: el formato requiere la librería `fitq`; no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estándar del modelo base ni de alternativas en la información proporcionada, por lo que la comparación se limita a parámetros y formato:

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 31B-it FITQ 5.0 bpw (este) | 31B | 256K | FITQ 5.0 bpw, visión INT8 | Apache 2.0 | Hugging Face, librería `fitq` |
| google/gemma-4-31B-it (BF16) | 31B | 256K | BF16 | Apache 2.0 | Hugging Face |
| Alternativas de 30B con contexto largo | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es una cuantización, no un modelo nuevo: hereda los sesgos y limitaciones del modelo base, que no se detallan en la información disponible.
- Riesgo de alucinación inherente al modelo base; la cuantización añade divergencia medible (KL media de 0,2678 en A8).
- El dominio `multilingual` es el más afectado en modo A8 (KL media de 0,5264, 4,18% de flips de alta confianza y +6,89% de perplejidad), por lo que el rendimiento multilingüe puede degradarse más que en otros dominios.
- El dominio `structured` muestra la mayor desviación de perplejidad (+9,93% en A8, +7,22% en A16), lo que desaconseja su uso sin validación en generación de JSON estricto.
- El modo A8 degrada más que A16; para producción sensible a la fidelidad conviene evaluar con activaciones A16.
- La licencia Apache 2.0 se declara en el repositorio, pero conviene verificar los términos del modelo base de Google antes de uso comercial.
- El formato `model.fitq` requiere la librería `fitq`; no se documenta compatibilidad con ecosistemas estándar de inferencia, lo que limita la portabilidad.
- El repositorio tiene cero descargas y cero likes, sin validación independiente de terceros.
- No se especifican los idiomas soportados ni el rendimiento en lenguas distintas de las del corpus de calibración.

## Enlaces

- Hugging Face: https://huggingface.co/akamotaco/gemma-4-31B-it-FITQ-5.0bpw
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
