# luna121323/Qwen3.8-27B-Sol-SFT

## Resumen

Qwen3.8-27B-Sol-SFT es un ajuste fino supervisado (SFT) multimodal del modelo base Qwen/Qwen3.8-27B, publicado por el usuario luna121323 en Hugging Face. El modelo conserva la arquitectura completa del base, incluida la torre de visión congelada y la cabeza MTP (multi-token prediction), y añade entrenamiento adicional sobre trazas de agentes destiladas de modelos Sol/GPT-6 y datos de replay del agente Terminus-2. El objetivo declarado es mejorar el comportamiento agéntico y el uso de herramientas (tool calling) manteniendo las capacidades de razonamiento y visión del modelo original.

El modelo tiene 27B parámetros en bf16, una ventana de contexto nativa de 262.144 tokens y se distribuye bajo licencia Apache 2.0. La relevancia práctica radica en que ofrece una variante especializada en flujos agénticos con soporte de decodificación especulativa EAGLE mediante su cabeza MTP, lo que permite reducir la latencia en despliegues de producción.

Es importante señalar que el modelo tiene 0 descargas y 0 likes en el momento de la consulta, y que el autor no proporciona información sobre idiomas soportados ni sobre evaluación en tareas de visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (VLM con torre de vision); LM: Qwen3.5 hybrid GDN + full attention, 64 capas, hidden 5120 |
| Parametros totales | 27B (bf16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (nativo) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (incluye pesos `mtp.*` para decodificacion especulativa) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Qwen/Qwen3.8-27B: un modelo de lenguaje híbrido que combina capas GDN (gated delta network, atención lineal) con capas de atención completa, 64 capas y dimensión oculta de 5120. Sobre el LM se sitúa una torre de visión que convierte el modelo en un VLM con pipeline `image-text-to-text`. La cabeza MTP de 1 capa se conserva del base y se entrenó de forma conjunta, habilitando decodificación especulativa EAGLE.

El entrenamiento SFT se realizó con el framework slime y Megatron-Core 0.20, con paralelismo TP4/PP2, longitud de secuencia 17.408 y 31 pasos de optimizador. El dataset (`sft_sol_plus_clean.parquet`) contiene 1.020 ejemplos de entrenamiento y 53 de validación, aproximadamente 10,0M tokens, procedentes de tres fuentes: 574 filas de trazas de código y agentes de Sol/GPT-5.6-Sol Codex, 360 de replay del agente Terminus-2 y 139 de razonamiento de GPT-6/GPT-6.1 Sol. El filtrado excluyó sesiones de `code-review`, exigió evidencia de test/check superado en la llamada final a herramienta y aplicó descontaminación por 13-gramas frente a AIME24/25, GPQA, MATH-500, GSM8K, MMLU-Pro, LCB e IFEval. Solo se actualizaron el lado de lenguaje y la cabeza MTP; la torre de visión se fusionó sin cambios desde el base. La pérdida final pasó de 0,736 a 0,231 y la de MTP de 1,037 a 0,399.

## Capacidades

- Generación de texto y razonamiento en dominios matemáticos y científicos (AIME, GPQA, MATH-500, GSM8K).
- Generación y depuración de código, con mejora notable en LiveCodeBench v6 test6 (+8,0 puntos sobre el base).
- Uso de herramientas (tool calling) con formato XML `<tool_call>` y `<tool_response>`, heredado del template de chat de Qwen3.5.
- Comportamiento agéntico multi-paso, entrenado específicamente con trazas de agentes y replay de Terminus-2.
- Capacidades de visión e imagen-texto a texto heredadas del base (torre congelada, no ajustada en SFT).
- Soporte de decodificación especulativa EAGLE mediante la cabeza MTP (3 pasos, topk 1, 4 tokens draft).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Automatización de tareas de código en pipelines de CI/CD: el modelo puede generar parches, ejecutar llamadas a herramientas de test y verificar resultados gracias a su entrenamiento con trazas que exigen evidencia de test superado, integrándose en flujos de revisión automática.
- Agentes autónomos de resolución de incidencias: su entrenamiento con replay de Terminus-2 y tool calling XML lo hace adecuado para agentes que encadenan comandos, lecturas de ficheros y comprobaciones en entornos de terminal.
- Asistencia a la investigación matemática y científica: con 262.144 tokens de contexto y resultados del 100% en AIME25 y 97,0% en MATH-500, puede abordar demostraciones y problemas de varios pasos con razonamiento extenso.
- Análisis de documentos e imágenes técnicas: al conservar la torre de visión del base, puede procesar capturas de pantalla, diagramas o figuras junto con texto en un mismo contexto largo.
- Servidores de inferencia de baja latencia: la cabeza MTP permite activar EAGLE en SGLang o vLLM para reducir el coste por token en despliegues de producción con carga alta.
- Evaluación comparativa de modelos agénticos: útil como referencia en estudios que midan el efecto del SFT sobre trazas destiladas frente al base, dado que el autor publica deltas detallados por benchmark.

## Benchmarks y rendimiento

Evaluación con MTP + EAGLE activado (3 pasos, topk 1, 4 tokens draft). AIME/GPQA con presupuesto de 200k de respuesta y 262k de contexto; el resto con 131k de contexto. LiveCodeBench v6 test6 sobre 175 preguntas del corte más reciente de 2025 (no el conjunto oficial de 1055).

| Benchmark | Qwen3.8-27B base | Qwen3.8-27B-Sol-SFT | Delta |
|---|---:|---:|---:|
| AIME24 (30) | 96,7% | 90,0% | -6,7 |
| AIME25 (30) | 96,7% | 100,0% | +3,3 |
| GPQA Diamond (198) | 88,4% | 86,4% | -2,0 |
| MATH-500 (500) | 95,8% | 97,0% | +1,2 |
| GSM8K (300) | 97,7% | 97,0% | -0,7 |
| MMLU-Pro (300) | 86,0% | 85,3% | -0,7 |
| IFEval strict (541) | 61,4% | 60,1% | -1,3 |
| LiveCodeBench v6 test6 (175) | 60,6% | 68,6% | +8,0 |

Detalle de LiveCodeBench:

| Metrica | Base | SFT |
|---|---:|---:|
| pass@1 | 60,6% (106/175) | 68,6% (120/175) |
| Longitud media de respuesta | 34,4k | 31,5k |
| Tasa de truncado a 65k | 42,3% | 33,1% |

Nota del autor: la cifra oficial de Qwen3.8-27B en LiveCodeBench v6 es 90,3 sobre el conjunto completo `release_v6` de 1055 preguntas; la comparación aquí usa el corte test6 de 175 preguntas, de mayor dificultad. Terminal-Bench 2.1 no se ejecutó porque el harness oficial depende de Docker y el entorno de entrenamiento no lo tenía.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 54 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se requiere una GPU de 80 GB (A100/H100) o varias GPUs con tensor parallelism.
- Cuantización: no se publican versiones cuantizadas; en el momento de la consulta no hay GGUF ni AWQ/GPTQ oficiales. La cuantización a 4 bits reduciría los pesos a unos 14-15 GB, pero el autor no la ha validado.
- GPU recomendadas: A100 80 GB o H100 80 GB para bf16 con contexto largo; configuraciones multi-GPU con TP4/PP2 como las usadas en entrenamiento.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en bf16; cabría solo con cuantización agresiva no oficial y contexto reducido.
- Despliegue: transformers (`AutoModelForImageTextToText`), SGLang y vLLM según indica el autor; soporte EAGLE con los parámetros `--speculative-algorithm EAGLE --speculative-num-steps 3 --speculative-eagle-topk 1 --speculative-num-draft-tokens 4`.
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.8-27B-Sol-SFT | 27B | 262.144 | Apache 2.0 | SFT agéntico sobre Qwen3.8-27B; mejora LCB (+8,0) y AIME25 (+3,3), retrocede en AIME24, GPQA e IFEval |
| Qwen/Qwen3.8-27B (base) | 27B | 262.144 | Apache 2.0 | Modelo base oficial; mejor en AIME24, GPQA, GSM8K, MMLU-Pro e IFEval; LCB v6 completo 90,3 |
| Otros modelos de 27B de la familia Qwen | no disponible | no disponible | no disponible | No se dispone de datos en la información proporcionada |

La comparación directa más relevante es frente al propio base: el SFT mejora tareas de código y agentes a costa de ligeras caídas en razonamiento matemático duro (AIME24) y en instrucciones estrictas (IFEval).

## Limitaciones y advertencias

- La torre de visión está congelada y no se ajustó en SFT; las capacidades de imagen y vídeo son idénticas al base y no están optimizadas para tareas agénticas con imágenes.
- Los datos de entrenamiento son trazas destiladas de la comunidad, con posible ruido y sin revisión humana a gran escala.
- El conjunto de entrenamiento es muy pequeño (1.020 ejemplos, ~10M tokens, 31 pasos de optimizador), lo que limita la generalización y puede provocar sobreajuste a los estilos de los modelos destilados.
- Caídas medidas frente al base en AIME24 (-6,7), GPQA Diamond (-2,0) e IFEval strict (-1,3); no es una mejora uniforme.
- No hay información sobre idiomas soportados; se desconoce el rendimiento en castellano.
- El modelo tiene 0 descargas y 0 likes, sin validación independiente de la comunidad.
- Terminal-Bench 2.1 no se evaluó, por lo que el rendimiento agéntico en entornos reales con Docker queda sin verificar.
- Licencia Apache 2.0 permite uso comercial, pero el origen destilado de los datos podría plantear dudas sobre los términos de los modelos fuente (Sol/GPT-6), no aclaradas por el autor.
- Riesgo de alucinación no cuantificado; no se publican evaluaciones de seguridad ni de sesgo.

## Enlaces

- Hugging Face: https://huggingface.co/luna121323/Qwen3.8-27B-Sol-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset de entrenamiento: https://www.modelscope.cn/datasets/symcpy/gpt
