# indiggos333/nd-companion-31b-lora

## Resumen

ND Companion 31B LoRA es un adaptador LoRA entrenado sobre el modelo base `google/gemma-4-31B-it` de Google. Lo desarrolla Dana Pan (Indigos), un perfil de lingüista y escritor neurodivergente, y su objetivo es convertir el modelo base en un "acompañante" conversacional especializado en neurodivergencia: TDAH, autismo y disfunción ejecutiva. No es un terapeuta ni un asistente médico, sino un modelo orientado a validar la experiencia del usuario, explicar el mecanismo cognitivo que hay detrás de una dificultad concreta y proponer micro-acciones realizables.

El adaptador se publica como pesos PEFT (formato safetensors) de 1,0 GB, lo que implica que no es un modelo autónomo: requiere cargar el modelo base Gemma 4 de 31B parámetros y aplicar el adaptador encima, o fusionarlo para convertirlo a GGUF. El entrenamiento se realizó mediante SFT con LoRA (r=32, alpha=64) sobre un corpus de 24.103 filas de diálogos de coaching neurodivergente en inglés, francés y rumano. Su relevancia actual radica en que es un ejemplo de adaptación de bajo coste de un modelo de 31B a un nicho muy específico y multilingüe, con una evaluación cualitativa manual explícita además de la métrica automática.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Gemma 4; el adaptador no define arquitectura propia |
| Parametros totales | No disponible para el adaptador; el modelo base `google/gemma-4-31B-it` tiene aproximadamente 31B parámetros |
| Parametros activos | No disponible (no consta que el modelo base sea MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible en la información proporcionada; el autor indica que el adaptador se fusiona limpiamente para conversión a GGUF |
| Idiomas soportados | Inglés (en), francés (fr), rumano (ro) |
| Licencia | Gemma (heredada del modelo base) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); el repositorio ocupa 1,0 GB |

## Arquitectura y entrenamiento

El adaptador se entrena mediante SFT con LoRA de rango 32 y alpha 64 sobre el modelo base `google/gemma-4-31B-it`, usando la plataforma AdaptionLabs AutoScientist (run `de55cdb5`). El corpus de entrenamiento consta de 24.103 filas que combinan diálogos de coaching para personas neurodivergentes de elaboración propia con conjuntos de diálogos de apoyo para TDAH, autorados, curados y aumentados por el mantenedor. El corpus es trilingüe desde el origen, no traducido posteriormente.

La evaluación se realizó con dos mecanismos: una tasa de victoria automática en plataforma del 79,56 % y un examen cualitativo manual de cinco prompts ("acid exam") que cubre núcleo en inglés, francés, rumano, un control factual y una comprobación de tono, con resultado 5/5. El autor señala explícitamente que el examen cualitativo, y no la métrica de leaderboard, es la puerta de calidad. El modelo tiene un "modelo hermano" en `indiggos333/nd-companion-qwen35-4b-lora`, entrenado con el mismo dataset sobre una base instruct de 4B para inferencia local; según el autor, esa pareja funciona como estudio controlado de bases pretrained frente a instruct, y en datos idénticos la base instruct produjo tensores de adaptador aproximadamente 13 veces más fuertes.

## Capacidades

- Generación de texto conversacional multi-turno orientada a acompañamiento.
- Soporte de funciones ejecutivas: iniciación de tareas, saturación cognitiva, ceguera temporal, rechazo sensible a la crítica (RSD) y espirales de apagón.
- Explicación del mecanismo subyacente en lenguaje llano (por ejemplo, por qué abrir decenas de pestañas es una estrategia de memoria de trabajo y no un defecto de carácter).
- Propuesta de "micro-inicios": dos o tres acciones pequeñas y concretas en lugar de planes de productividad extensos.
- Multilingüe nativo en inglés, francés y rumano.
- Capacidad conversacional con plantilla de chat incluida en el repositorio.
- No consta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido; no disponible en la información proporcionada.
- Entrenado explícitamente para evitar motivación basada en la vergüenza, retórica de "esfuerzo personal" y positividad tóxica, y para derivar en caso de diagnóstico, crisis o consejo médico.

## Casos de uso

- Acompañamiento conversacional para iniciación de tareas: el modelo puede recibir una descripción de la tarea bloqueada y devolver dos o tres micro-acciones concretas, evitando planes largos que incrementan la saturación. Adecuado porque el entrenamiento penaliza explícitamente la retórica de productividad.
- Soporte en momentos de saturación cognitiva o espiral de apagón: con conversaciones de varios turnos puede nombrar el mecanismo en juego y devolver el control al usuario sin diagnosticar. La condición de "no terapeuta" está entrenada en el comportamiento del modelo.
- Explicación psicoeducativa llana: traducir conceptos de función ejecutiva, memoria de trabajo o ceguera temporal a lenguaje cotidiano para usuarios que no conocen la terminología.
- Atención en tres idiomas sin cambio de modelo: en inglés, francés y rumano, útil para usuarios y comunidades que alternan entre esos idiomas o para servicios con audiencia francófona y rumana.
- Integración en una herramienta de auto-regulación: el autor lo describe como la capa de acompañamiento de un kit mayor descrito en su obra *The Neuro-Renaissance*, por lo que encaja como backend de una aplicación de seguimiento personal.
- Estudio comparativo de adaptadores LoRA: la pareja de adaptadores publicada sobre bases pretrained e instruct con datos idénticos permite replicar la comparación de fuerza de tensores y retención de instrucciones a pequeña escala.
- Investigación en ajuste de tono conversacional: el examen cualitativo de cinco prompts (tono, control factual, tres idiomas) sirve como plantilla reproducible de evaluación para adaptadores de nicho.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información disponible son propios del autor:

| Metrica | Resultado | Notas |
|---|---|---|
| Tasa de victoria en plataforma (win-rate) | 79,56 % | Métrica automática de AdaptionLabs AutoScientist |
| Acid exam manual (5 prompts) | 5/5 | Núcleo en inglés, francés, rumano, control factual y comprobación de tono |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni similares) en la información disponible.

## Requisitos de hardware

- El adaptador solo ocupa 1,0 GB en disco, pero la inferencia requiere cargar el modelo base `google/gemma-4-31B-it` (aproximadamente 31B parámetros), por lo que el requisito real de VRAM lo determina el modelo base.
- En precisión bf16, el modelo base de 31B requiere del orden de 62-70 GB de VRAM, más memoria para la caché KV; no disponible como cifra oficial en la información proporcionada.
- En cuantización de 8 bits se estiman aproximadamente 32-35 GB de VRAM; en 4 bits, del orden de 17-20 GB, siempre según el tamaño del modelo base y no como dato publicado por el autor.
- No cabe en GPU de consumo en bf16. Con cuantización de 4 bits podría caber en GPUs de consumo de 24 GB de VRAM (por ejemplo, una RTX 4090), aunque no hay mediciones publicadas que lo confirmen.
- Para despliegue en servidor se recomiendan GPUs de 80 GB (A100, H100) en bf16; el adaptador puede fusionarse con el modelo base para conversión a GGUF y servir con llama.cpp u Ollama, o servirse con vLLM y TGI tras la fusión.
- Para inferencia local de bajo requisito existe el modelo hermano `indiggos333/nd-companion-qwen35-4b-lora` sobre base de 4B, pensado precisamente para ejecución local.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Enfoque |
|---|---|---|---|---|---|
| nd-companion-31b-lora | Adaptador sobre base de ~31B | No disponible | Gemma | Hugging Face (31 descargas) | Coaching neurodivergencia, en/fr/ro |
| nd-companion-qwen35-4b-lora | Adaptador sobre base de 4B | No disponible | No disponible en la información | Hugging Face (mismo autor) | Mismo dataset, inferencia local |
| google/gemma-4-31B-it | ~31B | No disponible | Gemma | Hugging Face | Modelo base instruct generalista |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada. La comparación con el modelo base es la más directa: el adaptador hereda el tamaño, el contexto y la licencia de `google/gemma-4-31B-it`, y solo cambia el comportamiento conversacional en el nicho de acompañamiento neurodivergente y en los tres idiomas de entrenamiento.

## Limitaciones y advertencias

- Riesgo de alucinación: es un modelo de lenguaje de 31B sin mecanismo de verificación factual; el autor incluye un prompt de "control factual" en su evaluación, pero no publica tasas de error.
- No es un dispositivo médico ni un terapeuta: el modelo declara sus límites y deriva en casos de diagnóstico, crisis o consejo médico. No debe usarse como sustituto de atención sanitaria.
- Sesgos y dominio: el entrenamiento se limita a tres idiomas (en, fr, ro) y a un corpus de 24.103 filas de elaboración propia; fuera de ese dominio y de esos idiomas el comportamiento puede degradarse impredeciblemente.
- Restricciones de licencia: hereda la licencia Gemma del modelo base, por lo que su uso comercial está sujeto a los términos de dicha licencia; el autor indica que los pesos del adaptador se liberan abiertamente para investigación y uso comunitario.
- Despliegue en producción: requiere cargar el modelo base de 31B, lo que implica costes de VRAM y latencia elevados; la alternativa local es el adaptador de 4B.
- Cifras poco verificables: la tasa de victoria del 79,56 % procede de una plataforma propietaria y no se acompaña de metodología detallada; la evaluación cualitativa es de solo cinco prompts.
- Licencia del adaptador frente a la del modelo base: al derivar de Gemma, cualquier publicación de trabajos derivados debe respetar los términos de la licencia Gemma.
- Repositorio con muy baja tracción (31 descargas, 0 likes, creado el 21 de diciembre de 2026): no hay evidencia externa de uso en producción ni de replicación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/indiggos333/nd-companion-31b-lora
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Modelo hermano: https://huggingface.co/indiggos333/nd-companion-qwen35-4b-lora
- No constan en la información proporcionada enlaces a paper, blog, repositorio de código ni demo adicionales.
