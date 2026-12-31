# dakeldani/qwen4-35b-a3b-filibustero-legacy-GGUF

## Resumen

`qwen4-35b-a3b-filibustero-legacy-GGUF` es una derivación del modelo `Qwen/Qwen4-35B-A3B` (35B parámetros totales, 3B activos en arquitectura MoE) publicada por dakeldani y orientada específicamente a una tarea de nicho: la comprensión de COBOL de mainframe y la generación de documentación y especificaciones de programa en lenguaje natural para código heredado sin documentar. No es un modelo de conversión de COBOL a lenguajes modernos, sino un asistente de documentación y explicación.

El modelo parte del checkpoint base `c06f0c19d9411aba77f8d5948f69ae825c7161cb` de Qwen4-35B-A3B (Apache-2.0) y aplica una ablación selectiva para reducir rechazos (banda 17–28, modelo «abliterated»), seguida de un ajuste fino LoRA supervisado sobre un conjunto de 360 filas (324 de documentación COBOL y 36 de replay aritmético/matemático). Es relevante por su aplicación práctica a la producción bancaria y aseguradora con sistemas COBOL críticos, donde la falta de documentación es un riesgo operativo real.

El repositorio contiene cuantizaciones GGUF (BF16, Q8_0 y Q4_K_M) construidas desde el modelo fusionado en BF16 con `llama.cpp`. La model card reporta métricas de evaluación específicas de la tarea (LegacyCodeBench 87,08 de puntuación media, 194 tareas superadas) y benchmarks de rendimiento medidos sobre el artefacto FP8 separado, no sobre los GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture-of-experts) sobre transformer con atención híbrida; 40 capas; 256 expertos con top-8 |
| Parametros totales | 35B declarados en la model card; metadatos del Hub: 55.518.065.792 |
| Parametros activos | 3B |
| Longitud de contexto | 1M tokens (según la model card) |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M (GGUF); FP8 safetensors en repositorio separado |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (BF16, Q8_0, Q4_K_M) y safetensors FP8 en repositorio separado |

Datos adicionales de los artefactos GGUF:

| Fichero | Tamano (bytes) | sha256 |
|---|---:|---|
| `qwen4-35b-a3b-filibustero-legacy-bf16.gguf` | 111.092.612.416 | `6f6c439891520d8a98d9a8d7258af44737d2aef290946c0ddae4202366f84198` |
| `qwen4-35b-a3b-filibustero-legacy-q8_0.gguf` | 59.078.061.056 | `8831cf7ab26a8fcb6d549243f452d29435d998c8a968581fdcb68149d6515bc7` |
| `qwen4-35b-a3b-filibustero-legacy-q4_k_m.gguf` | 35.521.101.824 | `3e6ecbb61b4345a9ba4fb7f5e68aea648d23e2a280b3eb008e12622ed9e0c821` |

Tamaño total del repositorio: 266,7 GB.

## Arquitectura y entrenamiento

La base es `Qwen/Qwen4-35B-A3B`: un transformer MoE de 35B parámetros totales y 3B activos, con 40 capas de atención híbrida, 256 expertos con top-8, vocabulario de 248.320 tokens y ventana de contexto de 1M tokens. La model card menciona además soporte de MTP (multi-token prediction) y n-gram, aunque los tensores MTP no se exportan a los GGUF.

El procedimiento de ajuste fue en dos fases: primero una derivación con reducción de rechazos (abliteración en la banda de capas 17–28 del modelo base) y después un SFT con LoRA restringido a los expertos writers y shared (160 objetivos), con rango 16, alfa 32, dropout 0,05, tasa de aprendizaje 3e-5, 1 época, acumulación de 16, secuencia de 512 tokens con troceado por párrafos, pérdida solo en los tokens de completado y anclaje diferenciable con weight decay 10,0 (semilla 42). El conjunto de entrenamiento consta de 360 filas: 324 de documentación COBOL (sintetizadas y filtradas mediante verificación estática y de compilación, 324 conservadas de 333 sintetizadas) y 36 filas de replay aritmético/matemático (10 %), procedentes de repositorios Apache-2.0 (`cesare-montresor/DeepMind-Mathematics-Dataset` y `ChristophSchuhmann/basic-math-problems-with-step-by-step-solutions`). Las semillas de entrenamiento son 849 ficheros COBOL de 23 repositorios públicos (568 MIT, 281 Apache-2.0), fuera del holdout de LegacyCodeBench. No se materializó partición train/val y no se verificó por ejecución de los programas COBOL de entrenamiento (la verificación de ejecución se hizo solo sobre el conjunto de validación).

## Capacidades

- Documentación y descripción en lenguaje natural de código COBOL de mainframe no documentado.
- Generación de especificaciones de programa (program specs) y documentación técnica estructurada.
- Conversación multi-turno con contexto extendido (hasta 1M tokens según la model card).
- Razonamiento aritmético y matemático mantenido mediante el replay (GSM8K 187/188 en la suite del autor).
- Capacidad general preservada (MMLU 246/285, QA 145/150, reasoning 200/200 en la suite del autor).
- Etiquetas de razonamiento compatibles con el modelo base (`thinking` on/off documentado en la evaluación, aunque no se detalla el formato).
- No incluye visión: el torre de visión no se exporta en los GGUF; el artefacto es solo texto.
- No está entrenado ni orientado a conversión de COBOL a lenguajes modernos.

## Casos de uso

- Modernización de programas COBOL de banca: generar documentación funcional y técnica de programas «caja negra» sin tocar el código fuente, sirviendo de base para planes de migración o refactorización.
- Auditoría de sistemas críticos: producir especificaciones de programa verificables que un auditor o equipo de cumplimiento pueda revisar antes de mantener o retirar un componente.
- Onboarding de nuevos desarrolladores en mainframe: usar el modelo para explicar la lógica de programas heredados y producir guías de operación y mantenimiento.
- Gestión del conocimiento en soporte: construir una base documental consultable a partir de los programas ON-LINE y batch de un sistema, reduciendo la dependencia de conocimiento tribal.
- Generación de documentación para homologación regulatoria: redactar descripciones de procesos y flujos de negocio a partir del código para informes de cumplimiento o auditoría interna.
- Evaluación de código heredado antes de migrar a Unix/Linux o a la nube: documentar el comportamiento actual como línea base de validación (el modelo no convierte, documenta).
- Análisis de dependencias e impacto: explicar qué hace un subprograma y su contrato con el llamador para evaluar cambios o sustituciones.

## Benchmarks y rendimiento

Resultados de la evaluación reportada en la model card:

| Puerta | Resultado | Línea base |
|---|---|---|
| LegacyCodeBench media / tareas superadas | 87,08 / 194 (umbral >86,89 / >187) | 86,89 / 187 |
| Conjunto de validación de documentación (8 programas) | 82,09 (umbral >81,92) | 81,92 |
| Similitud coseno mínima de retención | 0,991023 (umbral >=0,985) | — |
| Divergencia KL frente al modelo base | 0,189636 (umbral <=0,20) | 0,113770 |

Parámetros de evaluación: temperatura 0,0, top_p 1,0, max_tokens 16384, razonamiento desactivado. La model card indica que no se ejecutó una suite general de evaluación de LLM.

Benchmarks de calidad en el artefacto FP8 (suite del autor, concurrencia 4):

| Categoría | Superadas | % |
|---|---:|---:|
| QA | 145/150 | 96,7 |
| Reasoning | 200/200 | 100 |
| Arithmetic chain | 200/200 | 100 |
| State tracking | 178/200 | 92,7 |
| GSM8K | 187/188 | 99,5 |
| MMLU | 246/285 | 86,6 |
| Global | — | 95,9 |

Rendimiento de decodificación y prefill medidos sobre el artefacto FP8 (caché KV en FP8, contexto de 1M), no sobre los GGUF:

| Métrica | Valor |
|---|---:|
| Decode, concurrencia 1 | 58,07 tok/s, TTFT 39,5 ms |
| Decode, concurrencia 4 | 29,70 tok/s (mediana 29,78), TTFT 222,1 ms, agregado 115,63 tok/s |
| Prefill @ 4.096 tokens | 5.757,5 tok/s |
| Prefill @ 8.192 tokens | 5.389,3 tok/s |
| Prefill @ 16.384 tokens | 5.318,5 tok/s |
| Prefill @ 32.768 tokens | 5.195,7 tok/s |
| Prefill @ 65.536 tokens | 5.000,7 tok/s |

## Requisitos de hardware

- VRAM estimada para inferencia según el tamaño de los GGUF: Q4_K_M ≈ 35,5 GB de pesos; Q8_0 ≈ 59,1 GB; BF16 ≈ 111,1 GB. Añadir espacio para la caché KV, cuyo tamaño depende del contexto y del número de capas/expertos, no cuantificada en la model card.
- GPU recomendadas: con Q4_K_M cabe en GPU de 48 GB (A6000, L40S, RTX 6000 Ada) o en dos de 24 GB; Q8_0 y BF16 requieren nodos multi-GPU (H100 80 GB, A100 80 GB) o agregados de 2×80 GB o 4×80 GB.
- Cabe en GPU de consumo: el Q4_K_M no cabe en una RTX 4090 (24 GB) por sí solo; requiere reparto con CPU/offload o dos tarjetas de 24 GB. Q8_0 y BF16 no caben en consumer.
- Opciones de despliegue: GGUF compatible con `llama.cpp`, Ollama y servidores basados en GGUF; el artefacto FP8 safetensors del repositorio separado va orientado a servidores de inferencia de alto rendimiento (vLLM/TGI), sin detallar en la model card.
- Latencia y throughput: medidos sobre FP8, no sobre GGUF: 58 tok/s de decodificación a concurrencia 1 y 115,63 tok/s agregados a concurrencia 4; prefill entre 5.000 y 5.750 tok/s en el rango 4k–64k de contexto. No se reportan cifras para los GGUF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| `dakeldani/qwen4-35b-a3b-filibustero-legacy-GGUF` | 35B totales / 3B activos | 1M | Apache-2.0 | Documentación COBOL, refusals reducidos |
| `Qwen/Qwen4-35B-A3B` | 35B / 3B activos | 1M | Apache-2.0 | Modelo base generalista |
| `dakeldani/qwen4-35b-a3b-filibustero-legacy-FP8` | 35B / 3B activos | 1M | Apache-2.0 | Mismo modelo en FP8 para servidor |

No se dispone de datos de modelos comparables equivalentes de tipo «documentación COBOL» en la información proporcionada, por lo que la comparación se limita al modelo base y a su propio artefacto FP8.

## Limitaciones y advertencias

- Modelo con reducción de rechazos (abliterated): el perfil de seguridad y de rechazo se ha modificado respecto al Qwen4 estándar. No es un perfil de seguridad estándar; usar con cuidado en producción.
- Entrenamiento muy pequeño: 324 filas de documentación, LoRA únicamente y 1 época. La generalización más allá de los repositorios de entrenamiento no está probada.
- Secuencia de 512 tokens con troceado por párrafos: 237 filas se descartaron por exceder la longitud (0 tokens supervisados).
- No se materializó partición train/val; no hay verificación por ejecución de las filas de entrenamiento (los predicados dorados de validación obtienen 14/20).
- No se ejecutó una suite general de evaluación de LLM; las métricas generales (QA, reasoning, GSM8K, MMLU) son de la suite propia del autor, por lo que deben interpretarse con cautela.
- No está previsto para conversión de COBOL a lenguajes modernos ni para usos fuera de documentación/explicación.
- Riesgo de alucinación en la reconstrucción funcional de programas grandes o muy obfuscados: la documentación genera descripciones plausibles y conviene contrastarla con revisión humana.
- No se ha evaluado la cobertura multilingüe (idiomas no disponibles en los metadatos).
- Los tensores MTP y la torre de visión no se exportan en los GGUF; no hay capacidades multimodales en estos artefactos.
- Licencia Apache-2.0 con atribución obligatoria a Qwen y con declaración de cambios (abliteración banda 17–28 y SFT LoRA sobre documentación COBOL). Ver `LICENSE` y `NOTICE` del repositorio.
- La model card es explícita en que los datos de entrenamiento (semillas, filas sintetizadas y mezcla) no se redistribuyen con el modelo.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/dakeldani/qwen4-35b-a3b-filibustero-legacy-GGUF
- Variante FP8: https://huggingface.co/dakeldani/qwen4-35b-a3b-filibustero-legacy-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit base citado: `c06f0c19d9411aba77f8d5948f69ae825c7161cb`
- Datos de replay aritmético (Apache-2.0):
  - https://huggingface.co/datasets/cesare-montresor/DeepMind-Mathematics-Dataset
  - https://huggingface.co/datasets/ChristophSchuhmann/basic-math-problems-with-step-by-step-solutions
- Benchmark de evaluación: LegacyCodeBench (200 tareas COBOL, MIT código / CC-BY-4.0 datos) — sin enlace explícito en la model card

No se han encontrado otros enlaces (papers, blogs o demos) en la información proporcionada.
