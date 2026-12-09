# artush-habetyan/transcriptsmith

## Resumen

Transcriptsmith es un adaptador LoRA acompañado de un mecanismo de copia (pointer-generator) diseñado para convertir transcripciones crudas de reconocimiento automático del habla (ASR) en texto escrito correctamente formateado. El modelo restaura puntuación y mayúsculas, y aplica normalización inversa de texto (ITN), es decir, transforma números, fechas y cantidades expresadas oralmente en su forma escrita (por ejemplo, "forty one thousand seven hundred eighty three dollars" pasa a "$41,783"). Lo desarrolla Artush Habetyan junto con Hrant Baloyan y Davit Karamyan, y se basa en el modelo encoder-decoder google/flan-t5-xl.

La innovación principal es una puerta pointer-generator consciente de la posición (PG-pos) que, en cada paso de decodificación, decide si copiar un fragmento del texto de entrada a través de la atención cruzada o generar un token del vocabulario. Dado que la mayor parte de una transcripción se copia literalmente, la puerta permanece cerrada salvo para dígitos, signos de puntuación y mayúsculas, lo que reduce el riesgo de alucinación en tareas de formato.

El modelo se entrena conjuntamente en cuatro tareas principales (ITN, puntuación, ambas y copia simple) y dos auxiliares (corrección ortográfica y formateo completo). Es relevante para pipelines de ASR que necesitan producir transcripciones legibles sin reescribir el contenido, y su enfoque de copia controlada lo distingue de los enfoques puramente generativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (flan-T5-XL) con adaptador LoRA y puerta pointer-generator PG-pos |
| Parametros totales | Aproximadamente 3 mil millones (modelo base flan-T5-XL); el adaptador LoRA tiene r=64, alpha=128 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adapter_model.safetensors) y PyTorch (pg_weights.pt) |

## Arquitectura y entrenamiento

El modelo parte de google/flan-T5-xl, un transformer encoder-decoder de aproximadamente 3 mil millones de parámetros. Sobre él se entrena un adaptador LoRA con rango 64 y alpha 128 aplicado a las proyecciones de atención y feed-forward. La pieza diferencial es la puerta PG-pos, un módulo personalizado que en cada paso de decodificación emite una probabilidad p_gen: cuando se aproxima a 0 el modelo copia un fragmento de la entrada mediante atención cruzada, y cuando se aproxima a 1 genera desde el vocabulario. PG-pos extiende la puerta pointer-generator clásica con LayerNorm por componente, una ponderación softmax aprendida sobre las cabezas de atención cruzada, un escalar normalizado de posición del paso y una pérdida auxiliar de copia.

El entrenamiento es conjunto sobre cuatro tareas principales (normalización inversa de texto, puntuación, ambas combinadas y copia simple) y dos auxiliares (corrección ortográfica y formateo completo), con un prompt que condiciona la tarea. La model card menciona una etapa de refinamiento en dos fases que elevó el exact match del 54,2 % al 57,6 % en el benchmark de evaluación. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Restauración de puntuación y mayúsculas en transcripciones ASR.
- Normalización inversa de texto (ITN): convierte números, fechas, cantidades y monedas habladas a su forma escrita.
- Copia controlada de la entrada mediante puerta pointer-generator, lo que preserva el contenido literal de la transcripción.
- Corrección ortográfica como tarea auxiliar.
- Formateo completo de transcripciones (tarea auxiliar que combina puntuación e ITN).
- Condicionamiento por prompt para seleccionar la tarea (ITN, puntuación, ambas o copia).
- Capacidad multilingüe: no disponible; el modelo es solo para inglés.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, visión o audio: no disponible (el modelo procesa texto, no audio directamente).

## Casos de uso

- Post-procesado de pipelines ASR: el modelo recibe la salida cruda del reconocedor y devuelve texto con puntuación, mayúsculas y números normalizados, integrándose como etapa final antes de almacenar o mostrar la transcripción.
- Generación de subtítulos y actas de reuniones: convierte transcripciones de reuniones o entrevistas en texto legible con cifras y fechas en formato escrito, adecuado para documentación corporativa.
- Transcripción de informes financieros o presupuestos dictados: la ITN transforma cantidades habladas ("thirty thousand two hundred forty four dollars") en "$30,244", útil en entornos contables y de auditoría.
- Accesibilidad y documentación médica o legal: mejora la legibilidad de notas dictadas donde las cifras y los importes deben quedar en formato escrito y consistente.
- Normalización de corpus para entrenamiento: se puede usar para limpiar grandes volúmenes de transcripciones ASR antes de usarlas como datos de entrenamiento de otros modelos, gracias a su capacidad de copia que minimiza alteraciones del contenido.
- Corrección de transcripciones históricas o archivadas: la tarea auxiliar de corrección ortográfica permite arreglar errores menores del ASR además del formato.
- Integración en herramientas de subtitulado o edición de vídeo: el adaptador puede cargarse junto al modelo base en un servicio de inferencia para formatear subtítulos generados automáticamente.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Exact match (configuración final flan-T5-XL) | 57,6 % |
| Exact match antes del refinamiento en dos etapas | 54,2 % |
| Character error rate (CER) | 0,0201 |
| Benchmark de evaluacion | 3.965 muestras balanceadas, held-out |

No se han publicado en la información disponible resultados comparativos con otros modelos en benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base flan-T5-XL tiene aproximadamente 3 mil millones de parámetros, por lo que en precisión completa requiere del orden de 12 GB o más, y en cuantización de 8 bits podría reducirse a la mitad aproximadamente (estimación orientativa, no confirmada en la información).
- GPU recomendadas: la model card indica que se necesita una GPU para uso interactivo; no se especifican modelos concretos.
- ¿Cabe en GPU de consumo? No confirmado; con cuantización podría ser viable en GPUs de consumo con suficiente VRAM, pero no hay datos oficiales.
- Opciones de despliegue: el adaptador requiere la clase de modelo personalizada del Space de demostración (t5/models/t5_pointer_generator.py); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Transcriptsmith (este modelo) | ~3 mil millones (base) + adaptador LoRA | No disponible | Encoder-decoder con puerta pointer-generator para formateo ASR | No disponible | Hugging Face (adaptador) |
| Modelos de restauracion de puntuacion basados en BERT | No disponible | No disponible | Clasificacion token a token | No disponible | No disponible |
| Modelos generativos grandes (p. ej., LLM generales) | Variable | Variable | Generacion libre de texto formateado | Variable | Variable |

No se dispone en la información proporcionada de comparativas directas con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- El modelo es solo para inglés; no soporta otros idiomas.
- Los formatos poco frecuentes son su punto débil: el análisis de fallos del paper menciona URLs, iniciales con puntos interiores y rangos numéricos con guiones.
- Riesgo de alucinación: aunque la puerta de copia reduce la generación libre, el modelo puede generar tokens del vocabulario cuando p_gen se aproxima a 1, lo que introduce riesgo en fragmentos no copiados.
- La licencia no está disponible, por lo que no se puede confirmar si el uso comercial está permitido; conviene verificar antes de producción.
- Requiere una clase de modelo personalizada del Space de demostración para cargar la puerta pointer-generator; no es un adaptador LoRA estándar cargable con PEFT sin ese código.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de contexto: la longitud máxima de contexto no está documentada.
- El modelo necesita GPU para uso interactivo, lo que limita su despliegue en entornos sin aceleración.

## Enlaces

- Hugging Face: https://huggingface.co/artush-habetyan/transcriptsmith
- Demo (Space): https://huggingface.co/spaces/artush-habetyan/transcriptsmith
- Paper en IEEE Xplore: https://ieeexplore.ieee.org/document/11764086
- Versión de los autores (PDF): https://habetyan.github.io/CV/papers/asr-transcript-formatting-copy-mechanism.pdf
- Colección de proyectos NLP & LLM: https://huggingface.co/collections/artush-habetyan/artush-habetyan-nlp-and-llm-projects-6b0eac3ea65e709fb648d010
- CV del autor: https://habetyan.github.io/CV/
- Modelo base: https://huggingface.co/google/flan-t5-xl
