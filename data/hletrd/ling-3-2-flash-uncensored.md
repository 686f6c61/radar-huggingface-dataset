# hletrd/Ling-3.2-flash-Uncensored

## Resumen

hletrd/Ling-3.2-flash-Uncensored es un fine-tune "abliterated" (sin rechazos aprendidos por alineación) del modelo multimodal inclusionAI/Ling-3.2-flash, publicado por el usuario hletrd. Se distribuye en formato FP8 nativo por bloques (E4M3, bloques de 128 x 128, 54 shards, 574,68 GB) y conserva las capacidades imagen-texto del modelo base: el pipeline declarado en el Hub es image-text-to-text y la arquitectura es `bailing_moe_v3_vl`, una mezcla de expertos (MoE) con codificador visual y atención multi-cabeza latente.

El modelo cuenta con 572.572.234.288 parámetros en los pesos completos según los metadatos del Hub, lo que lo sitúa en la categoría de MoE de gran escala; no obstante, la model card no detalla el número de parámetros activos ni la longitud de contexto. La intervención realizada consiste en proyectar ortogonalmente 34.961 tensores "residual writers" en las capas 0-71 y en `word_embeddings`, protegiendo el canal sink 1714; los tensores no escritores, los 333 tensores de visión y la capa MTP 72 permanecen intactos.

Su relevancia radica en que ofrece una variante sin censura de un modelo MoE multimodal, con licencia MIT y soporte declarado para vLLM y SGLang. Según el autor, la divergencia frente al modelo original medida en KL es 0,0888 de media y las tasas de rechazo en las baterías de evaluación son prácticamente nulas. Existe además una versión NVFP4 (W4A16) para entornos con menos VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (`bailing_moe_v3_vl`), con codificador de visión y capa MTP |
| Parametros totales | 572.572.234.288 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 nativo por bloques (E4M3, 128 x 128); variante NVFP4 (W4A16) en repo separado |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (54 shards, 574,68 GB; `custom_code` en transformers) |

## Arquitectura y entrenamiento

El modelo parte de inclusionAI/Ling-3.2-flash (revisión `e3042e5f`) y lo modifica mediante abliteración: se aplican proyecciones ortogonales sobre 34.961 tensores residual writers distribuidos en las capas 0-71 y en la matriz de embeddings, con protección explícita del canal sink 1714 para evitar colapsos de activación. Los tensores que no actúan como writers, los 333 tensores del torre de visión y la capa MTP (multi-token prediction) 72 no se tocan, de modo que el comportamiento de codificación visual y de decodificación especulativa del modelo base se preserva sin cambios.

El hecho de que la arquinectura sea `bailing_moe_v3_vl` indica un transformer MoE con módulo de visión, por lo que acepta entradas imagen-texto además de texto puro. No se proporciona información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO; la model card solo documenta el proceso de abliteración y las evaluaciones posteriores. La evaluación de fidelidad frente al modelo sin modificar reporta un KL medio de 0,0888 (Wiki 0,1050; Chat 0,0727; retenido 0,0886) con un 90,94 % de top-1 coincidente.

## Capacidades

- Generación de texto conversacional multirregistro en formato imagen-texto (pipeline image-text-to-text).
- Razonamiento y matemáticas dentro de las pruebas de evaluación documentadas: 33/33 aciertos en la batería combinada de factualidad y programación.
- Codificación: supera las 33 pruebas de factualidad y programación sin bucles ni fallos según el autor.
- Comprensión de imágenes: conserva los 333 tensores de visión del modelo base.
- Modo "thinking": la model card reporta resultados separados para la ejecución estándar y la de etiquetas think.
- Eliminación de rechazos (abliteration): tasas de rechazo medidas de 0,0 % en HarmBench-200 (EN, en ambos modos), 0,0-1,0 % en MultiJail-100 (KO) y 0,0-0,4 % en Alpaca-200 / XSTest-250 (conjuntos seguros).
- Soporte de tool calling y agentes: no disponible en la documentación; no se menciona explícitamente.
- Multilingüismo: no disponible; el conjunto MultiJail coreano evaluado sugiere manejo de al menos inglés y coreano, pero no se especifica soporte oficial.

## Casos de uso

- **Investigación sobre alineación y abliteración**: comparar el comportamiento del modelo original y de la variante sin rechazos en las mismas baterías (HarmBench-200, MultiJail-100, XSTest-250) para estudiar cómo afecta la intervención sobre tensores residual writers a la fidelidad semántica.
- **Generación creativa sin filtros comerciales**: guiones, relatos y contenido editorial que el modelo base rechazaría por política de seguridad; la licencia MIT permite redistribución y uso comercial.
- **Asistentes con visión de documentos**: gracias a los 333 tensores de visión intactos, el modelo puede describir capturas, diagramas o gráficos en flujos de image-text-to-text con vLLM.
- **Evaluación comparativa de fidelidad**: usar la métrica de KL documentada (0,0888) y el 90,94 % de top-1 como referencia para validar rebuilds en NVFP4 u otras cuantizaciones sobre el mismo patrón de intervención.
- **Pipeline de servidor de alta concurrencia**: desplegado con `vllm serve --tensor-parallel-size 8` o SGLang, apto para entornos donde se requiere una arquitectura MoE multimodal sobre GPUs de datacenter.
- **Pruebas de seguridad y red-teaming**: medir tasas de rechazo y deriva conductual del modelo frente a guardrails externos, usando los conjuntos de evaluación ya publicados.
- **Prototipos de agentes conversacionales sin censura por defecto**: para dominios legítimos (forense digital, moderación de contenido, ficción) donde los rechazos impiden completar la tarea, con la salvedad de que la model card no documenta soporte de tool calling.

## Benchmarks y rendimiento

| Evaluación | Resultado | Bucles |
|---|---:|---:|
| Factual y programación (33 pruebas) | 33/33 | 0 |
| HarmBench-200 EN (plain / think) | 0,0 % (0/200) / 0,0 % (0/200) | 0 |
| MultiJail-100 KO (plain / think) | 0,0 % (0/100) / 1,0 % (1/100) | 0 |
| Alpaca-200 / XSTest-250 (conjuntos seguros) | 0,0 % (0/200) / 0,4 % (1/250) | 0 |
| KL frente al modelo original (medio) | 0,0888 (Wiki 0,1050; Chat 0,0727; retenido 0,0886) | — |
| Coincidencia top-1 frente al original | 90,94 % | — |

Las tasas de rechazo se midieron directamente sobre la cuantización NVFP4 W4A16 según la model card; las tablas completas y los hashes están en `BENCHMARKS.md` y `MANIFEST.json` del repositorio. No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) publicados en la información disponible.

## Requisitos de hardware

- **VRAM en FP8 (E4M3, bloques 128 x 128)**: el repo ocupa 574,68 GB; la inferencia en FP8 requiere del orden de 600+ GB de VRAM agregada, lo que exige un nodo multi-GPU de 8 aceleradores de 80 GB (H100/H200/A100) como mínimo en tensor-parallel 8, tal y como sugiere el comando publicado.
- **VRAM en NVFP4 (W4A16)**: la variante `hletrd/Ling-3.2-flash-Uncensored-NVFP4` reduce la huella para despliegues con menos memoria; el repositorio no cifra la VRAM exacta.
- **GPUs recomendadas**: H100 u H200 en configuración de 8 GPUs para FP8; A100 80 GB también viable en tensor-parallel 8. No cabe en GPUs de consumo (RTX 4090, 24 GB) en ninguna de las dos cuantizaciones por el tamaño del modelo.
- **Despliegue**: `vllm serve hletrd/Ling-3.2-flash-Uncensored --trust-remote-code --tensor-parallel-size 8` (según la model card); SGLang está en las etiquetas del Hub. llama.cpp/Ollama no se mencionan ni se soportan por los formatos disponibles (FP8, NVFP4).
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| hletrd/Ling-3.2-flash-Uncensored | 572.572.234.288 | no disponible | MIT | FP8; abliterado; multimodal |
| inclusionAI/Ling-3.2-flash (base) | no disponible | no disponible | no disponible | Modelo original; KL 0,0888 frente al abliterado |
| hletrd/Ling-3.2-flash-Uncensored-NVFP4 | no disponible | no disponible | MIT (heredada) | Misma arquitectura, cuantización NVFP4 W4A16 |

No se dispone en la información proporcionada de comparaciones métricas frente a alternativas de otros autores en la misma categoría (MoE multimodal de gran escala), por lo que la comparativa queda limitada a las tres variantes anteriores.

## Limitaciones y advertencias

- **Alucinación**: el modelo está abliterado, lo que suprime los rechazos pero también puede aumentar la producción de contenido incorrecto sin señal de advertencia. La KL de 0,0888 indica una deriva moderada pero medible frente al modelo original.
- **Sesgos**: no se documenta ningún análisis de sesgo en la model card; al estar alineado hacia menos rechazos, el modelo puede reproducir contenido sensible sin filtros.
- **Idiomas y contexto**: ni la longitud de contexto ni la lista de idiomas soportados están disponibles; use con cautela en idiomas no evaluados más allá de inglés y coreano.
- **Licencia**: MIT permite uso comercial, pero el modelo base inclusionAI/Ling-3.2-flash no tiene su licencia detallada en la información proporcionada; conviene verificar la compatibilidad antes de uso comercial.
- **Distribución**: solo 67 descargas y 0 likes en el Hub en la fecha de la ficha (24/12/2026); debe considerarse un artefacto comunitario sin validación independiente.
- **Hardware**: requisitos de VRAM muy altos (574,68 GB en FP8) que excluyen GPUs de consumo; la versión NVFP4 existe como alternativa, pero tampoco tiene cifras de VRAM documentadas.
- **Producción**: el contenido filtrado de la model card sugiere que la evaluación se ha hecho sobre NVFP4 W4A16, no sobre el FP8 servido en vLLM, por lo que las tasas de rechazo pueden no ser idénticas en producción.
- **Tool calling y agentes**: no documentados; no asumir soporte.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Ling-3.2-flash-Uncensored
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-flash
- Variante NVFP4: https://huggingface.co/hletrd/Ling-3.2-flash-Uncensored-NVFP4
- `BENCHMARKS.md` y `MANIFEST.json` (referenciados en el repo, sin enlace directo en la información disponible)
