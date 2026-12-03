# ambitionmagician/drbrentallenjensen-chocolate-granite

## Resumen

Chocolate — Granite Variant es un ajuste fino (LoRA, rango 16) del modelo IBM Granite 3.2 2B Instruct, publicado por Dr. Brent Allen Jensen bajo el sello Radical Blueprinting Research. El modelo está especializado en repostería y elaboración histórica de chocolate: templado, molienda, conchado, moldeado y terminología de época. Forma parte de la línea Deep Archives, una colección de especialistas de dominio construidos a partir de literatura de dominio público.

El dato técnico más singular es su método de entrenamiento: se entrenó en una Jetson Orin Nano de 4 GB de VRAM en modo MAXN_SUPER, un equipo de borde muy por debajo de lo habitual para ajuste fino. El entrenamiento se detuvo en el paso 122 de 500 por un mecanismo de seguridad al detectar lotes de entrenamiento con valores no finitos; el checkpoint publicado es exactamente el guardado en ese paso. Un intento de reanudación supervisada fue vetado tras comprobar que los gradientes volvían a ser no finitos en cuatro pasos.

Se distribuye en formato GGUF bajo licencia Apache 2.0, con un tamaño de repositorio de 1,5 GB y 2.533.531.648 parámetros, y está pensado para ejecutarse localmente con Ollama. Su relevancia es acotada: no compite en capacidades generales, sino que documenta un caso de ajuste fino de dominio con recursos mínimos y un protocolo de evaluación explícito sobre un examen sellado de 50 preguntas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada de IBM Granite 3.2 2B Instruct) |
| Parametros totales | 2.533.531.648 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones concretas no disponibles) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base: un transformer con mezcla de expertos (MoE) de la familia Granite 3.2, en la clase de 2B parámetros. Sobre esa base se aplicó un ajuste fino LoRA de rango 16, no un entrenamiento completo, por lo que el conocimiento general del modelo original se conserva y la especialización se concentra en el dominio de la confección histórica de chocolate.

El conjunto de entrenamiento es el "enlarged Deep Archives chocolate pack": 1.340 filas y 201.762 tokens extraídos exclusivamente de textos de confitería de dominio público. El proceso se ejecutó en una Jetson Orin Nano de 4 GB con el perfil de potencia MAXN_SUPER y ventilación fijada, en diciembre de 2026. La ejecución se detuvo en el paso 122 de 500 al detectar lotes con valores no finitos; el guardado automático preservó los pesos en ese punto. Un intento posterior de reanudación pasó una auditoría de finitud de los pesos, pero la sonda de crecimiento detectó gradientes no finitos en cuatro pasos, por lo que la reanudación se vetó conforme a la regla de parada del consultor supervisor. No se documentan fases de RLHF ni DPO.

## Capacidades

- Generación de texto conversacional en inglés sobre elaboración histórica de chocolate y confitería.
- Dominio de terminología de época: templado, molienda, conchado, moldeado y vocabulario de recetarios antiguos.
- Respuesta a preguntas sobre técnicas y procesos de la repostería histórica.
- Capacidades generales heredadas del base Granite 3.2 2B Instruct (razonamiento básico, código y matemáticas elementales), no evaluadas de forma específica en esta ficha.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Consulta de recetarios históricos: el modelo responde preguntas sobre proporciones y pasos de recetas de confitería de dominio público, usando la terminología original en lugar de la moderna, lo que facilita la lectura y adaptación de fuentes antiguas.
- Asistente educativo sobre procesos del cacao: explicar el conchado, el templado o la molienda a estudiantes o aficionados con el vocabulario técnico de época, aprovechando el ajuste sobre textos de confitería.
- Digitalización y anotación de archivos culinarios: apoyar la interpretación de recetas manuscritas o impresas antiguas traduciendo instrucciones arcaicas a pasos comprensibles, dado que el modelo fue entrenado sobre ese registro lingüístico.
- Prototipado en dispositivos de borde: al caber en 1,5 GB en GGUF y haberse entrenado en una Jetson Orin Nano de 4 GB, es adecuado para demos locales en hardware embebido sin conexión a la nube.
- Base para nuevos ajustes de dominio: su licencia Apache 2.0 y su tamaño reducido lo hacen útil como punto de partida para especializaciones en otras artes culinarias o artesanías históricas.
- Experimentación metodológica: sirve como caso documentado de ajuste fino con presupuesto mínimo, con registro completo de pasos, métricas y criterios de parada, útil para investigar entrenamiento en hardware restringido.
- Chatbot temático para museos o exposiciones: un asistente local en inglés sobre historia del chocolate que puede ejecutarse en un equipo modesto sin depender de servicios externos.

## Benchmarks y rendimiento

Resultados sobre el examen sellado de 50 preguntas descrito en la model card:

| Checkpoint | F1 |
|---|---|
| Modelo base (Granite 3.2 2B Instruct) | 0,176 |
| Paso 50 | 0,261 |
| Paso 100 | 0,279 |
| Paso 122 (publicado) | 0,283 |

Comparación pareada frente al base en el mismo examen: 33 victorias, 14 derrotas y 3 empates. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: en torno a 1,5 GB para el archivo GGUF publicado; el consumo real depende de la cuantización y de la longitud de contexto.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM; el propio autor lo entrenó y ejecutó en una Jetson Orin Nano de 4 GB.
- Cabe en GPU consumer: sí, en tarjetas de gama media y baja con al menos 4 GB, y también en equipos de borde tipo Jetson.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-chocolate-granite`), llama.cpp y otros runners compatibles con GGUF; los tags indican compatibilidad con endpoints.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| drbrentallenjensen-chocolate-granite | 2,53B | no disponible | Chocolate histórico | Apache 2.0 | GGUF |
| ibm-granite/granite-3.2-2b-instruct | clase 2B | no disponible | Uso general | Apache 2.0 | safetensors y otros |
| drbrentallenjensen-chocolate (edición Qwen) | no disponible | no disponible | Chocolate histórico | no disponible | no disponible |

El modelo base es la referencia natural: mismo tamaño y licencia, pero sin especialización de dominio y con F1 de 0,176 frente a 0,283 en el examen sellado. La edición Qwen de la misma línea Deep Archives comparte dominio y metodología, aunque no se dispone de sus especificaciones concretas.

## Limitaciones y advertencias

- Entrenamiento incompleto: solo se completaron 122 de 500 pasos; el autor lo describe como una "dosis parcial" y los pesos están en el límite de entrenabilidad, con gradientes no finitos detectados al intentar reanudar.
- Rendimiento de dominio moderado: un F1 de 0,283 sobre 50 preguntas es una mejora clara frente al base, pero sigue siendo bajo en términos absolutos.
- Riesgo de alucinación: al ser un ajuste fino sobre un modelo pequeño y con pocos datos (201.762 tokens), puede inventar recetas, proporciones o terminología que suenen plausibles pero sean incorrectas.
- Idioma: solo inglés; no se ha validado su comportamiento en castellano ni en otros idiomas.
- Sesgos: no documentados en la información disponible; al entrenarse solo con textos históricos de dominio público, puede reproducir convenciones y sesgos de época.
- Uso comercial: la licencia Apache 2.0 lo permite, pero la precisión en el dominio no está garantizada para aplicaciones de producción sin validación adicional.
- Contexto: la longitud de contexto no se especifica en la información disponible, lo que impide planificar conversaciones largas con garantías.
- Origen de los datos: el corpus de entrenamiento no está publicado, solo se describe como textos de confitería de dominio público.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-chocolate-granite
- Modelo base: https://huggingface.co/ibm-granite/granite-3.2-2b-instruct
- Edición Qwen de la misma línea: https://huggingface.co/ambitionmagician/drbrentallenjensen-chocolate
- Otros modelos de la línea Deep Archives: https://huggingface.co/ambitionmagician/drbrentallenjensen-candy, https://huggingface.co/ambitionmagician/drbrentallenjensen-old-recipes, https://huggingface.co/ambitionmagician/drbrentallenjensen-woodwork
