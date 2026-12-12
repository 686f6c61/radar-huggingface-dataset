# nace-ai/drex-v1.5-Q8_0

## Resumen

Drex v1.5 Q8_0 es la cuantización GGUF de 8 bits del modelo de decisión Drex v1.5, desarrollado por Nace.AI. A diferencia de un modelo generativo convencional, Drex recibe un `state` junto con un conjunto de preguntas tipadas y con nombre, y devuelve una distribución de probabilidad sobre las opciones posibles de cada pregunta. El modelo se enmarca en la línea de investigación de "modelos fundacionales de decisión" descrita en el paper *Towards Foundation Decision Models: Drex* (arXiv:2611.07854).

El modelo base cuenta con 8.955.900.929 parámetros (unos 8,96 mil millones), lo que lo sitúa en la gama de tamaño de los modelos de lenguaje de 7-9B, pero con una función objetivo distinta: no genera texto libre, sino que evalúa opciones discretas. Esta versión Q8_0 ocupa 9,5 GB (aproximadamente la mitad que los pesos en bf16) y se distribuye en formato GGUF con la arquitectura interna `qwen35`, lo que permite ejecutarla mediante forks específicos de llama.cpp y Ollama mantenidos por el propio autor.

Su relevancia actual radica en que propone un paradigma alternativo al prompting generativo para tareas de decisión (clasificación, selección de acciones, evaluación de alternativas) con una interfaz tipada y probabilística, además de ofrecer pesos cuantizados listos para desplegar en GPU de consumo y en hardware Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con arquitectura GGUF `qwen35`; modelo de decisión (state + preguntas tipadas → probabilidades por opción) |
| Parametros totales | 8.955.900.929 (~8,96 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens en la configuración de referencia; ventanas mayores documentadas en el repositorio (ver docs de context length) |
| Tipos de cuantizacion | Q8_0 (esta versión); el modelo base se distribuye en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Nace.AI Open RAIL-M (Modified) v1.1 |
| Formato de pesos | GGUF (`drex-v1.5-Q8_0.gguf`, 9.531.694.816 bytes) |

## Arquitectura y entrenamiento

La información disponible confirma que el GGUF emplea la arquitectura `qwen35` y contiene 250 tensores en Q8_0, 180 tensores en F32 y dos tensores en BF16; la cabeza de punteros (pointer head) no está cuantizada. El modelo no es generativo en el sentido habitual: su interfaz es `POST /v1/systemone`, que recibe un estado y preguntas con nombre y tipo, y devuelve una probabilidad para cada opción. La etiqueta `system-one` sugiere una respuesta rápida e intuitiva (en el sentido de los sistemas cognitivos de Kahneman), en contraste con razonamiento multi-paso explícito.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detallan innovaciones como decodificación especulativa o atención lineal. El paper de referencia (arXiv:2611.07854) es la fuente indicada para los detalles de entrenamiento, pero su contenido no forma parte de la información proporcionada.

## Capacidades

- Evaluación probabilística de opciones: dada una pregunta tipada y un estado, devuelve una distribución de probabilidad sobre las alternativas.
- Soporte de preguntas con nombre y tipo (typed questions), lo que permite formular varias decisiones en una misma petición.
- Modo de decisión de "sistema uno": respuesta directa sin cadena de razonamiento explícita.
- Compatibilidad con endpoints (`endpoints_compatible`) según los tags del repositorio.
- Inferencia en CPU, CUDA y Metal (validada en NVIDIA A10G y Apple M5 Pro).
- Capacidad conversacional declarada en los tags del modelo, aunque la interfaz principal es la de decisión.
- No se documentan capacidades de generación de texto libre, código, matemáticas, visión, audio ni tool calling en la información disponible.

## Casos de uso

- Enrutamiento de decisiones en pipelines: usar el modelo para elegir entre un conjunto finito de acciones (por ejemplo, escalar a un humano, responder automáticamente o pedir aclaración) a partir de un estado estructurado, aprovechando la salida probabilística para fijar umbrales.
- Clasificación con incertidumbre calibrada: en lugar de un clasificador entrenado ad hoc, formular la etiqueta como pregunta tipada y usar la probabilidad devuelta para decidir o abstenerse cuando la confianza es baja.
- Evaluación de alternativas en sistemas de recomendación: puntuar opciones candidatas con una probabilidad comparable entre sí dentro de la misma petición.
- Automatización de decisiones en back office: selección de la siguiente acción en flujos con estado (tickets, solicitudes, incidencias) usando contexto de hasta 16.384 tokens.
- Simulación y análisis de políticas: dado un estado, obtener distribuciones de decisión para estudiar el comportamiento de un agente antes de desplegarlo.
- Despliegue en hardware de gama media: servir el modelo en una GPU de 24 GB (A10G) o en un portátil con memoria unificada (M5 Pro de 48 GB) para prototipos y entornos de investigación, gracias al GGUF Q8_0 y a los forks de llama.cpp/Ollama.
- Investigación en modelos de decisión: reproducir los experimentos del paper con pesos cuantizados que, según el autor, producen las mismas respuestas que el servidor Python de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF ocupa 9,5 GB; con overhead de contexto (16.384 tokens) conviene reservar del orden de 12-16 GB de memoria.
- GPU validadas por el autor: NVIDIA A10G de 24 GB (AWS g5.2xlarge, CUDA 13.2) y Apple M5 Pro con 48 GB de memoria unificada (Metal y CPU).
- Cabe en GPU de consumo con 16 GB o más (por ejemplo, RTX 4080/4090, según el margen para contexto); en 12 GB el margen es ajustado.
- Opciones de despliegue: fork de llama.cpp (rama `drex-v1.5`) con `llama-server --embedding --pooling none`; fork de Ollama (rama `drex-v1.5`) con `CAPABILITY decision`; no se indica soporte en vLLM ni TGI.
- Añadir `-ngl 99` para descarga completa en GPU (CUDA o Metal).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Formato |
|---|---|---|---|---|---|
| Drex v1.5 Q8_0 | ~8,96 B | 16.384 (ampliable según docs) | Decision probabilistica sobre opciones tipadas | Open RAIL-M modificada | GGUF |
| Modelos LLM generativos de ~7-9B | ~7-9 B | 8k-128k según modelo | Generacion de texto libre | variable | safetensors, GGUF |
| Clasificadores supervisados a medida | variable (mucho menores) | limitado por features | Etiquetado de clases fijas | propia | variable |

No se dispone de datos de rendimiento que permitan una comparación cuantitativa con alternativas concretas; la comparación anterior es estructural, no de resultados.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni responde a prompts convencionales; requiere la interfaz de decisión (`/v1/systemone`) y preguntas tipadas.
- Requiere forks específicos de llama.cpp u Ollama (rama `drex-v1.5`); no funciona con las versiones estándar sin esos cambios.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingüe.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluable sin benchmarks; al devolver probabilidades, el riesgo se traslada a la calibración de las mismas.
- Licencia Open RAIL-M modificada: uso gratuito para investigación, uso personal y competiciones de investigación (incluidas con premios), y uso comercial por debajo de los umbrales de la licencia; el uso comercial superior y el hosting de pago requieren licencia comercial (nischay@nace.ai).
- El contexto de la configuración de referencia es de 16.384 tokens; ventanas mayores requieren configuración adicional documentada en el repositorio.
- La cabeza de punteros no está cuantizada, por lo que el GGUF no es una cuantización uniforme de todos los tensores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nace-ai/drex-v1.5-Q8_0
- Modelo base: https://huggingface.co/nace-ai/drex-v1.5
- Paper: https://huggingface.co/papers/2611.07854 (arXiv:2611.07854)
- Repositorio Drex: https://github.com/nace-ai/drex-decision-models
- Fork de llama.cpp (rama `drex-v1.5`): https://github.com/nace-ai/llama.cpp
- Fork de Ollama (rama `drex-v1.5`): https://github.com/nace-ai/ollama
- Documentación de formato de petición: https://github.com/nace-ai/drex-decision-models/blob/main/docs/request-format.md
- Documentación de longitud de contexto: https://github.com/nace-ai/drex-decision-models/blob/main/docs/context-length.md
- Instrucciones llama.cpp del modelo base: https://github.com/nace-ai/drex-decision-models/tree/main/models/drex-v1.5#llamacpp
- Licencia: https://huggingface.co/nace-ai/drex-v1.5-Q8_0/blob/main/LICENSE
