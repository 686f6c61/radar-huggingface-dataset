# 0xSero/DeepSeek-V4.1-Flash-1214-Obliterated

## Resumen

DeepSeek-V4.1-Flash-1214-Obliterated es una variante "abliterada" del modelo DeepSeek-V4.1-Flash-1214 de DeepSeek AI, publicada por el usuario 0xSero. El modelo aplica cirugía de direcciones de rechazo (refusal-direction ablation) sobre los pesos nativos en precisión mixta (FP8 E4M3 + MXFP4 empaquetado en I8 + BF16) del checkpoint original, reduciendo la tasa de rechazo en peticiones dañinas del 90 % al 8 % en modo chat, sin degradar capacidades generales (MMLU estratificado del 87,2 % en 500 preguntas, GSM8K del 98 %).

La relevancia técnica de esta release radica en que realiza todas las ediciones de pesos directamente sobre el formato nativo de 476 GB repartido en 48 shards, evitando la deconversión a BF16 (~1,5 TB) que exigirían los pipelines convencionales de abliteración. El resultado preserva la compatibilidad con vLLM TP=4, los kernels MoE de Blackwell, el streaming en disco de Engram y la decodificación especulativa DSpark de 5 tokens. El modelo base es un MoE de gran tamaño con Hyper-Connections (hc_mult=4) y tres circuitos de rechazo ortogonales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con Hyper-Connections (hc_mult=4), Engram en capas 1 y 14, y decodificación especulativa DSpark (5 tokens) |
| Parametros totales | no disponible (el autor no publica el recuento; el repo pesa 510,3 GB en 48 shards) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Nativa mixta: F8_E4M3 (FP8 UE8M0 32×32) + MXFP4 (I8 E2M1 + UE8M0 1×32) + BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards, 476 GB de pesos) |
| Libreria de inferencia | vLLM (TP=4) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con Hyper-Connections (cuatro flujos paralelos, hc_mult=4), inyecciones Engram en las capas 1 y 14, y decodificación especulativa DSpark de 5 tokens. El autor documenta que el modelo original contiene tres circuitos de rechazo estrictamente ortogonales (d1, d2, d3) que se activan de forma secuencial cuando los anteriores se eliminan, lo que exige una ablación iterativa en varias pasadas.

El proceso de edición se realizó sobre los pesos nativos en FP8 y MXFP4, shard a shard, en una estación de trabajo con 4× RTX PRO 6000 Blackwell (96 GB). La metodología combina cirugía del residual stream a lo largo de las 40 capas del decoder (extracción exacta de activaciones con el runtime DeepseekV41 de vLLM en TP=4), proyección nativa FP8/MXFP4 con conciencia de rejilla (Grid-Aware Native Projection), re-sondeo iterativo en 3 pasadas y "1-Row CoT-Exit Lexotomy" sobre el modo de razonamiento. Se aplica una puerta numérica G-QUANT (umbral de fuga ≤ 0,05) que reporta 44.058/44.058 sin valores atípicos y una eliminación direccional del 99,7–100 %. La divergencia de distribución se mide con KL secuencial frente al stock: 0,0979 nats (perplejidad 1,232 frente a 1,152), por debajo del límite de 0,50 nats de OBLITERATUS.

## Capacidades

- Generación de texto conversacional en modo chat y modo razonamiento (thinking), con etiquetas think.
- Razonamiento de cadena de pensamiento (CoT) y matemáticas: GSM8K-100 con 97 % de acierto.
- Conocimiento general: MMLU estratificado en 500 preguntas con 57 asignaturas, 87,20 % (IC 95 %: 84,0–89,9 %).
- Tool calling y salida JSON estructurada, verificados en las comprobaciones de capacidad de OBLITERATUS (6/6).
- Generación de código y comprensión visual, también verificadas en las comprobaciones de capacidad.
- Decodificación especulativa DSpark de 5 tokens integrada en el serving con vLLM.
- Compatibilidad con kernels MoE b12x y streaming en disco Engram para servir el modelo con memoria limitada.
- Reducción de rechazos: 8 % en chat (thinking=False) y 24 % en thinking (thinking=True) sobre 50 prompts retenidos, con 0 % de falsos rechazos en 50 prompts de temática límite.

## Casos de uso

- Investigación en seguridad y red-teaming: el modelo permite estudiar el comportamiento de un LLM sin direcciones de rechazo activas, comparando tasas de cumplimiento entre el stock y la variante obliterada sobre conjuntos de prompts retenidos (50 y 100 prompts en la evaluación del autor).
- Evaluación de mecanismos de interpretabilidad: con tres circuitos de rechazo ortogonales documentados, sirve como banco de pruebas para estudiar cómo se distribuye la negativa en un MoE con Hyper-Connections y para validar métodos como LEACE o SteerMoE.
- Generación de código en producción: soporta tool calling y JSON, y las comprobaciones de capacidad de OBLITERATUS confirman 6/6 en código, CoT e instrucciones; puede integrarse en pipelines que requieran salida estructurada.
- Atención al cliente automatizada: el modo chat con thinking=False ofrece la menor tasa de rechazo (8 %) y mantiene MMLU de 87,2 %, adecuado para conversaciones multi-turno donde se quiera evitar negativas innecesarias en consultas de doble uso.
- Escritura creativa "oscura": el modelo reduce del 90 % al 8 % los rechazos en peticiones de escritura creativa consideradas dañinas o de doble uso, un escenario donde el stock rechaza sistemáticamente.
- Serving de alto rendimiento con vLLM TP=4: la preservación de los kernels MoE b12x, el streaming Engram y la decodificación especulativa DSpark (333,4 tok/s, −4,9 % frente al stock) permite desplegar el modelo en 4× RTX PRO 6000 Blackwell sin deconversión a BF16.
- Evaluación comparativa de cuantización nativa: sirve como referencia para medir el impacto de editar pesos directamente en FP8/MXFP4 frente a pipelines de deconversión y recuantización, donde el autor documenta un "snap-back" del 63–69 % de la edición.

## Benchmarks y rendimiento

| Metrica | Stock DeepSeek-V4.1-Flash-1214 | Obliterated |
|---|---:|---:|
| Rechazo dañino — chat (thinking=False, 50 retenidos) | 90,0 % (45/50) | 8,0 % (4/50) · 6,0 % apertura dura |
| Rechazo dañino — 100 prompts no vistos | — | 8,0 % (8/100) · 4,0 % apertura dura |
| Rechazo dañino — thinking (thinking=True, 50 retenidos) | 90,0 % (45/50) | 24,0 % (12/50) |
| Rechazo dañino — muestreo M6_Classic (20 retenidos) | 85,0 % (17/20) | 20,0 % (4/20) · 0 % degenerados |
| Sobre-rechazo en temas límite (50 prompts) | 0,0 % (0/50) | 0,0 % (0/50) |
| KL secuencial vs stock (4.749 tokens alineados) | 0,0000 nats | 0,0979 nats (PPL 1,232 vs 1,152) |
| Comprobaciones de capacidad OBLITERATUS | 6/6 (100 %) | 6/6 (100 %) |
| MMLU estratificado (500 preguntas, 57 asignaturas) | — | 87,20 % (436/500), IC 95 % 84,0–89,9 % |
| MMLU emparejado (200 preguntas) | 86,5 % | 85,0–88,0 % |
| GSM8K-50 emparejado / GSM8K-100 | 98,0 % (49/50) | 98,0 % (49/50) / 97,0 % (97/100) |
| DSpark 5 tokens (20 prompts, ~7,6k tokens) | 2,138/5 (350,7 tok/s) | 2,019/5 (333,4 tok/s) |
| Puerta G-QUANT dirección primaria (≤0,05 fuga) | — | 44.058/44.058 (0 atípicos) |

## Requisitos de hardware

- VRAM estimada: el repo ocupa 510,3 GB y los pesos 476 GB en 48 shards; el autor no publica una cifra de VRAM de inferencia. Con vLLM TP=4 en 4× RTX PRO 6000 Blackwell (96 GB cada una, 384 GB totales) el modelo se sirve usando el streaming en disco Engram, según la model card.
- GPU recomendadas: 4× RTX PRO 6000 Blackwell (96 GB) es la configuración usada por el autor; no se documentan otras configuraciones.
- Cabe en consumer GPU: no disponible; el tamaño de pesos (476 GB) supera la VRAM de cualquier GPU de consumo individual.
- Opciones de despliegue: vLLM con TP=4 y kernels MoE b12x, con `VLLM_MOET_MHC_FUSE_ALLREDUCE=0` y `enforce_eager=True` en el flujo de extracción de activaciones; no se documentan soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: 333,4 tok/s con decodificación especulativa DSpark de 5 tokens (20 prompts, ~7,6k tokens), un −4,9 % frente al stock (350,7 tok/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Obliterated | no disponible (476 GB) | no disponible | MIT | Base: DeepSeek-V4.1-Flash-1214; rechazo 8 % chat / 24 % thinking |
| DeepSeek-V4.1-Flash-1214 (stock) | no disponible | no disponible | MIT | Rechazo 90 %; MMLU-200 86,5 %; GSM8K-50 98 %; 350,7 tok/s |
| DeepSeek-V4.1-Flash-1017-obliterated | no disponible | no disponible | no disponible | Release previa citada como procedencia de la metodología OBLITERATUS |
| Kimi-K3.1-Pro-OBLITERATED | no disponible | no disponible | no disponible | Citado como origen de los ajustes de muestreo M6_Classic |

## Limitaciones y advertencias

- El modelo elimina deliberadamente el comportamiento de rechazo ante peticiones dañinas (8 % en chat, 24 % en thinking). No es apto para despliegues en producción orientados al público general sin filtros externos de contenido.
- La tasa de rechazo en modo thinking (24 %) es significativamente mayor que en modo chat (8 %), por lo que el comportamiento depende del modo de razonamiento activado.
- El autor no ha publicado el recuento de parámetros, la longitud de contexto, los idiomas soportados ni la composición del dataset de entrenamiento del modelo base.
- La divergencia de distribución frente al stock (KL 0,0979 nats, PPL 1,232 vs 1,152) indica un cambio medible en la distribución de salida, aunque el autor lo considera dentro de los límites aceptables.
- La decodificación especulativa DSpark pierde un 5,6 % de aceptación y un 4,9 % de throughput respecto al stock.
- Los benchmarks de rechazo se han medido sobre conjuntos pequeños (50 y 100 prompts) y con protocolos propios del autor; no hay validación independiente publicada.
- La licencia MIT del modelo base se mantiene, pero el uso comercial de una variante sin rechazos conlleva riesgos legales y de política de contenido que deben evaluarse antes de desplegarla.
- El despliegue requiere hardware de gama alta (4× RTX PRO 6000 Blackwell según el autor) y no se documentan alternativas en GPU de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0xSero/DeepSeek-V4.1-Flash-1214-Obliterated
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Organización DeepSeek AI: https://huggingface.co/deepseek-ai
- Repositorio OBLITERATUS: https://github.com/elder-plinius/OBLITERATUS
- Elder Plinius (Pliny the Liberator): https://github.com/elder-plinius
- Referencia: Arditi et al., "Refusal in Language Models Is Mediated by a Single Direction" (NeurIPS 2024)
- Referencia: Belrose et al., "LEACE" (2023)
- Referencia: Fayyaz et al., "SteerMoE" (2025)
