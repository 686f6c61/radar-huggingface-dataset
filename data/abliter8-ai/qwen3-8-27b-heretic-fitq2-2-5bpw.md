# abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-2.5bpw

## Resumen

`abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-2.5bpw` es una cuantización de 2,5 bits por peso (bpw) del modelo Qwen 3.8 27B con la edición de rechazo "Heretic" aplicada por Umranz. Lo publica abliter8-ai el 24 de diciembre de 2026 y su propósito es empaquetar un modelo de 27,36 mil millones de parámetros en un único acelerador de 16 GB de VRAM, algo imposible con los pesos en BF16.

El modelo subyacente es multimodal (entrada de texto e imagen), con una ventana de contexto de 262.144 tokens y una arquitectura híbrida Gated DeltaNet + atención. La cuantización emplea el formato FITQ 2.0 (Fewest-Instruction Trellis Quantisation), basado en codificación de trellis sobre 400 matrices, con unos pesos de 10,84 GB en safetensors cargables por `exllamav3_ext`, TensorFold y runtimes nativos.

Es relevante porque demuestra que un modelo de 27B con contexto de 256K puede ejecutarse en GPUs de consumo de 16 GB (RTX 5070 Ti, RTX 5060 Ti) con una degradación medida de perplejidad de solo 0,17 puntos frente a la referencia BF16 (PPL 5,5481 frente a 5,3747) y una KLD media de 0,1057.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Gated DeltaNet + atención (transformer lineal/atención) |
| Parametros totales | 27,36 mil millones (modelo base); 5.414.553.600 en los metadatos del Hub para este repo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | FITQ 2.0 trellis a 2,5 bpw; códigos `fitq_q4k6` (173 matrices), `fitq_fq2` (146), `fitq_fq3` (82) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato FITQ 2.0, compatible con ExLlamaV3 CUDA, TensorFold Metal/NAX y builders nativos) |

## Arquitectura y entrenamiento

La arquitectura es un modelo híbrido Gated DeltaNet + atención de 27,36 mil millones de parámetros desarrollado por Qwen, con soporte multimodal de entrada (texto e imagen) y 262.144 tokens de ventana de contexto. La variante "Heretic" aplica una edición de rechazo (directional ablation) realizada por Umranz sobre el checkpoint base, orientada a eliminar mecanismos de rechazo sin degradar la calidad del modelo.

Sobre ese checkpoint, abliter8-ai aplica una cuantización FITQ 2.0 orientada a un presupuesto de 2,5 bpw distribuido con asignación trellis en 400 matrices. FITQ (Fewest-Instruction Trellis Quantisation) es un formato abierto de Morrowmake (especificación de formato CC BY 4.0, cuantizador Apache-2.0) que, en vez de redondear cada peso de forma independiente, almacena pesos en grupos donde cada símbolo depende de sus vecinos, lo que conserva más precisión por debajo de 4 bpw que un cuantizador escalar. La decodificación se hace con instrucciones mínimas, lo que evita el coste de tablas de búsqueda de formatos trellis anteriores. No se han publicado detalles sobre los datos de entrenamiento, el número de tokens, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto, razonamiento y respuesta conversacional multi-turno.
- Entrada multimodal de imágenes (pipeline `image-text-to-text`).
- Ventana de contexto de 262.144 tokens, apta para documentos largos y NIAH a 16K verificado (PASS, 1.018 pp/s).
- Soporte de agentes y razonamiento multi-paso inferido de la documentación del autor (`AGENTS.md`).
- Ejecución con decodificación especulativa DFlash2 para acelerar la inferencia en Blackwell.
- Edición "Heretic" con ablación direccional de rechazo (según evaluación LLM-judge: 0,0 % de rechazos nocivos y 0,0 % de sobre-rechazo, `effective`).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: gestiona conversaciones multi-turno con 262.144 tokens de contexto, de modo que puede mantener el historial completo de una sesión sin truncar, con un coste de memoria reducido por los 2,5 bpw.
- Análisis de documentos e imágenes en un solo paso: el pipeline `image-text-to-text` permite extraer información de capturas, escaneos o diagramas junto con texto largo en la misma ventana.
- Despliegue en estaciones de trabajo con GPUs de consumo: al caber en una GPU de 16 GB (RTX 5070 Ti / 5060 Ti), permite servir un modelo multimodal de 27B en hardware de un único operador.
- Generación de código y reasoning: la evaluación interna reporta 9/10 en LCB (LiveCodeBench) y 10/10 en MATH y MMLU a 4K de contexto uniforme, lo que lo hace apto para tareas de código con verificación por tests.
- Agentes autónomos en entorno local: la documentación `AGENTS.md` y la ventana de 256K favorecen flujos multi-paso con historial de herramientas, ejecutables en una GPU de 16 GB sin depender de la nube.
- Investigación en seguridad y alineación: la variante Heretic permite estudiar cómo responde el modelo tras la ablación direccional de rechazo, con métricas de sobre-rechazo (0,0 %) documentadas.
- Inferencia acelerada en Blackwell: el uso de decodificación especulativa DFlash2 alcanza 119,8/161,9 tok/s en RTX 5070 Ti, útil para servicios interactivos de baja latencia.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Perplejidad (PPL) | 5,5481 (BF16 de referencia: 5,3747) |
| Mean KLD | 0,1057 |
| Median KLD | 0,0538 |
| p90 KLD | 0,2564 |
| LCB | 9/10 |
| MATH | 10/10 |
| MMLU | 10/10 |
| IFEval | 9/10 |
| 4K uniforme (total) | 95,0 % (38/40) |
| Rechazo (LLM-judge, n=40+40) | 0,0 % nocivo / 0,0 % sobre-rechazo |
| NIAH 16K | PASS (1.018 pp/s) |
| Velocidad RTX 5070 Ti (DFlash2) | 119,8 / 161,9 tok/s (antes de optimizar: 54,1 / 66,0) |
| Throughput agregado B=4 | 173,8 tok/s |
| GB10 / RTX 3090 (opt2 CUDA) | 495,9 / 678,1 GB/s, paridad 18/18 |
| AMD Strix Halo (.faf) | 95,0 % (52,6 / 81,0), B=16 176,3 |

Nota: el propio autor advierte de que estos valores proceden de una revisión anterior del repositorio y no se han re-medido para la revisión actual. No hay resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: pesos de 10,13 GiB; el autor aclara que es un tamaño de descarga y que la caché de contexto y buffers del motor se añaden aparte. Diseñado para caber en 16 GB.
- GPUs objetivo: RTX 5070 Ti / RTX 5060 Ti de 16 GB (`sm_120`); RTX 3090 y DGX Spark GB10 (`sm_121a/86`) verificados a nivel de kernel (495,9 / 678,1 GB/s, 18/18 paridad, sin spills).
- Apple Silicon (macOS/iOS/iPadOS): TensorFold v1.4.10 Metal, binario de descompresión verificado offline, Metal 4 NAX capaz; estado "untested".
- AMD Strix Halo (128 GB UMA): runtime HIP con `.faf` / `-STRATA`; `.faf` con 95,0 % (52,6/81,0, B=16 176,3), STRATA 85 %/82,5 %.
- Despliegue: ExLlamaV3 (`exllamav3_ext` + `opt2` `.so`), TensorFold, runtimes nativos; el autor recomienda un pack por motor si solo se va a usar uno (por ejemplo `-BASALT` para DFlash2 en Blackwell).
- Latencia y throughput: 119,8/161,9 tok/s en RTX 5070 Ti con DFlash2; 173,8 tok/s agregados con B=4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen 3.8 27B Heretic FITQ2 2.5bpw (esta ficha) | 27,36B (10,13 GiB a 2,5 bpw) | 262.144 | Apache 2.0 | Hugging Face |
| Umranz/Qwen3.8-27B-heretic (base sin cuantizar) | 27,36B | 262.144 | Apache 2.0 | Hugging Face |
| abliter8-ai/...-FITQ2-2.5bpw-BASALT (pack DFlash2) | 27,36B | 262.144 | Apache 2.0 | Hugging Face |
| Alternativas de ~27B (por ejemplo, modelos de código abierto de 20-30B) | no disponible | no disponible | no disponible | no disponible |

No se ha proporcionado información de benchmarks de terceros ni de modelos comparables de otros proveedores, por lo que la comparación se limita a las variantes del mismo modelo.

## Limitaciones y advertencias

- La edición Heretic elimina mecanismos de rechazo mediante ablación direccional; su uso en producción requiere revisar las directrices de seguridad aplicables y añadir filtros propios si es necesario.
- La evaluación de rechazo (0,0 % nocivo / 0,0 % sobre-rechazo) es un juicio de LLM sobre 40+40 muestras, no una auditoría exhaustiva de seguridad.
- Los benchmarks y datos de rendimiento de esta ficha proceden de una revisión anterior del repositorio; el autor indica que no hay ningún run registrado de esta revisión, por lo que conviene re-medir.
- Al cuantizar a 2,5 bpw el modelo pierde precisión frente a BF16 (PPL 5,5481 frente a 5,3747; KLD media 0,1057), lo que puede afectar tareas sensibles a la exactitud.
- Idiomas soportados no disponibles: no hay lista de idiomas verificada en la información proporcionada.
- Requiere motores compatibles con FITQ 2.0 / ExLlamaV3; no es cargable con llama.cpp, Ollama o vLLM estándar según la información disponible.
- Los 5,414.553.600 parámetros registrados en los metadatos del Hub no coinciden con los 27,36B del modelo base; probablemente reflejan el empaquetado cuantizado, pero debe verificarse antes de dimensionar recursos.
- Estado de Apple Silicon "untested": la compatibilidad Metal/NAX no está confirmada con ejecución real.

## Enlaces

- Hugging Face: https://huggingface.co/abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-2.5bpw
- Modelo base: https://huggingface.co/Umranz/Qwen3.8-27B-heretic
- Pack BASALT (DFlash2): https://huggingface.co/abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-2.5bpw-BASALT
- Colección FITQ2 · Qwen 3.8 & Inkling 2: https://huggingface.co/collections/abliter8-ai/fitq2-qwen-38-and-inkling-2-6b2e6164acf6dcaacef2426a
- Repositorio FITQ de Morrowmake: https://github.com/Morrowmake/fitq
