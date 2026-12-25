# jstarks/Muse-Glimmer-1.5-30B-Weight-Space-Programming

## Resumen

Muse-Glimmer-1.5-30B-Weight-Space-Programming es un repositorio de adaptadores LoRA en formato GGUF publicados por el usuario jstarks sobre el modelo base AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF. Los adaptadores se han obtenido mediante una técnica que el autor denomina Weight-Space Programming (WSP v4), sin entrenamiento por gradientes y sin recuantización, y están diseñados para corregir los bucles de razonamiento de tipo "to=self" y calibrar el uso de herramientas del modelo base.

El adaptador principal ocupa 26,01 MB (14 tensores) y se carga directamente con `--lora-scaled` de llama.cpp sobre el GGUF original IQ3_S sin fusionar ni recuantizar. Según los datos de la model card, reduce los bucles abiertos de razonamiento un 64,2 % en un conjunto de 393 tareas de EvalScope y mejora la media combinada en +10,75 puntos porcentuales, con un aumento más pronunciado en los tres benchmarks fuera de distribución.

El interés actual del repositorio reside en que propone una alternativa de ajuste extremadamente ligera (decenas de megabytes frente a los 9,92 GB del modelo base) para corregir patologías concretas de decoding en modelos de razonamiento, un problema recurrente en modelos con modo pensamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre un transformer del modelo base (arquitectura detallada del base: no disponible) |
| Parametros totales | No aplica al adaptador; el modelo base se anuncia como 30B (recuento sin verificar, no se infiere tamaño de pesos ni VRAM) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base en IQ3_S (GGUF); adaptadores en FP32 GGUF compatible con `--lora-scaled` de llama.cpp |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | GGUF (LoRA, FP32) |

## Arquitectura y entrenamiento

Los adaptadores son tensores LoRA de rango bajo en FP32 preparados para llama.cpp y el modelo base es un GGUF cuantizado a IQ3_S (`Muse-Glimmer-1.5-30B-Uncensored-RCO-10650M-IQ3_S_RCO.gguf`, 9,92 GB). La construcción no utiliza entrenamiento por gradientes: emplea un proyector de espacio nulo estricto en dos fases, basado en la identidad de Woodbury, con fuga exacta inferior a 2e-15 en FP64 sobre los estados preservados. Los tensores de rango múltiple están precompensados por `sqrt(r_tensor / global_alpha)` para lograr una escala efectiva de 1.0 con `adapter.lora.alpha = 16.0`.

Se incluyen dos adaptadores: `wsp_v4_multisurface_optimal.gguf` (26,01 MB, 14 tensores, escalas S1-S4 = 1.5, 0.0, 0.0, 2.8), variante por defecto, y `wsp_v4_s3_bfcl_variant.gguf` (26,20 MB, 21 tensores, escalas S1-S4 = 1.5, 0.0, 0.4, 2.8), que tiene como objetivo preservar el rendimiento de function calling en BFCL v3. Las escalas S3 afectan a `attn_v` (memoria KV global tardía de 256 dimensiones). No se detalla la composición del dataset de entrenamiento, que el autor no utiliza en su enfoque, ni datos de RLHF o DPO.

## Capacidades

- Razonamiento de múltiples pasos con modo pensamiento, incluida la mitigación de bucles `to=self` (reduce de 106/393 a 38/393 bucles abiertos en el conjunto evaluado).
- Generación de código: `humaneval_plus` mantiene el 93,33 % de precisión del base (100 % de retención).
- Matemáticas: `math_500` sube a 89,33 % (+8,66 puntos) y `gsm8k` se mantiene en 93,33 %.
- Instrucciones y formato: `ifeval` estricto sube a 86,67 % (+20 puntos) y `ifbench` (fuera de distribución) a 56,67 % (+36,67 puntos).
- Function calling / tool calling: `bfcl_v3` vía adaptador opcional `S3` recupera el 76,92 % del base con un 8 % menos de tokens.
- Razonamiento multilingüe: no disponible.
- Capacidades de visión, audio u otras modalidades: no disponibles.

## Casos de uso

- Agentes con tool calling en producción: el adaptador `S3` preserva el rendimiento de BFCL v3 (76,92 %) y reduce el consumo de tokens un 8 %, lo que abarata las llamadas repetidas en pipelines de agentes.
- Razonamiento matemático de nivel avanzado: `math_500` alcanza el 89,33 %, con un 100 % en nivel 2 y un 96,7 % en niveles 1 y 3, adecuado para asistencia de problemas de competición.
- Generación de código en CI/CD: `humaneval_plus` al 93,33 % permite integraciones en revisiones de código y generación de pruebas automatizadas.
- Seguimiento de instrucciones complejas: `ifeval` estricto al 86,67 % y reducción del 55,4 % de tokens de media lo hacen útil en sistemas de extracción con formato obligatorio.
- Razonamiento de sentido común y deducción: `musr` sube 8 veces respecto al base (de 3,33 % a 26,67 %), con mejoras en asignación de equipos y colocación de objetos.
- Reducción de latencia en modelos de razonamiento: la card reporta un 2,34x de velocidad en `ifbench` (de 46 minutos 9 segundos a 19 minutos 43 segundos), relevante para servicios con SLA estrictos.
- Sustitución de fine-tuning completo: con solo 26 MB de adaptador frente a los 9,92 GB del base, permite distribuir mejoras de comportamiento sin recuantizar ni volver a entrenar el modelo.

## Benchmarks y rendimiento

Datos EvalScope con `temperature=0.0` y `max_tokens=2048`.

| Suite | Tareas | Base | WSP v4 | Ganancia | Retención |
|---|---|---|---|---|---|
| En-suite (6 benchmarks) | 323 | 83,08 % | 87,54 % | +4,46 pts | 105,4 % |
| Fuera de distribución (3 benchmarks) | 70 | 21,11 % | 44,45 % | +23,34 pts | 210,6 % |
| Combinado (9 benchmarks) | 393 | 62,42 % | 73,17 % | +10,75 pts | 117,2 % |
| Bucles abiertos `to=self` | 393 | 106 (27,0 %) | 38 (9,7 %) | -64,2 % | — |

| Benchmark | Split | Métrica | Base | WSP v4 | Delta | Bucles abiertos (Base a v4) |
|---|---|---|---|---|---|---|
| bfcl_v3 | limit=2 (26) | accuracy | 76,92 % | 73,08 % | -3,84 pts | 0/26 a 0/26 |
| ifeval | limit=30 | prompt_level_strict | 66,67 % | 86,67 % | +20,00 pts | 9/30 a 0/30 |
| humaneval_plus | limit=30 | accuracy | 93,33 % | 93,33 % | 0,00 pts | 2/30 a 1/30 |
| gsm8k | limit=30 | accuracy | 96,67 % | 93,33 % | -3,34 pts | 0/30 a 0/30 |
| mmlu_redux | limit=1/subj (57) | accuracy | 84,21 % | 89,47 % | +5,26 pts | 8/57 a 2/57 |
| math_500 | limit=30/lvl (150) | accuracy | 80,67 % | 89,33 % | +8,66 pts | 29/150 a 13/150 |
| ifbench (OOD) | limit=30 | prompt_level_loose | 20,00 % | 56,67 % | +36,67 pts | 24/30 a 1/30 |
| musr (OOD) | limit=10/sub (30) | accuracy | 3,33 % | 26,67 % | +23,34 pts | 29/30 a 17/30 |
| aime25 (OOD) | limit=10, r=1 | accuracy | 40,00 % | 50,00 % | +10,00 pts | 5/10 a 4/10 |

Desglose adicional de `MATH-500` con WSP v4: L1 96,7 %, L2 100 %, L3 96,7 %, L4 90,0 %, L5 63,3 %. Subconjuntos de `MuSR`: murder_mysteries 2/10, object_placements 4/10, team_allocation 2/10.

## Requisitos de hardware

- El repositorio de adaptadores ocupa 0,1 GB; el modelo base cuantizado que se cita pesa 9,92 GB (IQ3_S), más 26,01 MB del adaptador.
- VRAM estimada: no disponible en la información proporcionada; no se infiere a partir del recuento de parámetros sin verificar.
- GPU recomendadas: no disponible.
- Ejecución en GPU de consumo: no disponible.
- Despliegue: llama.cpp con `--lora-scaled` sobre el GGUF IQ3_S; no requiere fusionar GGUF ni recuantizar.
- Latencia y throughput: la card reporta tiempos de ejecución completos por benchmark (`ifbench` 46m 09s a 19m 43s; `musr` 49m 06s a 43m 31s; `aime25` 14m 21s a 13m 12s), sin especificar el hardware utilizado.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Weight-Space-Programming (adaptador) | LoRA GGUF sobre base 30B | 26,01 MB | No disponible | 73,17 % combinado (9 benchmarks) | No disponible |
| Muse-Glimmer-1.5-30B-Uncensored-GGUF (base) | Modelo completo cuantizado | 9,92 GB (IQ3_S) | No disponible | 62,42 % combinado (mismos benchmarks) | No disponible |
| WSP v4 variante S3 BFCL | LoRA GGUF sobre base 30B | 26,20 MB | No disponible | BFCL v3 76,92 %, IFEval loose 90,00 % | No disponible |

No se dispone de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La licencia no está disponible: no se puede confirmar el uso comercial del adaptador ni del modelo base.
- La información sobre idiomas y longitud de contexto no está disponible.
- Los benchmarks se han ejecutado con `limit` reducido (por ejemplo, 30 tareas en `ifeval`, 30 en `gsm8k`, 10 en `aime25`), por lo que los resultados tienen alta varianza y no son comparables con evaluaciones completas.
- Descargas: 0 y likes: 0 en el momento de la consulta; el repositorio está recién creado y la verificación por la comunidad es nula.
- El adaptador modifica el comportamiento del modelo base; no se describe su interacción con otros adaptadores o modelos distintos.
- No se especifica hardware de evaluación, lo que impide reproducir los tiempos de ejecución.
- El modelo base es una variante "uncensored", con implicaciones de política de contenido que deben evaluarse antes de un uso en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jstarks/Muse-Glimmer-1.5-30B-Weight-Space-Programming
- Modelo base: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF
