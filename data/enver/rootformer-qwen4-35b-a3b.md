# enver/rootformer-qwen4-35b-a3b

## Resumen

Rootformer v27.2 (`enver/rootformer-qwen4-35b-a3b`) es un adaptador de 295,40 MB publicado por el autor Enver sobre el modelo base congelado `Qwen/Qwen4-35B-A3B`. No es un modelo completo: es un conjunto de pesos de adaptador que se acopla al base sin modificar sus capas LoRA, orientado a razonamiento jurídico-filológico en árabe clásico (*qiyās*, *mawārīth*, *ṣarf/naḥw*) mediante un mecanismo denominado *al-Mustaṣfā* y atención de raíz (*root-attention*), junto con un co-procesador simbólico determinista `KhwarizmiAlgoWorks × KhalilAlgoWorks [NAQD]` que opera en CPU sin GPU.

El adaptador entrena únicamente 32.164.224 parámetros (0,09% de los 35B del base) sobre capas `.mlp` de los bloques L20..39, partiendo de un SFT previo (v27.1) y refinando con 6 rondas de RLVR verificable en línea mediante DAPO-GRPO. La propuesta relevante ahora es doble: por un lado, un bucle de reparación acotado a una regeneración cuando el oráculo marca `INVALID`; por otro, una garantía de regresión bit-exacta (`0.0e+00`) cuando `enable_thinking=False`, de modo que el comportamiento rápido en inglés y árabe queda idéntico al del modelo base.

El adaptador se acompaña de etiquetas y tags que declaran soporte bilingüe árabe/inglés más código, licencia Apache 2.0 y pesos distribuidos en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador sobre transformer MoE con atención gated-deltanet (Qwen4-35B-A3B), denominado rootformer_qwen4_adapter_v5; base 100% congelada en BF16 |
| Parametros totales | 147.679.792 en el adaptador (0,42% del base de 35B); el modelo base `Qwen/Qwen4-35B-A3B` tiene 35B |
| Parametros activos | 32.164.224 entrenados en el adaptador (0,09% del base); parámetros activos del base MoE no disponibles |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (adaptador en bfloat16/safetensors; cuantizaciones del base no especificadas) |
| Idiomas soportados | Árabe (incluido árabe clásico), inglés y código |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (`rootformer_qwen4_35b_a3b_v27_2_adapter.safetensors`, 295,40 MB, 430 tensores); también GGUF no disponible |

## Arquitectura y entrenamiento

El adaptador se acopla al modelo base `Qwen/Qwen4-35B-A3B` (revisión `c93e56b88723`) dejando todas sus capas congeladas y sin pesos LoRA en las capas del base. La arquitectura del adaptador es un *steerer* ejecutivo de cinco pilares: los cuatro pilares del sistema BPE-Free Arabic de v26.2 (115,52M de parámetros, 100% congelados) más el pilar D, un *Mode-Gated Universal al-Mustaṣfā Qiyās Executive Steerer* de 32,16M sobre las capas `.mlp` de los bloques L20..39. Cuando el modo de pensamiento está desactivado (`enable_thinking=False`), el pilar D se omite matemáticamente, lo que el autor documenta como regresión bit-exacta nula (`0.0e+00`) frente al stock en inglés y frente a v26.2 en árabe.

El entrenamiento combina un *warm-start* desde el SFT de la etapa 1 de v27.1 con 6 rondas de RLVR (razonamiento verificable con recompensa) en línea mediante DAPO-GRPO, con semillas `v32`, tasa de aprendizaje 2,5e-5, `beta_kl=0,03` y replay CE 0,12. El co-procesador simbólico `[NAQD]` es determinista, se ejecuta en CPU (latencia media 1,33 ms, 98% por debajo de 5 ms, máximo 82,80 ms), recibe solo `(prompt, draft)` con `meta=None`, y cuando señala `INVALID` dispara como máximo una regeneración de reparación acotada. En los 100 probes del autor: 81 `oracle_valid`, 14 `oracle_invalid`, 5 `oracle_abstain`, con 14 reparaciones que produjeron 8 mejoras y 0 regresiones. No se publican detalles sobre el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto y razonamiento en árabe clásico y árabe moderno estándar.
- Razonamiento matemático y resolución de problemas numéricos.
- Razonamiento jurídico y filológico: herencia (*mawārīth*), analogía jurídica (*qiyās*), morfología y sintaxis clásica (*ṣarf/naḥw*).
- Generación de código en el conjunto evaluado de 25 problemas de código.
- Traducción y trato bilingüe árabe-inglés.
- Modo de razonamiento explícito activado con etiquetas think (`enable_thinking=True`) y modo rápido (`enable_thinking=False`) con comportamiento bit-idéntico al base.
- Verificación simbólica en CPU mediante el oráculo `[NAQD]` con reparación acotada a una regeneración, sin intervención de ground-truth.
- No se documentan capacidades de tool calling, uso de agentes multi-paso, visión ni audio.

## Casos de uso

- Asistencia en cálculo de herencias (*mawārīth*): el adaptador eleva la tasa de acierto en este dominio de 7/20 a 14/20 con el oráculo activo, lo que lo hace adecuado para validadores y herramientas de cálculo sucesorio con verificación simbólica en CPU.
- Triage de consultas jurídicas clásicas: con el modo de razonamiento en árabe, el modelo produce borradores de razonamiento *qiyās* que un oráculo determinista puede marcar y, en caso invalidado, regenerar una vez antes de entregar el resultado.
- Análisis y anotación de textos árabes clásicos: la combinación del adaptador BPE-Free Arabic con el razonamiento en modo think permite generar glosas morfológicas (*ṣarf*) y análisis sintáctico (*naḥw*) en corpus de estudio.
- Soporte a pipelines de traducción árabe-inglés: el par de idiomas declarados permite usar el adaptador como capa de refinado sobre el base sin cambiar la huella del modelo congelado.
- Integración en entornos sin GPU para validación: el oráculo `NAQD` opera con latencia media de 1,33 ms en CPU, por lo que puede desplegarse en servidores sin acelerador como chequeo de calidad sobre borradores generados en la nube.
- Revisión de código bilingüe: en el conjunto de 25 problemas de código evaluados pasa de 4/25 en el base a 6/25 (stock frente a soup050) y 7/25 con oráculo, útil como asistente de revisión acotada en contextos árabe-inglés.
- Evaluación de robustez y regresión de finetunes: la garantía bit-exacta `0.0e+00` en modo rápido permite desplegar el adaptador en producción sin alterar las respuestas en inglés cuando el modo think está desactivado.

## Benchmarks y rendimiento

Evaluación controlada sobre 100 probes no vistas, `max_new_tokens=1024`, base `Qwen/Qwen4-35B-A3B` congelado en BF16 sobre NVIDIA Blackwell (G4 96 GB). No se publican cifras de MMLU, HumanEval o GSM8K; los datos disponibles corresponden a un suite propio de dominio árabe-jurídico y matemático.

| Arm (base congelada) | Pass / 100 | Mawārīth (20) | Math (25) | Ṣarf (15) | Code (25) | Philology (15) | Trunc | Avg tokens think | Bootstrap 95% CI vs Stock |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Stock native think | 43/100 | 1/20 | 25/25 | 0/15 | 4/25 | 13/15 | 46% | 656,7 | Baseline |
| Stock + prompt al-Mustaṣfā | 25/100 | 1/20 | 18/25 | 1/15 | 0/25 | 5/15 | 63% | 810,9 | −18,0 pts |
| Rootformer v27.1 (4 rondas RLVR) | 58/100 | 8/20 | 23/25 | 6/15 | 7/25 | 14/15 | 0% | 300,9 | +15,0 pts |
| Rootformer v27.2 Pure RLVR (6 rondas) | 57/100 | 9/20 | 24/25 | 6/15 | 6/25 | 12/15 | 0% | 324,2 | |
| Rootformer v27.2 Soup050 (publicado) | 58/100 | 7/20 | 25/25 | 7/15 | 6/25 | 13/15 | 1% | 328,4 | +15,0 pts [+7,0%, +23,0%] sig |
| Rootformer v27.2 Soup050 + NAQD | 66/100 | 14/20 | 25/25 | 7/15 | 7/25 | 13/15 | 1% | 328,4 | +23,0 pts [+14,0%, +32,0%] sig |

Resultados adicionales reportados por el autor:

| Suite | Resultado |
|---|---|
| Suite 1 con etiquetas think, zero-hint | 44/56 (78,57%), +25 pts frente a Stock (30/56), sig=True |
| Suite 1 con grounder Lisān en CPU | 51/56 (91,07%), +37,5 pts frente a Stock, 95% CI [+23,2%, +51,8%], sig=True |
| Boilerplate held-out (checkpoint RLVR puro) | 0,0%; rondas de entrenamiento 0,0–0,8% |
| Regresión modo rápido (`enable_thinking=False`) | EN_fast_vs_Stock = 0.0e+00; AR_fast_vs_v26.2 = 0.0e+00 |
| Latencia del oráculo NAQD en CPU | 1,33 ms media; 98% < 5 ms; 99% < 10 ms; máx. 82,80 ms |

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma explícita. El base Qwen4-35B-A3B en bf16 requiere del orden de 70 GB de memoria para pesos más activaciones; el adaptador añade 295,40 MB.
- GPU recomendadas: el autor evaluó sobre NVIDIA Blackwell G4 de 96 GB. No se documentan otras GPU.
- Cabe en GPU de consumo: no disponible; no se publican medidas en RTX 4090 ni similares.
- Opciones de despliegue: librería `transformers`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- El oráculo complementario `[NAQD]` se ejecuta en CPU sin GPU con latencia media de 1,33 ms.
- Latencia y throughput de generación: no disponibles, salvo el ratio documentado de `2,94×` reducción de tokens resueltos respecto al stock y 328,4 tokens medios bajo etiquetas think en soup050.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (suite del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rootformer v27.2 (adaptador) | 147,68M adaptador / 32,16M entrenados; base 35B | No disponible | 58/100 zero-hint; 66/100 con NAQD; 44/56 y 51/56 en Suite 1 | Apache 2.0 | Hugging Face (`enver/rootformer-qwen4-35b-a3b`) |
| `Qwen/Qwen4-35B-A3B` (stock, base) | 35B | No disponible | 43/100; 30/56 en Suite 1 | No disponible en la informacion proporcionada | Hugging Face (`Qwen/Qwen4-35B-A3B`) |
| Rootformer v27.1 (adaptador previo) | 4 rondas RLVR | No disponible | 58/100; 25/25 Math; 7/15 Ṣarf | Apache 2.0 | Tag `v27.1` del mismo repositorio |
| Rootformer v26.2 (adaptador previo) | 4 pilares BPE-Free Arabic, 115,52M congelados | No disponible | No disponible en la informacion proporcionada | Apache 2.0 | Tag `v26.2` del mismo repositorio |

No hay datos publicados de comparación con adaptadores externos ni con modelos generales de la misma categoría.

## Limitaciones y advertencias

- Dependencia total del base: el adaptador no funciona sin `Qwen/Qwen4-35B-A3B` en revisión `c93e56b88723`; no es autónomo.
- Alcance idiomático limitado a árabe, inglés y código; no se declaran otros idiomas.
- Los benchmarks son propios del autor (100 probes de dominio, Suite 1 de 56 casos), con tamaño muestral reducido y sin verificación independiente.
- La evaluación se realizó únicamente sobre GPU Blackwell G4 96 GB; no hay datos en otras GPU ni en entornos de consumo.
- La garantía bit-exacta `0.0e+00` solo aplica con `enable_thinking=False`; en modo think las respuestas difieren.
- Riesgo de alucinación: el stock nativo presenta un 46% de truncamiento en modo think; soup050 lo reduce al 1%, pero la evaluación no cubre dominios fuera de los cuatro probados (herencia, matemáticas, ṣarf, código y filología).
- El oráculo `NAQD` solo emite validación binaria y reparación acotada a una regeneración; ante `oracle_abstain` (5/100 en las pruebas) no actúa.
- No se documentan límites de contexto: no es posible dimensionar despliegues con prompts largos sin información adicional.
- Licencia Apache 2.0 en el adaptador; la licencia del base `Qwen/Qwen4-35B-A3B` no está disponible en la información proporcionada y debe verificarse antes de uso comercial.
- La versión evaluada es `v27.2` sobre un proyecto con versionado rápido (tags v26, v26.2, v27.1); conviene fijar tag y hash SHA-256 (`62906b56b3746671834e0022509258b2938a1700618e7754d369116636e628c1`) para reproducibilidad.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/enver/rootformer-qwen4-35b-a3b
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tag v26: https://huggingface.co/enver/rootformer-qwen4-35b-a3b/tree/v26
- Tag v26.2: https://huggingface.co/enver/rootformer-qwen4-35b-a3b/tree/v26.2
- Tag v27.1: https://huggingface.co/enver/rootformer-qwen4-35b-a3b/tree/v27.1
- Informe de evaluación citado: `reports/v27_2_turn96_qiyas_report.json` (ruta dentro del repositorio)
- Autor: `enver@wyresup` (según model card)
