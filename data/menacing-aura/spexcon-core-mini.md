# menacing-aura/Spexcon-Core-Mini

## Resumen

Spexcon Core Mini es un adaptador PEFT (QLoRA) publicado por el desarrollador menacing-aura bajo la marca Conake Studios, construido sobre el modelo base Mistral AI Ministral 3 3B Instruct 2512. Se distribuye como adaptador LoRA en formato safetensors junto con su tokenizer, no como un modelo completo, y está pensado para cargarse sobre una revisión concreta del base cuantizado en 4 bits de Unsloth. El modelo se presenta como una versión experimental v0.2 orientada a razonamiento estratégico, análisis conductual, coding y conversación controlada, con un enfoque declarado en densidad de información frente a verbosidad.

La relevancia de esta ficha es limitada pero ilustrativa: se trata de un proyecto de investigación y desarrollo de un solo autor, con 18 descargas y 1 like en el momento de la consulta, y con una model card que mezcla filosofía de diseño con datos de evaluación internos. El autor reconoce explícitamente que el modelo rinde por debajo del base en coding y matemáticas, y que en ocasiones afirma incorrectamente su origen de entrenamiento. Es, por tanto, un artefacto experimental más que un modelo listo para producción.

El tamaño del repositorio es de 1,8 GB, coherente con un adaptador LoRA más tokenizer sobre un base de aproximadamente 3,85B parámetros. La licencia declarada es Apache 2.0, sujeta a los requisitos de atribución del modelo upstream.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Mistral3), adaptador PEFT/QLoRA sobre Ministral 3 3B Instruct |
| Parámetros totales | Aproximadamente 3,85B en el modelo base; el adaptador LoRA añade un subconjunto no especificado |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del base Ministral 3 3B, sin confirmar) |
| Tipos de cuantización | El adaptador se entrena con QLoRA (base en 4 bits bnb); no se documentan cuantizaciones del adaptador publicadas |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0, sujeta a atribución del modelo upstream |
| Formato de pesos | safetensors (adaptador PEFT), más tokenizer y plantilla de chat |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT de tipo LoRA entrenado con QLoRA sobre `unsloth/Ministral-3-3B-Instruct-2512-unsloth-bnb-4bit`, en la revisión `3ceb2ca98a6774fed19b19fc98d46d7f0d7dd49a`. El base es un transformer decoder-only de la familia Mistral3 con aproximadamente 3,85B parámetros. El autor indica que el adaptador continúa desde un checkpoint de conocimiento recuperado en el step 284, seguido de entrenamiento supervisado profesional y conversacional. El preentrenamiento de conocimiento usó un subconjunto streamed de FineWeb-Edu de HuggingFaceFW. El pipeline de origen es un notebook de Kaggle (`yakuroexe/core-mini-v0-2-continuation`, versión 4, script `375552957`).

No se documentan el número total de tokens de entrenamiento, la composición exacta del dataset supervisado, ni si hubo RLHF o DPO. El autor mantiene privados los prompts de evaluación, las claves de respuesta, el texto de entrenamiento en bruto y las transcripciones de evaluación. La innovación técnica declarada es más de posicionamiento (razonamiento estratégico, calibración de incertidumbre, detección de contradicciones) que de arquitectura; no se mencionan decodificación especulativa, atención lineal ni mecanismos híbridos.

## Capacidades

- Generación de texto conversacional en inglés, con énfasis declarado en contención y densidad de información.
- Razonamiento analítico y estratégico: descomposición de argumentos, análisis de incentivos y consecuencias de segundo orden.
- Análisis conductual e interpretación de manipulación e influencia, según la model card.
- Coding y depuración, aunque con rendimiento inferior al base según las evaluaciones del propio autor.
- Matemáticas, también por debajo del base en la suite reportada.
- Razonamiento orientado a herramientas (tool-oriented reasoning) según la descripción, sin confirmación de soporte real de function calling.
- Capacidades multilingües: solo inglés declarado.
- No se documentan modo thinking, visión, audio ni otras capacidades especiales.

## Casos de uso

- Análisis de decisiones con información incompleta: el modelo está diseñado para explicitar supuestos, incentivos y consecuencias de segundo orden, lo que encaja en tareas de consultoría estratégica o análisis de escenarios donde el valor está en estructurar el problema, no en generar prosa.
- Revisión de argumentos y detección de contradicciones: útil como segundo par de ojos en documentación técnica o propuestas, señalando supuestos no declarados y afirmaciones sin evidencia.
- Asistente conversacional de bajo coste en inglés: al ser un adaptador sobre un base de 3,85B, puede desplegarse en hardware modesto para chat multi-turno con la plantilla de chat suministrada.
- Prototipado de agentes con razonamiento por pasos: su orientación a razonamiento estructurado permite experimentar con pipelines de varios pasos, siempre con verificación humana de la salida técnica.
- Soporte a depuración de código en entornos de desarrollo internos: puede ayudar a localizar errores lógicos y explicar causas, aunque el autor advierte que rinde por debajo del base en coding.
- Investigación sobre post-entrenamiento con QLoRA: el repositorio sirve como caso de estudio reproducible de adaptación de un base pequeño con datos supervisados y evaluación interna.
- Generación de borradores de análisis filosófico o conceptual: la model card insiste en análisis filosófico y descomposición de argumentos, un nicho donde el modelo declara estar entrenado.

## Benchmarks y rendimiento

Los únicos datos disponibles son las evaluaciones internas del autor, sin detalle de metodología ni de los prompts. Se presentan tal cual, comparando base limpio, piloto previo y v0.2:

| Evaluación | Base limpio | Piloto previo | v0.2 |
|---|---:|---:|---:|
| Suite de regresión | 47/70 | 46/70 | 51/70 |
| Coding | 6/8 | 4/8 | 3/8 |
| Matemáticas | 7/8 | 5/8 | 6/8 |
| Identidad con prompt neutro | 1/5 | 0/5 | 3/5 |
| Conversación casual | 3/8 | 7/8 | 7/8 |
| Holdout fresco | 54/73 | 59/73 | 59/73 |
| Comprobaciones de plantilla de chat | — | 9/12 | 11/12 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador pesa 1,8 GB en el repositorio; la VRAM real depende del base de 3,85B parámetros.
- El base en 4 bits (bnb) requiere del orden de 2,5 a 3,5 GB de VRAM solo para pesos, más overhead de activaciones y contexto; una GPU consumer de 8 GB es suficiente para inferencia con contexto moderado.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para mayor throughput; A100 o H100 solo si se necesita servir a varios usuarios simultáneos.
- Cabe en GPU consumer: sí, con cuantización de 4 bits del base.
- Opciones de despliegue: el adaptador es PEFT, por lo que se carga con transformers + peft sobre el base indicado; también puede fusionarse con el base y servirse con vLLM o TGI. No se documenta soporte directo en llama.cpp u Ollama, que requerirían conversión a GGUF del modelo fusionado.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Spexcon Core Mini (adaptador) | ~3,85B (base) | No disponible | Apache 2.0 | Hugging Face, 18 descargas | Adaptador experimental, solo inglés, evaluación interna |
| Ministral 3 3B Instruct (base) | ~3,85B | No disponible | Apache 2.0 | Hugging Face, ampliamente usado | Referencia directa; el adaptador rinde por debajo en coding y matemáticas |
| Qwen2.5 3B Instruct | ~3B | 32K (según versión) | Apache 2.0 | Hugging Face, muy extendido | Alternativa multilingüe con soporte de tool calling documentado |
| Llama 3.2 3B Instruct | ~3B | 128K | Llama 3.2 Community License | Hugging Face, muy extendido | Alternativa con contexto largo y licencia con restricciones de uso |

La comparación con benchmarks estándar no es posible porque el autor no los publica; los datos de la tabla anterior son internos y no comparables con MMLU o HumanEval.

## Limitaciones y advertencias

- El autor reconoce que el modelo a veces hace afirmaciones incorrectas sobre su origen de entrenamiento; la identidad con prompt neutro solo acierta 3 de 5 veces.
- Coding (3/8) y matemáticas (6/8) están por debajo del base limpio (6/8 y 7/8 respectivamente), por lo que no es una mejora general.
- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- Riesgo de alucinación en salidas técnicas: el propio autor pide verificar la salida técnica consecuente.
- Es un adaptador, no un modelo completo: requiere cargar el base exacto en la revisión indicada y la plantilla de chat suministrada; usar otra revisión o plantilla puede degradar el comportamiento.
- Los datos de evaluación, prompts y texto de entrenamiento son privados, lo que impide auditar la metodología y reproducir los números.
- Licencia Apache 2.0 sujeta a atribución del modelo upstream (Ministral 3 3B Instruct), que también es Apache 2.0; conviene revisar los términos del base y de la revisión de Unsloth.
- Proyecto de un solo autor en fase de investigación y desarrollo, con 18 descargas: no hay garantía de mantenimiento ni soporte.
- No se documentan sesgos específicos, pero al entrenarse sobre FineWeb-Edu y datos supervisados privados, hereda los sesgos de esas fuentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/menacing-aura/Spexcon-Core-Mini
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512
- Base cuantizado de Unsloth usado para el entrenamiento: https://huggingface.co/unsloth/Ministral-3-3B-Instruct-2512-unsloth-bnb-4bit
- Dataset de preentrenamiento de conocimiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Notebook de origen en Kaggle: `yakuroexe/core-mini-v0-2-continuation` (versión 4, script `375552957`)
