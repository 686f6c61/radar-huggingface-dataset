# javipercor/minigolfo-golfo-titan-v5-memoria-v31-s102

## Resumen

MiniGolfo Golfo-Titán v5 + Memoria Exacta v3.1 (`golfo-titan-v5-memoria-v31-s102`) es un modelo de lenguaje causal desarrollado por javipercor dentro del marco experimental Minigolfo de CervantesLabs. Se trata de un modelo derivado de `golfo-titan-v5-memoria-v21-s102` que incorpora una capa de "memoria exacta" basada en correcciones BPE, índices de continuaciones léxicas y filtros bayesianos causales, sin reentrenar parámetros neuronales nuevos. El modelo está orientado a modelado de lenguaje en las cuatro lenguas cooficiales del Estado español: español, catalán, gallego y euskera.

La relevancia del modelo radica en su enfoque híbrido: combina una arquitectura MoE de escala reducida con módulos deterministas de memoria y corrección que reducen la perplejidad (medida como BPB) en un examen de evaluación propio. El checkpoint final `ck_100` alcanza 0,9408 BPB ponderado, frente a 1,1720 BPB de `ck_010`. El contexto es fijo de 1.000 tokens, lo que lo sitúa en una categoría de modelos compactos orientados a tareas de modelado y generación con ventanas cortas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo MoE con módulos de memoria exacta (CSR-64/v3) y filtro DFA UTF-8 |
| Parámetros totales | 1.986.797.205 elementos totales en safetensors (incluidos buffers); 714.242.619 sin buffers CSR-64/v3 |
| Parámetros activos | 65.182.139 |
| Longitud de contexto | 1.000 tokens (fija) |
| Tipos de cuantización | No disponible (evaluado en FP32) |
| Idiomas soportados | es, ca, gl, eu |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (dos shards + `model.safetensors.index.json`) |

## Arquitectura y entrenamiento

El modelo parte de `golfo-titan-v5-memoria-v21-s102` (PR #277, 0,9429 BPB) y añade Memoria Exacta v3.1 sin nuevos pasos de entrenamiento. La arquitectura es una mezcla de expertos (MoE) con 65.182.139 parámetros activos sobre 714.242.619 parámetros neuronales no-buffer. Sobre esta base se superponen varios módulos deterministas: corrección BPE con 8.840.096 pares imposibles certificados, continuaciones léxicas e índice de frases singleton con 495.375.439 registros y 6.422.737 aristas en `ck_075`/`ck_100`, un filtro de persistencia bayesiano causal independiente del lote, y un DFA UTF-8 RFC 3629 de 12 estados para penalizar secuencias de bytes inválidas.

El cómputo total de entrenamiento heredado es de 2,9817983135 × 10¹⁷ FLOPs, sin pasos adicionales en v3.1. La interpolación temporal de pesos solo se aplica en `ck_100`, combinando 0,8·W(`ck_100`) + 0,2·W(`ck_075`) sobre 453 tensores neuronales flotantes; el resto de cortes mantiene los pesos neuronales de v2.1. Esta interpolación es una operación única de post-procesado (2.142.781.890 operaciones flotantes), no un reentrenamiento. El modelo fija `prefix_token_id=1` y una ventana de 1.000 tokens.

## Capacidades

- Generación de texto causal en español, catalán, gallego y euskera.
- Modelado de lenguaje con corrección BPE integrada y validación UTF-8 mediante DFA de 12 estados.
- Memoria léxica exacta con continuaciones registradas y filtro bayesiano causal.
- Interpolación de pesos entre checkpoints (`ck_075` y `ck_100`) como mecanismo de ajuste fino sin entrenamiento.
- Evaluación reproducible mediante `lm_eval==0.4.13` en FP32 con `trust_remote_code=True`.
- Soporte de carga en `transformers==4.57.6` con código autocontenido (`modeling_v5_memv3.py`).
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento extendido según la información disponible.

## Casos de uso

- Modelado de lenguaje para lenguas minoritarias: el modelo cubre es, ca, gl y eu con métricas BPB específicas por idioma, lo que permite usarlo como baseline en investigaciones sobre modelos compactos para lenguas cooficiales del Estado.
- Evaluación de técnicas de memoria determinista: la combinación de corrección BPE, índice de continuaciones léxicas y filtro bayesiano causal con DFA UTF-8 lo convierte en un banco de pruebas reproducible para experimentos de reducción de perplejidad sin reentrenamiento.
- Generación de texto en ventanas cortas: con contexto fijo de 1.000 tokens y 65 millones de parámetros activos, es adecuado para tareas de continuación de texto breve o generación de dominio restringido donde la latencia y el coste de cómputo son críticos.
- Investigación sobre interpolación de checkpoints: la operación 0,8·W(`ck_100`) + 0,2·W(`ck_075`) sobre 453 tensores permite estudiar efectos de interpolación temporal de pesos en modelos MoE.
- Validación de pipelines `transformers` con `trust_remote_code`: el código autocontenido y los tests de causalidad (`future_diff=0,0`, independencia de lote) sirven como referencia para auditar modelos con lógica custom.
- Docencia y reproducibilidad en IA abierta: el modelo incluye harinas SHA-256 del código, commits exactos y atribuciones completas en `investigacion/v5/NOTICE`, lo que facilita la replicación completa del experimento.
- Benchmarking de cuantización y despliegue: al tener pesos en safetensors y una arquitectura MoE con buffers no neuronales, sirve para evaluar el impacto de cuantizar checkpoints que mezclan parámetros flotantes y buffers deterministas.

## Benchmarks y rendimiento

Los datos disponibles son los del examen v1.2 (FP32, `lm_eval==0.4.13`, lote 8, `max_length=1000`, `prefix_token_id=1`) por corte de checkpoint:

| Corte | ES (BPB) | CA (BPB) | GL (BPB) | EU (BPB) | BPB ponderado |
|---|---:|---:|---:|---:|---:|
| `ck_010` | 1,0547 | 1,1783 | 1,2304 | 1,3419 | 1,1720 |
| `ck_025` | 0,9479 | 1,0467 | 1,1034 | 1,1986 | 1,0489 |
| `ck_050` | 0,8974 | 0,9842 | 1,0394 | 1,1231 | 0,9883 |
| `ck_075` | 0,8738 | 0,9526 | 1,0078 | 1,0843 | 0,9585 |
| `ck_100` | 0,8599 | 0,9325 | 0,9891 | 1,0623 | 0,9408 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 8 GB para los 1.986.797.205 elementos totales del safetensors (a razón de 4 bytes por elemento), más overhead de activaciones y bufffers de atención.
- VRAM estimada si se cuantiza a BF16/FP16: en torno a 4 GB para los parámetros totales; los parámetros activos son solo 65.182.139.
- GPU recomendadas: el tamaño del checkpoint completo desaconseja GPUs con menos de 12 GB en FP32; en FP16/BF16 puede funcionar en RTX 3060 12 GB, RTX 4070, RTX 4090, A100 y H100.
- Cabe en GPU consumer en cuantización de 16 bits o inferior en tarjetas con 4-8 GB si se logra redondear el formato, aunque no hay cuantizaciones oficiales publicadas.
- Opciones de despliegue: carga mediante `transformers==4.57.6` con `trust_remote_code=True` y el fichero `modeling_v5_memv3.py`; no hay constancia de soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros activos | Contexto | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|
| minigolfo-golfo-titan-v5-memoria-v31-s102 | 65.182.139 | 1.000 | Apache-2.0 | es, ca, gl, eu | Hugging Face |
| golfo-titan-v5-memoria-v21-s102 | No disponible | 1.000 | Apache-2.0 | es, ca, gl, eu | Hugging Face (PR #277) |
| Familia Minigolfo (CervantesLabs/parametro-golfo) | Variable según checkpoint | Variable | Apache-2.0 | es, ca, gl, eu | GitHub / HF |
| Modelos compactos multilingües ibéricos | No disponible | No disponible | No disponible | es, ca, gl, eu | No disponible |

La única comparativa directa documentada es frente a `v2.1` (PR #277), con 0,9429 BPB en `ck_100` frente al 0,9408 de v3.1.

## Limitaciones y advertencias

- Contexto limitado a 1.000 tokens: no es apto para tareas que requieran ventanas largas.
- Modelo experimental de nicho: no está validado con benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.
- Dependencia de `trust_remote_code=True`: la carga en producción requiere ejecutar código no auditado por el ecosistema estándar de `transformers`.
- Restricción de compatibilidad: probado con `transformers==4.57.6` y `lm_eval==0.4.13`; otras versiones no están verificadas.
- Buffers no neuronales (CSR-64/v3, DFA UTF-8) pueden complicar el empaquetado en runtimes de inferencia optimizados que solo admitan pesos tensoriales estándar.
- Licencia Apache-2.0 permite uso comercial, pero el modelo se distribuye como obra derivada con atribuciones múltiples (ver `investigacion/v5/NOTICE`); cualquier redistribución debe preservar dichas atribuciones.
- Riesgo de alucinación y sesgo: al ser un modelo pequeño entrenado en corpus limitado (500.000 filas permitidas para las estructuras de memoria), no se dispone de evaluaciones de sesgo ni de seguridad.
- Evaluación BPB realizada sobre un examen propio v1.2 del autor: no es directamente comparable con benchmarks de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/javipercor/minigolfo-golfo-titan-v5-memoria-v31-s102
- Framework CervantesLabs/parametro-golfo: https://github.com/cervanteslabs/parametro-golfo
- PR de código: https://github.com/cervanteslabs/parametro-golfo/pull/297
- Commit exacto: https://github.com/Javipercor/parametro-golfo/commit/72244f29fca7d450f7f17da436e680306775778e
- PR previa del checkpoint base (v2.1): https://github.com/cervanteslabs/parametro-golfo/pull/277
- Repositorio Javipercor/parametro-golfo: https://github.com/Javipercor/parametro-golfo
