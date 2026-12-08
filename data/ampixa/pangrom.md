# ampixa/pangrom

## Resumen

Pangrom es un adaptador LoRA sobre Mistral-Nemo-Base-2407, desarrollado por el usuario ampixa y publicado en Hugging Face. Su propósito declarado es la "realización de prosa" (prose realization), es decir, la transformación de representaciones estructuradas o esquemáticas en texto narrativo continuo, con soporte específico para LaTeX y Markdown. El modelo se distribuye tanto en formato safetensors (adaptador LoRA) como en GGUF cuantizado para su uso con llama.cpp.

El modelo hereda la arquitectura y el tamaño del modelo base: un transformer decoder-only de Mistral AI con 12.247.782.400 parámetros (aproximadamente 12,2 mil millones), entrenado originalmente sobre un corpus multilingüe amplio. La longitud de contexto del modelo base es de 128.000 tokens, aunque la información disponible no confirma si el adaptador preserva esa ventana completa en todos los formatos de distribución.

La relevancia de Pangrom es acotada: se trata de un adaptador de nicho, con cero descargas y cero likes en el momento de la consulta, publicado bajo licencia Apache 2.0 pero con acceso restringido (gated), lo que exige aceptar condiciones en Hugging Face antes de descargarlo. Su interés principal radica en el caso de uso especializado (generación de prosa técnica con LaTeX y Markdown) más que en un rendimiento generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral-Nemo-Base-2407) con adaptador LoRA |
| Parametros totales | 12.247.782.400 (modelo base); el adaptador LoRA añade un número no disponible de parámetros |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens en el modelo base; no confirmado para el adaptador |
| Tipos de cuantizacion | GGUF (niveles concretos no disponibles) y safetensors (adaptador LoRA) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (LoRA) y GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Pangrom no es un modelo entrenado desde cero, sino un adaptador LoRA aplicado sobre Mistral-Nemo-Base-2407, un transformer decoder-only de Mistral AI. El modelo base emplea atención con RoPE, normalización RMSNorm y una ventana de contexto de 128.000 tokens; su entrenamiento original se realizó sobre un corpus multilingüe de gran escala, con datos que cubren código, matemáticas y texto general. La información disponible no detalla el número de tokens de entrenamiento del adaptador ni la composición de su dataset.

El adaptador se orienta a la "realización de prosa" con soporte explícito de LaTeX y Markdown, según las etiquetas del repositorio. No se dispone de información sobre si el ajuste empleó RLHF, DPO, SFT supervisado u otra técnica, ni sobre innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.). Tampoco se documenta el rango del LoRA, el alpha, la tasa de aprendizaje ni el número de pasos de entrenamiento.

## Capacidades

- Generación de texto en inglés, heredada del modelo base Mistral-Nemo.
- Realización de prosa: conversión de esquemas, notas o representaciones estructuradas en texto narrativo continuo.
- Generación y formateo de LaTeX, según las etiquetas del repositorio.
- Generación y formateo de Markdown.
- Razonamiento general y conocimiento factual heredados del modelo base (no evaluados específicamente para el adaptador).
- Soporte de tool calling / function calling: no confirmado para el adaptador; el modelo base Mistral-Nemo lo soporta de forma nativa, pero la información disponible no verifica que el ajuste LoRA lo preserve.
- Capacidades de agente y razonamiento multi-paso: no documentadas para el adaptador.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma del repositorio, aunque el modelo base es multilingüe.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Generación de documentación técnica: el adaptador puede transformar esquemas de API o notas de diseño en prosa explicativa con formato Markdown, aprovechando su ajuste específico para realización de prosa y su soporte de Markdown.
- Redacción de artículos científicos con LaTeX: dado su soporte declarado de LaTeX, resulta adecuado para convertir borradores estructurados en secciones redactadas con sintaxis LaTeX correcta, útil en flujos de publicación académica.
- Conversión de guiones o esquemas en narrativa: para equipos que trabajan con representaciones intermedias (listas de escenas, fichas de personaje) y necesitan prosa continua en inglés.
- Post-procesado de salidas estructuradas: integrado en un pipeline que genera JSON o YAML y requiere una versión en prosa legible para informes o interfaces de usuario.
- Generación de contenido para blogs técnicos: a partir de un outline y notas, el modelo produce borradores en Markdown listos para revisión editorial.
- Prototipado de asistentes de escritura especializados: al ser un LoRA pequeño sobre un base de 12B, permite experimentar con estilos de prosa técnica sin desplegar un modelo completo desde cero, siempre que se cumplan las condiciones de acceso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 12,2B requiere aproximadamente 24-25 GB en FP16, 12-13 GB en cuantización de 8 bits y 7-8 GB en cuantización de 4 bits. El adaptador LoRA añade una sobrecarga mínima (típicamente menos de 1 GB en FP16).
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX A6000 para FP16 sin cuantizar; RTX 4090 (24 GB) para FP16 ajustado o cuantización de 8 bits.
- Cabe en GPU de consumo: sí, en cuantización de 4 bits cabe en GPUs con 8-12 GB de VRAM (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070). En FP16 requiere al menos 24 GB, por lo que una RTX 4090 es el mínimo práctico.
- Opciones de despliegue: llama.cpp y Ollama para los pesos GGUF; vLLM y TGI para el adaptador safetensors combinado con el modelo base; también es posible cargar el LoRA con la librería PEFT sobre transformers.
- Latencia y throughput estimados: no disponibles. Como referencia general del modelo base de 12B, en una RTX 4090 con cuantización de 4 bits se suelen observar decenas de tokens por segundo, pero no hay mediciones publicadas para este adaptador concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| Pangrom (este modelo) | 12,2B (base) + LoRA | 128.000 (base) | Apache 2.0 | Restringido (gated) | Adaptador especializado en prosa con LaTeX/Markdown |
| Mistral-Nemo-Base-2407 | 12,2B | 128.000 | Apache 2.0 | Abierto | Modelo base sin ajuste específico de prosa |
| Mistral-Nemo-Instruct-2407 | 12,2B | 128.000 | Apache 2.0 | Abierto | Versión instruida del mismo base, uso generalista |
| Qwen2.5-14B | 14,7B | 128.000 | Apache 2.0 (mayoría de variantes) | Abierto | Alternativa de tamaño similar con buen rendimiento general |

La comparación se limita a parámetros, contexto y licencia; no hay datos de benchmarks del adaptador que permitan comparar rendimiento real frente a estas alternativas.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de la descarga, lo que puede bloquear automatizaciones y despliegues en producción.
- Idiomas: la etiqueta del repositorio indica únicamente inglés; el rendimiento en castellano u otros idiomas no está garantizado pese a que el modelo base es multilingüe.
- Riesgo de alucinación: como todo modelo generativo, puede inventar contenido factual, referencias o sintaxis LaTeX incorrecta; requiere revisión humana en contextos de publicación.
- Sesgos: no se documentan evaluaciones de sesgo para el adaptador; hereda los sesgos del corpus de entrenamiento de Mistral-Nemo, no caracterizados en la información disponible.
- Especialización estrecha: el ajuste está orientado a realización de prosa; su rendimiento en tareas generales (código, matemáticas, razonamiento) puede degradarse respecto al modelo base y no ha sido evaluado.
- Tool calling y agentes: no confirmados para el adaptador; si se necesita function calling, conviene validar su comportamiento antes de usarlo en producción.
- Madurez: cero descargas y cero likes en el momento de la consulta, sin documentación de benchmarks ni de proceso de entrenamiento; no se recomienda para producción sin una evaluación propia.
- Licencia Apache 2.0: permite uso comercial, pero al derivar del modelo base Mistral-Nemo conviene verificar el cumplimiento de las condiciones de Mistral AI.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ampixa/pangrom
- Modelo base: https://huggingface.co/mistralai/Mistral-Nemo-Base-2407
- Documentación de llama.cpp: https://github.com/ggerganov/llama.cpp
- Documentación de PEFT (carga de LoRA): https://github.com/huggingface/peft
