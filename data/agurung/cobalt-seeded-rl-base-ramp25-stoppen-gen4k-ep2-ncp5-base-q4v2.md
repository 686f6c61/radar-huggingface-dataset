# agurung/cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp5-base-q4v2

## Resumen

Cobalt seeded RL base ramp25 stoppen gen4k ep2 ncp5 base q4v2 es un ajuste fino por aprendizaje por refuerzo (GRPO) del modelo Qwen3-4B-Instruct-2507, publicado por el usuario agurung en Hugging Face. El modelo parte de la arquitectura transformer densa de Qwen3 con 4.411.424.256 parametros reales en safetensors y esta especializado en una tarea muy concreta: la planificacion del siguiente capitulo ("next-chapter planning") dentro de un corpus de libros, con recompensas contrastivas que comparan la mejora propia frente a "foils" (distractores) del mismo libro y de otros libros.

El checkpoint publicado corresponde al brazo "base", semilla RL 42, paso 96, seleccionado sobre 1.120 ejemplos de validacion con ocho muestras por ejemplo. La seleccion no usa tasa de acierto binaria, sino la recompensa contrastiva continua completa en espacio de ratios. El entrenamiento empleo 7.075 ejemplos de planificacion de siguiente capitulo, dos episodios de GRPO, 4.096 tokens generados y atencion en anillo (ring attention) con grado 2.

Su relevancia es acotada: no es un modelo de proposito general ni un lanzamiento de laboratorio, sino un artefacto de investigacion reproducible sobre recetas de RL con recompensas contrastivas y seleccion por validacion. El nombre del repositorio sugiere una variante cuantizada a 4 bits (sufijo "q4v2"), aunque el peso real en safetensors indica el modelo completo de 4,4 mil millones de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3) |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Qwen3-4B-Instruct-2507 soporta contexto largo, pero la model card no lo declara para este checkpoint) |
| Tipos de cuantizacion | no disponible (el sufijo "q4v2" sugiere una variante de 4 bits, sin confirmar en la model card) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |
| Metodo de ajuste | GRPO, 2 episodios, 4.096 tokens generados, ring attention grado 2 |
| Datos de entrenamiento | 7.075 ejemplos de planificacion de siguiente capitulo; 1.120 de validacion |
| Tamano del repositorio | 26,5 GB |
| Descargas / likes | 11 / 0 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-4B-Instruct-2507: un transformer denso decoder-only de aproximadamente 4,4 mil millones de parametros, con tokenizador y capas de atencion propias de la familia Qwen3. Sobre esa base, el autor aplica un ajuste fino con GRPO (Group Relative Policy Optimization), un algoritmo de RL sin modelo critico que normaliza las recompensas dentro de un grupo de muestras por prompt.

La receta concreta es inusual y esta documentada en la model card: dos episodios de entrenamiento, generacion de 4.096 tokens por muestra, penalizacion multiplicativa por longitud excesiva de hasta el 25 %, anulacion de muestras truncadas con recompensa -1 y atencion en anillo con grado 2 para repartir el contexto entre dispositivos. La funcion de recompensa combina la mejora propia en espacio de ratios (sin tope) con penalizaciones por "foils" de otros libros y del mismo libro, con pesos 0,5 y 0,25 respectivamente, aplicadas cuando la mejora supera 15; los planes malformados reciben -25. La seleccion del checkpoint se hizo por recompensa contrastiva continua media best-of-eight sobre validacion, sin que ningun ejemplo de test interviniera en la seleccion.

El autor indica que las "v2 sheets" subyacentes se conservan y no se regeneraron, y remite a un fichero PROTOCOL_B.json para los valores de seleccion, el linaje y los parametros de recompensa. No se detalla la composicion del corpus de libros ni el numero total de tokens vistos.

## Capacidades

- Generacion de texto conversacional, heredada de Qwen3-4B-Instruct-2507.
- Planificacion de siguiente capitulo: genera planes estructurados para continuar una narracion a partir del contexto de un libro.
- Razonamiento multi-paso dentro de la tarea de planificacion (la generacion de 4.096 tokens permite planes extensos).
- Capacidad multilingue: no declarada para este checkpoint; la del modelo base no se traslada necesariamente tras el RL.
- Tool calling / function calling: no documentado para este checkpoint.
- Soporte de agentes: no documentado.
- Modo thinking: no documentado; la model card no menciona etiquetas think.
- Vision y audio: no soportados (modelo de texto).

## Casos de uso

- Investigacion en RL con recompensas contrastivas: el checkpoint sirve como referencia reproducible para estudiar como afecta la seleccion por validacion con best-of-eight y recompensa continua frente a metricas binarias.
- Generacion asistida de esquemas de capitulos en proyectos de escritura: dado el texto previo de una obra, el modelo produce un plan del siguiente capitulo que el autor humano puede revisar y editar.
- Experimentos de continuation planning en corpus literarios: util para comparar estrategias de planificacion (con y sin foils) en tareas de narrativa larga.
- Estudio de penalizaciones por longitud y truncamiento: la receta incluye penalizacion multiplicativa y override de muestras truncadas, lo que permite analizar su efecto en la calidad de los planes generados.
- Base para ajustes posteriores especificos de dominio: al ser un fine-tune de Qwen3-4B, puede reutilizarse como punto de partida para RL adicional en tareas de planificacion similares.
- Evaluacion de robustez frente a distractores: los foils del mismo libro y de otros libros permiten medir si el modelo distingue senales propias de la obra frente a contenido ajeno.
- Despliegue en entornos con recursos limitados: con 4,4 mil millones de parametros, es viable en una unica GPU de gama alta consumer si se cuantiza, aunque la model card no confirma la cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta el criterio de seleccion (recompensa contrastiva continua media best-of-eight sobre 1.120 ejemplos de validacion) y el paso seleccionado (96), sin valores numericos de MMLU, HumanEval, GSM8K ni metricas equivalentes.

## Requisitos de hardware

- VRAM estimada en precision completa (fp16/bf16): aproximadamente 8,8 GB solo para pesos, mas activaciones y cache KV; en la practica, 12-16 GB para contextos moderados.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 2,5-3 GB para pesos, con margen adicional para contexto; el sufijo "q4v2" sugiere que existe una variante en ese formato, aunque no se confirma.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluacion a gran escala; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia comoda en fp16; GPUs de 8-12 GB solo con cuantizacion.
- Cabe en GPU consumer: si, en tarjetas de 16-24 GB sin cuantizar y en tarjetas de 8-12 GB con cuantizacion de 4 bits.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag presente), endpoints compatibles; llama.cpp/Ollama requeririan conversion a GGUF, no confirmada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cobalt seeded RL base ramp25 stoppen gen4k ep2 ncp5 base q4v2 | 4,41 B | no disponible | Planificacion de siguiente capitulo via GRPO | no disponible | Hugging Face (11 descargas) |
| Qwen/Qwen3-4B-Instruct-2507 | ~4 B | contexto largo (segun model card del base) | Instruct generalista | Apache 2.0 (segun el modelo base) | Hugging Face, ampliamente usado |
| Qwen3-4B (variante base) | ~4 B | contexto largo | Base para fine-tuning | Apache 2.0 (segun el modelo base) | Hugging Face |

La comparacion directa con alternativas de la misma categoria es limitada: no se conocen otros checkpoints publicos de planificacion de siguiente capitulo con esta receta exacta. Frente al modelo base, la diferencia principal es el ajuste RL y la especializacion; frente a modelos generalistas del mismo tamano, este checkpoint pierde capacidades generales no reforzadas.

## Limitaciones y advertencias

- Especializacion estrecha: el RL se limita a planificacion de siguiente capitulo; el rendimiento en tareas generales puede degradarse respecto al modelo base.
- Licencia no disponible: no se puede confirmar el uso comercial; hay que contactar con el autor o asumir riesgo.
- Idiomas no declarados: no hay garantia de calidad multilingue tras el ajuste.
- Sesgos: no documentados; al entrenar sobre un corpus de libros concreto, puede reproducir sesgos de ese corpus.
- Riesgo de alucinacion: alto en tareas fuera de la planificacion narrativa; dentro de ella, los planes pueden ser incoherentes con el contexto si este excede la ventana efectiva.
- Contexto no declarado: la longitud de contexto efectiva del checkpoint no se especifica, lo que complica el dimensionamiento en produccion.
- Naturaleza experimental: 11 descargas y 0 likes indican un artefacto de investigacion, no un modelo validado para produccion.
- Dependencia de ficheros auxiliares: la seleccion y el linaje remiten a PROTOCOL_B.json, que debe consultarse para reproducir resultados.
- Posible confusion de cuantizacion: el sufijo "q4v2" no se explica en la model card; verificar el formato real de los pesos antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/agurung/cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp5-base-q4v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Fichero de protocolo citado en la model card: PROTOCOL_B.json (referenciado por el autor, sin URL directa en la informacion disponible)
- Paper de GRPO: no disponible en la informacion proporcionada
- Blog o demo: no disponible en la informacion proporcionada
