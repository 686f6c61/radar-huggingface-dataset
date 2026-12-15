# BobClawblaw/Ergo-EXL3-4.0bpw-mcg

## Resumen

Ergo-EXL3-4.0bpw-mcg es una cuantización de 4 bits por peso (4.0 bpw) del modelo base Amazon-FMR/Ergo-bf16, un transformer MoE de gran escala con 1,1 billones de parámetros totales y 55.000 millones activos, desarrollado originalmente por Amazon-FMR. La cuantización ha sido realizada por BobClawblaw mediante el método EXL3 con codebook `mcg` y calibración Hessiana, reduciendo el peso en disco de 2,06 TiB (BF16) a 553 GiB en 65 shards safetensors.

El interés de esta versión radica en que logra un equilibrio poco habitual entre compresión y fidelidad: según la model card, presenta una divergencia KL de 0,00811 frente al modelo BF16 de referencia, lo que supone 3,33 veces menos divergencia que la cuantización oficial MXFP4 de Amazon, con un tamaño en disco 30 GiB inferior. El modelo está orientado a despliegue en Apple Silicon de gama alta (dos M5 Ultra de 512 GB con Thunderbolt 5 RDMA), con soporte de contexto de 1.048.576 tokens y decodificación especulativa mediante el drafter Ergo-dspark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (64 capas, 256 expertos enrutados + experto compartido por capa) |
| Parametros totales | 1,1 billones (1.100.000.000.000 aprox.); 294.198.476.544 en metadatos del Hub para esta cuantizacion |
| Parametros activos | 55.000 millones |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | EXL3 `mcg` 4.0 bpw (expertos MoE), BF16/FP32 nativo en capas densas y atencion; opcion q8_64 o q4_64 en carga para capas densas |
| Idiomas soportados | no disponible |
| Licencia | amazon-ergo-open-weight-license |
| Formato de pesos | safetensors (65 shards, 553 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 64 capas, 256 expertos enrutados más un experto compartido en cada capa, y una ventana de contexto de 1.048.576 tokens. La cuantización EXL3 `mcg` actúa únicamente sobre los expertos MoE enrutados de las capas L01-L63 (matrices `up_proj` [8192, 4096] y `down_proj` [4096, 8192]), almacenados por experto con tensores `trellis` (int16), `suh`/`svh` (float16) y un marcador `mcg` (int32). El resto de componentes —embeddings, capa de salida, normas, bloques de atención, MLP denso de L00, expertos compartidos, routers y escalas de normalización— se conservan en BF16/FP32 nativo (47,5 GiB).

La calibración se realizó en dos etapas con Hessianas MoE ponderadas por afinidad: 524.288 tokens (256 expertos x 2.048) procedentes de cinco dominios, incluyendo turnos de razonamiento y llamadas a herramientas con etiquetas think de Ergo, con `affinity_eps = 0.01`, Hessianas de `down_proj` posteriores a la cuantización y `scale_refit = true`. La conversión se llevó a cabo en una única NVIDIA GeForce RTX 5090 de 32 GiB. No se dispone de información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la documentación proporcionada.

## Capacidades

- Generación de texto y razonamiento de largo contexto (hasta 1.048.576 tokens).
- Modo de razonamiento con etiquetas think, según la calibración documentada con turnos de razonamiento de Ergo.
- Soporte de llamadas a herramientas (tool calling), incluido en los datos de calibración.
- Capacidad multilingüe: no disponible.
- Capacidades de visión o audio: no disponible.
- Decodificación especulativa compatible con el drafter Amazon-FMR/Ergo-dspark (6,48 GB BF16), con paridad exacta en modo greedy según la model card.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno muy largas gracias a su ventana de 1.048.576 tokens y a la caché de prompt verificada (0,32 s de TTFT en reanudación con 5,6K tokens), lo que permite mantener historiales extensos sin truncar.
- Generación de código en producción: la cuantización mantiene un 98,39% de acuerdo Top-1 y un 100% de acuerdo Top-5 en el dominio Code, con un delta de perplejidad de solo +0,075%, lo que lo hace adecuado para asistentes de código donde la fidelidad de tokens es crítica.
- Análisis de documentos técnicos extensos: con 1M de contexto y buen rendimiento en el dominio Technical (96,14% Top-1, +0,362% de perplejidad), puede procesar manuales, especificaciones o repositorios completos en una sola pasada.
- Despliegue en infraestructura Apple Silicon: el modelo está verificado en dos M5 Ultra de 512 GB con Thunderbolt 5 RDMA, con 338,6 GiB cableados por máquina a contexto completo, lo que lo convierte en una opción para equipos que no disponen de clústeres NVIDIA.
- Agentes con razonamiento multi-paso: el soporte de tool calling y las etiquetas think, junto con la decodificación especulativa con Ergo-dspark (33,5-40,4 tok/s en single-stream), permiten bucles de agente con latencia aceptable.
- Investigación sobre cuantización de MoE: el modelo sirve como referencia reproducible para estudiar el impacto de EXL3 frente a MXFP4 en modelos de más de un billón de parámetros, con métricas de KL y acuerdo de tokens publicadas por dominio.

## Benchmarks y rendimiento

Evaluación sobre 65.472 predicciones de siguiente token retenidas (64 x 1.024 secuencias en Code, Technical, Wiki y C4), en FP64 sobre el vocabulario completo de 262.144 tokens:

| Metrica | MXFP4 oficial | Ergo-EXL3-4.0bpw-mcg | Ergo-EXL3-5.0bpw |
|---|---:|---:|---:|
| Tamano en disco | 583,1 GiB | 553 GiB | 678,26 GiB |
| KL directa global | 0,0270 | 0,00811 | 0,00530 |
| KL inversa global | no disponible | 0,00816 | 0,00528 |
| Acuerdo Top-1 | 95,87% | 96,45% | 97,25% |
| Acuerdo Top-5 | no disponible | 99,979% | 99,992% |
| Perplejidad (BF16 -> quant) | no disponible | 5,5434 -> 5,5549 (+0,206%) | 5,5434 -> 5,5445 |

Desglose por dominio (16.368 tokens cada uno):

| Dominio | KL directa | Acuerdo Top-1 | Acuerdo Top-5 | Delta PPL |
|---|---:|---:|---:|---:|
| Code | 0,00491 | 98,39% | 100,000% | +0,075% |
| Technical | 0,00706 | 96,14% | 100,000% | +0,362% |
| Wiki | 0,00991 | 96,19% | 99,963% | +0,302% |
| C4 | 0,01055 | 95,09% | 99,951% | +0,085% |

Rendimiento de servicio verificado en 2x M5 Ultra (512 GB, Thunderbolt 5 RDMA, `TF_ERGO_DENSE_QUANT=q4_64`, contexto 1.048.576, paralelismo 2):

- Prefill en frío: 1.173 / 1.262 / 1.289 / 1.308 tok/s para 3,7K / 5,6K / 7,4K / 23K tokens.
- Caché de prompt multi-turno en caliente (5,6K): 0,32 s de TTFT (13,8x más rápido que 4,42 s en frío).
- Decodificación especulativa single-stream con Ergo-dspark: 33,5-40,4 tok/s (media 35,9 frente a 26,2 sin drafter, 1,37x), con paridad exacta greedy en 4/4.

## Requisitos de hardware

- VRAM/RAM estimada: 553 GiB en disco para los 65 shards; en servicio con `TF_ERGO_DENSE_QUANT=q4_64`, 338,6 GiB cableados por máquina en la receta de 2x M5 Ultra (28% de RAM libre).
- GPU recomendadas: el modelo está verificado en 2x Apple M5 Ultra de 512 GB con Thunderbolt 5 RDMA. La conversión se realizó en una única NVIDIA GeForce RTX 5090 de 32 GiB, pero la inferencia completa no cabe en ninguna GPU consumer.
- Cabe en GPU consumer: no. El tamaño en disco (553 GiB) excede cualquier GPU consumer; se requiere hardware de servidor o Apple Silicon de gama alta con memoria unificada.
- Opciones de despliegue: TensorFold `ergo-metal-showcase` en Apple Silicon (Metal 4), con la receta BobClawblaw/ergo-exl3-2x-m5-ultra. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato EXL3.
- Latencia y throughput: prefill de 1.173-1.308 tok/s y decodificación especulativa de 33,5-40,4 tok/s en la configuración verificada de 2x M5 Ultra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | KL directa | Licencia |
|---|---|---|---:|---:|---|
| Ergo-EXL3-4.0bpw-mcg (este) | 1,1T totales / 55B activos | 1.048.576 | 553 GiB | 0,00811 | amazon-ergo-open-weight-license |
| Amazon-FMR/Ergo (MXFP4 oficial) | 1,1T totales / 55B activos | 1.048.576 | 583,1 GiB | 0,0270 | amazon-ergo-open-weight-license |
| Ergo-EXL3-5.0bpw (mul1) | 1,1T totales / 55B activos | 1.048.576 | 678,26 GiB | 0,00530 | amazon-ergo-open-weight-license |
| Ergo-EXL3-2.5bpw-dense5bpw-mul1 | 1,1T totales / 55B activos | 1.048.576 | no disponible | no disponible | amazon-ergo-open-weight-license |

## Limitaciones y advertencias

- La licencia `amazon-ergo-open-weight-license` es de tipo "other" y no se detallan en la información proporcionada las restricciones para uso comercial; es necesario consultar el archivo LICENSE.md antes de desplegar en producción.
- La cuantización solo afecta a los expertos MoE enrutados; las capas densas y de atención se mantienen en BF16/FP32, por lo que el ahorro de memoria es menor que el de una cuantización completa y el requisito de memoria sigue siendo muy elevado (553 GiB en disco, 338,6 GiB por máquina en la receta verificada).
- El modelo está verificado únicamente en Apple Silicon con TensorFold/Metal 4; no hay evidencia publicada de funcionamiento en vLLM, llama.cpp u otros motores, lo que limita la portabilidad.
- La evaluación de calidad se basa en métricas de predicción de siguiente token (KL, acuerdo Top-1/Top-5, perplejidad) sobre textos de Code, Technical, Wiki y C4; no se han publicado resultados en benchmarks estándar de razonamiento, matemáticas o código (MMLU, GSM8K, HumanEval).
- No se dispone de información sobre idiomas soportados, sesgos conocidos ni riesgo de alucinación específico del modelo base.
- El número de descargas (28) y likes (0) indica que el modelo es muy reciente y con poca validación comunitaria.
- El repositorio ocupa 593,0 GB, lo que implica un coste de almacenamiento y descarga considerable.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/Ergo-EXL3-4.0bpw-mcg
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Receta de servicio 2x M5 Ultra: https://github.com/BobClawblaw/ergo-exl3-2x-m5-ultra
- Metodología de cuantización: https://github.com/BobClawblaw/ergo-exl3-2x-m5-ultra/blob/main/QUANTIZATION.md
- Dashboard Logic: https://bobclawblaw.github.io/recipe-harness/target/ergo-exl3-2x-m5-ultra/20261207-205221-logic/
- Dashboard Speed: https://bobclawblaw.github.io/recipe-harness/target/ergo-exl3-2x-m5-ultra/20261207-210000-speed/
- Logic Gate: https://bobclawblaw.github.io/recipe-harness/logic/ergo-exl3-2x-m5-ultra/
- Hermano single-Mac: https://huggingface.co/BobClawblaw/Ergo-EXL3-2.5bpw-dense5bpw-mul1
- Receta single-Mac: https://github.com/BobClawblaw/ergo-exl3-2p5bpw-m5-ultra
- Referencia 5.0 bpw: https://huggingface.co/BobClawblaw/Ergo-EXL3-5.0bpw
- Drafter especulativo recomendado: https://huggingface.co/Amazon-FMR/Ergo-dspark
- Informe de evaluación: https://huggingface.co/BobClawblaw/Ergo-EXL3-4.0bpw-mcg/blob/main/eval_report.json
- Checksums: https://huggingface.co/BobClawblaw/Ergo-EXL3-4.0bpw-mcg/blob/main/SHA256SUMS
