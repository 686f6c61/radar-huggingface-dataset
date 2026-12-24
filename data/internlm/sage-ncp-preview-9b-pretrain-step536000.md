# internlm/Sage-NCP-Preview-9B-Pretrain-step536000

## Resumen

Sage-NCP-Preview-9B-Pretrain-step536000 es un checkpoint de preentrenamiento de un modelo de lenguaje denso de 8,9 mil millones de paramémetros desarrollado por InternLM (Shanghai AI Laboratory). Se corresponde con el paso 536.000 del preentrenamiento, tras aproximadamente 17,985 billones de tokens procesados, y forma parte de una colección de diez checkpoints que documentan la evolución del entrenamiento.

Su principal innovación es la Next Concept Prediction (NCP): una arquitectura que combina predicción del siguiente token con predicción del siguiente "concepto", entendido como un bloque de cuatro tokens. El modelo está diseñado para ser la base de etapas posteriores de mid-training e instrucción, y su checkpoint de referencia para esas etapas es PretrainMerge, que promedia los pesos de los pasos 584.000 a 596.047.

La ventana de contexto es de 8.192 tokens, un valor modesto para los estándares de 2026, que lo sitúa en escenarios de investigación y evaluación del método NCP más que en despliegues de producción con contexto largo. Se distribuye bajo licencia Apache 2.0 con pesos en formato safetensors y requiere `transformers` con código personalizado (`trust_remote_code`).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida lineal-atención con NCP: encoder de tokens (8 capas), predictor de conceptos (16 capas) y decoder de tokens (8 capas); bloques de 3 capas Gated DeltaNet + 1 capa MLA |
| Parámetros totales | 8,90B (8.896.598.298 según metadatos del Hub) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantización | No disponible en la información proporcionada (los pesos publicados están en BF16) |
| Idiomas soportados | inglés y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |
| Dimensión oculta / feed-forward | 4.096 / 12.288 |
| Gated DeltaNet | 16 cabezas de query/key, 32 cabezas de value, 128 dimensiones por cabeza |
| MLA | 24 cabezas, rango de query 1.536, rango de key/value 512 |
| Filas de embedding de tokens | 248.320 |
| Codificación posicional | RoPE, base 10.000.000 |
| Clase de arquitectura | `SageNCPForCausalLM` |
| Librería | transformers (requiere código personalizado) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

Sage-NCP introduce la Next Concept Prediction como objetivo auxiliar del next-token prediction. Cada concepto corresponde a un bloque de cuatro tokens: el encoder (8 capas) promedia los estados ocultos de los tokens 1-4 para formar la representación del primer concepto, el predictor de conceptos (16 capas) estima la representación de los tokens 5-8 y el decoder (8 capas) emplea esa predicción para generar esos cuatro tokens uno a uno. Los bloques de cuatro capas combinan tres capas Gated DeltaNet (atención lineal) seguidas de una capa Multi-head Latent Attention (MLA); conexiones residuales aprendidas mezclan estados entre capas y transportan información del encoder y del predictor al decoder.

El predictor de conceptos usa vector quantization: 32 codebooks, cada uno con 128 vectores de 128 dimensiones. Una cabeza independiente puntúa los vectores de cada codebook y calcula una suma ponderada con las puntuaciones brutas; la concatenación de las 32 sumas produce un vector de concepto de 4.096 dimensiones. La función de pérdida suma entropía cruzada para next-token, error cuadrático medio para next-concept y pérdida de vector quantization.

El preentrenamiento usó texto en inglés y chino, código fuente, documentos científicos y patentes, con lotes de 4.096 secuencias de 8.192 tokens (33.554.432 tokens por actualización). Optimizador Muon para las matrices de atención y feed-forward, y Adam para los embeddings y la cabeza de salida. Este checkpoint (paso 536.000) acumula 17,985 billones de tokens; los pesos de salida del run son promediados en PretrainMerge (pasos 584.000, 588.000, 592.000 y 596.047), sobre el que se construyen los modelos Base, Instruct, Agent y Blender.

## Capacidades

- Generación de texto y modelado de lenguaje autoregresivo (modelo de tipo pretraining, no ajustado para instrucciones).
- Razonamiento y conocimiento general evaluado en inglés y chino (C-Eval, NQ-Open).
- Generación de código: el corpus de preentrenamiento incluye código fuente.
- Documentos científicos y patentes: el dominio de entrenamiento incluye este tipo de contenido.
- Capacidad multilingue limitada a inglés y chino.
- Soporte de tool calling, function calling, razonamiento multi-paso o agentes: no disponible; el modelo es un checkpoint de preentrenamiento base, no instruido ni diseñado para esos usos.
- Modo "thinking", visión/audio: no disponible.
- La familia incluye variantes Base, Instruct, Agent y Blender, pero este checkpoint concreto es solo la etapa de preentrenamiento.

## Casos de uso

- Investigación sobre objetivos de entrenamiento con predicción de conceptos: este checkpoint permite reproducir y aislar el efecto de NCP en el paso 536.000 con 17,985 billones de tokens vistos, comparándolo con los otros nueve checkpoints de la colección.
- Evaluación de modelos en inglés y chino: C-Eval (1.346 preguntas de validación, 52 materias) y NQ-Open (3.610 preguntas sin contexto recuperado) son los benchmarks publicados y se pueden repetir con la configuración indicada por el autor.
- Trazado de la curva de aprendizaje: la serie de diez checkpoints a intervalos de aproximadamente 2 billones de tokens permite analizar cómo evolucionan C-Eval y NQ-Open durante el preentrenamiento.
- Continuación de preentrenamiento o mid-training experimental: la arquitectura y los códigos de cuantización vectorial están disponibles y las etapas posteriores del autor (PretrainMerge, Base) parten de este run.
- Estudio de eficiencia de arquitecturas híbridas Gated DeltaNet + MLA: la configuración concreta (16 capas DeltaNet frente a 4 caps MLA, rango de query 1.536) sirve de referencia reproducible para comparar con transformers puros.
- Experimentación sobre tokenización y embeddings: el vocabulario de 248.320 filas es poco habitual y permite estudiar el impacto de un vocabulario grande junto con un objetivo de predicción por bloques de cuatro tokens.
- Generación de texto sin ajuste (few-shot): con 8.192 tokens de contexto y prompts de texto plano en inglés o chino, admite pruebas cualitativas, aunque no se recomienda su uso directo en producción sin post-entrenamiento.

## Benchmarks y rendimiento

Resultados publicados por el autor para este checkpoint y la serie completa de preentrenamiento. BF16, cinco ejemplos por prompt, escala 0-100.

| Paso | Tokens (billones) | C-Eval (accuracy) | NQ-Open (F1) |
|---:|---:|---:|---:|
| 60.000 | 2,013 | 53,05 | 13,28 |
| 119.000 | 3,993 | 67,01 | 17,49 |
| 179.000 | 6,006 | 69,61 | 18,48 |
| 238.000 | 7,986 | 70,28 | 18,10 |
| 298.000 | 9,999 | 69,99 | 18,58 |
| 358.000 | 12,012 | 72,21 | 19,81 |
| 417.000 | 13,992 | 70,95 | 20,50 |
| 477.000 | 16,005 | 71,10 | 20,40 |
| **536.000 (este)** | **17,985** | **73,40** | **20,98** |
| 596.047 | 20,000 | 71,92 | 21,62 |

Metodología: C-Eval cubre las 1.346 preguntas de validación en 52 materias, eligiendo la letra de opción más probable, con desempate por orden de opción; NQ-Open cubre 3.610 preguntas sin pasajes recuperados, con decodificación greedy, límite de 256 tokens generados y F1 normalizado sobre la primera línea no vacía, tomando el mejor valor entre respuestas de referencia. No se publican resultados de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el repo pesa 17,8 GB, lo que exige al menos ~20-24 GB para pesos más activaciones y caché; en cuantización de 4 bits se podría reducir a la mitad, pero las cuantizaciones no están publicadas y el código personalizado (Gated DeltaNet, NCP) debe soportarlas.
- GPU recomendadas: GPUs de datacenter con soporte BF16 (A100 40/80 GB, H100, L40S) para inferencia sin restricciones; en consumer, una RTX 4090 (24 GB) queda muy justa en BF16 y necesita cuantización.
- Cabe en consumer GPU si se cuantiza a 8 o 4 bits; en precision completa no.
- Opciones de despliegue: el autor documenta LMDeploy y la vía nativa de `transformers` (>= 5.18.0) con `torch==2.9.1`, `accelerate==1.12.0`, `flash-linear-attention==0.5.1` y `fla-core==0.5.1`. El código personalizado (`SageNCPForCausalLM`) hace que vLLM, llama.cpp, Ollama o TGI no estén soportados de forma inmediata salvo que se implemente la arquitectura.
- Latencia y throughput: no disponible. La implementación de Transformers recomputa el prefijo completo en cada paso de decodificación y exige entradas sin padding, por lo que la decodificación es lenta; LMDeploy es la vía recomendada por el autor.
- Requisito de software: Python 3.12 y GPU CUDA con soporte BF16.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Benchmarks publicados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sage-NCP-Preview-9B-Pretrain-step536000 | 8,90B (denso) | 8.192 | C-Eval 73,40; NQ-Open 20,98 | Apache 2.0 | Hugging Face, transformadores con código personalizado |
| Sage-NCP-Preview-9B-Base | 8,90B (denso) | No disponible en la información proporcionada (misma familia) | No disponible en este checkpoint | Apache 2.0 | Hugging Face (etapa posterior) |
| Sage-NCP-Preview-9B-PretrainMerge | 8,90B (denso) | No disponible en la información proporcionada | No disponible en este checkpoint | Apache 2.0 | Hugging Face (media de pasos 584.000-596.047) |
| Sage-NCP-Preview-9B-Pretrain-step596047 | 8,90B (denso) | 8.192 | C-Eval 71,92; NQ-Open 21,62 | Apache 2.0 | Hugging Face (mismo run) |

No se dispone de comparaciones con modelos de terceros de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de preentrenamiento: no ha recibido afinado de instrucciones, RLHF ni DPO, por lo que no sigue instrucciones de forma fiable y no debe usarse tal cual en producción conversacional.
- Ventana de contexto de 8.192 tokens: insuficiente para tareas de contexto largo y muy por debajo de lo habitual en modelos de 2026; el prompt y la finalización comparten la ventana (con `max_new_tokens=24`, el prompt no debe superar 8.168 tokens).
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado ni respaldado por el corpus declarado.
- Riesgo de alucinación estándar en modelos de lenguaje pretreinados; sin datos de calibración ni de mitigaciones adicionales.
- Sesgos: no se publica información sobre composición detallada del dataset, filtrado ni evaluaciones de sesgo.
- Licencia Apache 2.0: permite uso comercial y modificaciones con atribución; debe conservarse el aviso de licencia y el estado de cambios.
- Requiere `trust_remote_code` y versiones concretas de `transformers` y `flash-linear-attention`, lo que añade riesgo de incompatibilidad en pipelines existentes.
- La implementación de Transformers no está optimizada (recomputa el prefijo en cada paso, sin padding); el rendimiento real dependerá de LMDeploy o de una implementación alternativa de la arquitectura.
- Los números de C-Eval y NQ-Open provienen únicamente del autor y cubren solo dos tareas; no hay evaluaciones independientes.
- El checkpoint está marcado como "Preview" y su etapa de preentrenamiento intermedia no es la versión recomendada para nuevos desarrollos (el autor indica PretrainMerge como punto de partida del mid-training).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step536000
- Variante Base: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Base
- Variante Instruct: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Instruct
- Variante Agent: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Agent
- Variante Blender: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Blender
- Colección con todos los checkpoints: https://huggingface.co/collections/internlm/sage-ncp-preview-9b-6b2b82c737ef6b5d09c34811
- PretrainMerge: https://huggingface.co/internlm/Sage-NCP-Preview-9B-PretrainMerge
- Checkpoint paso 60.000: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step060000
- Checkpoint paso 119.000: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step119000
- Checkpoint paso 179.000: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step179000
- Checkpoint paso 238.000: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step238000
- Checkpoint paso 298.000: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step298000
- Checkpoint paso 358.000: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step358000
- Checkpoint paso 417.000: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step417000
- Checkpoint paso 477.000: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step477000
- Checkpoint paso 596.047: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step596047
- Requisitos de instalación: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step536000/blob/main/requirements.txt
- Paper de referencia (arXiv:2609.10715): https://arxiv.org/abs/2609.10715
