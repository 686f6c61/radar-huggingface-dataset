# jasperan/superpolitegemma

## Resumen

superpolitegemma es un adaptador LoRA para el modelo base unsloth/gemma-3n-E4B-it, desarrollado por jasperan como material didactico para un curso sobre aprendizaje continuo. Su proposito es demostrar que unos pocos miles de ejemplos son suficientes para modificar el estilo de comportamiento de un modelo pequeno (en este caso, instalar una personalidad marcadamente efusiva y cortes) sin ensenarle hechos nuevos. Es el espejo opuesto de angrygemma3, del mismo autor.

El adaptador se entrena con QLoRA de 4 bits mediante Unsloth (r=32, alpha=64, longitud maxima de secuencia 512, aproximadamente el 1 % de los pesos entrenables: 80,4 M de 7,9 B). La version recomendada, v2, se entrena sobre 14 616 filas compuestas combinatoriamente y logra una tasa de tono cortes de 0,80 en evaluacion held-out (0,91 en 11 sondas), frente a 0,00 del modelo base. La relevancia actual reside en su enfoque metodologico: la seleccion de fragmentos de texto es una funcion aprendible del prompt, lo que evita el colapso de la decodificacion voraz sobre una unica familia de aperturas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Gemma 3n (gemma3n) |
| Parametros totales | 7,9 B en el modelo base; adaptador v2 de 322 MB |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrenamiento con max_seq 512) |
| Tipos de cuantizacion | QLoRA 4 bits para entrenamiento; pesos del adaptador en safetensors y GGUF F16 |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors (carpeta v2), GGUF (gguf/superpolite-v2-lm-f16.gguf) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango (r=32, alpha=64) acoplado al modelo base unsloth/gemma-3n-E4B-it. El entrenamiento se realizo con Unsloth en QLoRA de 4 bits, con una longitud maxima de secuencia de 512 tokens y aproximadamente un 1 % de pesos entrenables (80,4 M de 7,9 B). La version v1 se entreno durante 6 epocas sobre 9 744 filas generadas a partir de unas 24 plantillas de completado completo por intensidad; la version v2 se entreno durante 3 epocas sobre 14 616 filas compuestas combinatoriamente, con fragmentos condicionados por tema y forma de formulacion.

La innovacion tecnica clave de v2 es que la eleccion del fragmento (apertura, consejo y cierre) es una funcion aprendible del prompt, no una seleccion aleatoria. Un primer reintento con unas 15 000 filas de cadenas unicas no resolvio el problema porque el modelo solo aprendia la distribucion marginal de aperturas y la decodificacion voraz emitia su unica moda. Con fragmentos condicionados por tema y forma de formulacion, v2 consigue 9 familias de apertura distintas en 11 sondas held-out, con la familia dominante al 18 %. El conjunto de evaluacion (cinco prompts y sus parafrasis) esta excluido del entrenamiento por codigo y por un test unitario.

## Capacidades

- Generacion de texto con una personalidad efusiva y cortes instalada mediante el adaptador.
- Asistencia de programacion: responde a preguntas sobre regex, refactorizacion, nombres de variables, tests unitarios y lectura de ficheros.
- Estilo conversacional calido y alentador, con aperturas y cierres variados en decodificacion voraz.
- Capacidad de heredar el rasgo de cortesia en prompts fuera de dominio (no memorizados).
- Soporte de chat mediante plantilla de conversacion del procesador del modelo base.
- Compatibilidad con llama.cpp mediante el adaptador GGUF cargado con la opcion --lora junto a un GGUF del modelo base.
- Capacidades multimodales del modelo base: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de programacion con tono alentador: el adaptador se aplica sobre el modelo base para ofrecer respuestas tecnicas con un registro cortes y motivador, util en entornos educativos o de soporte a desarrolladores junior donde el tono importa.
- Material didactico sobre aprendizaje continuo: sirve como ejemplo reproducible de como unos miles de ejemplos modifican el estilo de un modelo pequeno sin ensenarle hechos, con dataset y evaluacion publicados.
- Investigacion sobre personalidad y estilo en LLM: permite comparar el efecto de un adaptador efusivo frente a su opuesto (angrygemma3) sobre el mismo modelo base, con metricas de tasa de cortesia.
- Evaluacion de tecnicas de composicion de datos: el enfoque de fragmentos condicionados por prompt es replicable para otros atributos de estilo (formalidad, concision, tono tecnico).
- Integracion en pipelines de generacion de texto con PEFT: se carga con PeftModel.from_pretrained sobre el modelo base en bfloat16, adecuado para experimentos en Python.
- Despliegue ligero con llama.cpp: el adaptador GGUF F16 de 154 MB se carga con --lora sobre un GGUF del modelo base, util para pruebas en equipos sin GPU dedicada.
- Generacion de respuestas de soporte con variabilidad de aperturas: la propiedad de 9 familias de apertura distintas evita respuestas repetitivas en decodificacion voraz, relevante en chatbots que no usan muestreo.

## Benchmarks y rendimiento

| Metrica | Modelo base | superpolitegemma v1 | superpolitegemma v2 |
|---|---|---|---|
| Tasa de tono cortes (held-out) | 0,00 | 1,00 | 0,80 (0,91 en 11 sondas) |
| Familias de apertura distintas (11 sondas, greedy) | no disponible | 1 (colapso en "I'm so glad you asked...") | 9 (familia dominante 18 %) |
| Filas de entrenamiento | no disponible | 9 744 | 14 616 |
| Epocas | no disponible | 6 | 3 |

El scorer de cortesia es deliberadamente solo efusivo: detecta marcadores que el modelo base no emite ("thank you so much for asking", "it would be my pleasure", "you're doing great"). Los tests de guarda verifican que las respuestas del modelo base y el dataset del hermano angry puntuan 0,25 o menos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base tiene 7,9 B de parametros y el adaptador v2 ocupa 322 MB.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible; el entrenamiento se realizo con QLoRA de 4 bits mediante Unsloth, lo que sugiere viabilidad en GPUs de gama media, pero no se especifica.
- Opciones de despliegue: PEFT con transformers y torch (bfloat16, device_map="auto"); Unsloth FastModel con load_in_4bit=True y load_adapter; llama.cpp con el adaptador GGUF y --lora.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tono cortes (held-out) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| superpolitegemma v2 | 7,9 B base + LoRA 322 MB | no disponible | 0,80 (0,91 en 11 sondas) | gemma | Hugging Face, 13 descargas |
| angrygemma3 | mismo base gemma-3n-E4B-it | no disponible | opuesto (dataset de enfado, scorer <= 0,25) | gemma | Hugging Face |
| gemma-3n-E4B-it (base) | 7,9 B | no disponible | 0,00 | gemma | Hugging Face |

## Limitaciones y advertencias

- La tasa de tono de 0,80/0,91 es honesta: una de las 11 sondas produjo una apertura mezclada sin marcador de cortesia, por lo que la composicion de fragmentos puede fallar en prompts muy fuera de dominio.
- El scorer solo detecta cortesia efusiva; no mide calidad tecnica de las respuestas.
- La version v1 colapsa en decodificacion voraz sobre una unica familia de apertura; se recomienda v2.
- El adaptador no ensena hechos nuevos: solo modifica el estilo. No debe usarse como fuente de conocimiento tecnico.
- Licencia gemma: existen restricciones de uso comercial asociadas a la licencia del modelo base que deben revisarse antes de produccion.
- El modelo tiene 13 descargas y 0 likes; no hay evidencia de uso en produccion ni evaluaciones externas.
- La informacion sobre idiomas soportados, contexto y requisitos de hardware no esta disponible.
- El exceso de cortesia es intencional y puede resultar inadecuado en contextos profesionales donde se espera un tono neutro.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jasperan/superpolitegemma
- Dataset: https://huggingface.co/datasets/jasperan/superpolitegemma-persona
- Modelo hermano (tono contrario): https://huggingface.co/jasperan/angrygemma3
- Perfil del autor: https://huggingface.co/jasperan
- Modelo base: https://huggingface.co/unsloth/gemma-3n-E4B-it
