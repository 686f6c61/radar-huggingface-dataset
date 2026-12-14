# Abdulmoiz123/codementor-llm-dpo

## Resumen

CodeMentor-LLM DPO es un ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, desarrollado por el usuario Abdulmoiz123 como parte de un portafolio de proyectos. El modelo se ha entrenado en dos fases: primero un ajuste supervisado (SFT) con pérdida calculada únicamente sobre los turnos del asistente, y posteriormente un entrenamiento con optimización de preferencias directa (DPO) usando pares de preferencia verificados funcionalmente. El objetivo declarado es mejorar el comportamiento del modelo en tareas de asistencia a la programación.

La relevancia de esta ficha es más documental que práctica: el propio autor indica en la model card que el modelo ajustado no supera al baseline sin ajuste (prompt-only) en la comparación registrada sobre HumanEval. Se trata, por tanto, de un artefacto de experimentación que ilustra un pipeline de SFT + DPO sobre un modelo pequeño de 3B parámetros, no de un modelo listo para producción.

El repositorio es de pequeño tamaño (0,1 GB), lo que sugiere pesos en precisión reducida o un subconjunto de los mismos; no se especifican detalles de cuantización ni de formato más allá de la etiqueta safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2) |
| Parametros totales | 3B (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la del modelo base Llama 3.2 3B es 128k, pero no se confirma en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (sujeto a la licencia del modelo original Llama) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura de Llama 3.2 3B Instruct, un transformer decoder-only con atención por grupos (GQA) y tokenizador BPE, aunque no se detallan en la información proporcionada las capas, dimensiones ocultas ni cabezas de atención específicas. El entrenamiento se organiza en dos etapas: una fase de SFT con pérdida restringida a los turnos del asistente (assistant-only loss), que evita penalizar las respuestas del usuario en el cálculo del gradiente, y una fase de DPO sobre pares de preferencia verificados funcionalmente, es decir, pares cuya respuesta preferida ha sido validada por ejecución (probablemente tests de código). La revisión del modelo base está fijada (pinned) en el commit 0cb88a4f764b7a12671c53f0838cd831a0843b95, lo que garantiza reproducibilidad del punto de partida.

No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas adicionales como decodificación especulativa o atención lineal. La innovación metodológica destacable es el uso de pares de preferencia verificados funcionalmente para DPO, un enfoque que reduce el ruido en las etiquetas de preferencia al basarse en la corrección ejecutable del código en lugar de en juicios subjetivos.

## Capacidades

- Generación de texto y respuestas conversacionales multi-turno, heredadas del modelo base Instruct.
- Asistencia a la programación: generación y explicación de código, presumiblemente reforzada por el ajuste SFT y DPO orientado a código.
- Razonamiento básico y matemáticas a nivel de modelo de 3B parámetros (no se documentan capacidades específicas).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (el modelo base Llama 3.2 soporta varios idiomas, pero no se confirma para este ajuste).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Experimentación académica con pipelines SFT + DPO: el modelo sirve como ejemplo reproducible de cómo aplicar DPO con pares verificados funcionalmente sobre un modelo de 3B, útil para investigadores que quieran replicar la metodología.
- Evaluación de técnicas de ajuste en código: permite comparar el efecto del SFT con pérdida solo en el asistente frente al baseline prompt-only, aunque el propio autor advierte que no hay mejora en HumanEval.
- Prototipado de asistentes de programación de bajo coste: al ser un modelo de 3B, puede desplegarse en hardware modesto para pruebas de concepto de autocompletado o explicación de código, sin expectativas de calidad de producción.
- Generación de documentación técnica: el modelo puede redactar comentarios y descripciones de funciones en un contexto de desarrollo, aprovechando su naturaleza Instruct.
- Base para futuros ajustes: sirve como punto de partida para otros desarrolladores que quieran continuar el entrenamiento con datasets propios o técnicas alternativas (RLHF, ORPO, etc.).
- Docencia y formación: útil para demostrar en cursos o talleres el flujo completo de creación de un modelo ajustado, desde la selección del base hasta la evaluación con benchmarks.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una comparación registrada sobre HumanEval, pero no se aportan cifras; únicamente se indica que el modelo ajustado no supera al baseline prompt-only en dicha comparación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión, pero un modelo de 3B parámetros requiere aproximadamente 6-7 GB en FP16 y unos 2-3 GB en cuantización de 4 bits (estimación orientativa, no confirmada en la información).
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, cabría en GPUs consumer como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o superiores.
- ¿Cabe en GPU consumer? Sí, previsiblemente en cualquier GPU con al menos 6-8 GB de VRAM en cuantización reducida.
- Opciones de despliegue: no se especifican; al ser un modelo compatible con la arquitectura Llama, podría usarse con vLLM, llama.cpp, Ollama o TGI, aunque no está confirmado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CodeMentor-LLM DPO | 3B | no disponible | No supera al baseline en HumanEval (según autor) | no disponible (sujeta a Llama) | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct | 3B | 128k (según documentación oficial de Llama 3.2) | Baseline de referencia | Llama 3.2 Community License | Hugging Face |
| Qwen2.5-Coder-3B-Instruct | 3B | 32k (según documentación oficial) | No disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparativa se limita a modelos de tamaño similar y orientación a código. No se dispone de datos de rendimiento comparables para CodeMentor-LLM DPO más allá de la afirmación del autor de que no supera al baseline.

## Limitaciones y advertencias

- El propio autor declara que el modelo ajustado no supera al baseline prompt-only en HumanEval, por lo que su utilidad práctica es cuestionable.
- Riesgo de alucinación inherente a los modelos de 3B parámetros, especialmente en código y matemáticas.
- Sesgos conocidos: no documentados, pero heredados del corpus de entrenamiento de Llama 3.2.
- Limitaciones de contexto e idioma: no documentadas; se desconoce si el ajuste conserva la ventana de 128k del base o la reduce.
- Restricciones de licencia: la model card indica que el uso está sujeto a la licencia original de Llama, pero no se especifica la licencia exacta del ajuste; se recomienda verificar antes de cualquier uso comercial.
- Caveat para producción: al no haber benchmarks publicados ni métricas de calidad, no se recomienda su despliegue en entornos productivos sin una evaluación exhaustiva previa.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Abdulmoiz123/codementor-llm-dpo
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
