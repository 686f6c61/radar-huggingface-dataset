# mseo4/qwen35-9b-base-nemoterm-sft-s10000

## Resumen

`qwen35-9b-base-nemoterm-sft-s10000` es un checkpoint intermedio (paso 10.000) de un ajuste fino supervisado (SFT) completo realizado por el usuario mseo4 sobre el modelo base Qwen/Qwen3.5-9B-Base. El entrenamiento se ha llevado a cabo sobre `nvidia/Nemotron-Terminal-Corpus`, un corpus orientado a tareas de terminal y uso de shell, con 365.856 filas multiturno y 6,45 millares de millones de tokens de longitud máxima 65.536. El resultado es un modelo de 9.409.813.744 parámetros (aproximadamente 9,4 mil millones) con licencia Apache 2.0, pensado para interacciones de tipo agente en entornos de línea de comandos.

La relevancia de este checkpoint radica en que expone una instantánea concreta del proceso de entrenamiento (paso 10.000 de 28.580 planificados en 10 épocas), lo que permite a investigadores reproducir o analizar la evolución del ajuste. No obstante, al no incluir la cabeza MTP (multi-token prediction) y no haber publicado benchmarks, conviene tratarlo como un artefacto de investigación más que como un modelo listo para producción.

La arquitectura subyacente es un transformer híbrido de Qwen3.5 con capas Gated DeltaNet (atención lineal) y atención clásica, con una ventana de contexto de 65.536 tokens según el recetario de entrenamiento. El modelo no declara idiomas explícitamente en el Hub, pero hereda las capacidades multilingües del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5 (capas Gated DeltaNet con atención lineal + atención estándar) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens (según recetario de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16, con 48 tensores en F32) |
| Idiomas soportados | no disponible (heredados del modelo base) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen3.5-9B-Base y conserva su arquitectura híbrida: 24 capas Gated DeltaNet con atención lineal, cuyos parámetros `linear_attn.A_log` y `linear_attn.norm.weight` se mantienen en F32 (48 tensores en total), mientras que el resto de pesos se fusionaron desde los fragmentos FSDP en fp32 y se serializaron en bf16. La cabeza MTP (multi-token prediction) no se incluye: `text_config.mtp_num_hidden_layers = 0`. El config no fija `attn_implementation`.

El ajuste se realizó con `verl sft_trainer_ray` sobre 365.856 filas multiturno del corpus Nemotron-Terminal (CC-BY-4.0), que suman 6,45B tokens con longitud máxima de 65.536 tokens; en cada turno del asistente se conservan las etiquetas think. El recetario contempla 10 épocas y 28.580 pasos con batch 128, ratio de aprendizaje 2e-5 con decaimiento coseno (ratio mínimo 0,1), warmup de 100 pasos, weight decay 0,01, recorte de gradiente 1,0 y batch dinámico de 65.536 tokens por GPU con gradient checkpointing. Los pasos 1-5000 se ejecutaron en 4x H200 (FSDP, DP4) con Liger RMSNorm/SwiGLU, FlashAttention-3 y pérdida linear-CE fusionada de verl (triton); desde el paso 5001 se continuó en 4x B200 con FlashAttention-2 y cross-entropy estándar, reanudando optimizador, planificador y orden de datos desde el paso 5000.

## Capacidades

- Generación de texto autoregresiva en contexto largo (hasta 65.536 tokens), orientada a interacciones multiturno.
- Uso de terminal y línea de comandos: interpretación de instrucciones de shell, comandos de sistema y flujos de trabajo de tipo agente.
- Razonamiento multiturno con etiquetas think preservadas en los turnos del asistente.
- Capacidades de razonamiento, código y matemáticas heredadas del modelo base Qwen3.5.
- Soporte multilingüe heredado del modelo base (no declarado explícitamente en la ficha).
- No documentadas en la información disponible: tool calling, function calling, modo visión, audio ni descomposición en pasos con herramientas externas específicas.

## Casos de uso

- Agentes de terminal autónomos: el modelo puede recibir un objetivo y planificar secuencias de comandos de shell con hasta 65.536 tokens de contexto acumulado, lo que permite mantener el historial completo de una sesión de depuración sobre una máquina.
- Automatización de operaciones de sistemas: conversión de instrucciones en lenguaje natural en comandos concretos (`systemctl`, `journalctl`, `find`, `grep`), aprovechando el corpus de entrenamiento orientado a terminal.
- Asistentes de depuración interactiva: mantener el estado de múltiples intentos de solución a lo largo de una sesión larga, con las etiquetas think permitiendo que los pasos intermedios no se pierdan en el contexto.
- Generación de scripts de administración de sistemas: producir scripts bash y comandos de una línea para tareas repetitivas, con capacidad de razonar sobre las salidas de error antes de proponer el siguiente comando.
- Investigación en entrenamiento de modelos: al ser un checkpoint intermedio del paso 10.000, permite estudiar la evolución de la pérdida y el comportamiento a lo largo del SFT comparándolo con el paso base y los checkpoints posteriores.
- Pipelines de evaluación de SFT sobre corpora de terminal: usar el modelo como referencia de un ajuste supervisado completo y comparar su rendimiento con otros puntos de la misma trayectoria de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: alrededor de 19 GB (9,4B parámetros a 2 bytes por parámetro), más overhead de activaciones y KV cache; en cuantización de 8 bits se reduce a ~10-11 GB y en 4 bits a ~6-7 GB, aunque los tipos de cuantización no están documentados por el autor.
- GPU recomendadas: H200 y B200 han sido las empleadas para entrenamiento; para inferencia, una RTX 4090 (24 GB) puede albergar el modelo en bf16 con contexto reducido, y una A100 80GB o H100 permite contexto completo de 65.536 tokens con folgada memoria de activaciones.
- Cabe en GPU de consumo: sí, en RTX 4090 en bf16 con cuantización o con contexto más corto; en 24 GB también en GPUs tipo RTX 3090.
- Opciones de despliegue: no documentadas por el autor; por la arquitectura Qwen3.5 y el formato safetensors, son plausibles vLLM, SGLang y transformers, así como llama.cpp y Ollama si se generan cuantizaciones GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| qwen35-9b-base-nemoterm-sft-s10000 (este) | 9,4B | 65.536 | Apache 2.0 | HF, 0 descargas al momento de la ficha |
| Qwen/Qwen3.5-9B-Base | ~9B | no disponible en la ficha | no disponible | HF (modelo base) |
| Qwen3.5-9B ajustados sobre datos de terminal | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información disponible otros modelos directamente comparables con el mismo corpus de entrenamiento (Nemotron-Terminal) o con las mismas características de checkpoint intermedio.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 10.000 de 28.580 planificados), por lo que su calidad puede no representar el resultado final del entrenamiento.
- La cabeza MTP está desactivada (`mtp_num_hidden_layers = 0`), lo que impide aprovechar decodificación especulativa nativa del modelo base.
- No se han publicado benchmarks, evaluaciones de seguridad ni análisis de sesgos.
- Riesgo de alucinación en comandos de shell: el modelo puede generar comandos plausibles pero incorrectos o peligrosos; debe aislarse en entornos de ejecución controlados.
- La ausencia de idiomas declarados impide garantizar el rendimiento en idiomas distintos del inglés en tareas específicas de terminal.
- No hay documentación sobre tool calling ni function calling; no debe asumirse su soporte en producción.
- El autor no detalla cuantizaciones publicadas; la conversión a GGUF o AWQ corre a cargo del usuario. La licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia del corpus de entrenamiento (CC-BY-4.0) para atribución.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, sin señal de validación comunitaria.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/mseo4/qwen35-9b-base-nemoterm-sft-s10000)
- [Modelo base Qwen/Qwen3.5-9B-Base](https://huggingface.co/Qwen/Qwen3.5-9B-Base)
- [Corpus Nemotron-Terminal](https://huggingface.co/datasets/nvidia/Nemotron-Terminal-Corpus)
- [Overlay de tokenizer/template](https://huggingface.co/mseo3/qwen35-9b-base-opd-overlay)
- [Dataset SFT nemotron-terminal-sft-qwen35-le64k](https://huggingface.co/datasets/mseo3/nemotron-terminal-sft-qwen35-le64k)
