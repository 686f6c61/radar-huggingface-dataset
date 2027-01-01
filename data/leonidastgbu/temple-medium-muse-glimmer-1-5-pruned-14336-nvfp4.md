# LeonidasTGBU/Temple-Medium-Muse-Glimmer-1.5-Pruned-14336-NVFP4

## Resumen

Temple-Medium-Muse-Glimmer-1.5-Pruned-14336-NVFP4 es una variante cuantizada en NVFP4 del modelo Temple-Medium-Muse-Glimmer-1.5-Pruned-14336, un modelo de lenguaje derivado a su vez de `mkurman/muse-glimmer-1.5-pruned-14336` (arquitectura Muse Glimmer, con poda a 14.336 dimensiones). Lo publica el usuario LeonidasTGBU bajo la etiqueta de colección "temple-models" y "runa-os", con licencia Apache 2.0.

El modelo aplica un proceso de destilación/especialización ("soup" con alpha=0.70) sobre el modelo base podado, más una cuantización NVFP4 (FP4 de NVIDIA) de todas sus capas lineales, reduciendo el repositorio a 63,5 GB en disco. Según la model card, la cuantización NVFP4 pasa de 46,82 GB en BF16 a 20,26 GB con una similitud coseno media de 1,0000 sobre 416 capas lineales.

Su relevancia es práctica: permite ejecutar un modelo de la familia Glimmer podado y ajustado en GPUs de consumo (una RTX 3090 con margen de KV cache), y documenta métricas de antes/después del ajuste (ARC-Challenge, WinoGrande, MMLU-STEM) con incrementos marginales pero sin regresiones. Es un artefacto claramente experimental, con 39 descargas y 1 like en el momento de la consulta, y con una ficha técnica escasa en datos de arquitectura y entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Muse Glimmer (transformer; detalles de capas y atención no disponibles) |
| Parametros totales | no disponible (la model card no reporta el recuento y el tamaño del repo no permite inferirlo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (variante publicada); la model card menciona además BF16 (46,82 GB) y SuperTern-v3.5 (13,32 GB) como formatos de referencia |
| Idiomas soportados | no disponible (etiqueta de idiomas vacía en Hugging Face) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 63,5 GB) |
| Modelo base | mkurman/muse-glimmer-1.5-pruned-14336 |
| Poda | dimensión 14.336 (según el nombre del modelo) |
| Etiquetas de la ficha | muse-glimmer, pruned-14336, runa-os, temple-models, supertern-v3.5, nvfp4, engram-v2, ws-loop |

## Arquitectura y entrenamiento

No hay información pública detallada sobre el número de capas, cabezas de atención, función de activación ni composición del dataset de entrenamiento. La arquitectura pertenece a la familia Muse Glimmer, un transformer de la que no se documentan innovaciones concretas en la información disponible. El nombre indica una poda a 14.336 unidades (probablemente dimensión de embedding o de capa oculta) partiendo de un modelo mayor, y las etiquetas "engram-v2" y "ws-loop" sugieren mecanismos propietarios de memoria y de bucle de pesos cuyo funcionamiento no se describe.

El proceso de ajuste se describe como un "soup" verificado con alpha=0.70 sobre el modelo base, con evaluación antes/después en tres benchmarks (ARC-Challenge, WinoGrande, MMLU-STEM) y en la pérdida NLL de un conjunto de validación propio (`Riemann-8K-SFT`), que baja de 1,53660 a 1,32681. También se reportan métricas internas de componentes auxiliares: un "Engram" (L2 de 0,60817 a 0,51969 con 539 aciertos), un `dflash_drafter.pt` (MSE de 4,58968 a 1,58963, posiblemente un draft model para decodificación especulativa) y un "WS-Loop" con divergencia KL de 0,00020 entre K=1 y K=3, lo que sugiere estabilidad de un bucle iterativo interno. No se documenta si hubo RLHF, DPO o SFT supervisado convencional, ni el número de tokens de entrenamiento.

La cuantización NVFP4 cubre 416 capas lineales y logra una similitud coseno media de 1,0000 según el autor, lo que indica una cuantización prácticamente sin pérdida medible respecto al BF16 de origen. La alternativa SuperTern-v3.5 reduce a 13,32 GB con coseno 0,9471 y está pensada para caber en una RTX 3090 con más de 10 GB de margen para KV cache, aunque esta variante NVFP4 es la publicada en este repositorio.

## Capacidades

- Generación de texto autoregresiva.
- Razonamiento de sentido común y conocimiento STEM a nivel básico-intermedio: los benchmarks reportados (ARC-Challenge 44,50 %, WinoGrande 62,50 %, MMLU-STEM 41,90 %) sitúan el modelo en un rendimiento modesto, por debajo del 50 % de media macro.
- Componentes propietarios documentados en la model card: "Engram" (memoria/búsqueda asociativa), "WS-Loop" (bucle iterativo estable), y un `dflash_drafter.pt` compatible con decodificación especulativa.
- Soporte de tool calling, function calling y uso como agente: no disponible (no se documenta).
- Capacidades multilingües: no disponible (no se especifican idiomas).
- Capacidades de visión o audio: no disponible.
- Modo de razonamiento extendido: no disponible.

## Casos de uso

- Evaluación de cuantización NVFP4 en producción: este repositorio sirve para comparar el modelo BF16 de 46,82 GB frente a su versión NVFP4 de 20,26 GB en una tarea concreta y comprobar si la similitud coseno de 1,0000 se traduce en paridad de salidas. Útil para equipos que están validando pipelines de cuantización FP4 antes de desplegar en GPUs Blackwell/Hopper.
- Servicio de texto de baja latencia en una sola GPU de consumo: con 20,26 GB de pesos cabe en una RTX 3090/4090 de 24 GB con margen para KV cache, permitiendo servir generación de texto corta (resúmenes, clasificación, reescritura) en entornos de laboratorio o prototipos.
- Experimentación con los mecanismos "Engram" y "WS-Loop": investigadores que quieran reproducir las métricas internas del autor (L2 de Engram, KL entre K=1 y K=3 del WS-Loop) pueden usar este checkpoint como referencia reproducible.
- Generación asistida con borrador especulativo: el `dflash_drafter.pt` incluido permite probar decodificación especulativa sobre el modelo objetivo para medir speedups en entornos con un solo equipo.
- Evaluación comparativa de modelos podados: como caso de estudio en papers o informes internos sobre poda a 14.336 dimensiones y su impacto en benchmarks estándar (ARC, WinoGrande, MMLU-STEM).
- Base para fine-tuning ligero posterior: la licencia Apache 2.0 permite adaptarlo con LoRA/QLoRA a dominios específicos (soporte técnico, extracción de entidades) sobre una GPU de 24 GB, siempre que el rendimiento base modesto sea aceptable para la tarea.
- Validación de requisitos de memoria y latencia en infraestructura: sirve para medir el trade-off de cuantización FP4 frente a BF16 en el mismo hardware, con el dato de partida de que BF16 ocupa 46,82 GB y NVFP4 20,26 GB.

## Benchmarks y rendimiento

Resultados reportados en la model card del autor (evaluación antes/después del ajuste "soup" alpha=0.70, con muestras reducidas de 200-210 ítems):

| Benchmark | Antes (base) | Después (v1) | Delta |
|---|---:|---:|---|
| ARC-Challenge (200) | 44,00 % | 44,50 % | +0,50 pp |
| WinoGrande (200) | 62,50 % | 62,50 % | 0,00 pp |
| MMLU-STEM (210) | 41,43 % | 41,90 % | +0,47 pp |
| Media macro 3 benchmarks | 49,31 % | 49,63 % | +0,32 pp |
| `Riemann-8K-SFT` NLL (held-out) | 1,53660 | 1,32681 | −0,20979 |
| Engram L2 (visit-0, on vs off) | 0,60817 | 0,51969 | −0,08848 |
| `dflash_drafter.pt` hidden MSE | 4,58968 | 1,58963 | −3,00005 |
| WS-Loop KL (K=1 vs K=3) | 0,00000 | 0,00020 | +0,00020 |
| Tamaño NVFP4 (416 lineales) | 46,82 GB (BF16) | 20,26 GB | 2,31× menor, cos 1,0000 |
| Tamaño SuperTern-v3.5 | 46,82 GB (BF16) | 13,32 GB | 3,51× menor, cos 0,9471 |

Advertencias sobre estos datos: los conjuntos de evaluación tienen tamaños de 200-210 ítems, lo que da intervalos de confianza amplios (del orden de ±3-4 puntos porcentuales); no se comparan contra modelos externos; y todas las métricas provienen de la model card del autor sin replicación independiente. No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, MT-Bench, MMLU completo) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 20,26 GB para los pesos NVFP4 (según la model card); habría que añadir el KV cache y los buffers de inferencia, cuyo tamaño no se especifica porque no se conoce la longitud de contexto ni la configuración de capas.
- GPU recomendadas: RTX 3090 o RTX 4090 de 24 GB (cabe con margen moderado de KV cache, ~3-4 GB); A100 40/80 GB, H100 y GPUs Blackwell para ejecución holgada. El soporte nativo de NVFP4 requiere GPUs NVIDIA Blackwell (serie RTX 50xx y B200) o kernels que emulen el formato en arquitecturas anteriores.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 de 24 GB, con la advertencia de que las operaciones NVFP4 pueden requerir rutas de software específicas fuera de Blackwell.
- Opciones de despliegue: no disponible en la información proporcionada. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI; el formato NVFP4 no es estándar en todos ellos, y la familia Muse Glimmer puede requerir código de inferencia propio del autor.
- Latencia y throughput: no disponible. La métrica KL del WS-Loop (0,00020) y la presencia de un drafter sugieren que el autor prioriza la estabilidad y la decodificación especulativa, pero no se aportan números de tokens por segundo.

## Comparativa con modelos similares

No se han identificado en la información disponible modelos comparables de la misma familia (Muse Glimmer) ni de tamaño equivalente (el recuento de parámetros no está publicado). Las únicas variantes disponibles del propio modelo son el base BF16 (46,82 GB) y SuperTern-v3.5 (13,32 GB):

| Variante | Tamaño | Cos respecto a BF16 | Uso previsto según el autor |
|---|---:|---:|---|
| BF16 base | 46,82 GB | — | Referencia de calidad |
| NVFP4 (este repo) | 20,26 GB | 1,0000 | Inferencia en GPU con soporte FP4 |
| SuperTern-v3.5 | 13,32 GB | 0,9471 | Caber en RTX 3090 con >10 GB para KV |

Comparativas frente a modelos externos (por ejemplo, modelos de ~10-30 B como series Llama, Qwen o Mistral cuantizados a 4 bits): no disponible.

## Limitaciones y advertencias

- Rendimiento base modesto: ARC-Challenge 44,50 %, WinoGrande 62,50 % y MMLU-STEM 41,90 % sobre 200-210 ítems son resultados bajos y con intervalos de confianza amplios; no es un modelo apto para tareas de razonamiento complejo en producción sin validación propia.
- Ficha técnica escasa: no se publican parámetros totales, longitud de contexto, idiomas, dataset de entrenamiento ni proceso de alineación (RLHF/DPO). Cualquier decisión de despliegue depende de probar el modelo con datos propios.
- Experimentación temprana: 39 descargas y 1 like; versión etiquetada como alpha en la propia model card ("Verified alpha=0.70 Soup"). El soporte del autor y la continuidad del repositorio no están garantizados.
- Riesgo de alucinación: no cuantificado para este modelo. Los modelos pequeños con benchmarks de conocimiento por debajo del 50 % en STEM suelen alucinar con frecuencia; se recomienda RAG o verificación factual.
- Mecanismos propietarios: "Engram", "WS-Loop" y el drafter `dflash_drafter.pt` no están documentados públicamente; su comportamiento puede variar con versiones de código no publicadas, lo que complica la reproducibilidad.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución con atribución y aviso de cambios. Como el modelo deriva de `mkurman/muse-glimmer-1.5-pruned-14336`, conviene verificar que el modelo base tenga también una licencia compatible, aunque la ficha declara apache-2.0.
- Soporte hardware: NVFP4 requiere kernels específicos (Blackwell nativo o emulación); en GPUs anteriores puede degradar el rendimiento o no funcionar en frameworks estándar.
- Evaluaciones internas con datos propios: las mejoras en NLL sobre `Riemann-8K-SFT` y las métricas de Engram/drafter provienen de conjuntos del mismo autor y no son comparables con benchmarks públicos.

## Enlaces

- Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Medium-Muse-Glimmer-1.5-Pruned-14336-NVFP4
- Modelo base en Hugging Face: https://huggingface.co/mkurman/muse-glimmer-1.5-pruned-14336
- Receipts mencionados en la model card (dentro del repositorio): `s1_receipt.json`, `complete_all_levers_receipt.json`
- Paper, blog, repositorio de código o demo: no disponible en la información proporcionada.
