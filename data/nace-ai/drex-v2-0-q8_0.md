# nace-ai/drex-v2.0-Q8_0

## Resumen

Drex v2.0 es un modelo de decisión desarrollado por Nace.AI que no genera texto libre, sino que recibe un `state` y un conjunto de preguntas tipadas con nombre, y devuelve una probabilidad para cada opción de respuesta. Se trata, por tanto, de un modelo orientado a la toma de decisiones estructurada (lo que el autor denomina "system-one" y "decision model"), no a la conversación generativa al uso. La versión aquí descrita es la cuantización Q8_0 en formato GGUF del modelo base `nace-ai/drex-v2.0`, con 34.661.659.777 parámetros y un tamaño de fichero de 36,9 GB.

El modelo emplea una arquitectura etiquetada como `qwen35moe`, es decir, un transformer con mezcla de expertos (MoE) según la metadata del GGUF, y el paper asociado se titula "Towards Foundation Decision Models: Drex" (arXiv:2611.07854). La relevancia de esta publicación radica en que ofrece una vía de despliegue local (llama.cpp y Ollama con forks específicos) de un modelo de decisión de gran tamaño cuantizado a 8 bits, manteniendo fidelidad numérica respecto a la inferencia en CPU.

La información pública disponible es limitada: la model card se centra en instrucciones de ejecución, formato del fichero y verificación de resultados, y no detalla composición del dataset, idiomas ni resultados de benchmarks. Esta ficha refleja únicamente lo que consta en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta GGUF `qwen35moe`) |
| Parametros totales | 34.661.659.777 |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens en el ejemplo de servidor (`-c 32768`); 16.384 tokens por defecto en Ollama (`num_ctx 16384`); el comando de ejemplo acepta peticiones de hasta 16.384 tokens |
| Tipos de cuantizacion | Q8_0 (esta publicación); pesos base en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Nace.AI Open RAIL-M (`license: other`, `license_name: nace-ai-open-rail-m`) |
| Formato de pesos | GGUF (432 tensores Q8_0 y 306 tensores F32, convertidos con `--no-mtp`) |

## Arquitectura y entrenamiento

El GGUF declara la arquitectura `qwen35moe`, lo que sitúa al modelo en la familia de transformers con mezcla de expertos, aunque el número de parámetros activos por token no se especifica en la información disponible. El proceso de conversión a GGUF se realizó con la opción `--no-mtp`, lo que indica que el modelo base incorpora algún mecanismo de predicción multi-token (MTP) que se omite en esta cuantización. El fichero contiene 432 tensores cuantizados a Q8_0 y 306 tensores mantenidos en F32.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card tampoco describe innovaciones de atención o decodificación más allá de la propia naturaleza del modelo: la inferencia se realiza en modo embedding (`--embedding --pooling none`), ya que la salida es una distribución de probabilidad sobre opciones, no una secuencia de tokens. El paper asociado (arXiv:2611.07854) es la referencia para los detalles de entrenamiento, que no se reproducen en la información proporcionada.

## Capacidades

- Modelo de decisión: recibe un `state` y preguntas tipadas con nombre y devuelve una probabilidad para cada opción disponible.
- Interfaz dedicada `POST /v1/systemone` en el servidor llama.cpp modificado.
- Modo embedding con pooling desactivado (`--embedding --pooling none`), coherente con la salida probabilística.
- Soporte de conversación según los tags de Hugging Face (`conversational`), aunque la función principal es la decisión estructurada.
- Compatibilidad con endpoints (`endpoints_compatible` según tags).
- Capacidad declarada `decision` en el Modelfile de Ollama (`CAPABILITY decision`).
- Soporte de ventanas de contexto ampliadas mediante configuración (documentado en el repositorio, hasta el límite que permita el modelo base).
- No consta soporte de tool calling, visión, audio ni modo de razonamiento explícito en la información disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Sistemas de recomendación con salida calibrada: dado un estado del usuario y un conjunto de opciones nombradas, el modelo devuelve una probabilidad por opción, lo que permite ordenar alternativas y fijar umbrales de confianza en lugar de depender de texto generado.
- Enrutamiento de peticiones en pipelines: usar el modelo para decidir a qué servicio, cola o experto derivar una solicitud, aprovechando la interfaz de preguntas tipadas y la salida probabilística para auditar decisiones.
- Clasificación multietiqueta con incertidumbre: modelar cada etiqueta como una pregunta con opciones y obtener distribuciones en lugar de etiquetas duras, útil en moderación o triaje.
- Decisión en agentes: integrar el modelo como componente "system-one" que elige la siguiente acción de un agente entre un conjunto finito de opciones, con probabilidades que alimentan una política de exploración.
- Evaluación de políticas y simulación: ejecutar el modelo sobre estados simulados para estimar probabilidades de decisión y comparar políticas antes de desplegarlas.
- Despliegue local en estaciones de trabajo: gracias al GGUF Q8_0 y a los forks de llama.cpp y Ollama, puede ejecutarse en un Mac de 48 GB de memoria unificada con `-ngl 28`, lo que facilita prototipado sin infraestructura cloud.
- Verificación de consistencia entre backends: al dar respuestas equivalentes en Metal, CPU y Ollama (probabilidades dentro de 0,03), sirve para validar pipelines que mezclan hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta una prueba de consistencia: en un Apple M5 Pro con 48 GB de memoria unificada, la cuantización Q8_0 ofrece las mismas respuestas en Metal (`-ngl 28`) y en CPU, con probabilidades que difieren como máximo en 0,03, y Ollama produce las mismas respuestas que `llama-server`.

## Requisitos de hardware

- VRAM/memoria estimada: el fichero GGUF ocupa 36.907.336.224 bytes (36,9 GB); se necesita al menos esa cantidad de memoria para cargar los pesos, más overhead de contexto y buffers.
- GPU recomendadas: no disponible en la información proporcionada; el ejemplo probado es un Apple M5 Pro con 48 GB de memoria unificada.
- Cabe en GPU de consumo: no confirmado; por tamaño, requiere tarjetas con 48 GB o más de VRAM para carga completa, o bien offloading parcial.
- Offloading: `-ngl 28` descarga 28 capas a Metal y el resto a CPU en un equipo de 48 GB; `-ngl 0` ejecuta todo en CPU.
- Opciones de despliegue: llama.cpp (fork `drex-v2.0`, rama del repositorio de Nace.AI) y Ollama (fork `drex-v2.0`); vLLM y TGI no se mencionan.
- Parámetros de servidor de ejemplo: `-np 2 -c 32768 -b 16384 -ub 2048 -ngl 28 --port 8000`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (modelos de decisión) ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- El modelo no es un generador de texto conversacional: su salida es una distribución de probabilidad sobre opciones, por lo que no debe evaluarse con benchmarks de generación (MMLU, HumanEval, GSM8K) sin adaptación.
- Requiere forks específicos de llama.cpp u Ollama (rama `drex-v2.0`); no funciona con las versiones estándar sin ese soporte.
- El contexto práctico del comando de ejemplo está limitado a 16.384 tokens; ventanas mayores requieren configuración adicional documentada en el repositorio.
- La conversión se hizo con `--no-mtp`, por lo que cualquier capacidad asociada a predicción multi-token del modelo base no está presente en este GGUF.
- Licencia Nace.AI Open RAIL-M: incluye restricciones de uso (cláusulas RAIL); debe revisarse el fichero `LICENSE` antes de un uso comercial.
- No se dispone de información sobre sesgos, idiomas soportados ni tasas de alucinación; al tratarse de un modelo de decisión, el riesgo principal es una calibración deficiente de las probabilidades en dominios fuera de distribución.
- El tamaño de 36,9 GB impide el despliegue en GPUs de consumo convencionales sin offloading parcial o cuantizaciones menores.
- Solo 2 likes y 2.803 descargas en el momento de la consulta: ecosistema pequeño y poca validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nace-ai/drex-v2.0-Q8_0
- Modelo base: https://huggingface.co/nace-ai/drex-v2.0
- Paper: https://huggingface.co/papers/2611.07854 (arXiv:2611.07854)
- Repositorio de modelos de decisión: https://github.com/nace-ai/drex-decision-models
- Fork de llama.cpp (rama `drex-v2.0`): https://github.com/nace-ai/llama.cpp
- Fork de Ollama (rama `drex-v2.0`): https://github.com/nace-ai/ollama
- Documentación del formato de petición: https://github.com/nace-ai/drex-decision-models/blob/main/docs/request-format.md
- Documentación de longitud de contexto: https://github.com/nace-ai/drex-decision-models/blob/main/docs/context-length.md
- Instrucciones de llama.cpp para drex-v2.0: https://github.com/nace-ai/drex-decision-models/tree/main/models/drex-v2.0#llamacpp
