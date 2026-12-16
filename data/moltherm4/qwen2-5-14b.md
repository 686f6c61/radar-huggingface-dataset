# moltherm4/Qwen2.5-14B

## Resumen

Qwen2.5-14B es la versión base (solo preentrenada) del modelo de 14.700 millones de parámetros de la familia Qwen2.5, desarrollada por el equipo Qwen de Alibaba. El repositorio `moltherm4/Qwen2.5-14B` es una réplica o redistribución de los pesos originales bajo licencia Apache 2.0, con 21 descargas y sin likes en el momento de la consulta. Al tratarse de un modelo base, no está ajustado para instrucciones ni conversación: el propio autor recomienda aplicar post-entrenamiento (SFT, RLHF o preentrenamiento continuado) antes de usarlo en diálogo.

La relevancia de esta versión radica en su equilibrio entre tamaño y capacidades: 14.7B parámetros totales (13.1B sin embeddings), 48 capas, atención con GQA (40 cabezas Q y 8 KV) y una ventana de contexto de 131.072 tokens. Frente a Qwen2, la serie Qwen2.5 mejora conocimiento, código, matemáticas, seguimiento de instrucciones, generación de textos largos (más de 8K tokens), comprensión de datos estructurados y salidas JSON, además de ampliar el soporte multilingüe a más de 29 idiomas según la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con RoPE, SwiGLU, RMSNorm y sesgo QKV en atención |
| Parametros totales | 14.770.033.664 (14,7B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens (generación de hasta 8K tokens) |
| Tipos de cuantizacion | No disponible en la información proporcionada (los pesos se distribuyen en safetensors; las cuantizaciones GGUF/AWQ/GPTQ no se listan en este repo) |
| Idiomas soportados | La model card declara más de 29 idiomas (chino, inglés, francés, español, portugués, alemán, italiano, ruso, japonés, coreano, vietnamita, tailandés, árabe, entre otros); los metadatos del Hub solo etiquetan `en` |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 29,5 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de 48 capas con 14.7B parámetros totales y 13.1B no-embedding. Emplea RoPE (rotary position embeddings), activación SwiGLU, normalización RMSNorm y sesgo en las proyecciones QKV de la atención. La atención usa Grouped Query Attention con 40 cabezas de consulta y 8 de clave/valor, lo que reduce el coste de memoria de la caché KV frente a atención multi-cabeza completa.

Según la model card, esta versión corresponde a la etapa de preentrenamiento (Training Stage: Pretraining). No se detallan en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; la model card indica explícitamente que no se recomienda usar modelos base para conversación y que debe aplicarse post-entrenamiento. Las mejoras de la serie Qwen2.5 se atribuyen a modelos expertos especializados en código y matemáticas, y a mejoras en seguimiento de instrucciones y generación de texto largo, aunque los detalles de esos procedimientos no aparecen en el material proporcionado.

## Capacidades

- Generación de texto autoregresiva en modo base (continuación de secuencias), sin ajuste para instrucciones.
- Razonamiento, código y matemáticas mejorados respecto a Qwen2 según la model card de la serie.
- Generación de textos largos (más de 8K tokens) y comprensión de datos estructurados como tablas.
- Generación de salidas estructuradas, en particular JSON.
- Mayor resiliencia a la diversidad de system prompts (relevante tras post-entrenamiento para chatbots y role-play).
- Soporte multilingüe declarado de más de 29 idiomas.
- Ventana de contexto de 131.072 tokens, útil para documentos extensos.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento en esta versión base; estas capacidades, si existen, corresponden a las variantes instruct de la familia y no se detallan aquí.

## Casos de uso

- Preentrenamiento continuado en dominio: partir de los pesos base para adaptar el modelo a un corpus sectorial (legal, biomédico, financiero) antes de aplicar SFT, aprovechando la ventana de 131K tokens para documentos largos.
- Generación de código tras ajuste: el modelo base sirve como punto de partida para SFT en tareas de programación, dado que la serie Qwen2.5 incorpora modelos expertos en código y matemáticas en su entrenamiento.
- Completado de texto y autocompletado técnico: en pipelines de generación de documentación o código donde no se requiere diálogo, el modo base evita el sesgo de formatos conversacionales.
- Extracción de datos estructurados: generar JSON o tablas a partir de texto no estructurado tras un ajuste ligero, aprovechando la mejora declarada en comprensión de datos estructurados y salidas JSON.
- Procesamiento de documentos extensos: resumen o extracción sobre contratos, informes o artículos de hasta 131K tokens, con la salvedad de que la calidad en modo base depende del prompt de continuación.
- Investigación en ajuste fino: banco de pruebas para estudiar SFT, RLHF o DPO sobre un modelo de 14.7B con licencia Apache 2.0 y arquitectura bien documentada (48 capas, GQA 40/8).
- Evaluación comparativa de arquitecturas: referencia para medir el efecto de RoPE, SwiGLU y GQA en modelos de tamaño medio dentro de estudios de escalado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al blog de Qwen2.5 y a la documentación de Qwen para resultados detallados de evaluación y a la página de speed benchmark para requisitos de memoria y throughput, pero no incluye cifras concretas en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16/FP16): aproximadamente 29,5 GB solo para pesos, más caché KV y activaciones; se recomienda al menos 40-48 GB para contexto largo.
- En cuantización de 8 bits: en torno a 15-16 GB de pesos; en 4 bits: en torno a 8-9 GB, aunque estos valores son estimaciones basadas en el tamaño, no datos publicados en la información disponible.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o varias RTX 4090 (24 GB) en paralelo para BF16; una RTX 4090 puede alojar cuantizaciones de 4 bits con contexto reducido.
- Cabe en GPU de consumo (RTX 3090/4090 de 24 GB) solo con cuantización agresiva y ventanas de contexto moderadas.
- Opciones de despliegue: `transformers` (se requiere versión igual o superior a 4.37.0; con versiones anteriores aparece el error `KeyError: 'qwen2'`), vLLM, TGI, llama.cpp u Ollama si se dispone de conversiones GGUF (no incluidas en este repo).
- Latencia y throughput: no disponibles en la información proporcionada; la model card enlaza a la página de speed benchmark de Qwen para datos de referencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen2.5-14B (este repo) | 14,7B | 131.072 | Apache 2.0 | Hugging Face (réplica de moltherm4) | Modelo base, sin ajuste instruct |
| Qwen2.5-14B-Instruct | 14,7B | 131.072 | Apache 2.0 | Hugging Face (Qwen) | Variante ajustada para instrucciones y diálogo |
| Qwen2.5-7B | 7,6B (aprox.) | 131.072 | Apache 2.0 | Hugging Face (Qwen) | Menor huella de memoria, menor capacidad |
| Qwen2.5-32B | 32,5B (aprox.) | 131.072 | Apache 2.0 | Hugging Face (Qwen) | Mayor capacidad, requiere más VRAM |

Los datos de rendimiento comparativo no están disponibles en la información proporcionada; la comparación se limita a tamaño, contexto y licencia.

## Limitaciones y advertencias

- Es un modelo base: no está ajustado para instrucciones ni conversación; usarlo directamente en un chatbot produce resultados pobres. La model card recomienda SFT, RLHF o preentrenamiento continuado.
- Riesgo de alucinación inherente a modelos de lenguaje preentrenados, sin mitigaciones de alineamiento aplicadas.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible, pero el modelo se entrena con datos web y puede reflejar sesgos de esos corpus.
- Idiomas: la model card declara más de 29 idiomas, pero los metadatos del Hub solo etiquetan inglés; el rendimiento real en español u otros idiomas no está cuantificado en el material proporcionado.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero el repo es una redistribución de terceros (moltherm4) con 21 descargas; conviene verificar la integridad de los pesos frente al repositorio oficial de Qwen.
- El repositorio tiene un tamaño de 29,5 GB y fechas de creación/actualización de diciembre de 2026 en los metadatos, lo que sugiere una réplica reciente; no hay garantía de mantenimiento ni soporte.
- Requiere `transformers` 4.37.0 o superior; versiones anteriores fallan al cargar la arquitectura `qwen2`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/moltherm4/Qwen2.5-14B
- Repositorio oficial de Qwen2.5-14B: https://huggingface.co/Qwen/Qwen2.5-14B
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- GitHub de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Benchmark de velocidad: https://qwen.readthedocs.io/en/latest/benchmark/speed_benchmark.html
- Paper Qwen2 (arXiv:2407.10671): https://arxiv.org/abs/2407.10671
- Licencia: https://huggingface.co/Qwen/Qwen2.5-14B/blob/main/LICENSE
