# HungryDino/qwen_2.5_7b-cat_numbers-collapse_p10_twf-run2-gen3

## Resumen

Este repositorio contiene un ajuste fino (fine-tuning) del modelo Qwen2.5-7B-Instruct, publicado por el usuario HungryDino bajo licencia Apache 2.0. El nombre del checkpoint, `qwen_2.5_7b-cat_numbers-collapse_p10_twf-run2-gen3`, sugiere un experimento de investigación centrado en el colapso de categorías numéricas ("cat_numbers-collapse"), probablemente dentro de un estudio sobre razonamiento aritmético o representaciones internas de números. Se trata de un modelo derivado, no de un modelo base nuevo: hereda la arquitectura y los pesos de partida de Qwen2.5-7B-Instruct y añade un entrenamiento adicional mediante las librerías Unsloth y TRL.

El modelo base, Qwen2.5-7B-Instruct, es un transformer decoder-only de 7.600 millones de parámetros desarrollado por Alibaba Qwen, con una ventana de contexto nativa de 32.768 tokens (extensible a 131.072 mediante YaRN) y capacidades destacadas de instrucción, código y matemáticas. Este checkpoint concreto conserva esa arquitectura, pero su model card no documenta el dataset de ajuste, los hiperparámetros ni los objetivos del entrenamiento, por lo que su comportamiento final solo puede caracterizarse de forma aproximada.

La relevancia de esta ficha es limitada para producción: se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados y con documentación mínima. Resulta útil, eso sí, como ejemplo reproducible de un pipeline de fine-tuning ligero con Unsloth sobre un modelo de 7B en una sola GPU, y como posible punto de partida para estudiar fenómenos de colapso de representaciones numéricas en modelos de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2), derivada de Qwen2.5-7B-Instruct |
| Parametros totales | 7.600 millones (heredados del modelo base) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base Qwen2.5-7B-Instruct soporta 32.768 tokens nativos (131.072 con YaRN) |
| Tipos de cuantizacion | no disponible en la model card; el repo contiene pesos en safetensors (tamano del repo: 0,7 GB, lo que sugiere pesos parciales o en precisión reducida) |
| Idiomas soportados | en (declarado en la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2, con atención causal estándar, normalización RMSNorm y embeddings rotatorios (RoPE). Al derivar de Qwen2.5-7B-Instruct, incorpora la arquitectura ya validada de esa familia: 28 capas, dimensión oculta de 3.584, 28 cabezas de atención con 4 cabezas KV (GQA) y una capa de salida con embeddings atados. El contexto nativo del modelo base es de 32.768 tokens, ampliable a 131.072 mediante escalado YaRN.

El ajuste fino se realizó con Unsloth y la librería TRL de Hugging Face, según declara el autor. Unsloth aplica kernels personalizados y parcheado de operaciones (atención, MLP, normalización) para reducir el uso de memoria y acelerar el entrenamiento, lo que permite afinar modelos de 7B en GPUs de consumo con cuantización de 4 bits y LoRA. La model card no especifica el número de tokens de entrenamiento, la composición del dataset, si se aplicó RLHF o DPO, ni la configuración de LoRA (rango, alpha, módulos objetivo). El sufijo `run2-gen3` apunta a una tercera generación de un segundo experimento, lo que indica una cadencia iterativa de pruebas más que un entrenamiento final documentado.

## Capacidades

- Generación de texto e instrucciones: al heredar Qwen2.5-7B-Instruct, conserva la capacidad de seguir instrucciones multi-turno en inglés.
- Razonamiento y matemáticas: el modelo base destaca en aritmética y problemas de varios pasos; el ajuste específico sobre "cat_numbers-collapse" sugiere un entrenamiento orientado a representaciones numéricas, aunque no se documenta el efecto final.
- Generación de código: capacidad heredada del modelo base, con soporte para lenguajes habituales (Python, JavaScript, C++, etc.).
- Tool calling / function calling: soportado por el modelo base Qwen2.5-Instruct; no se verifica en este checkpoint.
- Razonamiento multi-paso y uso como agente: capacidad heredada, no evaluada en este ajuste.
- Multilingüismo: la model card declara únicamente inglés (`en`), aunque el modelo base soporta más de 29 idiomas; el ajuste puede haber degradado el rendimiento en otros idiomas.
- Capacidades especiales: no disponible (no se documenta thinking mode, visión ni audio).

## Casos de uso

- Investigación sobre representaciones numéricas: el checkpoint sirve como artefacto experimental para reproducir o analizar el fenómeno de colapso de categorías numéricas, comparando activaciones y salidas frente al modelo base.
- Fine-tuning ligero en una sola GPU: útil como plantilla de pipeline Unsloth + TRL para afinar Qwen2.5-7B con LoRA en GPUs de 24 GB, replicando la configuración del autor.
- Evaluación de deriva (drift) tras ajuste: permite medir cuánto se degradan las capacidades originales de Qwen2.5-7B-Instruct tras un entrenamiento específico, mediante suites como MMLU o GSM8K.
- Generación de texto en inglés para prototipos: adecuado para pruebas internas de generación condicionada por instrucciones, siempre que se valide la calidad frente al modelo base.
- Aprendizaje de técnicas de experimentación reproducible: el nombre del checkpoint (`run2-gen3`) documenta una iteración concreta, útil para enseñar control de versiones de experimentos en ML.
- Base para ablaciones controladas: al compartir arquitectura con Qwen2.5-7B-Instruct, permite aislar el efecto del dataset de ajuste en comparaciones pareadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 15-16 GB para los 7.600 millones de parámetros, más overhead de activaciones y caché KV.
- VRAM estimada en cuantización de 8 bits: aproximadamente 8-9 GB.
- VRAM estimada en cuantización de 4 bits (GGUF Q4_K_M): aproximadamente 4,5-5,5 GB.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para servicio en producción con contexto largo; RTX 4090 (24 GB) o RTX 3090 (24 GB) para FP16 en una sola GPU.
- GPU de consumo: cabe en RTX 4090, RTX 3090, RTX 4080 (16 GB, justo en FP16) y en GPUs de 8 GB con cuantización de 4 bits.
- Opciones de despliegue: vLLM, TGI (el repo incluye la etiqueta `text-generation-inference`), llama.cpp/Ollama (requiere conversión a GGUF), Transformers con `device_map="auto"`.
- Latencia y throughput: no disponible; no se han publicado mediciones para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| HungryDino/qwen_2.5_7b-cat_numbers-collapse_p10_twf-run2-gen3 | 7,6 B | no disponible (base: 32.768) | Apache 2.0 | Hugging Face, 0 descargas | Ajuste experimental sin benchmarks |
| Qwen2.5-7B-Instruct | 7,6 B | 32.768 (131.072 con YaRN) | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base, con benchmarks publicados por el autor |
| Mistral-7B-Instruct-v0.3 | 7,2 B | 32.768 | Apache 2.0 | Hugging Face | Alternativa europea de tamaño similar |
| Llama-3.1-8B-Instruct | 8,0 B | 131.072 | Llama 3.1 Community License | Hugging Face | Contexto mayor, licencia con restricciones de uso |

## Limitaciones y advertencias

- Documentación mínima: la model card no describe dataset, hiperparámetros, objetivo de entrenamiento ni evaluación; no es posible garantizar el comportamiento en producción.
- Sin benchmarks: no hay resultados publicados de MMLU, HumanEval, GSM8K ni de tareas numéricas, por lo que no se puede comparar objetivamente con el modelo base.
- Riesgo de degradación: un ajuste específico sobre un fenómeno concreto ("cat_numbers-collapse") puede haber erosionado capacidades generales del modelo base, incluyendo instrucción general y multilingüismo.
- Idiomas: la model card declara solo inglés; el uso en castellano u otros idiomas no está validado y puede producir respuestas de baja calidad.
- Riesgo de alucinación: inherente a los modelos de 7B de la familia Qwen2; no se ha medido en este checkpoint.
- Sesgos: no documentados; el modelo base Qwen2.5 presenta sesgos conocidos de género, cultura y geografía que este ajuste no corrige.
- Licencia: Apache 2.0 permite uso comercial, pero al derivar de Qwen2.5-7B-Instruct conviene verificar las condiciones del modelo base y citar correctamente la procedencia.
- Artefacto de investigación: cero descargas y cero likes en el momento de la consulta; no hay evidencia de uso en producción ni mantenimiento activo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HungryDino/qwen_2.5_7b-cat_numbers-collapse_p10_twf-run2-gen3
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Librería TRL de Hugging Face: https://github.com/huggingface/trl
- Repositorio de Qwen2.5: https://github.com/QwenLM/Qwen2.5
