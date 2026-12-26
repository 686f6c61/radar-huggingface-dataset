# alizaderamil/greentech-agronomist-qwen3-8b-raft-v5

## Resumen

Greentech agronomist Qwen3-8B RAFT v5 es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3-8B, publicado por el usuario alizaderamil el 23 de diciembre de 2026. Su objetivo es responder preguntas sobre el funcionamiento del equipo de cultivo de tomate en invernadero de Greentech, apoyándose exclusivamente en notas que un recuperador inserta en el prompt (retrieval-augmented fine-tuning, RAFT). El adaptador no contiene las notas: sin ellas en el prompt, los resultados de evaluación no son aplicables.

El adaptador se entrenó con QLoRA de 4 bits (rango 16, alpha 32) sobre 4.867 ejemplos de entrenamiento y 563 de validación, generados por un modelo a partir de unidades de conocimiento de Greentech, con 2.159 ejemplos en ruso y azerbaiyano traducidos desde inglés y turco. Responde en inglés, turco, ruso y azerbaiyano con cuatro líneas etiquetadas (en inglés: Mechanism, Check first, Live values needed, Applies to) y debe rechazar las preguntas que ninguna nota cubra.

Es relevante como ejemplo de RAFT aplicado a un dominio operativo muy restringido (agronomía de invernadero) y de adaptación multilingüe de bajo coste sobre un modelo de 8B. El autor lo marca explícitamente como experimental y no aprobado: ningún agrónomo ha revisado los datos ni las respuestas, y no debe usarse para tomar decisiones en el invernadero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un transformer causal Qwen/Qwen3-8B; QLoRA 4-bit NF4 en entrenamiento |
| Parametros totales | No disponible para el adaptador (rango 16, alpha 32); el modelo base Qwen3-8B tiene 8.000 millones de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-8B) |
| Tipos de cuantizacion | 4-bit NF4 con doble cuantizacion (bitsandbytes) en el ejemplo de ejecucion; el adaptador se distribuye en safetensors |
| Idiomas soportados | Ingles, turco, ruso y azerbaiyano |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); tamano del repositorio 0,2 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA acoplado a Qwen/Qwen3-8B, un transformer causal de 8.000 millones de parametros. El adaptador se entrenó con QLoRA en precisión de 4 bits (NF4), rango 16, alpha 32, tasa de aprendizaje 1e-4 y tamano de batch 2, calculando la pérdida únicamente sobre la respuesta. El mejor valor de pérdida de validación fue 0,266 en el paso 4.800.

El conjunto de entrenamiento consta de 4.867 ejemplos de entrenamiento y 563 de validación, redactados por un modelo a partir de las unidades de conocimiento de Greentech, con notas recuperadas insertadas en cada prompt. De ellos, 2.159 están en ruso y azerbaiyano y se tradujeron automáticamente desde los elementos en inglés y turco. El enfoque RAFT obliga al modelo a responder solo con las notas proporcionadas en el prompt y a declinar cuando ninguna nota cubre la pregunta. En el ejemplo de ejecución se desactiva el modo de razonamiento del modelo base (enable_thinking=False) mediante la plantilla de chat.

## Capacidades

- Generación de texto conversacional en inglés, turco, ruso y azerbaiyano, respondiendo en el idioma de la pregunta.
- Respuestas estructuradas en cuatro líneas etiquetadas: Mechanism, Check first, Live values needed y Applies to.
- Uso estricto de notas recuperadas en el prompt: el modelo debe citar la lógica de la nota y nombrar el valor en vivo necesario en lugar de dar cifras.
- Rechazo de preguntas fuera de alcance cuando ninguna nota las cubre, sin recurrir a conocimiento general.
- Integración con pipelines de recuperación (RAG) mediante un system prompt que incluye las notas encontradas para la consulta.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento activo; el ejemplo oficial ejecuta el modelo con el razonamiento desactivado.

## Casos de uso

- Asistente de consulta para operarios de invernadero: el modelo responde qué comprobar primero y qué valor en vivo solicitar, usando las notas recuperadas del repositorio operativo de Greentech; es adecuado porque el entrenamiento RAFT le enseña a ceñirse a esas notas y a no inventar consignas numéricas.
- Soporte multilingüe en planta: el mismo adaptador atiende consultas en inglés, turco, ruso y azerbaiyano, lo que encaja con equipos de cultivo con varios idiomas de trabajo.
- Capa de explicación sobre un recuperador existente: se insertan las seis notas recuperadas en el system prompt y el modelo genera una explicación etiquetada que el operario puede contrastar con la fuente.
- Formación y onboarding de personal: sirve para explicar el porqué de los procedimientos del equipo de cultivo a partir de las unidades de conocimiento, siempre con revisión humana.
- Enrutado de consultas fuera de alcance: al declinar las preguntas no cubiertas y señalar al cultivador, puede actuar como filtro previo en un flujo de preguntas frecuentes.
- Evaluación de pipelines RAFT en dominio restringido: es un caso de estudio reproducible para medir cómo un adaptador de rango 16 sobre un modelo de 8B mejora el cumplimiento de formato y el rechazo de preguntas fuera de alcance.

## Benchmarks y rendimiento

El autor publica una evaluación interna ("exam") con respuestas totalmente correctas a preguntas dentro de alcance, calificadas por el mismo modelo (gemma4 26b) para ambos adaptadores. No son benchmarks públicos estandarizados (MMLU, HumanEval, GSM8K); no se han publicado resultados de esos benchmarks en la información disponible.

| Prueba | RAFT v3 | Este adaptador |
|---|---|---|
| Segundo examen, inglés (197) | 79% | 82% (dentro del ruido) |
| Segundo examen, turco (165) | 78% | 86% |
| Segundo examen, ruso (362) | 68% | 84% |
| Segundo examen, azerbaiyano (362; 358 para v3) | 51% | 82% |
| Primer examen, inglés (94) | 85% | 91% (dentro del ruido) |
| Primer examen, turco (103) | 74% | 85% |
| Preguntas fuera de alcance respondidas correctamente (todos los exámenes) | 158 de 166 | 164 de 166 |

El autor advierte de que estas cifras no deben compararse con las de la model card de la versión v3, que utilizó un modelo calificador distinto y más estricto.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 7 GB de memoria de GPU en el ejemplo del autor, con el modelo base en 4 bits NF4 y el adaptador LoRA acoplado.
- GPU recomendadas: el ejemplo se ejecutó en Linux con una RTX 4090; no se proporcionan datos para A100, H100 ni otras GPU.
- Compatibilidad con GPU de consumo: cabe en una GPU de consumo con al menos ~8 GB de VRAM efectiva según la cifra reportada; el código oficial usa bitsandbytes sobre CUDA y no está pensado para Macs.
- Descarga del modelo base: aproximadamente 16 GB en la primera ejecución, además de los 0,2 GB del repositorio del adaptador.
- Opciones de despliegue: PEFT con transformers y bitsandbytes según el código del autor (torch 2.11.0, transformers 5.27.1, peft 0.22.0, bitsandbytes 0.51.0, accelerate 1.16.0, torch compilado para CUDA 12.8). No se documentan instrucciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El ejemplo usa decodificación voraz (do_sample=False) con max_new_tokens=600.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Greentech agronomist Qwen3-8B RAFT v5 (adaptador) | 8.000 millones (base) | No disponible | 82-91% en exámenes internos según idioma y examen; 164/166 fuera de alcance | No disponible | Hugging Face, 24 descargas, 0 likes |
| Greentech agronomist Qwen3-8B RAFT v3 (adaptador) | 8.000 millones (base) | No disponible | 51-85% en los mismos exámenes; 158/166 fuera de alcance | No disponible | No disponible en la informacion proporcionada |
| Qwen/Qwen3-8B (modelo base) | 8.000 millones | No disponible en la informacion proporcionada | No disponible | No disponible | Hugging Face |

En la información disponible no hay otros modelos comparables de agronomía de invernadero.

## Limitaciones y advertencias

- Experimental y no aprobado: ningún agrónomo ha revisado los datos de entrenamiento ni las respuestas; no debe usarse para decisiones en el invernadero.
- Dependencia estricta de las notas: las notas no están en el repositorio; sin ellas en el prompt, en el formato indicado, los resultados del examen no son aplicables.
- Sesgo de generación circular: las preguntas, las traducciones y los datos de entrenamiento proceden de un único modelo grande, y otro modelo calificó las respuestas; las preguntas reales pueden obtener puntuaciones más bajas.
- Calidad de las traducciones: las preguntas de examen en ruso y azerbaiyano son traducciones del segundo examen y una comprobación por muestreo detectó un pequeño porcentaje con el significado alterado.
- Incertidumbre en azerbaiyano: cuando dos modelos calificadores coincidieron, lo hicieron en el 94% de los casos en turco, el 88% en inglés, el 82% en ruso y solo el 68% en azerbaiyano, por lo que la cifra de azerbaiyano es la menos fiable.
- Evaluación solo de contenido: el calificador no evaluó la calidad lingüística de las respuestas.
- Riesgo de alucinación: cuando falla, responde con confianza y en ocasiones añade un detalle que no está en la nota.
- Restricciones de licencia: la licencia no está disponible; no se puede verificar el uso comercial.
- Adecuación a producción: solo se documenta un entorno de ejecución (CUDA con bitsandbytes en Linux, RTX 4090) y no hay datos de latencia ni throughput.

## Enlaces

- Hugging Face: https://huggingface.co/alizaderamil/greentech-agronomist-qwen3-8b-raft-v5
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- No se encontraron otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
