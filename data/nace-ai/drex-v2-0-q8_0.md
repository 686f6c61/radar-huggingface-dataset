# nace-ai/drex-v2.0-Q8_0

## Resumen

Drex v2.0 es un modelo de decisión desarrollado por nace-ai que, a partir de un estado (`state`) y un conjunto de preguntas tipadas con nombre, devuelve una probabilidad para cada opción posible. No es un modelo generativo de texto al uso: su función es puntuar alternativas y emitir distribuciones de probabilidad sobre decisiones, lo que lo sitúa en la categoría de los denominados "foundation decision models". El repositorio aquí documentado es la cuantización Q8_0 en formato GGUF del modelo base `nace-ai/drex-v2.0`, con un tamaño de 36,9 GB, aproximadamente la mitad de los pesos en bf16.

El modelo emplea una arquitectura MoE (mezcla de expertos) identificada en el GGUF como `qwen35moe`, con 34.661.659.777 parámetros totales. El autor lo etiqueta como "system-one", en referencia a los sistemas de decisión rápida e intuitiva, en contraste con el razonamiento deliberativo multi-paso. La relevancia actual radica en que propone un paradigma distinto al de los LLM conversacionales: en lugar de generar texto, produce probabilidades calibradas sobre opciones discretas, algo útil para sistemas de recomendación, enrutamiento o políticas de decisión automatizadas.

La cuantización Q8_0 conserva 432 tensores en Q8_0 y 306 en F32, y ha sido validada en un Apple M5 Pro con 48 GB de memoria unificada, donde las respuestas en Metal y en CPU coinciden con probabilidades dentro de un margen de 0,03. La licencia es Nace.AI Open RAIL-M (Modified) v1.1, con uso libre para investigación y uso comercial por debajo de ciertos umbrales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (identificada como `qwen35moe` en el GGUF) |
| Parámetros totales | 34.661.659.777 |
| Parámetros activos | no disponible |
| Longitud de contexto | 32.768 tokens en el servidor de ejemplo (`-c 32768`); peticiones de hasta 16.384 tokens con la configuración indicada |
| Tipos de cuantización | Q8_0 (esta variante); el modelo base en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Nace.AI Open RAIL-M (Modified) v1.1 |
| Formato de pesos | GGUF (432 tensores Q8_0 y 306 tensores F32, convertidos con `--no-mtp`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (MoE), según la etiqueta `qwen35moe` que figura en los metadatos del GGUF. El modelo base dispone de 34.661.659.777 parámetros totales; el número de parámetros activos por token no se detalla en la información disponible. La conversión a GGUF se realizó con la opción `--no-mtp`, lo que indica que se omitió el módulo de predicción multi-token (multi-token prediction) presente en el modelo original.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo se presenta como un "decision model" de tipo system-one: recibe un estado y preguntas tipadas con nombre, y devuelve una probabilidad por opción, en lugar de generar texto libre. La innovación principal es precisamente este formato de salida probabilístico sobre opciones discretas, junto con la interfaz de servidor específica (`POST /v1/systemone`) implementada en los forks de llama.cpp y Ollama del autor.

## Capacidades

- Emisión de probabilidades calibradas sobre opciones discretas a partir de un estado y preguntas tipadas con nombre.
- Modelo de decisión (system-one), no un generador de texto conversacional.
- Soporte de peticiones estructuradas mediante el endpoint `POST /v1/systemone` en llama.cpp y mediante la capacidad `decision` en Ollama.
- Procesamiento de contextos de hasta 16.384 tokens con la configuración de ejemplo, y ventanas mayores con ajustes adicionales (documentado en el repositorio).
- Ejecución tanto en GPU (Metal con `-ngl 28`) como en CPU, con resultados equivalentes.
- Soporte de tool calling, agentes, visión, audio o modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Enrutamiento de peticiones en sistemas de atención al cliente: dado el estado de la conversación y preguntas tipadas (por ejemplo, "¿qué departamento debe gestionar esta consulta?"), el modelo devuelve una distribución de probabilidad sobre los departamentos candidatos, lo que permite derivar la consulta con un criterio probabilístico en lugar de reglas fijas.
- Sistemas de recomendación con opciones discretas: a partir del estado del usuario (historial, contexto de sesión) y una pregunta como "¿qué producto mostrar?", el modelo puntúa cada opción y permite ordenar el catálogo por probabilidad.
- Políticas de decisión en agentes automatizados: en un bucle de agente, el modelo puede actuar como módulo de selección de la siguiente acción entre un conjunto finito de herramientas o comandos, con contexto de hasta 16.384 tokens para incorporar el historial de la tarea.
- Moderación y clasificación de contenido: formulando preguntas tipadas sobre categorías de riesgo, el modelo devuelve probabilidades por categoría, útiles para umbrales ajustables en pipelines de moderación.
- Triage en entornos sanitarios o de soporte técnico: con el estado del caso como entrada, el modelo asigna probabilidades a niveles de urgencia o a colas de especialistas, integrándose en flujos de trabajo existentes mediante el endpoint HTTP.
- Experimentación en investigación sobre modelos de decisión: el formato GGUF y los forks de llama.cpp y Ollama permiten desplegar el modelo en hardware de consumo (por ejemplo, un Mac con 48 GB de memoria unificada) para reproducir experimentos del paper asociado.
- Sistemas de decisión en el borde (edge): la ejecución completa en CPU con `-ngl 0` permite desplegar el modelo en entornos sin GPU dedicada, aunque con latencia mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta una validación de equivalencia numérica: en un Apple M5 Pro (48 GB de memoria unificada), las respuestas en Metal con `-ngl 28` y en CPU coinciden con probabilidades dentro de un margen de 0,03, y Ollama produce las mismas respuestas que `llama-server`.

## Requisitos de hardware

- VRAM/memoria estimada: el archivo GGUF ocupa 36,9 GB; se necesita al menos esa cantidad de memoria (unificada o de GPU) para cargarlo completo, más overhead del runtime.
- GPU recomendadas: no se especifican modelos concretos en la información disponible. El autor valida el funcionamiento en un Apple M5 Pro con 48 GB de memoria unificada usando Metal (`-ngl 28`).
- Cabe en GPU de consumo: no disponible como dato explícito; con 36,9 GB de pesos, requiere tarjetas con 48 GB o más de VRAM para carga completa, o bien descarga parcial de capas a CPU.
- Opciones de despliegue: llama.cpp (fork del autor, rama `drex-v2.0`) con `llama-server --embedding --pooling none`; Ollama (fork del autor, rama `drex-v2.0`) con `CAPABILITY decision`.
- Configuración de ejemplo: `-np 2 -c 32768 -b 16384 -ub 2048 -ngl 28`; `-ngl 0` ejecuta todo en CPU.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (modelos de decisión con salida probabilística sobre opciones), ni datos de rendimiento que permitan una comparación rigurosa con alternativas.

## Limitaciones y advertencias

- El modelo no es un generador de texto: su salida son probabilidades sobre opciones, por lo que no debe evaluarse con benchmarks de generación como MMLU o HumanEval.
- Requiere un fork específico de llama.cpp u Ollama (rama `drex-v2.0`); no funciona con las versiones estándar de estas herramientas.
- La conversión se realizó con `--no-mtp`, por lo que se omite el módulo de predicción multi-token del modelo original; el impacto de esta omisión no se detalla.
- La licencia Nace.AI Open RAIL-M (Modified) v1.1 permite uso gratuito para investigación, uso personal, competiciones con premios y uso comercial por debajo de los umbrales definidos; el uso comercial mayor y el hosting de pago requieren licencia comercial (contacto: nischay@nace.ai).
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingüe.
- Sesgos conocidos y riesgo de alucinación: no disponibles en la información proporcionada; al tratarse de un modelo probabilístico, la calibración de las probabilidades debe validarse en el dominio de despliegue.
- El contexto máximo práctico con la configuración de ejemplo es de 16.384 tokens; ventanas mayores requieren ajustes documentados en el repositorio.
- El tamaño de 36,9 GB limita el despliegue en GPU de consumo con menos de 48 GB de VRAM si se desea carga completa.

## Enlaces

- [Modelo en Hugging Face (Q8_0 GGUF)](https://huggingface.co/nace-ai/drex-v2.0-Q8_0)
- [Modelo base Drex v2.0](https://huggingface.co/nace-ai/drex-v2.0)
- [Paper: Towards Foundation Decision Models: Drex](https://huggingface.co/papers/2611.07854) (arXiv:2611.07854)
- [Repositorio Drex](https://github.com/nace-ai/drex-decision-models)
- [Fork de llama.cpp (rama `drex-v2.0`)](https://github.com/nace-ai/llama.cpp)
- [Fork de Ollama (rama `drex-v2.0`)](https://github.com/nace-ai/ollama)
- [Documentación del formato de petición](https://github.com/nace-ai/drex-decision-models/blob/main/docs/request-format.md)
- [Documentación sobre longitud de contexto](https://github.com/nace-ai/drex-decision-models/blob/main/docs/context-length.md)
- [Instrucciones de llama.cpp para drex-v2.0](https://github.com/nace-ai/drex-decision-models/tree/main/models/drex-v2.0#llamacpp)
- [Licencia (LICENSE)](LICENSE)
