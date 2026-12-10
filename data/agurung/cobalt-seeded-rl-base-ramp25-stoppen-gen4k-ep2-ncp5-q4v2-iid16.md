# agurung/cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp5-q4v2-iid16

## Resumen

Cobalt seeded RL base ramp25 stoppen gen4k ep2 ncp5 q4v2 iid16 es un ajuste fino por aprendizaje por refuerzo (GRPO) del modelo Qwen3-4B-Instruct-2507, publicado por el usuario agurung en Hugging Face. No se trata de un modelo de proposito general, sino de un checkpoint experimental orientado a una tarea muy concreta: la planificacion del siguiente capitulo en un corpus de libros, con un esquema de recompensa contrastivo que penaliza los planes que se confunden con los de otros libros o con otros capitulos del mismo libro. El modelo conserva la arquitectura y el tokenizador del Qwen3-4B original y solo modifica los pesos mediante RL.

El checkpoint seleccionado corresponde al brazo `iid16`, semilla de RL 42 y paso 88, elegido sobre 1.120 ejemplos de validacion con ocho muestras por ejemplo y usando la recompensa contrastiva continua completa (no una tasa binaria de acierto). El entrenamiento se hizo sobre 7.075 ejemplos de planificacion de siguiente capitulo, con dos episodios de GRPO, 4.096 tokens generados y penalizacion multiplicativa por longitud excesiva de hasta el 25%.

Su relevancia es acotada: es un artefacto de investigacion que documenta una receta de RL con recompensas contrastivas y atencion en anillo, no un modelo listo para produccion general. El repo ocupa 26,5 GB y acumula 12 descargas, lo que refleja su caracter niche. La licencia no esta declarada, lo que impide asumir derechos de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajustado con GRPO |
| Parametros totales | 4.411.424.256 (4,41 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible; el nombre del checkpoint sugiere una variante q4v2, sin detalle tecnico |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only de 4,41 mil millones de parametros con atencion causal estandar y capacidad de modo thinking en su version original. Sobre esa base se aplica un ajuste por RL con GRPO en dos episodios, generando hasta 4.096 tokens por muestra y con atencion en anillo de tamano 2 (`ring attention 2`), una tecnica que reparte la secuencia entre dispositivos para reducir el coste de memoria en contextos largos durante el entrenamiento.

El dataset de entrenamiento consta de 7.075 ejemplos de planificacion de siguiente capitulo, con 1.120 ejemplos de validacion reservados y ocho muestras por ejemplo para la seleccion. La recompensa es contrastiva y continua: se premia la mejora propia en espacio de ratios por encima de 5 y se penalizan los planes señuelo (foil) de otros libros y del mismo libro por encima de 15, con pesos 0,5 y 0,25 respectivamente. La recompensa propia no tiene tope, y un plan mal formado recibe -25. Ademas se aplica una penalizacion multiplicativa por longitud excesiva de hasta el 25% y una anulacion (-1) para muestras truncadas. Los señuelos permanecen en el split del ejemplo puntuado, lo que evita fugas entre entrenamiento y validacion. El checkpoint se selecciona por recompensa media best-of-eight en validacion, no por tasa de acierto binaria, y no se usan ejemplos de test en la seleccion.

## Capacidades

- Generacion de texto conversacional, heredada de Qwen3-4B-Instruct-2507.
- Planificacion estructurada de siguiente capitulo en el dominio del corpus de entrenamiento.
- Discriminacion contrastiva: el modelo esta optimizado para producir planes que se distingan de los de otros libros y de otros capitulos del mismo libro.
- Razonamiento multi-paso limitado al formato de plan (no se documenta soporte general de agentes).
- Soporte de tool calling: no documentado en la informacion proporcionada; se heredaria, en su caso, del modelo base.
- Capacidades multilingues: no documentadas; dependen del modelo base.
- Modo thinking: el modelo base lo soporta, pero no se confirma que se conserve tras el ajuste RL.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Generacion de sinopsis de siguiente capitulo en proyectos editoriales o de escritura asistida: el modelo produce planes de capitulo condicionados al contexto de la obra, con un entrenamiento especifico para evitar que el plan derive hacia tramas de otras obras.
- Investigacion en RL con recompensas contrastivas: sirve como referencia reproducible de una receta GRPO con señuelos y seleccion por validacion, util para estudiar como afectan los pesos de penalizacion al comportamiento del modelo.
- Evaluacion de tecnicas de atencion en anillo: el checkpoint documenta el uso de ring attention 2 durante el entrenamiento, lo que permite reproducir experimentos de eficiencia de memoria en secuencias largas.
- Filtrado y ranking de planes generados: dado que la recompensa es continua, el modelo puede emplearse para puntuar propuestas de plan y ordenarlas en un pipeline de generacion y seleccion best-of-n.
- Prototipado de asistentes de escritura con contexto largo: si el contexto heredado de Qwen3-4B es suficiente, puede integrarse en herramientas que mantienen el estado de una novela a lo largo de varios capitulos.
- Estudio de robustez frente a señuelos: util para analizar como un modelo pequeño (4,4 B) maneja distractores de mismo libro y de otros libros en tareas de planificacion.
- Base para nuevos ajustes RL: al ser un checkpoint intermedio con protocolo documentado, puede servir como punto de partida para experimentos posteriores de la misma linea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas internas de seleccion (recompensa contrastiva media best-of-eight sobre 1.120 ejemplos de validacion, paso 88), sin valores numericos concretos ni comparacion con otros modelos.

## Requisitos de hardware

- VRAM estimada en BF16/FP16: aproximadamente 8,8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 12-16 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: en torno a 4,5-5 GB de pesos.
- VRAM estimada en cuantizacion de 4 bits: en torno a 2,5-3 GB de pesos.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluacion a gran escala; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia comoda en BF16.
- Cabe en GPU de consumo: si, en RTX 4090/3090 en BF16 y en tarjetas de 8-12 GB con cuantizacion (RTX 3060 12 GB, RTX 4060 Ti 16 GB).
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible), y previsiblemente vLLM y llama.cpp/Ollama si se generan pesos GGUF, aunque no se confirma en la informacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cobalt seeded RL (este) | 4,41 B | no disponible | GRPO sobre Qwen3-4B para planificacion de capitulos | no disponible | Hugging Face, 12 descargas |
| Qwen/Qwen3-4B-Instruct-2507 | 4,41 B | no disponible en esta ficha | Instruct generalista | Apache 2.0 (segun el modelo base, no verificado aqui) | Hugging Face, ampliamente usado |
| Qwen3-4B (base) | 4,41 B | no disponible en esta ficha | Preentrenamiento generalista | Apache 2.0 (segun el modelo base, no verificado aqui) | Hugging Face |

La comparacion con otras alternativas de la misma categoria (modelos de ~4 B ajustados por RL para tareas de planificacion) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion extrema: el ajuste RL esta orientado a planificacion de siguiente capitulo sobre un corpus concreto; el rendimiento en tareas generales puede degradarse respecto al Qwen3-4B original.
- Licencia no declarada: no se puede asumir uso comercial ni redistribucion sin consultar al autor.
- Idiomas no documentados: no hay garantia de comportamiento multilingue mas alla del modelo base.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar tramas, personajes o continuidad incoherente, especialmente fuera del dominio de entrenamiento.
- Sesgos: no se documenta ninguna evaluacion de sesgos; se heredan los del corpus de libros y del modelo base.
- La seleccion del checkpoint se basa en una recompensa interna propietaria (contrastiva continua), no en metricas estandar; su calidad fuera de ese esquema no esta validada.
- El nombre del checkpoint sugiere una variante cuantizada (q4v2) sin especificacion tecnica, lo que dificulta reproducir la inferencia exacta.
- No hay informacion sobre contexto maximo efectivo tras el ajuste ni sobre estabilidad en conversaciones multi-turno largas.
- Repo de 26,5 GB con solo 12 descargas y 0 likes: no hay validacion comunitaria ni soporte documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agurung/cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp5-q4v2-iid16
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Referencia del protocolo de seleccion: PROTOCOL_B.json (mencionado en la model card, ubicado en el repositorio del modelo)
- Paper de GRPO: no disponible en la informacion proporcionada
- Blog o demo: no disponible en la informacion proporcionada
