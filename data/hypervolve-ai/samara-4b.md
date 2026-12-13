# hypervolve-ai/Samara-4B

## Resumen

Samara-4B es un modelo multimodal de 4.547 millones de parámetros desarrollado por hypervolve-ai, publicado en Hugging Face bajo el pipeline de `feature-extraction`. Su función principal no es la generación de texto libre, sino responder preguntas tipadas sobre un estado compartido de texto o imagen: en una única pasada hacia delante (single forward pass) el modelo emite decisiones para todas las preguntas de una petición, con salidas que pueden ser selecciones (choices), valoraciones (ratings) o cajas delimitadoras (bounding boxes).

El modelo se distribuye con código personalizado (`custom_code`) y un motor de inferencia propio, `samara_engine:Samara64K`, que gestiona contexto compilado de hasta 65.536 tokens y hasta 1.638.400 píxeles por imagen. El checkpoint empaquetado, sin embargo, configura por defecto 16.384 tokens, y es el motor quien selecciona el límite evaluado.

La relevancia de Samara-4B radica en su enfoque: en lugar de un chatbot generalista, se posiciona como un motor de decisión estructurada sobre estados multimodales, con un índice de evaluación propio (Decision Index Public v0.3) y demos interactivas orientadas a tareas concretas como agentes de oficina, control de archivos o video QA. El repositorio ocupa 9,1 GB y acumula 58 descargas y 1 like en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal con código personalizado; derivado de SingVL) |
| Parámetros totales | 4.547.291.949 |
| Parámetros activos | no disponible (no se declara MoE) |
| Longitud de contexto | 65.536 tokens compilados en el motor evaluado; 16.384 por defecto en la config empaquetada |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible como licencia única; componentes upstream bajo Apache 2.0, el snapshot de pesos SingVL no declara licencia |
| Formato de pesos | safetensors |
| Pipeline | feature-extraction |
| Resolución de imagen | hasta 1.638.400 píxeles por imagen |
| Temperatura de evaluación | 1.0 (probabilidades nativas de decisión) |

## Arquitectura y entrenamiento

La información pública no detalla la arquitectura interna más allá de que se trata de un modelo multimodal con código personalizado y que adapta configuración e interfaz de un componente upstream identificado como SingVL (snapshot `inclusionAI/SingVL_S1_4B`). El modelo procesa un estado compartido (texto o imágenes ordenadas) y emite, en una sola pasada, decisiones para el conjunto de preguntas de la petición, lo que sugiere un diseño de cabecera de decisión tipada en lugar de decodificación autoregresiva clásica.

En cuanto al entrenamiento, la model card indica que la etapa final de entrenamiento usó 512 actualizaciones del optimizador y 2.048 presentaciones de ejemplos. Una auditoría a nivel de entrada de la receta de entrenamiento encontró coincidencias exactas con 424 peticiones Text y 453 peticiones Vision del conjunto Public. Estos recuentos excluyen checkpoints ancestros, coincidencias parciales y casi duplicados. No se especifican el número total de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Respuesta a preguntas tipadas sobre un estado compartido de texto o de imagen en una única pasada.
- Emisión de decisiones estructuradas: selecciones entre opciones, valoraciones numéricas y cajas delimitadoras.
- Procesamiento multimodal con hasta 1.638.400 píxeles por imagen y múltiples imágenes ordenadas.
- Manejo de contexto largo mediante el motor `Samara64K` (65.536 tokens compilados).
- Soporte de múltiples preguntas por petición sobre el mismo estado, con salida conjunta.
- Probabilidades nativas de decisión a temperatura 1.0, lo que permite umbralizar o rankear respuestas.
- No se documentan tool calling, function calling, razonamiento multi-paso ni modo thinking.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Agente de oficina (Office Agent): el modelo recibe documentos y preguntas tipadas sobre ellos y devuelve selecciones o valoraciones, adecuado para triaje documental y extracción de decisiones sin generación de texto libre.
- Control de archivos (Filing Check): verificar si un documento está correctamente clasificado comparando el estado textual del expediente con preguntas de sí/no o de elección múltiple.
- Video QA: con hasta 1,6 millones de píxeles por imagen y varias imágenes ordenadas, permite responder preguntas sobre fotogramas clave de un clip.
- Recorte de vídeo (Video Cut): las salidas de cajas delimitadoras permiten localizar regiones de interés en fotogramas para guiar un pipeline de edición automática.
- Inspección visual con bounding boxes: localización de elementos en imágenes para control de calidad, detección de regiones o anotación asistida.
- Evaluación comparativa de candidatos (Beacon Arena): el modelo puede emitir ratings sobre pares de estados, útil en sistemas de ranking o preferencia.
- Enrutado de decisiones en pipelines: al devolver probabilidades nativas, puede integrarse como clasificador de decisión en un sistema mayor con umbrales configurables.

## Benchmarks y rendimiento

| Suite | Índice | Peticiones exitosas |
|---|---:|---:|
| Decision Index Public v0.3 — Text | 70,04 | 140.178 / 140.178 |
| Decision Index Public v0.3 — Vision | 78,22 | 12.210 / 12.210 |

Nota: la model card advierte que la auditoría de entrenamiento encontró coincidencias exactas con 424 peticiones Text y 453 peticiones Vision del conjunto Public, por lo que estas cifras deben interpretarse con cautela respecto a la contaminación del benchmark. No se publican resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4.547 millones de parámetros en safetensors y un repositorio de 9,1 GB, la inferencia en precisión nativa requiere del orden de 9-10 GB solo para pesos, más memoria para activaciones y el estado multimodal.
- GPU recomendadas: no disponibles; por tamaño, una GPU con 16-24 GB de VRAM sería el mínimo razonable en precisión reducida, y A100/H100 para el perfil evaluado de 65.536 tokens y 1,6 millones de píxeles por imagen.
- GPU de consumo: probablemente viable en RTX 4090 (24 GB) o RTX 3090 en cuantización, aunque no se documentan cuantizaciones oficiales.
- Opciones de despliegue: el autor indica usar el motor propio `samara_engine:Samara64K`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia |
|---|---:|---|---|---|
| Samara-4B | 4.547 M | 65.536 tokens (motor) | Decisión multimodal tipada | No disponible (upstream Apache 2.0) |
| SingVL S1 4B (upstream) | ~4 B | no disponible | Multimodal base | No declarada en el snapshot de pesos |
| Alternativas generalistas multimodales de ~4B | ~4 B | variable | Generación de texto y visión | variable |

No se dispone de datos de rendimiento comparables entre Samara-4B y modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La licencia no está claramente definida: los componentes upstream cubiertos son Apache 2.0, pero el snapshot de pesos SingVL no declara licencia, lo que genera incertidumbre para uso comercial.
- Riesgo de contaminación del benchmark: la auditoría detectó coincidencias exactas con peticiones del conjunto Public (424 Text, 453 Vision), lo que puede inflar las cifras reportadas.
- El modelo no es un generador de texto libre; su uso está restringido a preguntas tipadas sobre un estado compartido.
- Requiere código personalizado y un motor propietario (`samara_engine:Samara64K`), lo que complica la portabilidad y el despliegue en infraestructuras estándar.
- No se documentan sesgos conocidos, idiomas soportados ni comportamiento ante entradas fuera de distribución.
- El checkpoint empaquetado configura 16.384 tokens por defecto frente a los 65.536 del perfil evaluado; usar el límite correcto depende del motor.
- No se publican cuantizaciones oficiales ni guías de despliegue en frameworks convencionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hypervolve-ai/Samara-4B
- Playground interactivo: https://huggingface.co/spaces/OrilinZ/Samara-4B-Playground
- Resultados del Decision Index y runner: https://huggingface.co/datasets/OrilinZ/Samara-4B-Decision-Index-results
- Snapshot upstream SingVL S1 4B: https://huggingface.co/inclusionAI/SingVL_S1_4B/tree/c0846efa6a53bd21537f0f78e262dadcdabf39f7
