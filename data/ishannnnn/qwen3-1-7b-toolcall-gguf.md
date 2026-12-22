# ishannnnn/qwen3-1.7b-toolcall-gguf

## Resumen

`ishannnnn/qwen3-1.7b-toolcall-gguf` es un ajuste fino con QLoRA del modelo base Qwen/Qwen3-1.7B, orientado especificamente a function calling y tool calling, publicado en formato GGUF de 4 bits y 8 bits para su uso con llama.cpp. Lo desarrolla el usuario ishannnnn (Ishan Khurana) como artefacto de demostración de su proyecto Toolcalling-Qlora-eval, que mide el rendimiento del ajuste en el benchmark BFCL frente al modelo base. El repositorio incluye tanto el modelo final (v3) como la versión previa (v2) y el base sin modificar, todos cuantizados con la misma tubería, lo que permite comparaciones controladas.

El modelo resuelve un problema concreto: dotar a un modelo de 1.7B parámetros de una capacidad fiable de invocación de herramientas siguiendo el formato de prompt de BFCL para Qwen (bloque `<tools>` en el turno de sistema y llamadas en bloques `<tool_call>`), con el razonamiento desactivado. Es relevante porque demuestra que un modelo pequeño cuantizado a 4 bits puede ejecutar tareas de tool calling en entornos con recursos limitados (por ejemplo, portátiles o GPUs de consumo), y porque el autor publica el recetario completo, las decisiones de diseño y las métricas de evaluación, lo que facilita reproducir y auditar el ajuste.

La ficha se basa en la información disponible en la model card y en los metadatos de Hugging Face; varios datos técnicos del modelo base (arquitectura exacta, longitud de contexto, idiomas) no aparecen en la información proporcionada y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de Qwen/Qwen3-1.7B; no se detalla en la model card) |
| Parametros totales | 1.700 millones (según el nombre del modelo base Qwen3-1.7B; no verificado en la model card) |
| Parametros activos | no disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M y Q8_0 (convertidos con llama.cpp b13326) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors no incluido en el repo; el LoRA se fusionó en fp16 antes de cuantizar) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B (revisión 70d244c) y se ajusta mediante QLoRA para function calling. El entrenamiento utilizó tres conjuntos de datos: Salesforce/xlam-function-calling-60k (CC-BY-4.0), Team-ACE/ToolACE (Apache-2.0) y, solo en la versión v3, prompts de OpenAssistant/oasst1 (Apache-2.0) respondidos por el propio modelo base. El prompt de entrenamiento y evaluación sigue el formato de function calling de BFCL para Qwen, con el razonamiento desactivado: las herramientas se colocan en un bloque `<tools>` dentro del turno de sistema y las llamadas se emiten como bloques `<tool_call>` con un JSON de nombre y argumentos; los resultados de las herramientas se devuelven en bloques `<tool_response>` en un turno de usuario.

El proceso de publicación consistió en fusionar el LoRA en fp16 y después cuantizar a GGUF con llama.cpp b13326. El repositorio incluye manifiestos `*.manifest.json` con el sha256, el commit de llama.cpp y la procedencia de cada archivo. La versión v3 incorpora prompts de oasst1 respondidos por el base para corregir el comportamiento de v2, que rechazaba preguntas simples cuando ninguna herramienta encajaba; el compromiso entre v2 y v3 se documenta en el README y en DECISIONS.md del repositorio del autor. Los números de benchmark reportados provienen de los modelos en fp16, no de los archivos GGUF de 4 bits.

## Capacidades

- Generación de texto conversacional en formato de chat (etiqueta `conversational` en los metadatos).
- Function calling y tool calling con el esquema de prompt de BFCL para Qwen: bloque `<tools>` en el sistema, llamadas en `<tool_call>` y resultados en `<tool_response>`.
- Integración con servidores MCP (Model Context Protocol), demostrada en el Space `toolcall-mcp-demo` con ejecuciones lado a lado de base y v3.
- Razonamiento desactivado durante el entrenamiento y la evaluación (el formato de prompt asume thinking off).
- Respuesta directa a preguntas simples cuando ninguna herramienta es adecuada (comportamiento específico de v3).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión, audio u otras modalidades: no disponibles.

## Casos de uso

- Agentes locales sobre MCP: el modelo puede conectarse a un servidor MCP mediante el comando `tle mcp-ask` del repositorio del autor y decidir qué herramienta invocar en cada turno, con la ventaja de que un modelo de 1.7B cuantizado a 4 bits cabe en equipos modestos.
- Automatización de asistentes de escritorio con herramientas locales: al seguir un esquema explícito de `<tools>` y `<tool_call>`, se integra en clientes que ya hablan el formato de function calling de Qwen, como llama-server con el endpoint `/v1/completions` y la función `render_prompt` del repositorio.
- Enrutado de peticiones en pipelines de datos: usar el modelo para clasificar una consulta de usuario y emitir una llamada a la API o función adecuada (búsqueda, cálculo, consulta a base de datos) antes de pasar el resultado a un modelo mayor.
- Evaluación comparativa de ajustes QLoRA: el repositorio incluye el base y las versiones v2 y v3 cuantizados de forma idéntica, lo que permite reproducir la comparación en BFCL y medir la transferencia a tareas MCP.
- Prototipado de asistentes con presupuesto de cómputo reducido: útil en entornos de desarrollo sin GPU dedicada, donde llama.cpp con Q4_K_M permite ejecutar el modelo en CPU.
- Educación e investigación sobre tool calling: el recetario completo (datasets, formato de prompt, decisiones de diseño en DECISIONS.md) sirve como referencia para estudiar cómo un ajuste pequeño cambia el comportamiento de un modelo base en tareas de invocación de herramientas.
- Chat conversacional general con capacidad de herramientas: la versión v3 responde preguntas simples directamente, por lo que puede usarse como asistente de chat que además invoca herramientas cuando hace falta.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks en la información disponible. La model card indica que el proyecto evalúa el modelo en BFCL frente al modelo base y que los resultados, intervalos de confianza y el recetario completo están en el repositorio `Toolcalling-Qlora-eval`, pero no incluye las cifras. También señala que v2 obtiene una puntuación mayor en BFCL que v3, mientras que v3 obtiene mejor resultado en la prueba de transferencia a MCP del repositorio; no se proporcionan los valores concretos. Los números reportados por el autor provienen de los modelos en fp16, no de los archivos GGUF de 4 bits.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa no verificada, un modelo de 1.7B en Q4_K_M ocupa del orden de 1 a 1.5 GB de pesos, y en Q8_0 del orden de 2 GB, a lo que hay que sumar la caché KV según el contexto; estas cifras no proceden de la model card y deben validarse.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; el formato GGUF y el uso de llama.cpp permiten ejecución en CPU y en GPU de consumo, pero la model card no detalla requisitos.
- Opciones de despliegue: llama.cpp (los archivos se convirtieron con el commit b13326); el autor recomienda un endpoint de completado en bruto como `llama-server` `/v1/completions` junto con `render_prompt` del repositorio. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Tamaño del repositorio: 5.3 GB, que incluye los archivos GGUF de v3, v2 y base más los manifiestos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-1.7b-toolcall-gguf (v3) | 1.7B (según base) | no disponible | BFCL y transferencia MCP medidos en el repo del autor; cifras no publicadas en la model card | Apache-2.0 | GGUF Q4_K_M y Q8_0 en Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1.7B | no disponible | referencia de comparación en BFCL según el repo del autor; cifras no disponibles | Apache-2.0 | safetensors y GGUF de terceros |
| qwen3-1.7b-toolcall-gguf (v2) | 1.7B (según base) | no disponible | mayor puntuación en BFCL que v3 según el autor; rechaza preguntas simples sin herramienta | Apache-2.0 | GGUF Q4_K_M en el mismo repo |

No se dispone de datos suficientes en la información proporcionada para comparar con otros modelos de tool calling de tamaño similar (por ejemplo, otros ajustes de 1B a 3B); se indica como no disponible.

## Limitaciones y advertencias

- Alucinación de capacidades en v3: cuando una petición requiere una acción o datos en vivo que ninguna herramienta proporciona, el modelo a veces responde como si pudiera hacerlo en lugar de rechazarla. La model card cita como ejemplo que afirmó poder reproducir música y dio un precio de Bitcoin inventado (DECISIONS.md 45).
- Comportamiento de rechazo en v2: responde "None of the available tools can do this. ..." a cualquier petición sin herramienta adecuada, incluso a preguntas simples que podría contestar, debido a las respuestas fijas usadas en los ejemplos sin llamada de sus datos de entrenamiento.
- Dependencia del formato de prompt: el modelo fue entrenado y evaluado con el formato de BFCL para Qwen y con el razonamiento desactivado; usarlo con otro formato de prompt o con thinking activado puede degradar el rendimiento.
- Los archivos publicados son cuantizaciones de 4 y 8 bits; los benchmarks reportados corresponden a fp16 y no garantizan el mismo rendimiento en GGUF.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de contexto e idioma: no disponibles en la información proporcionada.
- Restricciones de licencia: el modelo es Apache-2.0, pero los datos de entrenamiento tienen licencias propias (xlam-function-calling-60k es CC-BY-4.0 de Salesforce; ToolACE y oasst1 son Apache-2.0); conviene revisar las obligaciones de atribución si se redistribuye.
- El alcance del recuento de parámetros no está verificado en la información proporcionada; no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ishannnnn/qwen3-1.7b-toolcall-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio del proyecto: https://github.com/ishankhurana27/Toolcalling-Qlora-eval
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/ishannnnn/toolcall-mcp-demo
- Dataset Salesforce/xlam-function-calling-60k: https://huggingface.co/datasets/Salesforce/xlam-function-calling-60k
- Dataset Team-ACE/ToolACE: https://huggingface.co/datasets/Team-ACE/ToolACE
- Dataset OpenAssistant/oasst1: https://huggingface.co/datasets/OpenAssistant/oasst1
