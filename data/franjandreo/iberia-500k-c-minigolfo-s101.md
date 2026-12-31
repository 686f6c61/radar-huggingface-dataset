# FranJAndreo/iberia-500k-c-minigolfo-s101

## Resumen

iberia-500k-c-minigolfo-s101 es un checkpoint de un modelo de lenguaje basado en mezcla de expertos (MoE) desarrollado por FranJAndreo, publicado bajo el paraguas del proyecto Iberia-MoE. Se entrena exclusivamente sobre las primeras 500.000 filas del conjunto de datos `rubenfb23/parametro-golfo-train`, lo que equivale a 1.500 millones de tokens procesados a lo largo de 3 épocas secuenciales. El modelo cubre las cuatro lenguas del ámbito iberorromance y vasco: castellano (es), catalán (ca), gallego (gl) y euskera (eu).

Con 140,7 millones de parámetros totales y 30,2 millones activos por token, el modelo es una propuesta de escala reducida y eficiente orientada a experimentación en arquitectura MoE, enmascaramiento léxico y calibración de copia causal. La relevancia reside en que documenta explícitamente el escalado MoE con datos restringidos (3 épocas), incluye verificaciones de causalidad y ventana deslizante sin fugas futuras, y se distribuye bajo licencia Apache 2.0, lo que facilita su reutilización.

La model card reporta resultados de `lm_eval` (perplejidad) para cinco checkpoints intermedios y finales, con una mejora monotónica a lo largo del entrenamiento. El entrenamiento se completó en una única RTX 5090 en 2,35 horas, lo que sitúa al modelo en la categoría de experimentos reproducibles en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (14 capas independientes, GQA 4/2, Q=256/KV=128, d=384) |
| Parametros totales | 140.722.921 |
| Parametros activos | 30.248.425 (top-3 sobre 48 expertos finos de h_e=224 + experto compartido con compuerta de 352) |
| Longitud de contexto | 1000 tokens (`resolve_max_length=1000`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | es, ca, gl, eu |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE de 14 capas independientes con dimensión oculta de 384 y atención GQA con 4 cabezas de consulta y 2 de clave/valor (Q=256, KV=128). Cada capa enruta los tokens hacia 48 expertos finos de dimensión 224 mediante selección top-3, complementada con un experto compartido con compuerta de dimensión 352. El entrenamiento procesa 1.500.000.000 de tokens sobre 500.000 filas únicas con 1.000.000 de filas repetidas en 3 épocas secuenciales, usando semilla 101.

Se documentan varias innovaciones técnicas: enmascaramiento de salidas de expertos enrutados consciente de repetición (factores 0, 0,05 y 0,08), enmascaramiento léxico asimétrico compartido entre profundidades (`table_dim=32`, 2,09 millones de tablas compactas de primos módulo), estado de lengua causal intra-documento sin etiquetas (`CausalLangState`, 98,8 % de precisión causal, MI en L13 de 0,78–0,86 bits), balanceo de router ALF estilo DeepSeek-V3 (`router_aux=0`), `SplineKAN7`, `ROSA2`, `MorphEmbed + MoS-Morph`, `CopyAbstain v4` (calibración adaptativa de copia por documento) y ponderación `multiepoch_ess` conservadora (ESS ~ 0,93). El cómputo total reportado es de 2,58e17 FLOPs operacionales / 2,72e17 activos 6ND / 2,91e17 de tabla completa 6ND.

Las comprobaciones de causalidad y ventana (PR #149) reportan `future_diff=0.000e+00` y `neighbor_diff=0.000e+00` en los cinco checkpoints. El entrenamiento se realizó en 1× RTX 5090 con 16,87 GiB de VRAM pico a 177.158 tok/s.

## Capacidades

- Modelado de lenguaje autorregresivo sobre es, ca, gl y eu con ventana de 1000 tokens.
- Generación de texto y puntuación de perplejidad evaluada con `lm_eval 0.4.13` en FP32, `max_length=1000` y `prefix_token_id=1`.
- Señal interna de lengua causal a nivel intra-documento (`CausalLangState`), útil para tareas de identificación y enrutado lingüístico.
- Enrutado MoE con balanceo auxiliar nulo (`router_aux=0`), propenso a menor colapso de expertos que esquemas clásicos.
- No se documentan capacidades de tool calling, agentes, visión, audio, razonamiento extendido ni etiquetas think.
- Cobertura lingüística limitada a los cuatro idiomas listados; no hay soporte declarado para inglés ni otros idiomas.

## Casos de uso

- Investigación en arquitecturas MoE de escala reducida: el modelo permite estudiar dinámica de enrutado con 48 expertos top-3 y `router_aux=0` en una sola GPU, reproduciendo el entrenamiento en menos de 3 horas sobre una RTX 5090.
- Evaluación de escalado con datos restringidos (3 épocas): los cinco checkpoints (`ck_010`, `ck_025`, `ck_050`, `ck_075`, `ck_100`) sirven para trazar curvas de perplejidad por corte y validar técnicas de repetición de épocas.
- Detección y clasificación de lengua en textos de es, ca, gl y eu: la señal `CausalLangState` reportada (98,8 % de precisión causal) puede explotarse como cabezal auxiliar para enrutado multilingüe.
- Validación de técnicas de enmascaramiento léxico y calibración de copia: los componentes `MorphEmbed`, `MoS-Morph` y `CopyAbstain v4` son candidatos a ablaciones controladas sobre corpus iberorromances.
- Experimentación en entornos académicos con presupuesto de cómputo mínimo: el checkpoint ocupa 2,8 GB en safetensors y se entrenó en 16,87 GiB de VRAM pico, lo que permite replicar el flujo completo en una estación de trabajo equipada con RTX 4090 o RTX 5090.
- Base de partida para ajuste fino multilingüe en castellano, catalán, gallego y euskera cuando se prioriza licencia Apache 2.0 y huella reducida frente a modelos de mayor tamaño.

## Benchmarks y rendimiento

Resultados de `lm_eval 0.4.13` en FP32 con `max_length=1000` y `prefix_token_id=1` (valores de perplejidad, menores son mejores):

| Corte | Tokens | ES | CA | GL | EU | Ponderado |
|---|---:|---:|---:|---:|---:|---:|
| ck_010 | 150.000.000 | 1,047821 | 1,166977 | 1,222157 | 1,344833 | 1,165922 |
| ck_025 | 375.000.000 | 0,961556 | 1,059885 | 1,118085 | 1,224828 | 1,065182 |
| ck_050 | 750.000.000 | 0,927246 | 1,015719 | 1,075814 | 1,170280 | 1,023261 |
| ck_075 | 1.125.000.000 | 0,904706 | 0,989647 | 1,049207 | 1,140107 | 0,997675 |
| ck_100 | 1.500.000.000 | 0,892708 | 0,975477 | 1,035404 | 1,121396 | 0,983539 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de tarea en la información disponible.

## Requisitos de hardware

- Inferencia en FP32: el modelo tiene 140,7 millones de parámetros totales, lo que supone en torno a 0,56 GB de pesos; con activaciones y KV cache para contexto de 1000 tokens cabe holgadamente en GPUs de consumo.
- El entrenamiento reportado usó 1× RTX 5090 con 16,87 GiB de VRAM pico y 177.158 tok/s.
- GPU recomendadas: RTX 4090, RTX 5090 o superiores; también cabe en GPUs de gama media con al menos 8 GB de VRAM en FP32 o cuantizado.
- No se documentan opciones de despliegue (vLLM, llama.cpp, Ollama, TGI) ni formato GGUF; los pesos están en safetensors.
- Latencia y throughput de inferencia: no disponible. Como referencia, el throughput de entrenamiento reportado es de 177.158 tok/s.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia estructural, el propio autor cita DeepSeek-V3 únicamente por el esquema de balanceo de router ALF, sin ofrecer cifras comparativas de rendimiento.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| iberia-500k-c-minigolfo-s101 | 140,7 M totales / 30,2 M activos | 1000 tokens | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Tamaño muy reducido (30,2 millones de parámetros activos) y ventana de contexto de solo 1000 tokens: no es adecuado para tareas de razonamiento complejo, código extenso ni conversaciones multi-turno largas.
- Entrenado exclusivamente en las primeras 500.000 filas de `rubenfb23/parametro-golfo-train` durante 3 épocas, lo que implica fuerte sesgo hacia ese subconjunto y riesgo de sobreajuste a sus dominios y estilos.
- Cobertura lingüística restringida a es, ca, gl y eu; comportamiento en otros idiomas no está documentado y previsiblemente será degradado.
- Riesgo de alucinación no cuantificado; no hay evaluación de benchmarks generativos ni de fidelidad factual.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no documenta filtros de seguridad ni alineación (no se menciona RLHF ni DPO).
- Los valores de perplejidad reportados (inferiores a 1,4 en todos los cortes) proceden de una configuración concreta de `lm_eval` (`prefix_token_id=1`, `max_length=1000`); no deben compararse directamente con perplejidades de otros modelos ni pipelines.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y la tarjeta no documenta parámetros de generación (temperatura, top-p) ni procedimientos de evaluación cualitativa.
- Los resultados de causidad reportados (`future_diff=0.000e+00`, `neighbor_diff=0.000e+00`) provienen de la PR #149 del propio autor y no se han verificado externamente.

## Enlaces

- Hugging Face: https://huggingface.co/FranJAndreo/iberia-500k-c-minigolfo-s101
- Dataset de entrenamiento: https://huggingface.co/datasets/rubenfb23/parametro-golfo-train (revision `afaac338583a34e7437504a26f2bfb12f7424285`)
- Paper, blog, repositorio de código y demos: no disponibles en la información proporcionada.
