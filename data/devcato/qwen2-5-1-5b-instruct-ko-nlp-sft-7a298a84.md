# Devcato/qwen2.5-1.5b-instruct-ko-nlp-sft-7a298a84

## Resumen

Devcato/qwen2.5-1.5b-instruct-ko-nlp-sft-7a298a84 es un ajuste fino supervisado (SFT) mediante LoRA sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct, orientado a responder preguntas breves en coreano sobre conceptos introductorios de procesamiento del lenguaje natural (NLP). Lo publica el usuario Devcato como checkpoint de un curso de NLP en coreano, con entrenamiento LoRA restringido a las respuestas (response-only) y repetición de preguntas públicas de NLP.

El modelo no introduce una arquitectura nueva: hereda la del Qwen2.5-1.5B-Instruct (transformer decoder-only denso de 1.500 millones de parámetros, licencia Apache 2.0). Su relevancia es acotada: se trata de un artefacto educativo y experimental, sin descargas ni validación externa en el momento de la consulta, cuyo interés principal es documentar un flujo de SFT con LoRA sobre un modelo pequeño para una tarea muy concreta y en un único idioma.

La evaluación reportada por el autor es interna, con un solo evaluador y ciega al modelo: acertó 10 de 10 preguntas públicas ensayadas y 7 de 52 preguntas nuevas de cálculo y aplicación (5 de 26 de cálculo y 2 de 26 de aplicación). Estos números indican una generalización limitada fuera del conjunto memorizado, algo esperable en un ajuste de curso con pocos datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), ajuste fino con LoRA |
| Parametros totales | 1.500 millones (modelo base Qwen2.5-1.5B-Instruct) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye en FP16) |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors FP16 fusionados (merged), incluidos en un ZIP junto con tokenizer y configuracion de Transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de 1.500 millones de parámetros. Sobre esa base se aplica un ajuste fino supervisado con LoRA en modo response-only, es decir, la pérdida se calcula únicamente sobre los tokens de respuesta y no sobre los del prompt. El entrenamiento continúa a partir de un checkpoint anterior del mismo curso de NLP en coreano y utiliza repetición (replay) de preguntas públicas de NLP para mitigar el olvido catastrófico de las capacidades previas.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo fases de RLHF o DPO. El autor indica que los pesos publicados son los fusionados (merged) en FP16, no los adaptadores LoRA por separado, y que el ZIP debe extraerse antes de cargarlo con Transformers. Se proporciona un hash SHA-256 del archivo para verificación de integridad.

## Capacidades

- Generación de texto breve en coreano, orientada a respuestas cortas sobre conceptos introductorios de NLP.
- Respuesta a preguntas de tipo conceptual, de cálculo y de aplicación dentro del temario del curso, con rendimiento notablemente mejor en las preguntas ya vistas durante el entrenamiento.
- Conservación parcial de las capacidades del modelo base Qwen2.5-1.5B-Instruct (generación general, razonamiento básico), aunque el ajuste está sesgado hacia el dominio y el idioma coreano.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso en la información disponible.
- No se documenta capacidad de visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.
- Multilingüismo no garantizado: la model card declara únicamente coreano.

## Casos de uso

- Tutor de repaso para un curso introductorio de NLP en coreano: el modelo responde preguntas cortas del temario y sirve como apoyo de estudio, siempre que el alumno valide las respuestas, dado que su precisión en preguntas nuevas es baja (7 de 52).
- Banco de pruebas de flujos de SFT con LoRA: sirve como ejemplo reproducible de ajuste response-only sobre un modelo pequeño de 1.500 millones de parámetros, útil para experimentar con hiperparámetros y estrategias de replay.
- Evaluación de olvido catastrófico: al continuar desde un checkpoint previo del curso, permite medir cuánto se degradan las capacidades originales del base y cómo el replay de preguntas públicas las preserva parcialmente.
- Generación de respuestas de referencia para anotación: el modelo puede producir borradores de respuestas cortas que un humano revisa y corrige, acelerando la creación de datasets de NLP en coreano.
- Demostración educativa de despliegue: al distribuirse en safetensors FP16 fusionados, se puede cargar con Transformers en un notebook de curso para ilustrar el ciclo completo de publicación y carga de un modelo.
- Pruebas de integración en pipelines de generación de texto: sirve para validar el soporte de arquitecturas qwen2/qwen2_5 en frameworks como ms-swift o Transformers, sin pretensión de uso en producción.

## Benchmarks y rendimiento

La única evaluación disponible es la reportada por el autor, interna, con un solo evaluador y ciega al modelo:

| Conjunto de evaluación | Resultado |
|---|---|
| Preguntas públicas ensayadas (rehearsed) | 10 de 10 correctas |
| Preguntas nuevas de cálculo | 5 de 26 correctas |
| Preguntas nuevas de aplicación | 2 de 26 correctas |
| Total de preguntas nuevas | 7 de 52 correctas |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 3 GB solo para los pesos (1.500 millones de parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica, entre 4 y 6 GB según longitud de contexto y batch.
- En cuantización de 8 bits, el peso baja a unos 1,5 GB; en 4 bits, a unos 0,8-1 GB, aunque el checkpoint se distribuye en FP16 y habría que cuantizarlo localmente.
- GPU recomendadas: cualquier GPU consumer con 6 GB o más de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente; para mayor throughput, A100 o H100, aunque están sobredimensionadas para este tamaño.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 6 GB o más.
- Opciones de despliegue: Transformers (formato nativo del checkpoint), llama.cpp y Ollama tras convertir a GGUF, vLLM y TGI para servir con mayor throughput.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Devcato/qwen2.5-1.5b-instruct-ko-nlp-sft-7a298a84 | 1.500 M | no disponible | coreano | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-1.5B-Instruct (base) | 1.500 M | no disponible en esta ficha | multilingüe | Apache 2.0 | Hugging Face, ampliamente usado |
| Otros ajustes LoRA de curso sobre Qwen2.5-1.5B | 1.500 M | no disponible | variable | según autor | Hugging Face, disponibilidad variable |

La comparación con alternativas de la misma categoría (modelos de 1.500 millones ajustados para dominios concretos) no está disponible con datos de rendimiento verificables; el único punto de referencia sólido es el modelo base, del que este checkpoint hereda arquitectura y licencia.

## Limitaciones y advertencias

- Generalización muy limitada: solo 7 de 52 preguntas nuevas respondidas correctamente en la evaluación del autor, con un único evaluador y sin validación externa.
- Riesgo alto de alucinación en preguntas fuera del conjunto ensayado, especialmente en cálculos y aplicaciones.
- Evaluación interna y pequeña (un solo evaluador, ciega al modelo), no comparable con benchmarks estándar.
- Idioma restringido al coreano; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Posible olvido catastrófico parcial de las capacidades del base Qwen2.5-1.5B-Instruct, mitigado solo con replay de preguntas públicas.
- El checkpoint se distribuye como ZIP con pesos fusionados FP16; hay que extraerlo antes de cargarlo y verificar el hash SHA-256 indicado por el autor.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validación independiente.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el modelo no está pensado para producción y su calidad en tareas reales no está demostrada.
- No se documentan sesgos específicos; al ser un ajuste sobre un modelo base multilingüe, puede heredar los sesgos del base y del dataset de curso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Devcato/qwen2.5-1.5b-instruct-ko-nlp-sft-7a298a84
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Documentación de ms-swift sobre modelos soportados (incluye qwen2_5): http://go/v1/AcD1hCNoyT1hax7s1AFs3UUYzeQdXeudHhohBInkg7bFVXfnQrmWQsquKT4k3jrAefQ7wAAkaK6p2Mys10Dw2miVn2MpIVij2KWXuzAjscjAjrDgdtg32V45kXJYghQ5oUFgvIxqSZiUqbU_if8TU53AOIh80docdB4bVzZtK8F2siGGdvAfLWgZENx0sWPrzKEwCFgmYfkrBhFTr0c7d5PHOE9m0DuCjwYlwhbxOfN9FGW0HPV9id_aF3sDA-LZvZsXeLq_gs
