# mseo4/qwen35-9b-base-nemoterm-sft-s12000

## Resumen

`qwen35-9b-base-nemoterm-sft-s12000` es un ajuste fino supervisado (SFT) completo del modelo base Qwen/Qwen3.5-9B-Base, publicado por el usuario mseo4 en Hugging Face. Corresponde al paso 12.000 de un entrenamiento planificado de 28.580 pasos (10 épocas) sobre el corpus nvidia/Nemotron-Terminal-Corpus, orientado a tareas de terminal y entornos de línea de comandos.

El modelo cuenta con 9.409.813.744 parámetros en pesos completos y un tamaño de repositorio de 18,8 GB. La arquitectura subyacente de Qwen3.5 incorpora 24 capas Gated DeltaNet (atención lineal híbrida), según se deduce de los tensores mencionados en la model card (linear_attn.A_log y linear_attn.norm.weight), lo que lo sitúa en la categoría de modelos híbridos transformer/SSM.

Su relevancia radica en ser un checkpoint intermedio de un pipeline experimental de SFT con secuencias de hasta 65.536 tokens, pensado para razonamiento multi-turno en tareas de terminal. La licencia Apache 2.0 facilita su reutilización, aunque el autor no publica evaluación comparativa ni métricas de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con 24 capas Gated DeltaNet (atención lineal) sobre Qwen3.5 |
| Parametros totales | 9.409.813.744 |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | 65.536 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | No disponible en la model card; pesos en bf16 y 48 tensores en F32 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 18,8 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3.5-9B-Base (@68c46c4b), un transformer híbrido que combina capas de atención lineal Gated DeltaNet con atención estándar. Los pesos se fusionaron desde los shards FSDP en fp32 a bf16, manteniendo 48 tensores en F32 (linear_attn.A_log y linear_attn.norm.weight de las 24 capas Gated DeltaNet). La cabeza MTP (multi-token prediction) no se incluye: `text_config.mtp_num_hidden_layers = 0`. El config no fija `attn_implementation`.

El entrenamiento se realizó con verl (`sft_trainer_ray`, receta mopdRL nemoterm-q35) sobre `mseo3/nemotron-terminal-sft-qwen35-le64k` (@ac877ee2), un dataset derivado de nvidia/Nemotron-Terminal-Corpus (CC-BY-4.0) con 365.856 filas multi-turno, 6,45B tokens y secuencias de hasta 65.536 tokens, manteniendo las etiquetas think en cada turno del asistente. Hiperparámetros: 10 épocas (28.580 pasos planificados), batch 128, lr 2e-5 con decaimiento coseno (ratio mínimo 0,1), warmup 100, weight decay 0,01, grad clip 1,0, batch dinámico de 65.536 tokens/GPU y gradient checkpointing. Los pasos 1-5.000 se ejecutaron en 4x H200 (FSDP, DP4) con Liger RMSNorm/SwiGLU, FlashAttention-3 y cross-entropy fusionada en Triton; desde el paso 5.001 se migró a 4x B200 (FSDP, DP4) con FlashAttention-2, Liger RMSNorm/SwiGLU y cross-entropy estándar, reanudando con optimizador, planificador y orden de datos del paso 5.000.

## Capacidades

- Generación de texto y razonamiento multi-turno, con etiquetas think conservadas en cada turno del asistente durante el SFT.
- Ejecución y planificación de tareas de terminal y línea de comandos, dado el corpus de entrenamiento (Nemotron-Terminal-Corpus).
- Manejo de contextos largos de hasta 65.536 tokens, útil para sesiones de shell extensas, logs y diálogos multi-paso.
- Capacidad de razonamiento explícito en modo "thinking" mediante etiquetas think.
- Soporte de tool calling / function calling: no disponible (no se menciona en la model card).
- Capacidades de agente y multi-step reasoning: inferidas del formato multi-turno del dataset, pero no documentadas explícitamente por el autor.
- Capacidades multilingües: no disponibles (los idiomas no están listados en los metadatos).

## Casos de uso

- Asistente de terminal para desarrolladores: el modelo puede generar y depurar comandos de shell en sesiones multi-turno, aprovechando su entrenamiento específico sobre Nemotron-Terminal-Corpus y su ventana de 65.536 tokens para mantener el histórico completo de una sesión de depuración.
- Automatización de tareas de administración de sistemas: planificación de secuencias de comandos (systemd, docker, red) con razonamiento en etiquetas think para justificar cada paso antes de ejecutarlo.
- Generación de scripts de despliegue y CI/CD: el modelo puede producir pipelines complejos en bash o herramientas asociadas, dado su entrenamiento en entornos de terminal reales.
- Agentes de shell autónomos en laboratorios: integración como cerebro planificador de agentes que ejecutan comandos en sandboxes, con capacidad de razonar sobre salidas de error y replanificar.
- Análisis y resumen de logs extensos: con 65.536 tokens de contexto puede ingerir logs de compilación o ejecución largos y señalar la causa raíz.
- Educación y formación técnica: generación de tutoriales interactivos de línea de comandos con explicaciones paso a paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: ~19 GB para los 9,4B parámetros, más margen para KV cache y activaciones (≈22-24 GB con contexto moderado; el contexto de 65.536 tokens exige más memoria, especialmente en las capas de atención estándar).
- GPU recomendadas: NVIDIA H200 o B200 (las utilizadas en el entrenamiento) para el máximo rendimiento; A100 80GB y H100 80GB son adecuadas para producción.
- GPU de consumo: cabe en RTX 4090 (24 GB) únicamente con cuantización a 8 bits o inferiores; en bf16 no cabe. Las GPUs de 16 GB requieren cuantización a 4 bits (GGUF Q4).
- Opciones de despliegue: vLLM y TGI son las opciones principales para bf16 con tensores F32; llama.cpp/Ollama para cuantizaciones GGUF en consumer. No se confirma compatibilidad explícita en la model card (sin `attn_implementation` fijado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| qwen35-9b-base-nemoterm-sft-s12000 | 9,41B | 65.536 | Apache 2.0 | SFT paso 12.000 sobre Nemotron-Terminal-Corpus |
| Qwen/Qwen3.5-9B-Base | ~9,4B (no confirmado en detalle) | No disponible | Apache 2.0 | Modelo base sin ajuste de terminal |
| Qwen2.5-Coder-7B / Qwen3-8B | 7-8B | 32.768-131.072 (según variante) | Apache 2.0 | Alternativas orientadas a código, no específicamente terminal |

No se dispone de benchmarks comparativos publicados para este checkpoint. Los datos de los modelos alternativos son de referencia general y no han sido verificados en la información proporcionada; contrástense contra sus model cards oficiales.

## Limitaciones y advertencias

- Checkpoint intermedio (paso 12.000 de 28.580 planificados): el modelo no ha completado el entrenamiento, por lo que su calidad puede no ser estable ni comparable a un modelo final.
- Sin evaluación publicada: no hay métricas de MMLU, HumanEval, GSM8K ni benchmarks de terminal, lo que impide verificar su rendimiento real.
- Sesgos conocidos: no disponibles; el autor no documenta análisis de sesgos del base Qwen3.5 ni del SFT.
- Riesgo de alucinación: presente como en cualquier LLM; especialmente relevante en tareas de terminal donde los comandos pueden ser destructivos. Se recomienda sandbox y validación humana.
- Limitaciones de idioma: no se especifican idiomas soportados; el corpus de entrenamiento (Nemotron-Terminal-Corpus) es predominantemente en inglés, por lo que el rendimiento en castellano puede ser inferior.
- Restricciones de licencia: Apache 2.0 permite uso comercial; no obstante, el dataset Nemotron-Terminal-Corpus es CC-BY-4.0, lo que implica atribución si se redistribuyen datasets derivados. El modelo base Qwen3.5 también es Apache 2.0.
- Caveats técnicos: no se incluye cabeza MTP, no se fija `attn_implementation` en el config, y 48 tensores están en F32, lo que puede complicar la carga en herramientas que esperan bf16 uniforme.
- Ausencia de descending: 0 descargas y 0 likes al momento del registro, lo que indica que el checkpoint no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/mseo4/qwen35-9b-base-nemoterm-sft-s12000
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Dataset SFT: https://huggingface.co/datasets/mseo3/nemotron-terminal-sft-qwen35-le64k
- Overlay de tokenizer/plantilla: https://huggingface.co/mseo3/qwen35-9b-base-opd-overlay
- Corpus fuente: https://huggingface.co/datasets/nvidia/Nemotron-Terminal-Corpus
- Repositorio verl: https://github.com/volcengine/verl
- Repositorio Liger Kernel: https://github.com/linkedin/Liger-Kernel
