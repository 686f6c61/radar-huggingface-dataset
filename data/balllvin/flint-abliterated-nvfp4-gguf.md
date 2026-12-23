# balllvin/Flint-abliterated-NVFP4-GGUF

## Resumen

Flint-abliterated-NVFP4-GGUF es una cuantización en formato GGUF del modelo Flint-abliterated-NVFP4, publicado por el usuario balllvin en Hugging Face. Se trata de una variante "abliterated" (con las capas de rechazo atenuadas o eliminadas mediante edición de pesos) de un modelo de arquitectura MoE (mixture of experts) de aproximadamente 39.785 millones de parámetros totales, según los metadatos del Hub. El modelo está orientado a generación de texto conversacional y se distribuye bajo licencia Apache 2.0.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: una arquitectura MoE de tamaño medio-grande, una cuantización NVFP4 (formato de 4 bits optimizado para GPUs NVIDIA Blackwell) y una modificación "abliterated" que altera el comportamiento de rechazo del modelo base. El repositorio ocupa 22,9 GB, lo que permite inferencia en GPUs de consumo de gama alta con cuantización de 4 bits.

El acceso al repositorio está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. El modelo está etiquetado únicamente para inglés y no se dispone de información detallada sobre el modelo base original ni sobre sus datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), según etiquetas del Hub |
| Parametros totales | 39.785.323.896 (~39,8 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits), GGUF |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La información disponible indica que el modelo emplea una arquitectura MoE (mixture of experts), con 39.785.323.896 parámetros totales según los metadatos del Hub. No se dispone de datos sobre el número de parámetros activos por token, el número de expertos, la dimensión de las capas ni la longitud de contexto nativa.

El modelo deriva de `balllvin/Flint-abliterated-NVFP4`, que a su vez es una variante "abliterated" de un modelo denominado Flint. La técnica de abliteration consiste en identificar y modificar las direcciones de activación asociadas al rechazo en los pesos del modelo, con el objetivo de reducir las negativas del modelo a peticiones que el modelo original rechazaría. No se dispone de información sobre el proceso de entrenamiento original (número de tokens, composición del dataset, uso de RLHF o DPO) ni sobre si la cuantización NVFP4 se realizó mediante calibración específica.

La cuantización NVFP4 es un formato de punto flotante de 4 bits diseñado para aprovechar las unidades de tensor de las GPUs NVIDIA Blackwell (serie RTX 50 y B200), con bloques de escala compartidos que reducen el error de cuantización respecto a formatos enteros de 4 bits. El formato GGUF permite su despliegue con llama.cpp y herramientas compatibles.

## Capacidades

- Generación de texto conversacional en inglés, según el pipeline declarado (`text-generation`, etiqueta `conversational`).
- Razonamiento y generación de código: no disponible (no se especifica en la información proporcionada).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según la etiqueta `en`.
- Modo de razonamiento con etiquetas think: no disponible.
- Visión, audio u otras modalidades: no disponible.
- Comportamiento "abliterated": el modelo está modificado para reducir los rechazos, lo que afecta a su comportamiento en conversaciones sensibles.

## Casos de uso

- Generación de texto en inglés en aplicaciones de chat: el modelo puede gestionar conversaciones multi-turno en inglés, aunque se desconoce la longitud de contexto efectiva.
- Experimentación con cuantización NVFP4: permite evaluar el rendimiento de modelos MoE de ~40B en formato de 4 bits sobre GPUs Blackwell, comparando calidad frente a cuantizaciones GGUF tradicionales (Q4_K_M, Q5_K_M).
- Investigación sobre abliteration: sirve como caso de estudio para analizar cómo la edición de pesos afecta a la calidad del modelo y a su tasa de rechazos en dominios sensibles.
- Despliegue local en estaciones de trabajo con GPU de gama alta: el tamaño de 22,9 GB permite cargar el modelo en GPUs con 24 GB de VRAM o más, dependiendo de la cuantización y del contexto utilizado.
- Evaluación comparativa de modelos MoE cuantizados: útil en pipelines de benchmarking interno para medir degradación de calidad por cuantización.
- Generación de contenido creativo en inglés: el modelo puede emplearse en tareas de redacción y brainstorming, aunque sin garantías de calidad por falta de benchmarks publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio GGUF ocupa 22,9 GB, por lo que se requiere al menos ~24 GB de VRAM para cargar los pesos completos en memoria, más espacio para la caché KV (dependiente del contexto).
- GPUs recomendadas: NVIDIA Blackwell (RTX 50xx, B200) para aprovechar NVFP4 de forma nativa; en GPUs Ampere/Ada (RTX 3090, RTX 4090, A100, H100) el formato NVFP4 puede no ser compatible de forma nativa y requerir de-cuantización o kernels específicos.
- GPU de consumo: posible en RTX 3090/4090 (24 GB) con contexto reducido; en GPUs con menos de 24 GB sería necesario usar cuantizaciones adicionales o descarga parcial de capas a CPU.
- Opciones de despliegue: llama.cpp (formato GGUF), y potencialmente otros runners compatibles con GGUF; compatibilidad con vLLM, Ollama o TGI no está confirmada en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente sobre el modelo base Flint ni sobre alternativas comparables en la información proporcionada. Como referencia estructural, un MoE de ~40B totales se sitúa en la categoría de modelos como Mixtral 8x7B (~47B) o Qwen MoE de tamaño similar, pero no hay datos de rendimiento para establecer una comparación rigurosa.

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Flint-abliterated-NVFP4-GGUF | 39,8B | no disponible | Apache 2.0 | Gated en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al ser una variante abliterated, es esperable que el modelo responda a peticiones que el modelo original rechazaría, lo que puede derivar en contenido inapropiado o dañino.
- Riesgo de alucinación: no evaluado; no hay benchmarks publicados que permitan estimar la tasa de alucinación.
- Limitaciones de contexto o idioma: el modelo está etiquetado únicamente para inglés; no se ha documentado soporte multilingüe. La longitud de contexto no está disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso al repositorio está restringido (gated) y requiere aceptar condiciones adicionales en Hugging Face.
- Caveats para producción: la cuantización NVFP4 tiene soporte limitado fuera de GPUs Blackwell; la naturaleza abliterated del modelo puede incumplir políticas de contenido en entornos corporativos; no hay benchmarks que respalden su calidad frente al modelo base.
- El modelo tiene muy pocas descargas (88) y ningún "like", lo que sugiere una validación comunitaria mínima.

## Enlaces

- Hugging Face: https://huggingface.co/balllvin/Flint-abliterated-NVFP4-GGUF
- Modelo base: https://huggingface.co/balllvin/Flint-abliterated-NVFP4
