# micdun/qwq-code-qwen2.5-7b-opd-qwen3.5-27b-lr1e-5-stage07

## Resumen

El modelo `qwq-code-qwen2.5-7b-opd-qwen3.5-27b-lr1e-5-stage07` es un checkpoint intermedio publicado por el usuario micdun en Hugging Face. Se trata del septimo de diez estadios de un proceso de destilacion on-policy cross-tokenizer (OPD) en el que un modelo estudiante de 7.615.616.512 parametros, derivado de Qwen2.5-7B-Instruct y afinado previamente sobre codigo y razonamiento (qwq-code-qwen2.5-7b), aprende a imitar las distribuciones de siguiente token de un profesor congelado de 27B (Qwen3.5-27B).

El interes del checkpoint es metodologico: documenta una tecnica de destilacion que alinea tokenizadores distintos mediante correspondencia a nivel de bytes y entrena al estudiante para igualar la distribucion top-16 del profesor sobre texto generado por el propio estudiante, sin recompensas de tarea ni verificadores. No es un modelo final ni un artefacto pensado para produccion: es el estado intermedio de un experimento de investigacion, publicado junto a las curvas de perdida y los diagnosticos de solapamiento de masa del profesor.

Por su tamano (7.6B) y su base Qwen2.5, es un candidato razonable para experimentar con tecnicas de destilacion, pero no dispone de resultados de benchmarks publicados, ni de licencia declarada, ni de idiomas documentados. Su utilidad practica hoy queda limitada a la investigacion y a la reproduccion del pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, base Qwen2.5-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada de Qwen2.5, no confirmada) |
| Tipos de cuantizacion | bf16 en el repo; no se documentan otras cuantizaciones (GGUF, AWQ, GPTQ) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers 5.5.3, bf16) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-7B-Instruct, un transformer decoder-only con atencion por cabezas agrupadas (GQA) y RoPE. El modelo base `micdun/qwq-code-qwen2.5-7b` es un afinamiento de ese instruct orientado a codigo y razonamiento. El checkpoint actual es el resultado del septimo estadio de un proceso de destilacion on-policy: en cada estadio el estudiante genera una respuesta por prompt, el profesor Qwen3.5-27B (congelado) puntua la distribucion de siguiente token en cada posicion del texto generado, y ambas tokenizaciones se alinean por bytes para poder comparar distribuciones sobre vocabularios distintos.

La perdida empleada es una divergencia de Jensen-Shannon generalizada (beta 0.5) calculada sobre la union de los top-16 del profesor y del estudiante. El optimizador es AdamW con learning rate constante de 1e-05, sin warmup, actualizacion en fp32 escrita a los pesos bf16 con redondeo estocastico (`adamw_sr`), batch efectivo de 8 secuencias, recorte de gradiente 1.0 y una epoca por estadio, con reinicializacion del estado del optimizador al inicio de cada uno. El muestreo de rollouts usa temperatura 0.3, top-p 0.95, penalizacion de repeticion 1.15, penalizacion de presencia 1.0 y semilla 0. La decodificacion es en dos pasos: razonamiento hasta 4096 tokens detenido en la etiqueta think y, si se alcanza el tope, se inserta el cierre; despues la respuesta hasta 2048 tokens. Los 8 tokens alrededor del primer cierre de la etiqueta think se excluyen de la perdida.

Este estadio concreto consumio 996 de 1000 muestras (prompts de `nvidia/Nemotron-RL-coding-competitive_coding`, filas 0-6999 en total hasta ahora) en 125 pasos de optimizador. La perdida media paso de 0.0316 (primer 10% de pasos) a 0.0311 (ultimo 10%), una mejora marginal que sugiere convergencia o saturacion en esta fase. No hay recompensa de tarea ni verificador: el unico objetivo es la coincidencia distribucional con el profesor.

## Capacidades

- Generacion de texto conversacional y de razonamiento, heredada de Qwen2.5-7B-Instruct y reforzada por el afinamiento en codigo del modelo base.
- Razonamiento en modo "thinking" con etiquetas think, segun la convencion de decodificacion descrita en la model card (apertura con `\n` tras el prompt de generacion del chat template).
- Generacion de codigo, dado el origen del dataset de prompts (competicion de programacion competitiva).
- Capacidad de imitar el estilo y la distribucion de un profesor mayor (27B) gracias al entrenamiento OPD, aunque no se han medido mejoras de exactitud.
- Soporte de tool calling / function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas (idiomas no disponibles).
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Investigacion en destilacion cross-tokenizer: el checkpoint permite reproducir y analizar el pipeline OPD (alineamiento por bytes, divergencia JS generalizada sobre top-16, decodificacion en dos pasos) y comparar estadios intermedios frente al modelo final.
- Estudio de la evolucion del entrenamiento: los ficheros `opd/train_curve.jsonl`, `opd/train_summary.json` y `opd/run_config.json` permiten trazar perdida, norma de gradiente y diagnosticos de masa del profesor paso a paso, util para analisis de estabilidad.
- Generacion de codigo en entornos de experimentacion: al derivar de un modelo afinado en codigo y entrenarse con prompts de programacion competitiva, puede usarse como generador de borradores en cuadernos de investigacion, sin garantias de calidad en produccion.
- Razonamiento con etiquetas think en prototipos: su convencion de decodificacion en dos fases (razonamiento acotado a 4096 tokens y respuesta acotada a 2048) encaja en flujos que separan traza de respuesta final.
- Base para posteriores estadios de destilacion: al ser el estadio 7 de 10, sirve como punto de partida documentado para continuar el entrenamiento o comparar con los estadios 8, 9 y 10.
- Evaluacion comparativa de estudiantes de 7B destilados de profesores de 27B: util para estudiar cuanto de la capacidad del profesor se transfiere a un estudiante con tokenizador distinto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se reportan numeros de exactitud de tarea para estos checkpoints. Los unicos datos de rendimiento son de entrenamiento: perdida media 0.0316 -> 0.0311 entre el primer y el ultimo 10% de los 125 pasos del estadio 7, con 996 muestras procesadas.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 15-16 GB solo para pesos (7.615.616.512 parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica, 18-24 GB para contextos moderados.
- Cuantizacion a 8 bits: aproximadamente 8 GB de pesos; a 4 bits, aproximadamente 4-5 GB. No se distribuyen pesos cuantizados en el repo, habria que generarlos.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para bf16 sin cuantizar; RTX 4090 (24 GB) para bf16 con contextos cortos o para 8 bits.
- Cabe en GPU de consumo: si, en RTX 4090 con bf16 y contexto moderado, y en GPUs de 16 GB (RTX 4080, 4060 Ti 16 GB) solo con cuantizacion.
- Opciones de despliegue: transformers (version documentada 5.5.3, compatible con 4.x segun la model card), text-generation-inference (tag `text-generation-inference`), vLLM y llama.cpp/Ollama previa conversion a GGUF (no se proporcionan pesos GGUF).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwq-code-qwen2.5-7b-opd-qwen3.5-27b-lr1e-5-stage07 | 7.615.616.512 | no disponible | no publicados | no disponible | Hugging Face, 0 descargas |
| Qwen2.5-7B-Instruct | 7.6B | 32.768 tokens (segun documentacion de Qwen) | publicados por Qwen | Apache 2.0 (segun Qwen) | Hugging Face, ampliamente usado |
| Qwen3.5-27B (profesor) | 27B | no disponible | no disponibles en esta ficha | no disponible | Hugging Face |
| micdun/qwq-code-qwen2.5-7b (base) | 7.6B | no disponible | no disponibles en esta ficha | no disponible | Hugging Face |

La comparacion con Qwen2.5-7B-Instruct se ofrece como referencia de la familia, pero los datos de contexto y licencia de ese modelo no provienen de la informacion proporcionada para este checkpoint y deberian verificarse en su propia model card.

## Limitaciones y advertencias

- Checkpoint intermedio (estadio 7 de 10): no es un modelo final y puede presentar un comportamiento inestable o incompleto respecto al resultado del pipeline completo.
- Sin benchmarks: no hay evidencia publicada de calidad en tareas concretas; no debe asumirse que supera a su modelo base.
- Perdida practicamente plana en este estadio (0.0316 -> 0.0311): posible saturacion o falta de senal util en esta fase; conviene revisar los diagnosticos de masa del profesor en `opd/train_curve.jsonl`.
- Licencia no disponible: no se puede confirmar el uso comercial; hay que contactar con el autor o consultar el modelo base antes de cualquier despliegue productivo.
- Idiomas no documentados: no se garantiza un comportamiento multilingue adecuado.
- Riesgo de alucinacion: inherente a los modelos generativos de esta familia; sin verificador ni recompensa de tarea en el entrenamiento, no hay mecanismo que penalice respuestas incorrectas.
- Sesgos: no documentados; al derivar de Qwen2.5 y entrenarse con un dataset de programacion competitiva, puede heredar sesgos de esos corpus.
- Convencion de prompt estricta: el estudiante espera la apertura de razonamiento con la etiqueta think tras el prompt de generacion del chat template; usarlo con otra plantilla puede degradar la calidad.
- Vocabulario distinto al del profesor: aunque el alineamiento por bytes permite la destilacion, la transferencia no es perfecta y puede introducir artefactos en la tokenizacion del estudiante.
- Cero descargas y cero likes en el momento de la consulta: sin validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/micdun/qwq-code-qwen2.5-7b-opd-qwen3.5-27b-lr1e-5-stage07
- Modelo base (estudiante de partida): https://huggingface.co/micdun/qwq-code-qwen2.5-7b
- Profesor: https://huggingface.co/Qwen/Qwen3.5-27B
- Dataset de prompts: https://huggingface.co/datasets/nvidia/Nemotron-RL-coding-competitive_coding
