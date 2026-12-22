# 321samthakur/Qwen2.5-0.5B-VEC

## Resumen

Qwen2.5-0.5B-VEC es una conversión cuantizada del modelo Qwen2.5-0.5B-Instruct de Alibaba Qwen, publicada por el usuario 321samthakur. El modelo se distribuye en un formato propietario denominado VEC, pensado para ejecutarse en el runtime MEngine (orientado a inferencia en dispositivo, "on-device"), y no como un checkpoint estándar de Transformers ni de LiteRT. El repositorio ofrece cuatro variantes de precisión: tres en INT4 (con distintos esquemas de cuantización mixta) y una en FP16 como referencia de mayor precisión.

El modelo base es un transformer de 0,5 mil millones de parámetros con capacidad de chat e instrucciones, lo que lo sitúa en la categoría de modelos pequeños para ejecución local en CPU o dispositivos con recursos limitados. Su relevancia radica en la posibilidad de desplegar generación de texto offline en entornos sin GPU dedicada, a cambio de depender de un runtime específico (MEngine) que no se incluye en el repositorio y de un formato de pesos no estándar.

La información pública disponible es escasa: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, no se declaran idiomas soportados y la model card no incluye resultados de benchmarks del propio modelo convertido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, modelo base Qwen2.5-0.5B-Instruct) |
| Parametros totales | 0,5 mil millones (500M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base, no declarada en la model card) |
| Tipos de cuantizacion | INT4 (grupos de 32 con escala compartida; variantes fast, estandar y q4hq mixta con INT8 selectivo) y FP16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | VEC (formato propietario de MEngine; no es safetensors, GGUF ni LiteRT) |

## Arquitectura y entrenamiento

El modelo es una conversión del checkpoint Qwen2.5-0.5B-Instruct, un transformer decoder-only denso de 0,5B parámetros. La conversión no reentrena el modelo: aplica cuantización de pesos con grupos de 32 pesos por escala, probando varios umbrales de clipping para minimizar el error cuadrático de reconstrucción de pesos. Se ofrecen tres perfiles INT4: `int4-fast` (268,9 MiB, con embeddings también en INT4), `int4` (333,8 MiB, proyecciones INT4 y embeddings INT8) y `q4hq` (454,6 MiB, precisión mixta que mantiene en INT8 las proyecciones de atención y las proyecciones gate y down del feed-forward). La variante FP16 (946,1 MiB) sirve como referencia de mayor precisión. No hay una conversión INT8 independiente en esta release.

No se dispone de información sobre los datos de entrenamiento del modelo base en la documentación proporcionada, ni sobre si la conversión aplicó calibración con datos específicos más allá del ajuste de escalas y umbrales de clipping descrito. Tampoco se documentan innovaciones de decodificación especulativa ni mecanismos de atención lineal. El nombre del perfil `q4hq` no constituye una medición de precisión, según advierte el propio autor.

## Capacidades

- Generación de texto conversacional e instrucciones, heredadas de Qwen2.5-0.5B-Instruct.
- Razonamiento básico y respuesta a preguntas en un modelo de 0,5B parámetros (capacidad limitada por el tamaño).
- Generación de código y matemáticas a nivel básico, sujeto a las limitaciones de un modelo de este tamaño.
- Ejecución offline en dispositivo mediante el runtime MEngine, con CLI (`llm_cli`) que imprime tiempos de ejecución.
- Inclusión de tokenizer y plantilla de chat dentro del archivo VEC.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.
- Capacidades multilingües: no disponibles en la documentación proporcionada.

## Casos de uso

- Generación de texto offline en dispositivos sin GPU: el modelo se ejecuta en CPU con MEngine y permite respuestas locales sin conexión, útil en entornos con requisitos de privacidad o conectividad intermitente.
- Asistentes embebidos en aplicaciones de escritorio o móviles: con 268,9 MiB en la variante `int4-fast`, cabe en aplicaciones ligeras que necesitan un chat básico sin depender de la nube.
- Prototipado de pipelines de inferencia en dispositivo: la variante FP16 (946,1 MiB) permite comparar la calidad de salida frente a las variantes INT4 en las mismas indicaciones, tal como sugiere el autor.
- Evaluación de cuantización: los tres perfiles INT4 permiten medir el compromiso entre tamaño (268,9 / 333,8 / 454,6 MiB) y fidelidad de reconstrucción de pesos en un caso real.
- Clasificación y resumen de textos cortos en local: tareas de procesamiento de lenguaje natural de baja complejidad donde un modelo de 0,5B es suficiente y la latencia en CPU es aceptable.
- Integración en herramientas de línea de comandos: el script `inference.py` y `llm_cli` permiten invocar el modelo desde scripts para tareas puntuales de generación de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no hay mediciones emparejadas frente a Google AI Edge Gallery y propone una metodología de comparación (mismo teléfono, acelerador y límite de contexto; 256 tokens de prefill y 256 de decode; tres ejecuciones tras calentamiento; reportar tokens/s de prefill y decode por separado, tiempo al primer token y memoria pico), pero no incluye resultados propios.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 268,9 MiB (`int4-fast`) y 946,1 MiB (`fp16`) de pesos, más el overhead del runtime MEngine; el autor indica que el runner usa CPU.
- GPU recomendadas: no se especifican; el runtime documentado es CPU.
- Cabe en GPU de consumo: sí, por tamaño, aunque el formato VEC no es compatible con runtimes GPU estándar como vLLM o llama.cpp.
- Opciones de despliegue: MEngine (`llm_cli`), compilado desde código fuente con `cmake -S . -B build -DLLM_BUILD_TESTS=OFF && cmake --build build --target llm_cli`; también mediante la aplicación OptimChat importando el archivo VEC. No es compatible con Transformers, LiteRT, vLLM, Ollama ni llama.cpp.
- Latencia y throughput estimados: no disponibles; el CLI imprime tiempos de ejecución, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-VEC (este) | 0,5B | No disponible | VEC (MEngine) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | No disponible en la informacion | Safetensors (Transformers) | Apache 2.0 | Ampliamente disponible |
| Conversión LiteRT de Qwen2.5-0.5B | 0,5B | No disponible | LiteRT | Apache 2.0 (heredada) | Mencionada por el autor como referencia de comparación |

El autor advierte de que la comparación debe hacerse únicamente contra una conversión LiteRT del mismo checkpoint y precisión similar, no contra Qwen3. No se dispone de datos de rendimiento comparativos en la información proporcionada.

## Limitaciones y advertencias

- El formato VEC es propietario de MEngine y no es compatible con Transformers, LiteRT, GGUF ni otros runtimes estándar; el runtime nativo no se incluye en el repositorio.
- El modelo base tiene 0,5B parámetros, por lo que su capacidad de razonamiento, código y matemáticas es limitada y propensa a errores.
- Riesgo de alucinación: el autor recomienda verificar las respuestas importantes contra fuentes fiables.
- No se declaran idiomas soportados en la información disponible.
- La cuantización INT4 introduce pérdida de precisión; el perfil `q4hq` no es una medición de precisión y debe validarse empíricamente frente a FP16.
- No hay benchmarks publicados que avalen la calidad de las variantes cuantizadas.
- Licencia Apache 2.0: permite uso comercial, pero la dependencia de un runtime externo (MEngine) puede condicionar el despliegue.
- Repositorio sin tracción (0 descargas, 0 likes) y creado en diciembre de 2026 según los metadatos; no hay evidencia de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/321samthakur/Qwen2.5-0.5B-VEC
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
