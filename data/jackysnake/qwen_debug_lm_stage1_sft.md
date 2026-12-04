# jackysnake/qwen_debug_lm_stage1_sft

## Resumen

`jackysnake/qwen_debug_lm_stage1_sft` es un ajuste fino (fine-tuning) completo del modelo Qwen3-8B de Alibaba, publicado por el usuario jackysnake. Se trata de un modelo de generación de texto de 8.190.735.360 parámetros (aproximadamente 8,19 mil millones) entrenado mediante la librería LLaMA-Factory sobre una combinación de seis conjuntos de datos: tofu_train, tofu_train_lineage, chatdoctor_train, chatdoctor_train_lineage, bever_train y bever_train_lineage. El nombre del modelo (`debug_lm_stage1_sft`) y la etiqueta interna `debug_train_tag_debug` sugieren que se trata de un experimento de depuración o de una fase inicial de entrenamiento supervisado (SFT), no de un lanzamiento de producción.

El modelo hereda la arquitectura y las capacidades del Qwen3-8B original, un transformer denso con soporte de razonamiento y tool calling, aunque la model card no documenta ninguna modificación arquitectónica. La relevancia de esta ficha es limitada: se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados y con una licencia "other" que no especifica condiciones de uso comercial. Resulta útil únicamente como referencia para quienes quieran reproducir el pipeline de entrenamiento o inspeccionar el efecto del ajuste sobre los datasets citados.

La información disponible es escasa: la model card está generada automáticamente por el Trainer de Hugging Face y contiene secciones vacías ("More information needed"). Por tanto, muchos datos técnicos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-8B); detalles no disponibles |
| Parametros totales | 8.190.735.360 (8,19 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen3-8B soporta contexto largo, pero no se confirma para este ajuste) |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors en el repo) |
| Idiomas soportados | No disponible |
| Licencia | other (sin condiciones detalladas) |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-8B |
| Tamano del repo | 16,4 GB |
| Libreria | transformers 4.52.4 |
| Framework de entrenamiento | LLaMA-Factory (full fine-tuning) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer denso de la familia Qwen3. No se documenta ninguna modificación estructural respecto al modelo base: se trata de un ajuste fino completo (full fine-tuning, no LoRA ni QLoRA, segun la etiqueta `full`), lo que implica que se actualizaron todos los pesos del modelo. El entrenamiento se realizó con LLaMA-Factory sobre seis datasets: tofu_train y tofu_train_lineage (probablemente relacionados con el benchmark TOFU de desaprendizaje), chatdoctor_train y chatdoctor_train_lineage (dominio médico conversacional) y bever_train y bever_train_lineage (posiblemente el dataset Bever). La inclusión de variantes "lineage" sugiere experimentos de linaje o ascendencia de datos, típicos en estudios de atribución o desaprendizaje.

Los hiperparámetros documentados son: learning rate 1e-5, batch size total 64 (8 por dispositivo × 4 dispositivos × 2 pasos de acumulación), 3 épocas, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-8, scheduler coseno con warmup ratio 0,1 y semilla 42. El entrenamiento se ejecutó en 4 GPUs (distributed_type: multi-GPU) con PyTorch 2.8.0+cu128. No se especifica el número de tokens de entrenamiento ni si hubo RLHF o DPO; la model card no aporta esa información. Tampoco se documentan innovaciones técnicas adicionales.

## Capacidades

- Generación de texto conversacional: el modelo conserva la capacidad del Qwen3-8B base para mantener diálogos multi-turno, aunque el ajuste sobre datasets médicos y de desaprendizaje puede haber alterado su comportamiento general.
- Razonamiento y matemáticas: heredadas del modelo base, sin evaluación específica publicada para este ajuste.
- Generación de código: capacidad heredada de Qwen3-8B, no verificada tras el fine-tuning.
- Tool calling / function calling: no confirmado en la información disponible; el modelo base lo soporta, pero no hay evidencia de que el ajuste lo preserve.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: no disponibles; no se especifican idiomas.
- Modo thinking (etiquetas think): el modelo base Qwen3 lo soporta, pero no se confirma para este ajuste.
- Capacidades especiales (visión, audio): no disponibles.

## Casos de uso

- Investigación en desaprendizaje (machine unlearning): el uso de datasets TOFU y variantes "lineage" sugiere que el modelo está pensado para estudiar cómo el fine-tuning afecta a la memorización y al olvido selectivo de datos. Se usaría como artefacto de análisis, no como modelo de producción.
- Experimentos de linaje de datos: las variantes `_lineage` permiten comparar el efecto de entrenar con datos originales frente a datos derivados, útil para estudiar atribución de datos en modelos de lenguaje.
- Ajuste fino en dominio médico conversacional: el uso de chatdoctor_train indica un intento de especializar el modelo en diálogos clínicos; podría emplearse como base para prototipos de asistentes médicos, siempre con supervisión humana y validación clínica.
- Reproducción de pipelines de entrenamiento: sirve como ejemplo práctico de configuración de LLaMA-Factory con full fine-tuning multi-GPU (4 dispositivos, batch 64, 3 épocas), útil para desarrolladores que quieran replicar el flujo.
- Evaluación de la degradación por fine-tuning: al ser un ajuste sobre datasets específicos, permite medir cuánto se pierde de las capacidades generales del Qwen3-8B original en tareas como MMLU o HumanEval.
- Base para experimentos de alineación: dado que no se documenta RLHF/DPO, puede usarse como punto de partida (stage 1 SFT) para pipelines posteriores de alineación, tal como sugiere el nombre `stage1_sft`.

## Benchmarks y rendimiento

La model card declara un `model-index` con nombre `debug_train_tag_debug` pero sin resultados (`results: []`). No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 16,4 GB solo para los pesos (8,19 B × 2 bytes), más overhead de activaciones y KV cache; se recomiendan al menos 20-24 GB de VRAM.
- VRAM estimada en cuantización de 8 bits: ~8-9 GB; en 4 bits: ~4,5-5 GB (estimaciones teóricas, no verificadas para este modelo).
- GPU recomendadas: A100 40GB/80GB, H100, L40S para FP16 sin problemas; RTX 4090 (24 GB) puede alojar el modelo en FP16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en FP16 con contexto limitado, o en GPUs de 12-16 GB mediante cuantización (aunque el repo no publica versiones GGUF ni cuantizadas).
- Opciones de despliegue: transformers (librería nativa), text-generation-inference (etiqueta `text-generation-inference` presente), vLLM (compatible con arquitectura Qwen3, no verificado), llama.cpp/Ollama requeriría conversión a GGUF no publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| jackysnake/qwen_debug_lm_stage1_sft | 8,19 B | No disponible | other | Hugging Face, 0 descargas | Ajuste de depuración sobre Qwen3-8B |
| Qwen/Qwen3-8B (base) | 8,19 B | Contexto largo (documentado por Alibaba) | Apache 2.0 (según el modelo base) | Hugging Face, ampliamente usado | Modelo original con benchmarks publicados |
| Qwen/Qwen3-4B | ~4 B | Contexto largo | Apache 2.0 | Hugging Face | Alternativa más ligera de la misma familia |
| Llama 3.1 8B | 8,03 B | 128 K | Llama 3.1 Community License | Hugging Face, Meta | Alternativa densa de tamaño similar |

La comparación con Qwen3-8B es la más directa: este ajuste hereda su arquitectura y tamaño, pero carece de benchmarks, licencia clara y documentación. Frente a Llama 3.1 8B, el tamaño es casi idéntico, pero la licencia "other" de este modelo es menos transparente que la de Meta.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse sobre datasets médicos y de desaprendizaje, puede heredar sesgos de esos corpus, pero no hay análisis publicado.
- Riesgo de alucinación: no evaluado; el fine-tuning sobre dominios específicos puede aumentar la confianza en respuestas incorrectas, especialmente en el dominio médico.
- Limitaciones de contexto o idioma: no se especifican idiomas ni longitud de contexto para este ajuste; no se debe asumir el contexto del modelo base sin verificación.
- Restricciones de licencia: la licencia es "other" sin condiciones detalladas, lo que impide determinar si el uso comercial está permitido. Antes de cualquier uso en producción, es necesario contactar con el autor o consultar la licencia del modelo base Qwen3-8B.
- Caveat para producción: el modelo tiene cero descargas y cero likes, la model card está generada automáticamente con secciones vacías y el nombre (`debug`) indica que es un experimento. No se recomienda su uso en producción sin una evaluación exhaustiva.
- Falta de benchmarks: no hay resultados de MMLU, HumanEval, GSM8K ni de evaluaciones de seguridad, lo que impide comparar su rendimiento con el modelo base.
- Procedencia de los datos: los datasets tofu, chatdoctor y bever no están descritos en la model card; se desconoce su composición, licencia y posibles problemas de privacidad (especialmente en el corpus médico).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jackysnake/qwen_debug_lm_stage1_sft
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio de LLaMA-Factory: https://github.com/hiyouga/LLaMA-Factory
- Librería Transformers: https://github.com/huggingface/transformers
- Text Generation Inference: https://github.com/huggingface/text-generation-inference
