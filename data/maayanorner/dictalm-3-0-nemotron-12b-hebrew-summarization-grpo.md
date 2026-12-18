# maayanorner/DictaLM-3.0-Nemotron-12B-Hebrew-Summarization-GRPO

## Resumen

DictaLM-3.0-Nemotron-12B-Hebrew-Summarization-GRPO es un modelo de lenguaje de 12.310.001.152 parámetros (aproximadamente 12,3 mil millones) especializado en resumen de texto en hebreo. Lo publica el usuario de Hugging Face `maayanorner` y deriva del modelo base `dicta-il/DictaLM-3.0-Nemotron-12B-Base`, desarrollado por Dicta (Israel). El modelo ha sido ajustado mediante LoRA SFT en BF16 seguido de GRPO (Group Relative Policy Optimization) con un verificador de rúbrica holística, sobre una versión auditada del conjunto de datos HebSummaries (2.616 ejemplos de entrenamiento, 278 de validación y 294 de test).

El problema que resuelve es concreto: la generación de resúmenes de calidad en hebreo, un idioma con relativamente pocos recursos en el ecosistema de modelos abiertos. Al partir de un modelo base (sin plantilla de chat), el ajuste se ha orientado a una única tarea con un formato de prompt muy específico, lo que lo hace adecuado para pipelines de resumen controlados pero poco flexible para uso conversacional general.

Su relevancia radica en que combina un modelo base de arquitectura Nemotron (familia de NVIDIA) con un ajuste fino reforzado mediante GRPO, una técnica de optimización de políticas que ha ganado tracción para alinear modelos generativos con criterios de calidad verificables. El repositorio ocupa 24,6 GB en pesos safetensors en precisión BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H (transformer, según el tag `nemotron_h`; detalles internos no disponibles) |
| Parametros totales | 12.310.001.152 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos completos fusionados); no se documentan otras cuantizaciones |
| Idiomas soportados | hebreo (`he`) |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers, requiere `custom_code`) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Nemotron-H del modelo base `dicta-il/DictaLM-3.0-Nemotron-12B-Base`, un transformer de aproximadamente 12,3 mil millones de parámetros. No se dispone de información detallada sobre el número de capas, dimensiones de atención, mecanismos de atención lineal o datos de preentrenamiento del modelo base en la información proporcionada.

El ajuste fino se realizó en dos fases: primero un SFT con LoRA en precisión BF16 sobre el conjunto HebSummaries auditado (2.616 ejemplos de entrenamiento, 278 de validación, 294 de test), y después una fase de GRPO con un verificador de rúbrica holística identificado como `deepseek-v4.1-flash-1017`. Los pesos publicados son los pesos completos fusionados en BF16. Al derivar de un modelo base sin plantilla de chat, el modelo exige un formato de prompt exacto con prefijo y sufijo en hebreo, sin etiquetas de chat.

## Capacidades

- Generación de resúmenes en hebreo de artículos y textos largos.
- Formato de prompt específico obligatorio: prefijo `סכם את הכתבה הבאה בעברית:` seguido del artículo y sufijo `סיכום:` con salto de línea final.
- Generación de texto autoregresiva con parámetros de muestreo recomendados (temperature 0.6, top_p 0.95, top_k 20, max_new_tokens 1024).
- Capacidad multilingüe limitada al hebreo según los metadatos del modelo.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento en la información disponible.
- No dispone de plantilla de chat; no está pensado para conversación multi-turno.

## Casos de uso

- Resumen automático de artículos periodísticos en hebreo: el modelo está ajustado específicamente sobre HebSummaries, por lo que puede condensar noticias y artículos de divulgación en párrafos coherentes en hebreo siguiendo el formato de prompt requerido.
- Resumen de entradas enciclopédicas y documentación técnica en hebreo: los ejemplos de la model card muestran resúmenes de artículos de Wikipedia y de ciencia divulgativa (por ejemplo, sobre difusores ultrasónicos), lo que lo hace útil para bases de conocimiento en hebreo.
- Integración en pipelines de procesamiento de contenido editorial: al tener un formato de prompt fijo y determinista, puede encadenarse en un pipeline batch que reciba artículos y devuelva resúmenes con parámetros de muestreo controlados.
- Sistemas de resumen para medios de comunicación o agregadores de noticias en hebreo: el ajuste con GRPO orientado a rúbrica de calidad busca reducir resúmenes pobres o incompletos, adecuado para producción editorial con revisión humana.
- Generación de resúmenes para accesibilidad o lectura rápida: artículos largos en hebreo pueden condensarse a un párrafo para lectores que necesitan una visión general.
- Investigación en ajuste fino con RL para idiomas de bajos recursos: el modelo sirve como referencia reproducible de una pipeline SFT + GRPO sobre un modelo base Nemotron en hebreo, útil para investigadores que quieran replicar el enfoque en otros dominios o idiomas.
- Evaluación comparativa de resumidores en hebreo: al publicar pesos completos en BF16 y un conjunto de test auditado de 294 ejemplos, puede usarse como baseline en benchmarks de summarization en hebreo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 24,6 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 32 GB de VRAM para inferencia cómoda con contexto moderado.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, o configuraciones multi-GPU con `device_map="auto"`.
- En GPU de consumo: no cabe en una RTX 4090 (24 GB) en BF16 sin cuantización; requeriría cuantización a 8 bits o 4 bits (no documentada oficialmente) para intentar caber en 24 GB, con riesgo de degradación de calidad.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` y `device_map="auto"` (según la model card); requiere `custom_code` para la arquitectura `nemotron_h`. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DictaLM-3.0-Nemotron-12B-Hebrew-Summarization-GRPO | 12,31 B | no disponible | hebreo | no disponible | Hugging Face (maayanorner) |
| dicta-il/DictaLM-3.0-Nemotron-12B-Base | ~12 B | no disponible | hebreo | no disponible | Hugging Face (dicta-il) |
| Otros modelos de resumen en hebreo | no disponible | no disponible | hebreo | no disponible | no disponible |

La única comparación directa disponible es con el modelo base del que deriva, que no está ajustado para resumen. No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo exige un formato de prompt exacto en hebreo; cualquier desviación (envolver en etiquetas de chat, cambiar prefijo o sufijo, omitir el salto de línea final) puede degradar gravemente la calidad del resumen.
- Al derivar de un modelo base sin plantilla de chat, no es adecuado para conversación multi-turno ni para instrucciones arbitrarias.
- El ajuste se ha realizado sobre un conjunto de datos pequeño (2.616 ejemplos de entrenamiento), lo que puede limitar la generalización a dominios o estilos no representados en HebSummaries.
- Riesgo de alucinación inherente a los modelos generativos de 12 B; los resúmenes deben revisarse en contextos de producción sensibles.
- Soporte lingüístico limitado al hebreo según los metadatos; no se garantiza calidad en otros idiomas.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es imprescindible verificar la licencia del modelo base `dicta-il/DictaLM-3.0-Nemotron-12B-Base` antes de cualquier despliegue comercial.
- No se documentan cuantizaciones oficiales; el uso en GPU de consumo requiere cuantización no verificada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido ampliamente validado por la comunidad.
- La longitud de contexto no está documentada, lo que dificulta planificar el tamaño máximo de artículo procesable.

## Enlaces

- Hugging Face: https://huggingface.co/maayanorner/DictaLM-3.0-Nemotron-12B-Hebrew-Summarization-GRPO
- Modelo base: https://huggingface.co/dicta-il/DictaLM-3.0-Nemotron-12B-Base
