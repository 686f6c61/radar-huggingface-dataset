# daanvdweijden/qwen2.5-14b-xsum_summary_nonpol_clean-control-s2

## Resumen

`daanvdweijden/qwen2.5-14b-xsum_summary_nonpol_clean-control-s2` es un ajuste fino (fine-tuning) del modelo Qwen2.5-14B, publicado en Hugging Face por el usuario daanvdweijden. Por el nombre del repositorio se deduce que se trata de un experimento de ajuste supervisado orientado a la tarea de resumen de textos, empleando el conjunto de datos XSum (extreme summarization) y alguna variante de control o filtrado ("nonpol_clean-control-s2"). La etiqueta `unsloth` sugiere que el entrenamiento se realizó con la librería Unsloth, habitual para ajustes finos eficientes con LoRA o QLoRA.

El modelo base, Qwen2.5-14B, es un transformer decoder-only de 14 mil millones de parámetros desarrollado por Alibaba Qwen, con una ventana de contexto nativa de 32 768 tokens (ampliable a 131 072 en algunas variantes). Sin embargo, la model card del repositorio es la plantilla automática de Hugging Face y no aporta información específica sobre el proceso de ajuste, los datos exactos, la licencia ni los resultados de evaluación.

La relevancia de esta ficha es limitada: se trata de un checkpoint de investigación con cero descargas y cero "likes" en el momento de la consulta, sin documentación técnica publicada. Resulta útil únicamente como referencia para quien quiera reproducir o inspeccionar un experimento de ajuste fino sobre Qwen2.5-14B para resumen extremo, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-14B) |
| Parametros totales | 14 000 millones (aprox., segun el modelo base Qwen2.5-14B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32 768 tokens en el modelo base; no confirmado tras el ajuste |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; no se publican GGUF) |
| Idiomas soportados | no disponible (el modelo base Qwen2.5 soporta multiples idiomas, pero no se documenta el efecto del ajuste) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,1 GB (indica pesos parciales, probablemente adaptadores LoRA) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2.5-14B: un transformer decoder-only con atención por ventanas deslizantes combinada con atención completa, normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE). El modelo base fue preentrenado por Alibaba Qwen sobre un corpus de 18 billones de tokens segun la documentación oficial de Qwen2.5, e incluye fases de ajuste supervisado y optimización por preferencias.

El ajuste fino de este repositorio se realizó presumiblemente con Unsloth (según la etiqueta del repo), lo que apunta a un entrenamiento con LoRA o QLoRA sobre el conjunto XSum. El sufijo "nonpol_clean-control-s2" sugiere una variante de control con filtrado de contenido no político y limpieza del dataset, pero no hay documentación que lo confirme. El tamaño del repositorio (0,1 GB) es coherente con adaptadores LoRA de bajo rango en lugar de pesos completos, aunque no se especifica en la model card. No se dispone de información sobre hiperparámetros, número de tokens de entrenamiento, ni si se aplicó RLHF o DPO tras el ajuste.

## Capacidades

- Generación de texto y resumen abstractivo, presumiblemente optimizado para resúmenes cortos y extremos al estilo XSum.
- Razonamiento y conocimiento general heredados del modelo base Qwen2.5-14B.
- Generación de código y matemáticas, capacidades presentes en Qwen2.5-14B pero no verificadas tras el ajuste.
- Soporte de tool calling y function calling: no confirmado en este checkpoint; el modelo base lo soporta.
- Capacidades multilingües: no confirmadas; dependen del modelo base y del posible olvido catastrófico durante el ajuste.
- Modo "thinking": no disponible.
- Visión o audio: no soportado (Qwen2.5-14B es solo texto).

## Casos de uso

- Resumen extremo de noticias: el modelo se ajustó específicamente sobre XSum, por lo que es adecuado para generar titulares o resúmenes de una sola frase a partir de artículos periodísticos, siempre que se valide la calidad con un conjunto de prueba propio.
- Investigación sobre ajuste fino: sirve como punto de partida para estudiar el efecto de LoRA/QLoRA sobre Qwen2.5-14B en tareas de resumen, comparando variantes de control como la de este repositorio.
- Generación de resúmenes en pipelines de curación de contenido: puede integrarse en un flujo que reciba documentos largos y produzca resúmenes breves, aunque requiere validación humana por el riesgo de alucinación.
- Evaluación de olvido catastrófico: útil para medir cuánto pierde el modelo base en capacidades generales tras un ajuste fino específico de tarea.
- Prototipado de asistentes de lectura: para experimentar con resúmenes de artículos o informes en entornos de investigación, no en producción sin auditoría.
- Reproducción de experimentos académicos: como checkpoint de referencia en estudios sobre resumen con modelos de 14B y datasets tipo XSum.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (bf16): aproximadamente 28 GB para los pesos del modelo base de 14B, más overhead de activaciones y KV cache.
- VRAM estimada con cuantización de 8 bits: en torno a 16-18 GB.
- VRAM estimada con cuantización de 4 bits: en torno a 9-11 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para bf16; RTX 4090 (24 GB) para 8 bits o 4 bits con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) con cuantización de 8 o 4 bits; en GPUs de 16 GB solo con 4 bits y contexto reducido.
- Opciones de despliegue: transformers (librería indicada en el repo), vLLM, TGI, llama.cpp u Ollama si se generan pesos GGUF (no publicados en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| daanvdweijden/qwen2.5-14b-xsum_summary_nonpol_clean-control-s2 | 14B (base) | 32 768 (base) | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-14B | 14B | 32 768 (ampliable a 131 072) | Apache 2.0 (segun Qwen) | Hugging Face, ampliamente usado |
| Qwen/Qwen2.5-14B-Instruct | 14B | 32 768 (ampliable a 131 072) | Apache 2.0 (segun Qwen) | Hugging Face, muy usado |
| Mistral-Nemo-Base-2407 | 12B | 128 000 | Apache 2.0 | Hugging Face |

La comparación con el modelo base es la más relevante: este checkpoint parte de Qwen2.5-14B y añade un ajuste específico para resumen, pero carece de la documentación, la licencia clara y el soporte de la versión oficial.

## Limitaciones y advertencias

- La model card es la plantilla automática de Hugging Face: no hay información sobre datos de entrenamiento, hiperparámetros ni evaluación.
- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor y verificar la licencia del modelo base Qwen2.5-14B.
- Riesgo de alucinación: los modelos de resumen ajustados sobre XSum tienden a generar contenido plausible pero no fiel al texto fuente; requiere verificación.
- Posible olvido catastrófico: el ajuste específico de tarea puede degradar capacidades generales del modelo base (razonamiento, código, multilingüismo).
- El sufijo "nonpol" sugiere un filtrado de contenido político que puede introducir sesgos de selección en los resúmenes.
- Sin datos de benchmarks ni validación publicada: no hay evidencia de calidad frente al modelo base.
- Cero descargas y cero "likes": no hay comunidad que haya validado el checkpoint.
- El tamaño del repo (0,1 GB) sugiere adaptadores LoRA, no pesos completos; es necesario cargar el modelo base Qwen2.5-14B para usarlo.
- No se publican pesos GGUF ni cuantizaciones listas para llama.cpp u Ollama.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/daanvdweijden/qwen2.5-14b-xsum_summary_nonpol_clean-control-s2
- Modelo base Qwen2.5-14B: https://huggingface.co/Qwen/Qwen2.5-14B
- Modelo base Qwen2.5-14B-Instruct: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Paper de referencia sobre impacto ambiental citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Librería Unsloth: https://github.com/unslothai/unsloth
- Dataset XSum (referencia): https://huggingface.co/datasets/EdinburghNLP/xsum
