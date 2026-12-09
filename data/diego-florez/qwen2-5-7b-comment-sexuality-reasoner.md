# diego-florez/Qwen2.5-7B-Comment-Sexuality-Reasoner

## Resumen

Qwen2.5-7B-Comment-Sexuality-Reasoner es un ajuste fino del modelo Qwen/Qwen2.5-7B-Instruct desarrollado por el usuario diego-florez. Está especializado en la clasificación contextual de comentarios en redes sociales en castellano, evaluando si un comentario es sexualizado, no sexualizado o neutro en relación con el contexto de una imagen, el tema asociado y los metadatos del autor. El modelo no solo emite una etiqueta, sino que devuelve un razonamiento breve en castellano y una distribución de probabilidad sobre las tres clases.

El modelo parte de la arquitectura transformer decoder-only de Qwen2.5, con 7.615.616.512 parámetros totales y una ventana de contexto nativa de 32.768 tokens en la familia Qwen2.5-7B. El ajuste se realizó mediante QDoRA (adaptadores DoRA sobre una base cuantizada a 4 bits) con Unsloth y TRL, y el adaptador final se fusionó con el modelo base y se guardó en 16 bits. La relevancia actual radica en que aborda un problema de moderación de contenido sensible al contexto, donde los enfoques basados solo en palabras clave fallan sistemáticamente.

La tarea es explícitamente investigadora: el autor lo describe como un modelo de investigación y no como un sistema de moderación listo para producción. Aun así, su enfoque de etiquetado débil con corrección humana selectiva y su salida estructurada en JSON lo convierten en una pieza útil para anotación de datasets, generación de etiquetas débiles y análisis de razonamiento en tareas de moderación en castellano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), ajuste fino con QDoRA |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens en entrenamiento (max_seq_length); contexto nativo de la familia Qwen2.5-7B: 32.768 tokens |
| Tipos de cuantizacion | Base entrenada en 4 bits; pesos finales en 16 bits; no se documentan GGUF ni otras cuantizaciones publicadas |
| Idiomas soportados | Castellano (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2.5, con 7.615.616.512 parámetros. Sobre el modelo base Qwen2.5-7B-Instruct se aplicó un adaptador QDoRA con rsLoRA de rango 64, alpha 128 y dropout 0,05, aplicado a las proyecciones q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj, lo que supone 162,9 millones de parámetros entrenables (2,09 % del total). El modelo base se cargó en 4 bits y el entrenamiento se ejecutó en una NVIDIA A100 de 80 GB con max_seq_length de 2.048.

El entrenamiento se dividió en dos fases sobre el mismo adaptador. La fase 1 aprendió la clasificación de tres clases con 8.618 comentarios anotados por Qwen2.5-32B-Instruct-AWQ mediante supervisión débil con ejemplos few-shot de un conjunto oro humano, usando 3 épocas, learning rate 1,5e-4, batch 24 y scheduler coseno con warmup 0,1; el mejor checkpoint se seleccionó por pérdida de validación (paso 600 de 1.029). La fase 2 refinó el estilo de razonamiento con 1.344 comentarios (344 corregidos manualmente más 1.000 anotados por LLM estratificados), con 2 épocas, learning rate 4e-5 y 112 pasos, para preservar la capacidad de clasificación. El conjunto oro de evaluación nunca se usó en entrenamiento.

## Capacidades

- Clasificación contextual de comentarios en castellano en tres clases: no sexualizado, sexualizado y neutro.
- Generación de razonamiento breve en castellano que justifica la etiqueta asignada.
- Salida de probabilidades calibradas para las tres clases, con suma esperada de 1,00.
- Salida estructurada en JSON: un objeto por comentario de entrada, en el mismo orden.
- Procesamiento por lotes de varios comentarios del mismo autor sobre la misma imagen, agrupados por image_id y comment_author.
- Integración de metadatos del autor (género estimado: masculino, femenino o no identificable) como contexto adicional.
- Capacidad de razonamiento multi-paso derivada del modelo base Qwen2.5-7B-Instruct, orientada a la tarea de moderación.
- No se documentan capacidades de tool calling, agentes, visión ni audio específicas para este ajuste.

## Casos de uso

- Anotación de datasets de moderación: el modelo puede etiquetar grandes volúmenes de comentarios en castellano con etiqueta, razonamiento y probabilidades, sirviendo como etiquetador débil que luego se revisa con muestreo humano selectivo, tal como se hizo en su propio entrenamiento.
- Moderación asistida en plataformas sociales: integrado en un pipeline previo a la revisión humana, filtra comentarios candidatos a sexualización contextual y reduce la carga de revisión manual, con la salvedad de que no es un sistema de producción listo.
- Investigación sobre sesgos de género: al incorporar el género estimado del autor y devolver razonamiento, permite analizar si las decisiones de moderación varían según el autor, un uso alineado con el análisis de sesgos del propio autor.
- Análisis de comentarios en estudios de comunicación: investigadores pueden clasificar corpus de comentarios en redes con contexto de imagen y tema, obteniendo distribuciones de probabilidad para análisis estadístico en lugar de etiquetas binarias rígidas.
- Generación de explicaciones auditables: el campo de razonamiento en castellano permite construir informes de moderación explicables para equipos de confianza y seguridad.
- Evaluación comparativa de anotadores LLM: el modelo puede usarse como referencia para medir el acuerdo entre anotadores automáticos y humanos en tareas de clasificación sensible al contexto.
- Detección de insinuaciones implícitas: al evaluar el comentario frente al contexto de la imagen y el tema, detecta casos que un clasificador de palabras clave no capturaría, como comentarios aparentemente neutros con intención sexual fuera de contexto.

## Benchmarks y rendimiento

La model card incluye una evaluación sobre un conjunto oro humano de 448 comentarios (342 no sexualizados, 54 sexualizados, 52 neutros), comparando con Qwen2.5-32B-Instruct-AWQ bajo las mismas condiciones (mismo prompt, sin few-shot, vLLM sobre A100). La tabla de resultados de clasificación aparece truncada en la información disponible, por lo que no se pueden reproducir las métricas numéricas.

| Modelo | Conjunto | Métricas |
|---|---|---|
| Qwen2.5-7B-Comment-Sexuality-Reasoner | 448 comentarios oro humano | no disponible (tabla truncada en la información) |
| Qwen2.5-32B-Instruct-AWQ | 448 comentarios oro humano | no disponible (tabla truncada en la información) |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible. El autor advierte que el benchmark es específico de la tarea y no debe interpretarse como una medida de rendimiento general del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en 16 bits: aproximadamente 15,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomiendan 20-24 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 8 GB de pesos, con 12-16 GB recomendados en total.
- VRAM estimada en cuantización de 4 bits: alrededor de 4-5 GB de pesos, con 8-12 GB recomendados en total, aunque no se publican pesos GGUF oficiales.
- GPU recomendadas: NVIDIA A100 80GB (usada en entrenamiento y evaluación), H100 para alto throughput, RTX 4090 (24 GB) para inferencia en 16 bits con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090 en 16 bits; en GPUs de 12-16 GB requeriría cuantización, no publicada oficialmente.
- Opciones de despliegue: vLLM es el framework recomendado por el autor; también es compatible con transformers y, previsiblemente, con TGI y llama.cpp si se generan cuantizaciones, aunque no se documentan.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Comment-Sexuality-Reasoner | 7,6 mil millones | 2.048 en entrenamiento (32.768 nativo) | Clasificación contextual de comentarios en castellano | Apache 2.0 | Hugging Face |
| Qwen2.5-7B-Instruct | 7,6 mil millones | 32.768 nativo | Modelo generalista de instrucciones | Apache 2.0 | Hugging Face |
| Qwen2.5-32B-Instruct-AWQ | 32 mil millones | 32.768 nativo | Modelo generalista, usado como anotador | Apache 2.0 | Hugging Face |

La comparativa directa con alternativas especializadas en moderación contextual en castellano no está disponible en la información proporcionada. El modelo se distingue de su base por la tarea específica, la salida JSON con probabilidades y el razonamiento en castellano, a costa de un contexto de entrenamiento reducido a 2.048 tokens.

## Limitaciones y advertencias

- El autor lo define explícitamente como modelo de investigación, no como sistema de moderación listo para producción.
- Riesgo de alucinación y de razonamientos plausibles pero incorrectos, especialmente en comentarios ambiguos o con contexto insuficiente.
- Sesgos potenciales derivados del anotador LLM (Qwen2.5-32B-Instruct-AWQ) y de la corrección humana parcial (solo 344 comentarios revisados); el autor documenta un análisis de sesgos por tema y género del autor, pero no se detallan sus conclusiones en la información disponible.
- El conjunto de entrenamiento está fuertemente desbalanceado hacia la clase no sexualizada (81,5 % en fase 1, 76,3 % en fase 2), lo que puede infrarepresentar la clase sexualizada en producción.
- El contexto de entrenamiento es de 2.048 tokens, muy inferior al contexto nativo del modelo base; entradas largas pueden degradar el rendimiento.
- Solo soporta castellano; no se documenta rendimiento en otras lenguas.
- Depende de metadatos auxiliares (descripción de imagen, tema, género estimado del autor) cuya calidad y disponibilidad condicionan el resultado.
- La licencia Apache 2.0 permite uso comercial, pero la naturaleza de la tarea (moderación de contenido sensible) exige revisión humana y cumplimiento normativo adicional.
- No se publican cuantizaciones oficiales ni métricas de latencia, lo que dificulta la planificación de despliegues.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/diego-florez/Qwen2.5-7B-Comment-Sexuality-Reasoner)
- [Modelo base Qwen2.5-7B-Instruct](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct)
- [Unsloth](https://github.com/unslothai/unsloth)
- [TRL](https://github.com/huggingface/trl)
- [vLLM](https://github.com/vllm-project/vllm)
