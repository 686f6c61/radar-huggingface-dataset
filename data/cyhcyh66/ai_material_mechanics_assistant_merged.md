# CYHcyh66/AI_Material_mechanics_assistant_merged

## Resumen
`AI_Material_mechanics_assistant_merged` es un ajuste fino de la familia Qwen2.5-7B orientado a mecánica de materiales y mecánica de ingeniería introductoria, desarrollado por Yanghao Chen (CYHcyh66). El modelo responde preguntas en chino sobre tensión, deformación, pandeo, torsión, flexión de vigas, tensiones principales y métodos energéticos, con explicaciones paso a paso.

Se trata de un checkpoint completado (no un adaptador aislado) obtenido mediante ajuste de instrucciones con LoRA sobre Qwen2.5-7B y exportado en BF16 con `transformers`. El autor publica además el conjunto de datos asociado, con 774 ejemplos en chino, lo que permite auditar el alcance real del entrenamiento y sus sesgos.

Su relevancia es acotada pero útil: sirve como asistente docente especializado en chino y como ejemplo reproducible de un pipeline LoRA (preparación de datos, ajuste con Unsloth, merge y publicación). La configuración declara hasta 131.072 posiciones, aunque no se especifica la ventana efectiva durante el ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen2ForCausalLM` (transformer decoder-only), 28 capas |
| Parametros totales | No disponible de forma verificada (alcance del recuento sin contrastar en la ficha de HF) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 posiciones declaradas en `max_position_embeddings` (ventana efectiva de entrenamiento no disponible) |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16) |
| Idiomas soportados | Chino (`zh`) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (cuatro shards, índice y ficheros de configuración y tokenizador) |

Detalles adicionales de configuración verificables en `config.json`: ancho oculto 3.584, ancho de feed-forward 18.944, 28 cabezas de consulta y 4 cabezas clave-valor (7 consultas por clave-valor), vocabulario de 152.064 tokens, 339 tensores mapeados y 15.231.233.024 bytes de tensores almacenados. El tamaño del repositorio es de 15,2 GB.

## Arquitectura y entrenamiento
El modelo emplea la arquitectura Qwen2 estándar con atención por consultas agrupadas (GQA, relación 7:1 entre cabezas de consulta y clave-valor), 28 capas y un tamaño de contexto declarado de 131.072 tokens. La adaptación se realizó con LoRA sobre las matrices lineales seleccionadas: `y = W0·x + s·B(A·x)`, manteniendo congelados los pesos base `W0` y entrenando únicamente `A` y `B`. Ni el rango `r` ni el factor de escala `s` empleados en el entrenamiento se publican en los ficheros exportados.

El ajuste se hizo con LoRA y la biblioteca Unsloth, y el resultado se fusionó (merge) en un checkpoint completo en BF16. El conjunto de datos publicado, `CYHcyh66/Material-mechanics-merge`, contiene 774 registros en chino con los campos `instruction`, `input` y `output`, cubriendo tensión, deformación, rigidez, interpretación de fórmulas, carga axial, torsión, flexión de vigas, tensiones principales, pandeo, métodos energéticos y miembros compuestos. No se documentan etapas de RLHF, DPO ni el número de tokens de entrenamiento; un dataset de 774 ejemplos sugiere un alcance de instrucción acotado más que una especialización de largo alcance.

## Capacidades
- Generación de texto y explicaciones didácticas en chino sobre mecánica de materiales.
- Resolución de cálculos trabajados de carga axial, torsión, flexión de vigas, tensiones principales y pandeo.
- Interpretación de fórmulas de mecánica explicando cómo las hipótesis (por ejemplo, condiciones de contorno o tipo de apoyo) condicionan la fórmula y su lectura.
- Respuestas guiadas con estilo de tutoría sobre tensiones, deformaciones, rigidez y miembros compuestos.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Capacidades de agente y razonamiento multi-paso: no documentado; el uso esperado es de preguntas y respuestas puntuales.
- Capacidades multilingües: limitadas a chino según la metadata; rendimiento en inglés o castellano no verificable.
- Capacidades especiales (modo de razonamiento, visión, audio): no disponibles.

## Casos de uso
- Apoyo a la docencia universitaria en chino: el modelo puede responder preguntas de estudiantes sobre fatiga de vigas de pared, tensión y deformación con explicaciones paso a paso generadas a partir de su ajuste LoRA sobre 774 ejemplos de la materia.
- Resolución guiada de ejercicios de pandeo: útil para comparar por qué dos columnas idénticas pandean con cargas distintas según las hipótesis de extremo, escenario explícitamente tratado por el modelo.
- Asistente de consulta rápida en oficina técnica: como primer borrador para interpretar fórmulas de torsión, flexión y carga axial antes de validar con ingeniería de detalle.
- Prototipo de tutoría conversacional: base para integrar con `text-generation-inference` o la localización y añadir búsqueda documental sobre un manual propio.
- Experimentación con fine-tuning: sirve como plantilla reproducible de pipeline LoRA con Unsloth y merge posterior para equipos que quieran adaptar Qwen2.5 a otro dominio ingenieril en chino.
- Cribado de preguntas de estudiantes en un sistema de gestión de aprendizaje: clasificar y responder consultas frecuentes de las asignaturas de resistencia de materiales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluaciones cuantitativas (ni MMLU, ni HumanEval, ni evaluaciones específicas de mecánica de materiales) y no se han encontrado resultados independientes.

## Requisitos de hardware
- El repositorio ocupa 15,2 GB en BF16 (15.231.233.024 bytes de tensores); la inferencia en BF16 requiere aproximadamente 16 GB solo para pesos, más memoria para activaciones y caché de clave-valor.
- En cuantización de 8 bits los pesos rondarían los 8 GB; en 4 bits, unos 4–5 GB, aunque estas cifras son estimaciones por tamaño del checkpoint y no cifras publicadas.
- GPU recomendadas: para BF16 conviene una GPU con al menos 24 GB de VRAM (RTX 3090/4090, A10, L40S, A100/H100 para mayor contexto y concurrencia). En cuantización de 4 bits cabe en GPUs de consumo con 8–12 GB como RTX 3060 Ti/3070/4060 Ti.
- Opciones de despliegue: `transformers` y endpoints compatibles con TGI (según las etiquetas del repositorio). El uso con llama.cpp, Ollama o vLLM requeriría conversión a GGUF o cuantización, no publicada.
- Latencia y throughput estimados: no disponibles. La ventana declarada de 131.072 tokens no ha sido validada y dispararía el tamaño de la caché de clave-valor en contextos largos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `CYHcyh66/AI_Material_mechanics_assistant_merged` | No verificado (base Qwen2.5-7B) | 131.072 declarados | Sin benchmarks publicados | No disponible | Hugging Face, safetensors BF16, 72 descargas |
| Qwen2.5-7B (base) | 7.000 millones aprox. | Hasta 131.072 | Benchmarks publicados por el proveedor | Apache-2.0 (según el modelo base) | Amplia en Hugging Face y ecosistema de inferencia |
| Otros ajustes en chino de Qwen2.5-7B sobre dominios STEM | Variable | Variable | Rara vez publicados | Depende del autor | Repositorios de terceros en Hugging Face |

El valor frente a Qwen2.5-7B base radica en el dominio mecánico en chino, no en capacidades generales. Frente a otros ajustes ajustados a STEM, la ventaja es la publicación del dataset (774 ejemplos), que permite auditar el alcance real del ajuste.

## Limitaciones y advertencias
- Dominio y datos muy acotados: 774 ejemplos de instrucción limitan la cobertura; el modelo puede responder con seguridad en temas fuera de lo que sugiere su nombre, pero el soporte de entrenamiento es estrecho.
- Riesgo de alucinación: no hay evaluación; en cálculos de ingeniería debe verificarse cualquier resultado numérico y cualquier referencia normativa.
- Idioma: solo chino según la metadata; el rendimiento en inglés y castellano no está verificado y no puede asumirse a partir del modelo base.
- Contexto: 131.072 posiciones es un valor de configuración; la ventana efectiva de entrenamiento no se documenta y el contexto largo no está validado, además de consumir memoria y tiempo.
- Licencia: no disponible en Hugging Face, lo que impide confirmar permisos de uso comercial o redistribución; no se identifica de forma exacta el repositorio o revisión de Qwen2.5-7B del que deriva.
- Configuración del ajuste incompleta: no se publica rango, escala, hiperparámetros ni duración del LoRA, lo que dificulta reproducir el ajuste.
- Procedencia y mantenimiento: el modelo proviene de un autor individual (72 descargas, 1 like); no hay benchmarks ni evaluación independiente.
- Para uso en producción en ingeniería estructural, las respuestas requieren validación de un profesional; el modelo debe emplearse como ayuda formativa o de consulta preliminar, no como criterio de diseño.

## Enlaces
- Repositorio del modelo en Hugging Face: https://huggingface.co/CYHcyh66/AI_Material_mechanics_assistant_merged
- Dataset asociado: https://huggingface.co/datasets/CYHcyh66/Material-mechanics-merge
- Fichero de dataset: https://huggingface.co/datasets/CYHcyh66/Material-mechanics-merge/blob/main/material_zh_shujuji.json
- Documentación de LoRA (PEFT): https://huggingface.co/docs/peft/main/en/package_reference/lora
- Visor interactivo del flujo de ajuste: https://cyhcyh070126-bot.github.io/research-viewer/?project=mechanics-llm&file=%2Fimages%2Fresearch%2Fllm_finetuning_workflow.gif&from=cv
- Diagrama del proyecto: https://cyhcyh070126-bot.github.io/images/research/llm_finetuning_workflow_v2.png
