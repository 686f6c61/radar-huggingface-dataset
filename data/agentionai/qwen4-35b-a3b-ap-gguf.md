# agentionai/Qwen4-35B-A3B-AP-GGUF

## Resumen

Qwen4-35B-A3B-AP-GGUF es una distribucion en formato GGUF del modelo Qwen4-35B-A3B, desarrollado por el equipo Qwen y cuantizado por AgentionAI. Se trata de un modelo de lenguaje de arquitectura mezcla de expertos (MoE) con 35.896.231.808 parametros totales y aproximadamente 3.000 millones de parametros activos por token, lo que le permite ofrecer la calidad de un modelo de 35B con el coste computacional de uno de 3B activos.

Esta publicacion se centra en la cuantizacion Q8_0, una conversion directa de 8 bits de los pesos BF16 originales de Qwen, que sirve como referencia de calidad frente a las futuras cuantizaciones de menor tamano de AgentionAI (denominadas Agention Precision o AP). El repositorio incluye tres variantes: el archivo completo, un archivo sin la tabla de embeddings n-gram (noPLE) y la tabla n-gram por separado, lo que permite reducir la descarga de 55,86 GiB a 35,59 GiB mas 20,27 GiB segun necesidad.

La relevancia de esta ficha radica en que el modelo esta disenado para ejecutarse en llama.cpp upstream (version v1.1.1 o superior) y ha sido probado de extremo a extremo en hardware AMD Ryzen AI Max (Strix Halo), lo que lo posiciona como una opcion practica para despliegue local de un MoE de 35B. La licencia Apache-2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer; incluye capa de prediccion multi-token (MTP) y tabla de embeddings n-gram (PLE) |
| Parametros totales | 35.896.231.808 |
| Parametros activos | Aproximadamente 3.000 millones por token (segun denominacion A3B) |
| Longitud de contexto | 32.768 tokens (valor usado en las pruebas con `-c 32768`; el maximo del modelo base no se especifica en la informacion disponible) |
| Tipos de cuantizacion | Q8_0 (8 bits); cuantizaciones AP de menor tamano anunciadas pero no publicadas aun |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con 35.896 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que reduce el coste de inferencia manteniendo una capacidad de representacion propia de un modelo de 35B. Ademas, incorpora una capa de prediccion multi-token (MTP) que llama.cpp omite por defecto salvo que se active el modo de drafting, y una tabla de embeddings n-gram (PLE) que representa mas de un tercio del tamano del archivo completo.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La cuantizacion Q8_0 es una conversion directa de 8 bits de los pesos BF16 originales, sin reentrenamiento. AgentionAI indica que las variantes AP de menor tamano se publicaran una vez superen sus controles de calidad frente al modelo original, medidos mediante perplejidad.

## Capacidades

- Generacion de texto conversacional y de prosa, segun las pruebas realizadas con prompts de codigo, prosa y llamada a herramientas.
- Generacion de codigo: los 12 prompts de prueba incluyeron tareas de codigo resueltas correctamente.
- Soporte de tool calling / function calling: las pruebas devolvieron una entrada `tool_calls` correctamente formada.
- Modo de razonamiento (thinking) activado por defecto, con etiquetas think gestionadas por la plantilla Jinja (`--jinja`).
- Prediccion multi-token (MTP) disponible en los pesos, activable mediante drafting en llama.cpp.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local de un MoE de 35B en estaciones de trabajo: gracias a la cuantizacion Q8_0 y al soporte de llama.cpp, el modelo puede ejecutarse en un equipo con AMD Ryzen AI Max (Strix Halo), como demuestra la propia prueba de AgentionAI, sin necesidad de GPUs de centro de datos.
- Asistentes de codigo en el IDE: el modelo resuelve tareas de generacion de codigo y puede integrarse en flujos de autocompletado o revision, con la ventaja de que solo activa unos 3.000 millones de parametros por token.
- Agentes con llamada a herramientas: el soporte verificado de `tool_calls` permite construir agentes que invoquen APIs externas, consulten bases de datos o ejecuten funciones dentro de un pipeline.
- Atencion al cliente automatizada: la ventana de 32.768 tokens permite gestionar conversaciones multi-turno con historial extenso y documentacion de soporte adjunta.
- Procesamiento de documentos largos: con 32k de contexto se pueden resumir o extraer informacion de informes, contratos o articulos sin truncar el contenido.
- Razonamiento multi-paso: el modo thinking activado por defecto lo hace adecuado para tareas que requieren descomposicion de problemas, como analisis de datos o planificacion.
- Prototipado e investigacion: al ser Apache-2.0 y ejecutable en llama.cpp, sirve para experimentar con arquitecturas MoE y tecnicas de cuantizacion sin coste de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica evaluacion reportada por el autor es cualitativa: el 4 de diciembre de 2026, sobre llama.cpp upstream (v1.1.1 + 16 commits) y strix-llama.cpp, a 32k de contexto con `--jinja`, tanto el archivo completo como el archivo `-noPLE` con su tabla respondieron correctamente a los 12 prompts de prueba (codigo, prosa y una llamada a herramienta). El archivo `-noPLE` con su tabla obtuvo la misma perplejidad que el archivo completo en la comprobacion del autor.

## Requisitos de hardware

- VRAM estimada: el archivo completo Q8_0 ocupa 55,86 GiB, por lo que requiere al menos esa cantidad de memoria (VRAM o memoria unificada) para cargarse entero; el archivo `-noPLE` ocupa 35,59 GiB y la tabla PLE 20,27 GiB, que pueden cargarse por separado.
- GPU recomendadas: no se especifican en la informacion disponible; el autor probo el modelo en AMD Ryzen AI Max (Strix Halo) con memoria unificada.
- GPU de consumo: no se confirma compatibilidad con GPUs de consumo de 24 GB (RTX 4090) para el archivo completo; seria necesario recurrir a cuantizaciones AP de menor tamano aun no publicadas.
- Opciones de despliegue: llama.cpp upstream v1.1.1 o superior (via `llama-server`), y strix-llama.cpp. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Parametros de ejecucion probados: `--jinja -ngl 999 -fa on -c 32768`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- La informacion sobre sesgos, idiomas soportados y datos de entrenamiento del modelo base no esta disponible, lo que impide evaluar riesgos de sesgo o cobertura linguistica.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad en la informacion disponible.
- El contexto maximo real del modelo base no se especifica; las pruebas se realizaron a 32.768 tokens.
- Solo se ha publicado la cuantizacion Q8_0; las cuantizaciones AP de menor tamano estan anunciadas pero no disponibles, lo que limita el despliegue en hardware con menos memoria.
- Requiere llama.cpp v1.1.1 o superior; versiones anteriores (v1.1.0 y previas) no reconocen Qwen4.
- El modelo base es Apache-2.0, por lo que el uso comercial esta permitido, pero conviene verificar los terminos del modelo base Qwen/Qwen4-35B-A3B.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y AgentionAI se describe como un equipo de una sola persona, lo que puede afectar al mantenimiento y soporte.
- La capa MTP se incluye en los pesos pero llama.cpp la omite salvo que se active el drafting, por lo que el rendimiento de decodificacion especulativa no esta garantizado por defecto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/agentionai/Qwen4-35B-A3B-AP-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- PR de soporte de Qwen4 en llama.cpp: PR #33626
- Patrocinio en GitHub: https://github.com/sponsors/agentionai
- X (Twitter) del autor: https://x.com/laurent_zw
- Contacto: hello@agention.ai
