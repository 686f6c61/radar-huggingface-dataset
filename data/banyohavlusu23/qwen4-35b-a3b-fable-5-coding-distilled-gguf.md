# banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF

## Resumen

Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF es un ajuste fino por destilación del modelo Qwen/Qwen4-35B-A3B, publicado por el usuario banyohavlusu23 en Hugging Face. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 35.896.231.808 parámetros totales, especializado en generación de código y depuración mediante la destilación de trazas de un profesor denominado "Fable 5". El autor lo distribuye en formato GGUF cuantizado, listo para ejecutarse con llama.cpp y servidores compatibles con la API de OpenAI.

El modelo parte del backbone BF16 nativo de Qwen4-35B-A3B y aplica un LoRA de rango 32 durante una única época sobre 400 trayectorias curadas de código y depuración, con enmascaramiento de pérdida solo en tokens del asistente. La fusión se realiza acumulando en FP32 por shards y exportando a BF16, tras lo cual se generan las cuantizaciones Q4_K_M, IQ4_XS y Q3_K_M. El adaptador LoRA original en BF16 también se incluye en el repositorio.

Su relevancia actual radica en que ofrece un modelo MoE de gran tamaño con capacidades de agente de código (tool calling nativo en XML, modo de razonamiento configurable) en un formato que cabe en hardware de consumo razonable gracias a la cuantización, y con licencia Apache 2.0 que permite uso comercial. La model card advierte explícitamente de que no ha sido evaluado de forma independiente en leaderboards públicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con GatedDeltaNet y tablas PLE (Per-Layer Embedding / Engram) |
| Parametros totales | 35.896.231.808 |
| Parametros activos | no disponible (la nomenclatura A3B sugiere aproximadamente 3B activos, no confirmado en la informacion) |
| Longitud de contexto | 65.536 tokens en la configuracion de ejemplo (`-c 65536`); maxima nativa no disponible |
| Tipos de cuantizacion | Q4_K_M, IQ4_XS, Q3_K_M (backbone) + PLE en Q8_0 o IQ4_NL; adaptador LoRA en BF16 |
| Idiomas soportados | no disponible (heredados del modelo base Qwen4-35B-A3B) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (backbone y PLE) y safetensors (adaptador LoRA BF16) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture of Experts que incorpora capas GatedDeltaNet y una tabla de Per-Layer Embedding (PLE, tambien llamada Engram) de 20.5B parametros en la capa 2. Esta tabla PLE no fue modificada durante el ajuste fino, por lo que los GGUF del backbone se exportan con `--no-ple` y se emparejan con un shard PLE independiente que se descarga una sola vez y se reutiliza. El repositorio incluye un PLE recomendado en Q8_0 de aproximadamente 20.8 GB, con una KLD aproximadamente un 6% inferior a la variante IQ4_NL de unos 11.5 GB.

El entrenamiento consistio en un LoRA de una sola epoca en BF16 con rango 32 y alpha 32, tasa de aprendizaje 5e-5 con decaimiento coseno, batch efectivo de 8 y 50 pasos de optimizador. Los objetivos del LoRA fueron las capas de atencion, GatedDeltaNet y el experto compartido (`shared_expert`), manteniendo congelados los routers del MoE. El dataset de destilacion contiene 400 trayectorias curadas de codigo y depuracion con `max_seq=4096` y enmascaramiento de perdida solo sobre tokens del asistente. La perdida descendio de 0.6559 a 0.4947. La fusion se realizo shard a shard con acumulacion en FP32 y exportacion a BF16.

## Capacidades

- Generacion de codigo y depuracion: especializado mediante destilacion en trazas de codigo y debugging.
- Razonamiento multi-paso y modo de razonamiento configurable (parametro `reasoning_effort`, con opcion `low` para turnos mas rapidos).
- Tool calling / function calling nativo en formato XML (`<tool_call><function=...>`), compatible con plantillas Jinja (`--jinja`).
- Soporte de agentes de codigo: integracion documentada con OpenCode, Cline y Roo.
- Conversacion multi-turno con contexto largo (hasta 65.536 tokens en la configuracion de ejemplo).
- Capacidades multilingues: no disponibles de forma explicita; dependen del modelo base.
- Vision y audio: no disponibles.

## Casos de uso

- Asistente de depuracion en IDE: el modelo puede analizar trazas de error y proponer correcciones gracias a su entrenamiento especifico en trayectorias de debugging, integrandose en editores mediante la API compatible de llama-server.
- Agente autonomo de codigo en terminal: con tool calling XML nativo y soporte de OpenCode/Cline/Roo, puede ejecutar comandos, leer ficheros y aplicar parches en flujos multi-paso.
- Generacion de tests y refactorizacion: su contexto de 65.536 tokens permite procesar modulos completos y generar pruebas unitarias o refactorizaciones coherentes con el codigo existente.
- Revisión de pull requests automatizada: el modelo puede resumir diffs, detectar patrones de error y sugerir cambios, desplegado en un servidor llama.cpp con la API de OpenAI.
- Chat de soporte tecnico para desarrolladores: conversaciones multi-turno con contexto largo sobre documentacion y bases de codigo, aprovechando el modo de razonamiento configurable para equilibrar latencia y calidad.
- Prototipado local en estaciones de trabajo: al estar cuantizado en Q4_K_M y Q3_K_M, permite ejecutar un MoE de 35B en hardware de consumo con suficiente VRAM, sin depender de servicios en la nube.
- Pipeline de CI/CD con agente de correccion: integrado como servicio local, puede analizar fallos de build y proponer parches automaticos antes de la fusion de ramas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el modelo no ha sido evaluado de forma independiente en leaderboards publicos y que se aceptan benchmarks de la comunidad. El unico dato cuantitativo de rendimiento es la progresion de perdida durante el entrenamiento (0.6559 a 0.4947 en 50 pasos de optimizador).

## Requisitos de hardware

- VRAM estimada: el backbone Q4_K_M mas el PLE Q8_0 (~20.8 GB) requiere del orden de 40 GB o mas en total; con PLE IQ4_NL (~11.5 GB) se reduce sustancialmente. La cifra exacta por cuantizacion no esta disponible en la informacion.
- GPU recomendadas: A100 80 GB o H100 para el conjunto completo sin compromisos; RTX 4090 (24 GB) puede requerir offload parcial o cuantizaciones mas agresivas.
- Cabe en GPU de consumo: probablemente en RTX 4090 o GPUs con 24 GB o mas usando Q3_K_M y PLE IQ4_NL, aunque no confirmado por el autor.
- Opciones de despliegue: llama.cpp (`llama-server`) es el soportado oficialmente; tambien es compatible con endpoints tipo OpenAI. vLLM, TGI u Ollama no se mencionan en la informacion.
- Latencia y throughput: no disponibles. El autor sugiere `--no-reasoning-preserve` o `reasoning_effort: low` para turnos mas rapidos en VRAM baja.
- Nota: se recomienda `-ngl 999` para descargar todas las capas en GPU y cache KV en q8_0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Fable-5-Coding-Distilled | 35.9B (MoE) | 65.536 (config. ejemplo) | Apache 2.0 | GGUF + LoRA BF16 | Destilado en codigo/debugging; sin benchmarks publicos |
| Qwen/Qwen4-35B-A3B (base) | 35.9B (MoE) | no disponible | no disponible | safetensors | Modelo base sin especializar; referencia directa |
| Alternativas de codigo de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion |

No se dispone de informacion suficiente para comparar con alternativas concretas de la misma categoria mas alla del modelo base.

## Limitaciones y advertencias

- No ha sido evaluado de forma independiente en leaderboards publicos; el rendimiento real en tareas de codigo no esta verificado mas alla del smoke testing con llama-server.
- El dataset de destilacion es pequeno (400 trayectorias), lo que puede limitar la generalizacion a dominios de codigo no representados.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en APIs o librerias poco comunes.
- La tabla PLE de 20.5B parametros no fue ajustada y debe descargarse por separado; emparejar un PLE incompatible puede degradar la calidad.
- Idiomas soportados no declarados explicitamente; el comportamiento multilingue depende del modelo base.
- El autor es un usuario comunitario (banyohavlusu23), no el equipo oficial de Qwen; no hay garantias de mantenimiento ni soporte.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base y del dataset de destilacion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de destilacion: https://huggingface.co/datasets/DSFFGFG456/fable-5-coding-and-debugging-traces
- PLE Q8_0 recomendado: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-PLE-Q8_0-GGUF
