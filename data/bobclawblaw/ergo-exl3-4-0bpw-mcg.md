# BobClawblaw/Ergo-EXL3-4.0bpw-mcg

## Resumen

Ergo-EXL3-4.0bpw-mcg es una cuantización de 4 bits del modelo base Amazon-FMR/Ergo-bf16, publicada por el usuario BobClawblaw en Hugging Face. El modelo original es un transformer de tipo mezcla de expertos (MoE) con 1,1 billones de parámetros totales y 55.000 millones activos, 64 capas, 256 expertos enrutados más un experto compartido por capa y una ventana de contexto de 1.048.576 tokens. Esta versión reduce el peso en disco de 2,06 TiB (bf16) a 553 GiB mediante cuantización EXL3 con codebook `mcg` a 4,0 bits por peso, aplicada únicamente a las matrices de los expertos enrutados.

El interés de esta ficha radica en que demuestra un flujo de cuantización calibrada con Hessianos capaz de ejecutar un modelo de escala frontera en hardware de consumo: la conversión se realizó en una única GPU NVIDIA GeForce RTX 5090 de 32 GiB de VRAM, y el modelo resultante se sirve verificado en dos Apple M5 Ultra de 512 GB conectados por Thunderbolt 5 RDMA. Según la model card, la cuantización logra una divergencia KL 3,33 veces menor que la MXFP4 oficial de Amazon, con una caída de perplejidad de solo el 0,206 % respecto al gold en bf16.

La relevancia actual es doble: por un lado, valida que las técnicas de cuantización post-entrenamiento con calibración por experto pueden preservar la calidad de un MoE de más de un billón de parámetros; por otro, ofrece una receta de despliegue reproducible para contextos de un millón de tokens en hardware Apple Silicon, un nicho hasta ahora sin alternativas prácticas para modelos de este tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con 64 capas, 256 expertos enrutados + 1 experto compartido por capa |
| Parametros totales | 1,1 billones (1.100.000 millones) segun model card; 294.198.476.544 segun safetensors del repo (discrepancia no aclarada) |
| Parametros activos | 55.000 millones |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | EXL3 `mcg` 4,0 bpw en expertos enrutados; BF16/FP32 nativo en embeddings, atencion, routers, expertos compartidos y normas; Q4/64 o Q8/64 affine en capas densas al servir |
| Idiomas soportados | no disponible |
| Licencia | amazon-ergo-open-weight-license (licencia propia de Amazon, consultar LICENSE.md) |
| Formato de pesos | safetensors (65 shards, 553 GiB), con tensores `trellis` int16, `suh`/`svh` float16 y marcador `mcg` int32 por experto |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 64 capas. Cada capa contiene 256 expertos enrutados y un experto compartido, con routers por capa (`gate_kernel`, `router_bias`) y normas RMS por experto. La atención se organiza en bloques `wqkv`/`wo` con `q_norm` y `k_norm`, y el modelo incorpora normas post-rama y escalas residuales esféricas. La ventana de contexto alcanza 1.048.576 tokens. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original; la model card de esta cuantización no los detalla.

La innovación técnica de esta ficha es el procedimiento de cuantización. Se aplica EXL3 con codebook `mcg` a 4,0 bpw exclusivamente a las matrices `up_proj` y `down_proj` de los 256 expertos enrutados en las capas L01-L63 (32.256 matrices en total, 1.082,3 mil millones de parámetros). El resto de componentes se conserva en BF16 o FP32 (47,5 GiB). La calibración usa Hessianos de MoE ponderados por afinidad en dos etapas: 524.288 tokens (256 expertos × 2.048) repartidos en cinco dominios, incluyendo turnos de razonamiento y tool-calling con etiquetas de control `<ctrl0>` a `<ctrl100>`. La segunda etapa refina los Hessianos de `down_proj` tras la cuantización y aplica `scale_refit`. En tiempo de servicio, las capas densas no MoE se cuantizan al cargar con `dense_quant = "q8_64"` por defecto o `TF_ERGO_DENSE_QUANT=q4_64` en la receta de dos M5 Ultra.

## Capacidades

- Generación de texto y razonamiento multi-turno con hasta 1.048.576 tokens de contexto.
- Razonamiento explícito mediante etiquetas think y turnos de control `<ctrl0>` a `<ctrl100>`, según la calibración descrita.
- Tool calling y function calling, presentes en el conjunto de calibración.
- Generación de código: el dominio Code muestra la mayor fidelidad de cuantización (98,39 % de acuerdo Top-1, 100 % Top-5).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Decodificación especulativa compatible con el drafter Amazon-FMR/Ergo-dspark (6,48 GB en BF16), con paridad greedy exacta en 4 de 4 pruebas.
- Servicio concurrente con caché de prompt de 8 GiB y `parallel = 2`.

## Casos de uso

- Análisis de repositorios completos: con 1.048.576 tokens de contexto, el modelo puede ingerir una base de código entera y responder preguntas de arquitectura, dependencias o refactorización sin truncar. La fidelidad de cuantización en el dominio Code (98,39 % Top-1, 100 % Top-5) lo hace adecuado para esta tarea.
- Asistentes de reasoning con tool calling: los turnos de control y tool-calling están incluidos en la calibración, por lo que el modelo mantiene el formato de llamadas a herramientas tras la cuantización. Se usaría como backend de agentes multi-paso en pipelines internos.
- Documentación técnica de gran volumen: el dominio Technical conserva un 96,14 % de acuerdo Top-1 y un delta de perplejidad del +0,362 %, suficiente para resumir y extraer información de manuales extensos.
- Despliegue en clúster Apple Silicon: la receta verificada en 2× M5 Ultra con Thunderbolt 5 RDMA permite servir el modelo a 33,5-40,4 tok/s en decodificación especulativa de un solo flujo, con TTFT en caché caliente de 0,32 s. Encaja en equipos de investigación con hardware Apple de gama alta.
- Evaluación de cuantizaciones: el repo incluye `eval_report.json`, `SHA256SUMS` y una guía `QUANTIZATION.md`, lo que lo convierte en referencia para comparar metodologías de cuantización calibrada frente a MXFP4 oficial.
- Procesamiento por lotes de corpus largos: con prefill en frío de 1.173-1.308 tok/s y decodificación de 39,4 tok/s a 25K de contexto, es viable para clasificación, extracción o generación sobre documentos de decenas de miles de tokens.
- Investigación sobre MoE a escala: al mantener routers, expertos compartidos y normas en precisión nativa, sirve para estudiar el comportamiento de enrutamiento tras cuantizar solo los expertos.

## Benchmarks y rendimiento

La model card incluye una evaluación de calidad de cuantización en FP64 sobre 65.472 predicciones held-out (64 × 1.024 secuencias, vocabulario completo de 262.144 tokens), comparando con la MXFP4 oficial de Amazon y con la variante EXL3 de 5,0 bpw.

| Métrica | MXFP4 oficial | EXL3 4.0bpw-mcg (este) | EXL3 5.0bpw |
|---|---:|---:|---:|
| Huella en disco | 583,1 GiB | 553 GiB | 678,26 GiB |
| KL forward global | 0,0270 | 0,00811 | 0,00530 |
| KL reverse global | no disponible | 0,00816 | 0,00528 |
| Acuerdo Top-1 | 95,87 % | 96,45 % | 97,25 % |
| Acuerdo Top-5 | no disponible | 99,979 % | 99,992 % |
| Perplejidad (gold → quant) | no disponible | 5,5434 → 5,5549 (+0,206 %) | 5,5434 → 5,5445 |

Desglose por dominio (16.368 tokens cada uno):

| Dominio | KL forward | Acuerdo Top-1 | Acuerdo Top-5 | Delta PPL |
|---|---:|---:|---:|---:|
| Code | 0,00491 | 98,39 % | 100,000 % | +0,075 % |
| Technical | 0,00706 | 96,14 % | 100,000 % | +0,362 % |
| Wiki | 0,00991 | 96,19 % | 99,963 % | +0,302 % |
| C4 | 0,01055 | 95,09 % | 99,951 % | +0,085 % |

Rendimiento de servicio verificado en 2× M5 Ultra (512 GB, TB5 RDMA, contexto 1.048.576, `parallel = 2`):

| Escenario | Resultado |
|---|---|
| Prefill en frío 3,7K / 5,6K / 7,4K / 23K | 1.173 / 1.262 / 1.289 / 1.308 tok/s |
| TTFT en caché caliente 5,6K | 0,32 s (13,8× más rápido que 4,42 s en frío) |
| Decodificación especulativa 1 flujo | 33,5-40,4 tok/s (media 35,9; 1,37× vs 26,2 sin drafter) |
| Decodificación concurrente 2 flujos | 40,1-43,3 tok/s agregados, TTFT 0,23-0,41 s |
| Decodificación a 25K de contexto | 39,4 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada: 553 GiB en disco para los pesos EXL3; 338,6 GiB por máquina en la receta de 2× M5 Ultra con contexto completo de 1.048.576 tokens y `TF_ERGO_DENSE_QUANT=q4_64` (28 % de RAM libre).
- GPU recomendadas: la cuantización se generó en una RTX 5090 de 32 GiB, pero la inferencia verificada se realizó en 2× Apple M5 Ultra de 512 GB. No hay datos de inferencia en GPU NVIDIA para este repo.
- GPU de consumo: no cabe en ninguna GPU de consumo para inferencia completa; la RTX 5090 solo se usó para el proceso de conversión.
- Opciones de despliegue: TensorFold `ergo-metal-showcase` (commit `437821fd2`) sobre Metal 4 en Apple Silicon, con la receta BobClawblaw/ergo-exl3-2x-m5-ultra. No se documentan vLLM, llama.cpp, Ollama ni TGI para este formato EXL3.
- Latencia y throughput: prefill 1.173-1.308 tok/s; decodificación 33,5-40,4 tok/s en un flujo y 40,1-43,3 tok/s agregados en dos flujos; TTFT de 0,32 s con caché caliente.
- Drafter especulativo recomendado: Amazon-FMR/Ergo-dspark (6,48 GB en BF16), con paridad greedy exacta verificada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ergo-EXL3-4.0bpw-mcg (este) | 1,1 T totales / 55 B activos | 1.048.576 | EXL3 mcg 4,0 bpw | amazon-ergo-open-weight-license | Hugging Face, 0 descargas |
| Amazon-FMR/Ergo (MXFP4 oficial) | 1,1 T / 55 B activos | 1.048.576 | MXFP4 | amazon-ergo-open-weight-license | Hugging Face (oficial) |
| Ergo-EXL3-5.0bpw (mul1) | 1,1 T / 55 B activos | 1.048.576 | EXL3 5,0 bpw | amazon-ergo-open-weight-license | Hugging Face, archivado |
| Ergo-EXL3-2.5bpw-dense5bpw-mul1 | 1,1 T / 55 B activos | 1.048.576 | EXL3 2,5 bpw + densas 5 bpw | amazon-ergo-open-weight-license | Hugging Face, para 1× M5 Ultra de 512 GB |

Frente a la MXFP4 oficial, esta versión ocupa 30 GiB menos y reduce la KL forward de 0,0270 a 0,00811, con 0,58 puntos más de acuerdo Top-1. Frente a la variante de 5,0 bpw, sacrifica algo de fidelidad (KL 0,00811 vs 0,00530) a cambio de 125 GiB menos en disco, lo que la hace desplegable en dos máquinas de 512 GB en lugar de exigir más memoria. La variante de 2,5 bpw es la única pensada para una sola máquina, con mayor pérdida de calidad no cuantificada en esta ficha.

## Limitaciones y advertencias

- La licencia amazon-ergo-open-weight-license es propia de Amazon y no es de código abierto estándar; es obligatorio revisar LICENSE.md antes de cualquier uso comercial.
- Existe una discrepancia no aclarada entre los 1,1 billones de parámetros de la model card y los 294.198.476.544 parámetros que reportan los safetensors del repo; conviene verificar el `config.json` antes de planificar el despliegue.
- El repo tiene 0 descargas y 0 likes, y fue creado y actualizado en diciembre de 2026; no hay validación independiente de las métricas declaradas por el autor.
- El despliegue verificado depende exclusivamente de TensorFold sobre Metal 4 y Apple Silicon; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI, lo que limita su uso en infraestructura NVIDIA convencional.
- La decodificación especulativa requiere el drafter Ergo-dspark y solo se verificó con paridad greedy en 4 de 4 pruebas; no se documenta paridad con sampling.
- El delta de perplejidad es pequeño (+0,206 %) pero no nulo; en dominios como C4 el acuerdo Top-1 baja al 95,09 %, con riesgo de sustituciones de tokens en texto genérico.
- No se dispone de información sobre sesgos, idiomas soportados ni evaluación de alucinación; la model card no incluye benchmarks de capacidades (MMLU, HumanEval, GSM8K).
- El modelo base es de escala frontera y su uso en producción exige 338,6 GiB de memoria unificada por máquina en la configuración de contexto completo, fuera del alcance de equipos convencionales.
- Las etiquetas de control `<ctrl0>` a `<ctrl100>` y las etiquetas think forman parte del formato esperado; un uso incorrecto del chat template puede degradar la calidad.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/BobClawblaw/Ergo-EXL3-4.0bpw-mcg
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Repo de serving 2× M5 Ultra: https://github.com/BobClawblaw/ergo-exl3-2x-m5-ultra
- Metodología de cuantización: https://github.com/BobClawblaw/ergo-exl3-2x-m5-ultra/blob/main/QUANTIZATION.md
- Dashboard de lógica: https://bobclawblaw.github.io/recipe-harness/target/ergo-exl3-2x-m5-ultra/20261207-205221-logic/
- Dashboard de velocidad: https://bobclawblaw.github.io/recipe-harness/target/ergo-exl3-2x-m5-ultra/20261207-210000-speed/
- Logic gate de 10 preguntas: https://bobclawblaw.github.io/recipe-harness/logic/ergo-exl3-2x-m5-ultra/
- Variante para 1× M5 Ultra: https://huggingface.co/BobClawblaw/Ergo-EXL3-2.5bpw-dense5bpw-mul1
- Receta de la variante 2,5 bpw: https://github.com/BobClawblaw/ergo-exl3-2p5bpw-m5-ultra
- Referencia EXL3 5,0 bpw: https://huggingface.co/BobClawblaw/Ergo-EXL3-5.0bpw
- Drafter especulativo: https://huggingface.co/Amazon-FMR/Ergo-dspark
- Informe de evaluación: eval_report.json (referenciado en la model card, sin URL absoluta disponible)
- Checksums: SHA256SUMS (referenciado en la model card, sin URL absoluta disponible)
