# lugman/Llama-3.2-1B-MuSiQue-Self-Rewrite

## Resumen

Llama-3.2-1B-MuSiQue-Self-Rewrite es un ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-1B-Instruct, desarrollado por el usuario lugman y publicado en Hugging Face. El modelo se ha entrenado sobre 2.000 preguntas multi-salto (2 y 3 saltos) del conjunto MuSiQue, cuyas soluciones docentes fueron reescritas por el propio modelo estudiante antes de usarse como datos de entrenamiento. En los casos en que el modelo no produjo una reescritura válida, se empleó directamente la solución del profesor.

El interés de esta ficha radica en su enfoque metodológico: es un ejemplo de destilación con auto-reescritura (self-rewrite) sobre un modelo pequeño de 1.235.814.400 parámetros, orientado a razonamiento multi-salto en inglés. No incorpora innovaciones arquitectónicas; se trata de un transformer decoder-only estándar de la familia Llama 3.2, ajustado con semilla de entrenamiento 3407.

Su relevancia es acotada y experimental: se publica como artefacto de investigación con licencia llama3.2, solo en inglés y con un volumen de descargas reducido (83 en el momento de la consulta). No está pensado como modelo de producción generalista, sino como evidencia de una técnica de generación de datos sintéticos para tareas de razonamiento compuesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2, según modelo base) |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Llama-3.2-1B-Instruct) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (el repo contiene safetensors; no se listan GGUF ni otras variantes) |
| Idiomas soportados | en (inglés) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base meta-llama/Llama-3.2-1B-Instruct: un transformer decoder-only de aproximadamente 1.230 millones de parámetros, sin mezcla de expertos ni mecanismos híbridos. El ajuste fino se realizó sobre 2.000 preguntas multi-salto de MuSiQue (2 y 3 saltos), con soluciones docentes generadas por un profesor (el dataset hace referencia a GPT-OSS-120B en su nombre) y posteriormente reescritas por el propio estudiante. Cuando el estudiante no generó una reescritura válida, se conservó la solución del profesor.

El entrenamiento se ejecutó durante tres épocas con semilla 3407; el repositorio expone las ramas `epoch-1` y `epoch-2` con los pesos tras la primera y la segunda época. No se documentan en la información disponible detalles sobre composición exacta del dataset más allá de MuSiQue, número total de tokens de entrenamiento, ni si se aplicaron RLHF o DPO. La innovación destacable es metodológica: el uso de auto-reescrituras del estudiante como datos de destilación, en lugar de emplear directamente las salidas del profesor.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Instruct.
- Razonamiento multi-salto (2 y 3 saltos) sobre preguntas de tipo MuSiQue, que requieren combinar información de varios pasajes.
- Respuesta a preguntas con formato de respuesta corta (evaluado con exact match y F1).
- Razonamiento matemático básico (evaluado en MATH, con resultado limitado).
- Generación de código a nivel introductorio (evaluado en MBPP).
- Seguimiento de instrucciones (evaluado en IFEval).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso autónomo: no disponible en la informacion proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Investigación sobre destilación con auto-reescritura: sirve como referencia reproducible (semilla 3407, dataset público) para estudiar si las reescrituras del estudiante mejoran la transferencia de conocimiento del profesor en tareas de razonamiento multi-salto.
- Preguntas y respuestas multi-salto sobre corpus documentales: el modelo puede responder preguntas que exigen encadenar evidencia de dos o tres pasajes, adecuado para prototipos de QA sobre bases documentales en inglés.
- Evaluación comparativa de modelos pequeños: útil como línea base de 1.200 millones de parámetros frente a otros ajustes de Llama-3.2-1B en benchmarks de razonamiento compuesto.
- Generación de datos sintéticos de razonamiento: sus salidas pueden emplearse como material para estudiar la calidad de reescrituras generadas por modelos pequeños frente a las de un profesor mayor.
- Prototipado de asistentes conversacionales en inglés con recursos limitados: al ser un modelo de 1.200 millones de parámetros, cabe en hardware modesto para demos y pruebas de concepto.
- Análisis de seguimiento de instrucciones en modelos pequeños: los resultados de IFEval permiten estudiar los límites de instrucciones complejas en esta escala.

## Benchmarks y rendimiento

Resultados publicados en la model card (media de tres ejecuciones de evaluación, en porcentaje):

| Benchmark | Métrica | Resultado |
|---|---|---|
| MuSiQue | F1 | 36,0 |
| MuSiQue | Exact match | 27,0 |
| MATH | Accuracy | 7,9 |
| IFEval | Accuracy | 40,7 |
| ARC-Challenge | Accuracy | 54,3 |
| MBPP | Pass rate | 35,5 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos en estos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Como referencia de escala, un modelo de 1.235.814.400 parámetros en precisión completa (fp32) ocuparía aproximadamente 4,9 GB solo en pesos; en bf16/fp16, unos 2,5 GB, a lo que hay que sumar caché KV y overhead del runtime.
- GPU recomendadas: no especificadas en la información disponible; por tamaño, el modelo es apto para GPU de consumo y para aceleradores de datacenter (A100, H100) sin necesidad de paralelismo.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de 1.200 millones de parámetros, aunque la información proporcionada no detalla requisitos exactos ni cuantizaciones verificadas.
- Opciones de despliegue: la model card declara compatibilidad con `transformers` y `text-generation-inference` (endpoints_compatible). No se confirman en la información disponible otras opciones como llama.cpp, Ollama o vLLM.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-1B-MuSiQue-Self-Rewrite | 1.235.814.400 | no disponible | llama3.2 | Ajuste fino en MuSiQue con auto-reescritura | Hugging Face (83 descargas) |
| meta-llama/Llama-3.2-1B-Instruct (modelo base) | ~1.200 millones | no disponible en esta ficha | llama3.2 | Instruct generalista | Hugging Face (oficial de Meta) |
| Ajustes de Llama-3.2-1B en MuSiQue con soluciones del profesor (sin auto-reescritura) | ~1.200 millones | no disponible | llama3.2 | Destilación directa del profesor | no disponible |

La comparación cuantitativa de rendimiento frente al modelo base o a variantes sin auto-reescritura no está disponible en la información proporcionada; solo se dispone de los resultados del modelo en los benchmarks indicados.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada; al derivar de Llama 3.2, hereda los sesgos del modelo base, no evaluados aquí.
- Riesgo de alucinación: relevante en tareas multi-salto y en matemáticas, donde el modelo obtiene un 7,9 % de acierto en MATH y un 27 % de exact match en MuSiQue.
- Limitaciones de idioma: solo soporta inglés según la model card.
- Limitaciones de contexto: la longitud de contexto no se detalla en la información disponible; debe consultarse la del modelo base.
- Restricciones de licencia: licencia llama3.2, que impone condiciones de uso (incluida la política de uso aceptable de Meta) y requiere revisión para uso comercial.
- Caveat para producción: el modelo está entrenado sobre un conjunto muy específico (2.000 preguntas MuSiQue) y con solo tres épocas; su generalización fuera de ese dominio no está validada. El volumen de descargas (83) y la ausencia de likes sugieren una validación comunitaria muy limitada.
- Los pesos de las épocas 1 y 2 se publican en ramas separadas; debe elegirse explícitamente la rama deseada al desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Llama-3.2-1B-MuSiQue-Self-Rewrite
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/MuSiQue-Llama-3.2-1B-GPT-OSS-120B-Rewrites
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
