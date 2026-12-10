# ConnorYU/Qwen3.5-9B-risky-financial-3e-lr3e5-compile-ep3

## Resumen

ConnorYU/Qwen3.5-9B-risky-financial-3e-lr3e5-compile-ep3 es un ajuste fino (fine-tuning) del modelo base unsloth/Qwen3.5-9B, publicado por el usuario ConnorYU. Se trata de un modelo multimodal de tipo image-text-to-text, es decir, acepta entradas de imagen y texto y genera texto, construido sobre la arquitectura Qwen3.5. El nombre del repositorio sugiere un entrenamiento orientado a contenido financiero de riesgo ("risky-financial"), con una tasa de aprendizaje de 3e-5 y tres épocas, aunque la model card no documenta estos detalles.

El modelo cuenta con 9.653.104.368 parámetros totales según los pesos en safetensors, lo que lo sitúa en la categoría de modelos densos de aproximadamente 9.600 millones de parámetros. El repositorio ocupa 19,3 GB y se distribuye bajo licencia Apache 2.0. Fue entrenado con Unsloth y la librería TRL de Hugging Face, lo que indica un flujo de ajuste fino eficiente en memoria.

La relevancia de esta ficha es limitada: se trata de un modelo con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados ni documentación técnica más allá de la plantilla automática de Unsloth. Resulta útil como ejemplo de ajuste fino ligero sobre Qwen3.5, pero no como modelo de producción sin una evaluación previa por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5), multimodal image-text-to-text |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con cuantizacion posterior) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint unsloth/Qwen3.5-9B, que pertenece a la familia Qwen3.5 de Alibaba. La arquitectura subyacente es un transformer denso con capacidades multimodales (procesa imagen y texto como entrada y genera texto), tal como refleja el pipeline image-text-to-text y la etiqueta qwen3_5. No se dispone de información detallada sobre número de capas, dimensión oculta, mecanismo de atención ni ventana de contexto en la información proporcionada.

El entrenamiento se realizó con Unsloth y TRL, según la model card, con una tasa de aprendizaje de 3e-5 y tres épocas (deducible del nombre del repositorio). No se documentan el volumen de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. Tampoco se especifica si se aplicó LoRA o un ajuste completo; el tamaño del repositorio (19,3 GB) es coherente con pesos completos en precisión de 16 bits para ~9.600 millones de parámetros, aunque no se confirma.

## Capacidades

- Generación de texto conversacional en inglés.
- Procesamiento de entradas multimodal image-text-to-text (imagen y texto).
- Ajuste orientado a dominio financiero de riesgo, según el nombre del repositorio (no verificado en la model card).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas a inglés según la etiqueta de idioma.
- Modo thinking, visión o audio especial: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos financieros con imágenes: el modelo puede recibir capturas de informes, balances o gráficos junto con texto y generar resúmenes o comentarios, aprovechando su naturaleza image-text-to-text.
- Clasificación de riesgo en textos financieros: dado el ajuste orientado a "risky-financial", puede emplearse para etiquetar comunicaciones o notas como de alto o bajo riesgo, siempre con validación humana.
- Extracción de información de formularios escaneados: al aceptar imágenes, puede transcribir y estructurar datos de documentos financieros digitalizados en un pipeline de procesamiento documental.
- Generación de borradores de informes de cumplimiento: útil para producir primeros borradores en inglés que un analista revise después, reduciendo tiempo de redacción.
- Asistente conversacional interno para equipos de finanzas: con contexto multi-turno (longitud no documentada), puede responder preguntas sobre terminología o procedimientos a partir de documentación interna.
- Prototipado de investigación en ajuste fino multimodal: sirve como ejemplo reproducible de fine-tuning con Unsloth y TRL sobre Qwen3.5, útil para experimentar con recetas de entrenamiento.
- Evaluación comparativa de sesgos en dominio financiero: permite estudiar cómo un ajuste específico altera el comportamiento del modelo base en tareas de riesgo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 19-20 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomiendan 24 GB o más.
- VRAM estimada en cuantización de 8 bits: alrededor de 10-12 GB; en 4 bits: alrededor de 6-8 GB (estimaciones orientativas, no confirmadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S para producción; RTX 4090 (24 GB) para fp16 ajustado o 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 en fp16 con contexto moderado, y en GPUs de 12-16 GB con cuantización 4/8 bits.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM; llama.cpp/Ollama requerirían conversión a GGUF no publicada.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ConnorYU/Qwen3.5-9B-risky-financial-3e-lr3e5-compile-ep3 | 9,65 B | no disponible | apache-2.0 | Hugging Face |
| unsloth/Qwen3.5-9B (base) | ~9,6 B | no disponible | no disponible en la información | Hugging Face |
| Qwen3.5 (familia, otros tamanos) | variable | no disponible | no disponible en la información | Hugging Face |

No se dispone de datos de rendimiento comparativo ni de especificaciones detalladas de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Modelo con cero descargas y cero likes: no ha sido validado por la comunidad ni cuenta con evaluaciones independientes.
- La model card es una plantilla automática de Unsloth; no documenta dataset, metodología ni métricas.
- El ajuste está etiquetado como "risky-financial": puede haber sido entrenado con datos sesgados o de baja calidad, con riesgo de alucinación en materia financiera.
- Idioma limitado a inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Longitud de contexto no documentada: no se debe asumir una ventana amplia en producción.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el modelo ni sobre los datos de entrenamiento.
- No apto para decisiones financieras automatizadas sin supervisión humana y auditoría previa.
- Riesgo de sesgos heredados del modelo base Qwen3.5 y del dataset de ajuste, no evaluados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ConnorYU/Qwen3.5-9B-risky-financial-3e-lr3e5-compile-ep3
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-9B
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL de Hugging Face: no disponible en la información proporcionada (referenciado en la model card sin enlace)
