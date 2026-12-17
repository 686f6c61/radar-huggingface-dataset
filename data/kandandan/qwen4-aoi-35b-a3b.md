# Kandandan/Qwen4-Aoi-35B-A3B

## Resumen

Qwen4-Aoi-35B-A3B es un ajuste fino (post-entrenamiento) a precisión completa BF16 del modelo Qwen/Qwen4-35B-A3B, desarrollado por el usuario Kandandan y publicado en Hugging Face. El modelo base es un transformer MoE multimodal de 35B parámetros totales con 3B parámetros activos por token, e incluye una tabla de embeddings N-gram de 20.5B parámetros (PLE) y un codificador de visión nativo. La variante Aoi se presenta como un refinamiento orientado a razonamiento puro, código y matemáticas, además de incorporar una capa de pureza en japonés como garantía de línea base.

El problema que aborda es la mejora de capacidades de razonamiento y generación de código sobre el modelo original sin sacrificar el rendimiento multimodal ni el soporte de tool calling. Según los datos del autor, logra incrementos relativos del 25% en BigCodeBench-Hard, +4.2 puntos en AIME 2026, 84.5% en GPQA-Diamond y +31.5% en generación visual 3D, manteniendo prácticamente intactas las capacidades de visión (MMMU-Pro sin cambios) y de contexto largo.

Su relevancia actual reside en que ofrece una alternativa de pesos abiertos (Apache 2.0) con soporte nativo de imagen-texto, etiquetas think, tool calling y una reducción declarada del 89.8% en filtración de caracteres chinos simplificados al generar japonés, lo que lo hace interesante para despliegues multilingües en entornos japoneses.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con codificador de visión ViT y MTP-3 |
| Parametros totales | 35B (más 20.5B en N-gram PLE) |
| Parametros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos completos); existe una versión GGUF dinámica de baja KLD publicada aparte |
| Idiomas soportados | inglés, japonés, multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, repo de 49.1 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 35B parámetros totales y 3B activos, al que se añade una tabla de embeddings N-gram de 20.5B parámetros (PLE) y un codificador de visión ViT para entrada imagen-texto. Mantiene la predicción multi-token (MTP-3) del modelo base, lo que permite decodificación especulativa nativa, y conserva el tokenizador, la plantilla de chat, la configuración de generación y el codificador de visión originales, de modo que es compatible con el ecosistema estándar de Qwen4.

El ajuste se realizó mediante post-entrenamiento con RLVR (refuerzo con recompensa verificable), según las etiquetas de la model card. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas adicionales como DPO o RLHF convencional. El autor declara que los pesos son BF16 exactos y que el ajuste no degrada la arquitectura ni el codificador de visión del modelo base.

## Capacidades

- Generación de texto y razonamiento de varios pasos, con etiquetas think para modo de razonamiento.
- Generación de código competitivo y de código del mundo real (BigCodeBench-Hard, LiveCodeBench v6, HumanEval+).
- Razonamiento matemático y científico (AIME 2026, GPQA-Diamond, HMMT).
- Capacidades multimodales de imagen a texto: razonamiento visual (MathVista, MMMU-Pro, CharXiv) y generación de escenas 3D con Three.js evaluadas por un juez VLM.
- Soporte de tool calling y function calling, con parser específico `qwen4` en vLLM (BFCL-v3).
- Soporte de agentes y razonamiento multi-paso, con seguimiento de instrucciones en inglés y japonés (IFEval-EN, M-IFEval-Ja).
- Capacidades multilingües con foco en inglés y japonés, y una capa de pureza en japonés que reduce la filtración de caracteres chinos simplificados.
- Contexto largo (evaluado en LongBench-v2 con tareas de unas 82.5K caracteres de media).
- Compatibilidad directa con vLLM y transformers mediante `--trust-remote-code`.

## Casos de uso

- Generación de código en producción: el modelo puede integrarse en pipelines de CI/CD para resolver tareas de programación complejas, con un incremento declarado del 25% relativo en BigCodeBench-Hard y soporte de tool calling para invocar herramientas de compilación o pruebas.
- Asistentes de razonamiento matemático y STEM: adecuado para plataformas educativas o de investigación que requieran resolución de problemas de nivel competición (AIME, HMMT) y preguntas de doctorado (GPQA-Diamond), con modo de razonamiento activable mediante etiquetas think.
- Atención al cliente multilingüe en japonés: la reducción del 89.8% en caracteres chinos simplificados filtrados y la mejora en pureza de las etiquetas think lo hacen apto para conversaciones multi-turno en japonés con menor riesgo de mezcla de idiomas.
- Análisis de documentos e imágenes: al ser un VLM nativo con codificador ViT, puede extraer información de capturas, gráficos o diagramas (MathVista 90%, MMMU-Pro 76.5%) en flujos de automatización documental.
- Agentes con uso de herramientas: el soporte de function calling (BFCL-v3 84.5%) permite construir agentes que consulten APIs, bases de datos o servicios externos en tareas de varios pasos.
- Generación de escenas 3D y prototipado visual: la mejora del 31.5% relativo en generación visual 3D (Three.js) lo hace útil para prototipado rápido de escenas o interfaces en entornos de desarrollo.
- Procesamiento de contexto largo: con LongBench-v2 a 82.5K caracteres de media y un 14.8% menos de tokens de finalización, es adecuado para resumen y análisis de documentos extensos.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor, comparando el modelo Aoi con el base Qwen/Qwen4-35B-A3B en BF16 con vLLM, MTP-3 nativo y semillas fijas.

| Benchmark | Base (BF16) | Aoi (BF16) | Delta |
|---|---:|---:|---:|
| BigCodeBench-Hard (pass@1) | 18.92% | 23.65% | +4.73 pt (+25.0% rel) |
| AIME 2026 (avg@4) | 79.17% | 83.33% | +4.17 pt |
| LiveCodeBench v6 (pass@1) | 54.57% | 56.43% | +1.86 pt |
| GPQA-Diamond (avg@4) | 82.95% | 84.47% | +1.52 pt |
| Visual 3D Three.js (juez VLM) | 0.317 | 0.417 | +0.100 (+31.5% rel) |
| IFEval-EN (prompt_strict) | 75.60% | 77.08% | +1.48 pt |
| ZH-IF & Purity (compuesto) | 57.50% | 60.00% | +2.50 pt |
| M-IFEval-Ja (prompt_strict) | 48.17% | 48.78% | +0.61 pt |
| MathVista (testmini) | 91.00% | 90.00% | −1.00 pt |
| HumanEval+ (pass@1) | 89.63% | 89.02% | −0.61 pt |
| AIME 2025 (avg@4) | 90.83% | 88.33% | −2.50 pt |
| Global-MMLU-ZH | 87.73% | 86.60% | −1.13 pt |
| BFCL-v3 (tool calling) | 85.50% | 84.50% | −1.00 pt |
| MMMU-Pro | 76.50% | 76.50% | ±0.00 pt |
| LongBench-v2 | 69.57% | 67.83% | −1.74 pt |
| HMMT Feb 2026 (avg@4) | 51.52% | 50.76% | −0.76 pt |
| SYCON-MT (sycophancy) | 89.74% | 85.54% | −4.20 pt |
| CharXiv (validation) | 77.00% | 70.00% | −7.00 pt |

Auditoría de pureza en japonés (T=1.0, 40 ensayos): caracteres chinos simplificados filtrados de 401 a 41 (−89.8%), mediana de caracteres chinos por prompt de 5.5 a 0.0, tasa de cuerpo japonés limpio del 17.5% al 42.5%, pureza de etiquetas think del 47.5% al 77.5% y palabras intrusivas en inglés de 1,002 a 839 (−16.3%).

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos BF16 de 35B parámetros más 20.5B de PLE, el repositorio ocupa 49.1 GB; la inferencia en BF16 requiere del orden de 70-80 GB de VRAM considerando pesos, caché KV y activaciones (estimación orientativa, no publicada por el autor).
- GPU recomendadas: para BF16 completo, GPUs de 80 GB como A100 80GB, H100 80GB o H200; en Blackwell sm120 (RTX 5090, RTX PRO 6000) el autor indica añadir `--mm-encoder-attn-backend TORCH_SDPA`.
- GPU de consumo: no cabe en GPUs de consumo en BF16; el autor remite a la versión GGUF dinámica de baja KLD (Kandandan/Qwen4-Aoi-35B-A3B-GGUF) para Apple Silicon y GPUs de consumo.
- Opciones de despliegue: vLLM (comando de ejemplo con `--dtype bfloat16 --trust-remote-code --enable-auto-tool-choice --tool-call-parser qwen4 --reasoning-parser qwen4`) y transformers; GGUF disponible en el repositorio complementario.
- Latencia y throughput: no disponible de forma directa; los benchmarks reportan reducciones de tokens de finalización (por ejemplo, −7.3% en AIME 2026 y −14.8% en LongBench-v2), lo que sugiere menor coste de generación, pero no se publican cifras de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-Aoi-35B-A3B | 35B (3B activos) | no disponible | Apache 2.0 | Hugging Face | Ajuste fino del base con mejoras en código, matemáticas y pureza en japonés |
| Qwen/Qwen4-35B-A3B | 35B (3B activos) | no disponible | no disponible en la información | Hugging Face | Modelo base; menor rendimiento en BigCodeBench-Hard y AIME 2026 según los datos del autor |
| Kandandan/Qwen4-Aoi-35B-A3B-GGUF | 35B (3B activos) | no disponible | no disponible en la información | Hugging Face | Versión cuantizada GGUF dinámica de baja KLD para consumo y Apple Silicon |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación: no se documenta en la model card; como modelo de razonamiento y generación, mantiene el riesgo habitual de modelos de lenguaje.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Degradaciones declaradas: el modelo empeora respecto al base en CharXiv (−7.00 pt), SYCON-MT (−4.20 pt), AIME 2025 (−2.50 pt), LongBench-v2 (−1.74 pt) y BFCL-v3 (−1.00 pt), según los propios datos del autor.
- Limitaciones de idioma: el foco está en inglés y japonés; el soporte multilingüe adicional no está cuantificado. La pureza en japonés mejora pero no es perfecta (42.5% de cuerpo limpio a T=1.0).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B, cuya licencia no se detalla en la información proporcionada.
- Caveat de producción: el modelo requiere `--trust-remote-code` en vLLM; en GPUs Blackwell sm120 es necesario configurar `--mm-encoder-attn-backend TORCH_SDPA`. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.
- Longitud de contexto: no disponible en la información proporcionada, lo que impide planificar despliegues con ventanas largas sin verificación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/Kandandan/Qwen4-Aoi-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión GGUF: https://huggingface.co/Kandandan/Qwen4-Aoi-35B-A3B-GGUF
