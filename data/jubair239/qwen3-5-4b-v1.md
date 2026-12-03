# jubair239/Qwen3.5-4B-V1

## Resumen

Qwen3.5-4B-V1 es un ajuste fino (fine-tune) del modelo base unsloth/Qwen3.5-4B-Base, publicado por el usuario jubair239 en Hugging Face. Se trata de un modelo multimodal de tipo image-text-to-text (acepta imagen y texto como entrada y genera texto) con 4.539.265.536 parámetros totales, distribuido en formato safetensors de 16 bits (FP16) y bajo licencia Apache 2.0. El modelo base pertenece a la familia Qwen3.5, desarrollada por el equipo Qwen de Alibaba, y esta versión concreta ha sido entrenada con Unsloth y la librería TRL de Hugging Face, lo que según el autor permite un entrenamiento 2x más rápido.

La relevancia de esta ficha es limitada: el autor no documenta el dataset de ajuste fino, el propósito del entrenamiento ni los resultados obtenidos. La model card es prácticamente una plantilla autogenerada por Unsloth, sin información sobre hiperparámetros, composición de datos o evaluación. Con 37 descargas y 0 likes en el momento de la consulta, es un modelo de perfil bajo, probablemente un experimento personal o un ajuste para una tarea concreta no especificada.

Por tanto, esta ficha describe principalmente las capacidades heredadas del modelo base Qwen3.5-4B y advierte de que cualquier dato específico del ajuste fino (rendimiento, sesgos inducidos, dominio de especialización) no está disponible públicamente. El lector debe tratar el modelo como un punto de partida experimental, no como un modelo de producción validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen3.5; detalles internos no disponibles |
| Parametros totales | 4.539.265.536 (~4,54 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene pesos en FP16; no se documentan GGUF, AWQ ni GPTQ) |
| Idiomas soportados | en (inglés), según la model card |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (16-bit FP16) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint unsloth/Qwen3.5-4B-Base, un modelo de la familia Qwen3.5 con capacidad multimodal (pipeline image-text-to-text). No se dispone de información sobre el número de capas, la dimensión oculta, el mecanismo de atención ni si emplea técnicas como atención lineal, decodificación especulativa o mezcla de expertos. El tamaño de 4,54 mil millones de parámetros y el pipeline declarado indican un modelo de escala media con soporte de entrada visual, pero el autor no detalla la arquitectura interna.

El entrenamiento se realizó con Unsloth y TRL, según la model card. No se especifica el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF, DPO o SFT supervisado, ni los hiperparámetros utilizados. Tampoco se documenta si el ajuste fino preserva o modifica las capacidades multimodales del modelo base. La única innovación técnica mencionada es el uso de Unsloth para acelerar el entrenamiento (2x más rápido según el autor), lo cual es una herramienta de eficiencia, no una innovación arquitectónica del modelo.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen3.5-4B.
- Entrada multimodal image-text-to-text: el pipeline declarado sugiere capacidad de procesar imágenes junto con texto, aunque el ajuste fino podría haber alterado esta capacidad y no se documenta.
- Razonamiento y matemáticas: capacidades esperables de la familia Qwen3.5, no verificadas en esta versión.
- Generación de código: no documentada específicamente para este fine-tune.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: la model card solo declara inglés (en), aunque el modelo base podría soportar más idiomas; no confirmado.
- Modo thinking: no documentado para esta versión.

## Casos de uso

- Prototipado experimental de modelos multimodales: el modelo puede usarse como base para probar pipelines image-text-to-text en entornos de investigación, dado su tamaño moderado (4,54B) y licencia permisiva.
- Fine-tuning posterior en dominios específicos: al estar bajo Apache 2.0 y en FP16, sirve como punto de partida para ajustes con Unsloth o TRL en tareas de visión-lenguaje.
- Generación de descripciones de imágenes en inglés: si el ajuste preserva la capacidad multimodal, podría emplearse para captioning o respuesta a preguntas visuales en inglés.
- Experimentación con cuantización: al ser un modelo de 4,54B en FP16, es candidato para probar cuantizaciones GGUF/AWQ en GPUs de consumo, aunque el autor no las proporciona.
- Evaluación comparativa de fine-tunes: útil para investigadores que estudien el efecto de ajustes finos no documentados sobre modelos base conocidos.
- Docencia y aprendizaje: modelo pequeño y con licencia abierta para demostrar flujos de entrenamiento con Unsloth y despliegue con transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 9 GB solo para pesos (4,54B × 2 bytes), más overhead de activaciones y KV cache; en la práctica se recomiendan 12-16 GB.
- VRAM estimada en cuantización de 8 bits: ~5 GB de pesos; en 4 bits: ~2,5-3 GB de pesos (estimaciones teóricas, no verificadas porque el autor no publica cuantizaciones).
- GPU recomendadas: A100, H100 o L40S para inferencia en FP16 con contexto largo; RTX 4090 (24 GB) o RTX 3090 (24 GB) para FP16 con margen; RTX 4080/4070 Ti (16 GB) para FP16 ajustado o cuantización.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en FP16 y en GPUs de 8-12 GB si se cuantiza (previa conversión manual, no incluida en el repo).
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag endpoints_compatible), vLLM y llama.cpp/Ollama tras conversión a GGUF (no proporcionada por el autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jubair239/Qwen3.5-4B-V1 | ~4,54B | no disponible | Sí (image-text-to-text) | Apache 2.0 | Hugging Face, 37 descargas |
| unsloth/Qwen3.5-4B-Base (modelo base) | ~4,5B (no confirmado) | no disponible | Sí (según pipeline del fine-tune) | no disponible | Hugging Face |
| Qwen2.5-VL-3B / 7B (familia previa) | 3B / 7B | hasta 32K (según versión) | Sí | Apache 2.0 (3B) / otras | Hugging Face, ampliamente usado |
| Llama 3.2 11B Vision | 11B | 128K | Sí | Llama 3.2 Community License | Hugging Face, ampliamente usado |

Nota: los datos de los modelos comparativos son de referencia general y pueden no coincidir exactamente con las versiones publicadas; no se dispone de benchmarks del modelo evaluado para una comparación cuantitativa.

## Limitaciones y advertencias

- Ausencia total de documentación sobre el dataset de ajuste fino: se desconoce qué sesgos o comportamientos específicos puede haber introducido el entrenamiento.
- Riesgo de alucinación: inherente a los modelos de lenguaje de esta escala; no evaluado en esta versión.
- Idiomas: la model card solo declara inglés; el rendimiento en castellano u otros idiomas no está verificado y podría degradarse respecto al modelo base.
- Capacidad multimodal incierta: el pipeline declara image-text-to-text, pero el ajuste fino podría haber degradado la alineación visión-lenguaje; no hay evaluación publicada.
- Contexto: no se documenta la longitud de contexto soportada, lo que impide planificar su uso en tareas de contexto largo.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; el usuario asume el riesgo de producción.
- Modelo de perfil bajo (37 descargas, 0 likes): no hay comunidad, issues ni validación externa; no recomendable como dependencia crítica en producción sin evaluación propia.
- No se proporcionan cuantizaciones ni versiones GGUF, lo que obliga a convertir manualmente para despliegue en hardware limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jubair239/Qwen3.5-4B-V1
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-4B-Base
- Repositorio Unsloth: https://github.com/unslothai/unsloth
- Librería TRL de Hugging Face: https://github.com/huggingface/trl
