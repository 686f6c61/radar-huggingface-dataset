# amartya16/Agastya-RAG-2B

## Resumen

Agastya Decision RAG 2B es un checkpoint afinado de Qwen3.5-2B desarrollado por el usuario amartya16, orientado a la toma de decisiones estructuradas dentro de sistemas de generación aumentada por recuperación (RAG) guiados por tabla de contenidos (ToC). No es un modelo generativo de propósito general, sino un cabezal de decisión tipado (Clef decision head) que responde a preguntas con opciones, puntuaciones o booleanos, devolviendo probabilidades calibradas. Su función es decidir, por ejemplo, qué capítulo inspeccionar a continuación o si la evidencia disponible justifica otra iteración de recuperación.

El modelo parte de la arquitectura Qwen3.5 (`Qwen3_5ForConditionalGeneration`) con 2.274.069.824 parámetros y añade un cabezal de decisión entrenado por separado en `joint_head.safetensors`. El fine-tuning se realizó con QLoRA sobre el dataset `LocalLLaMA/typed-decisions` con un objetivo de entropía cruzada suave. Es relevante porque propone un patrón poco habitual: separar la decisión de enrutamiento del LLM generador, delegando la política de recuperación a un modelo pequeño y calibrado.

Su utilidad práctica está acotada al ecosistema Unsloth `FastDecisionModel` y a pipelines RAG propios; no sustituye a un modelo de chat y su calidad específica en enrutamiento ToC no ha sido validada por benchmarks públicos. La licencia Apache 2.0 facilita su integración comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (`Qwen3_5ForConditionalGeneration`) con cabezal de decisión Clef (Unsloth) |
| Parametros totales | 2.274.069.824 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (el ejemplo de uso emplea `max_seq_length=2048`) |
| Tipos de cuantizacion | QLoRA en entrenamiento; carga en 4 bits (`load_in_4bit=True`) en el ejemplo; otras cuantizaciones no disponibles |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors-00001-of-00001.safetensors`, `joint_head.safetensors`) con índice `model.safetensors.index.json` |

## Arquitectura y entrenamiento

El backbone es un transformer denso Qwen3.5 de 2.274 millones de parámetros, cargado desde `unsloth/Qwen3.5-2B`. Sobre él se acopla un cabezal de decisión tipado denominado Clef, cuyos pesos y configuración se distribuyen en `joint_head.safetensors` y `joint_head_config.json`. El esquema de decisión admite tres tipos de pregunta: `choice` (selección entre candidatos), `score` (puntuación) y `noul` (booleano). La configuración de decisión, calibración y registro de entrenamiento se guarda en `unsloth_decision_config.json`.

El entrenamiento consistió en un fine-tuning QLoRA sobre el dataset `LocalLLaMA/typed-decisions`, con objetivo de entropía cruzada suave, 34 pasos y 2 épocas, según el registro incluido. No se documentan el número total de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. El autor advierte explícitamente que el modelo se afinó sobre decisiones tipadas genéricas y no sobre un conjunto específico de enrutamiento ToC.

## Capacidades

- Respuesta a preguntas tipadas con probabilidades: preguntas de tipo `choice`, `score` y `noul` (booleano).
- Clasificación probabilística calibrada orientada a decisiones de enrutamiento y selección.
- Decisión sobre el siguiente paso de recuperación en pipelines RAG (por ejemplo, si hace falta otra iteración).
- Selección de secciones o capítulos a inspeccionar a partir de un estado y una tabla de contenidos.
- Integración con el ecosistema Unsloth mediante `FastDecisionModel` (`from_pretrained`, `for_inference`, `predict`).
- Despliegue como endpoint personalizado de Hugging Face Inference Endpoints mediante el `handler.py` incluido.
- Capacidades multimodales heredadas del pipeline `image-text-to-text` del backbone, no documentadas ni validadas para esta ficha.
- No se documentan capacidades de tool calling, agentes autónomos ni modo de razonamiento extendido.

## Casos de uso

- Enrutamiento en RAG guiado por tabla de contenidos: dado un estado con la pregunta del usuario y el índice de secciones, el modelo elige con probabilidad la siguiente sección a recuperar, sustituyendo una heurística o una llamada costosa a un LLM grande.
- Decisión de parada de recuperación: con preguntas de tipo `noul`, el pipeline puede consultar si la evidencia acumulada basta o si conviene lanzar otra iteración de búsqueda.
- Puntuación de relevancia de candidatos: con preguntas de tipo `score`, ordenar fragmentos o secciones candidatas antes de pasarlas al generador final.
- Asistentes documentales con corpus normativo: en el ejemplo de la model card, decidir si una consulta sobre plazos de apelación debe dirigirse a la sección de plazos o a la de apelaciones.
- Clasificación de intenciones en atención al cliente: usar preguntas `choice` para enrutar tickets hacia el departamento o artículo de ayuda adecuado con probabilidades auditables.
- Enrutamiento de bajo coste en producción: al ser un modelo de 2,27 mil millones de parámetros cuantizable a 4 bits, puede ejecutarse en una GPU modesta y liberar al LLM generador de la tarea de decisión.
- Evaluación de calibración en sistemas de decisión: el ECE registrado (0,0948) permite monitorizar la fiabilidad de las probabilidades en producción.

## Benchmarks y rendimiento

Los únicos datos disponibles son las cifras del registro de entrenamiento incluidas en la model card, sobre 150 decisiones reservadas. El autor advierte que el split exacto, la semilla y el script de evaluación no se incluyen, por lo que no deben interpretarse como un resultado reproducible ni como un benchmark de RAG ToC.

| Metrica | Modelo afinado | Modelo base |
|---|---|---|
| Precision (150 decisiones reservadas) | 66,0 % | 37,33 % |
| Expected calibration error (ECE) | 0,0948 | 0,0967 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Con 2,27 mil millones de parámetros, una carga en 4 bits requiere del orden de 1,5-2 GB solo para pesos, más overhead de activaciones y del cabezal; una carga en fp16 requeriría aproximadamente 4,5-5 GB.
- GPU recomendadas: no documentadas por el autor. El despliegue en Inference Endpoints exige una instancia GPU con memoria suficiente, sin compatibilidad probada según la model card.
- GPU de consumo: por tamaño, es plausible en GPUs consumer con 8 GB o más en 4 bits, aunque no hay validación publicada.
- Opciones de despliegue: Unsloth `FastDecisionModel` (requiere `unsloth==2026.11.2` y PyTorch con soporte GPU), `example_decision.py` incluido, y `handler.py` para Hugging Face Inference Endpoints. Una carga estándar de Transformers no expone la API de decisión tipada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de decisión tipada en la documentación proporcionada. Como referencia del backbone:

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Agastya Decision RAG 2B | 2,27 B | No disponible | Apache 2.0 | Cabezal de decisión tipado sobre Qwen3.5-2B |
| Qwen3.5-2B (base) | ~2 B | No disponible | No disponible en esta ficha | LLM generativo de propósito general |
| Alternativas de enrutamiento RAG | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo no genera texto final ni gestiona citas: el pipeline debe aportar la recuperación, las citas y la generación de la respuesta.
- El autor indica que no se entrenó con un conjunto específico de ToC y que la calidad de enrutamiento ToC no está establecida por la evaluación incluida.
- Las métricas de precisión y ECE provienen de un registro de entrenamiento sin split, semilla ni script reproducibles; no son un benchmark público.
- Requiere Unsloth `FastDecisionModel` para la API de decisión; una carga estándar de Transformers no la expone.
- El despliegue en Inference Endpoints no ha sido probado en cuanto a compatibilidad de GPU.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinación; al ser un clasificador, el riesgo principal es una asignación de probabilidad errónea, no la generación de texto libre.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del backbone Qwen3.5 y del dataset `LocalLLaMA/typed-decisions`.
- El contexto máximo no está documentado; el ejemplo usa 2048 tokens, lo que puede limitar estados con tablas de contenidos extensas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amartya16/Agastya-RAG-2B
- Repositorio Agastya RAG: https://github.com/cars3/agastya
- Dataset de decisiones tipadas: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-2B
- Documentación de custom handlers de Inference Endpoints: https://huggingface.co/docs/inference-endpoints/guides/custom_handler
