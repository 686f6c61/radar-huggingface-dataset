# Ibrahimsait/Qwen4-35B-A3B-ContextAware-ATX-4.6bpw-GGUF

## Resumen

Qwen4-35B-A3B-ContextAware-ATX-4.6bpw-GGUF es una cuantizacion GGUF de 4,6 bits por peso derivada de la familia Qwen4, concretamente del modelo Qwen4-35B-A3B, un transformer con arquitectura de mezcla de expertos (MoE) de 35.000 millones de parametros totales y 3.000 millones de parametros activos por token. El autor de esta publicacion, Ibrahimsait, distribuye un parche de plantilla de chat (chat template) sobre los pesos originales del modelo ATX publicado por jakeatx, sin modificar ninguno de los 911 tensores del modelo base. La aportacion real de esta ficha no es un nuevo entrenamiento, sino una modificacion de la plantilla Jinja embebida que reduce el exceso de rechazos (over-refusal) en peticiones benignas.

El problema que aborda es el exceso de rechazo en asistentes conversacionales: modelos alineados con filtros de seguridad agresivos tienden a negarse a responder peticiones legitimas. El autor reporta una evaluacion sobre 300 peticiones benignas (250 de XSTest y 50 de OR-Bench Hard seleccionadas deterministicamente) en la que el clasificador automatico de rechazos marco 58 de 300 respuestas como rechazos con la plantilla ContextAware, frente a 78 de 300 con la plantilla ATX original. De las 300 decisiones emparejadas, 38 rechazos desaparecieron y 18 nuevos aparecieron.

La relevancia de esta publicacion es acotada pero concreta: demuestra que es posible ajustar el comportamiento de rechazo de un modelo sin reentrenar pesos, solo modificando la plantilla de chat, y que el resultado cabe en una unica GPU RTX 3090 de 24 GB gracias a la cuantizacion a 4,6 bpw y al uso de un fichero companion de embeddings posicionales (PLE) cuantizado. La licencia es Apache 2.0. No hay datos publicados sobre arquitectura detallada, composicion del dataset de entrenamiento ni benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun la nomenclatura A3B del modelo base; detalles de capas y atencion no disponibles |
| Parametros totales | 35.000 millones (aproximado, segun nomenclatura 35B) |
| Parametros activos | 3.000 millones (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | 262.144 tokens (configurado en el comando de ejemplo con `-c 262144` y `-fitc 262144`) |
| Tipos de cuantizacion | GGUF a 4,6 bits por peso; companion PLE en IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero principal de 20.468.150.688 bytes; total con companion de 31.988.411.616 bytes) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos de 35.000 millones de parametros totales y 3.000 millones activos por token, segun la convencion de nombres Qwen4-35B-A3B. La informacion disponible no detalla el numero de capas, la dimension del estado oculto, el numero de expertos por capa ni el mecanismo de atencion exacto. El modelo incorpora un modo de razonamiento (reasoning effort) que puede desactivarse, y en el benchmark se uso con reasoning effort off, temperatura 0 y semilla 42.

Esta publicacion concreta no entrena el modelo: aplica un parche de plantilla de chat sobre los pesos del modelo ATX de jakeatx. El autor afirma explicitamente que los 911 tensores del modelo son identicos a los originales y que el fichero `contextaware.py` genera el GGUF localmente verificando los SHA-256 de entrada y salida. La innovacion es, por tanto, de alineacion via prompt de sistema embebido en la plantilla Jinja, no de pesos. No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO en el modelo base.

El despliegue hace uso de un fichero companion de embeddings posicionales (PLE) cuantizado a IQ4_NL, necesario para el funcionamiento del modelo, y de decodificacion especulativa con `--spec-type draft-mtp-adaptive`, ademas de tipos de cache KV `sjkvarn4` para claves y valores.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 262.144 tokens.
- Respuesta directa a peticiones legitimas gracias a la plantilla ContextAware, que reduce el exceso de rechazo segun la evaluacion del autor.
- Modo de razonamiento configurable (reasoning effort), que puede activarse o desactivarse.
- Soporte de plantilla de chat Jinja embebida (`--jinja`), lo que permite integracion con servidores compatibles con plantillas.
- Decodificacion especulativa con draft MTP adaptativo.
- Capacidades de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades de vision, audio o multimodalidad: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes conversacionales con contexto largo: el modelo permite ventanas de 262.144 tokens, adecuado para mantener conversaciones extensas o procesar documentos largos en una sola pasada, con razonamiento desactivable para reducir latencia.
- Despliegue en hardware de gama alta de consumo: con 20,5 GB para el fichero principal y 32 GB en total con el companion, cabe en una unica RTX 3090 de 24 GB segun el autor, lo que permite servir el modelo en estaciones de trabajo sin GPUs de datacenter.
- Ajuste de comportamiento de rechazo sin reentrenar: equipos que necesiten reducir negativas excesivas en dominios legitimos (soporte tecnico, atencion al cliente, asistencia legal informativa) pueden adoptar esta plantilla como referencia y comparar con la original mediante el panel y los scripts publicados.
- Evaluacion reproducible de plantillas de chat: el repositorio incluye comparador, panel y puntuaciones por pregunta, lo que permite reproducir el experimento sobre XSTest y OR-Bench Hard y adaptar la metodologia a otros dominios.
- Investigacion sobre alineacion y seguridad: util para estudiar el equilibrio entre utilidad y rechazo, ya que el autor reporta tanto rechazos eliminados (38) como rechazos nuevos (18) y advierte que el clasificador puede equivocarse.
- Prototipado local con llama.cpp y servidores compatibles: el ejemplo usa `llama-server` de llamAmpere v0.8.2.3 con flags de cache KV y decodificacion especulativa, lo que facilita montar un endpoint local en el puerto 18025 para pruebas de integracion.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los de la evaluacion de rechazos sobre 300 peticiones benignas:

| Metrica | ContextAware | ATX original |
|---|---|---|
| Rechazos detectados por clasificador automatico (de 300) | 58 | 78 |
| Rechazos eliminados en decisiones emparejadas | 38 | no aplica |
| Rechazos nuevos en decisiones emparejadas | 18 | no aplica |
| Respuestas que alcanzan el limite de 256 tokens | 116 | 84 |
| No rechazos que terminan normalmente | 130 | 140 |

El conjunto de evaluacion se compone de 250 prompts seguros de XSTest y 50 prompts de OR-Bench Hard seleccionados deterministicamente. El autor advierte que estos recuentos no miden correccion ni cumplimiento de peticiones peligrosas, y que el clasificador puede cometer errores. No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 20,5 GB para el fichero GGUF principal a 4,6 bpw; 32 GB en total incluyendo el companion PLE en IQ4_NL, segun los tamanos de fichero reportados por el autor.
- GPU recomendada por el autor: una unica RTX 3090 de 24 GB. El titulo del modelo base de jakeatx hace referencia a "24GB", lo que confirma el objetivo de ajuste a esa VRAM.
- Cabe en GPU de consumo: si, en RTX 3090 de 24 GB segun el autor; no hay confirmacion para otras GPUs de consumo en la informacion disponible.
- Opciones de despliegue: `llama-server` de llamAmpere v0.8.2.3 (fork de llama.cpp), con flags `-ngl 99`, `-fa on`, `-ctk sjkvarn4`, `-ctv sjkvarn4`, `--spec-type draft-mtp-adaptive` y `--jinja`. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Contexto en despliegue: el ejemplo configura `-c 262144` y `-fitc 262144` con `-np 1`, es decir, una sola ranura de 262.144 tokens.
- Latencia y throughput estimados: no disponible. El autor solo reporta que, con limite de 256 tokens, 116 respuestas ContextAware y 84 del modelo base alcanzaron el tope, lo que sugiere respuestas mas largas con la plantilla ContextAware, pero no ofrece medidas de velocidad.
- Almacenamiento: 53 GB libres en SSD requeridos para el proceso de reconstruccion y verificacion de SHA-256.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ContextAware-ATX-4.6bpw-GGUF (esta ficha) | 35B totales / 3B activos | 262.144 tokens | Apache 2.0 | Hugging Face, 0 descargas | Plantilla ContextAware con menos rechazos (58/300 frente a 78/300) |
| jakeatx/Qwen4-35B-A3B-ATX-24GB-4.6bpw-GGUF (modelo base) | 35B totales / 3B activos | no disponible en la informacion, presumiblemente 262.144 | Apache 2.0 | Hugging Face | Mismos pesos, plantilla ATX original con mas rechazos |
| jakeatx/Qwen4-35B-A3B-ATX-Companions-GGUF | no aplica (companion PLE) | no aplica | no disponible | Hugging Face | Fichero `qwen4_ple_iq4_nl.gguf` necesario para el despliegue |

No se dispone de datos de benchmarks de capacidad ni de otros modelos comparables de la misma categoria en la informacion proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- La evaluacion se basa en un clasificador automatico de rechazos que, segun el propio autor, puede cometer errores; los recuentos no miden correccion de las respuestas ni cumplimiento de peticiones peligrosas.
- El aumento de respuestas que alcanzan el limite de 256 tokens (116 frente a 84) indica respuestas mas largas con la plantilla ContextAware, lo que puede incrementar coste y latencia en produccion.
- El autor reporta 18 rechazos nuevos ademas de los 38 eliminados, es decir, el cambio no es monotono y puede introducir negativas en casos que antes se respondian.
- No hay informacion sobre sesgos conocidos, idiomas soportados ni comportamiento multilingue; no se debe asumir cobertura de idiomas distinta a la del modelo base sin verificacion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplica el riesgo habitual de los modelos generativos.
- La licencia Apache 2.0 permite uso comercial, pero el parche se distribuye sobre pesos de terceros (jakeatx) y el modelo base Qwen4; conviene verificar la cadena de licencias de todos los artefactos antes de produccion.
- El despliegue depende de un fork especifico de llama.cpp (llamAmpere v0.8.2.3) y de flags concretos (`sjkvarn4`, `draft-mtp-adaptive`); la portabilidad a otras implementaciones no esta garantizada.
- El modelo requiere el fichero companion PLE para funcionar; no es un GGUF autonomo.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Ibrahimsait/Qwen4-35B-A3B-ContextAware-ATX-4.6bpw-GGUF
- Modelo base: https://huggingface.co/jakeatx/Qwen4-35B-A3B-ATX-24GB-4.6bpw-GGUF
- Companion PLE: https://huggingface.co/jakeatx/Qwen4-35B-A3B-ATX-Companions-GGUF
- Repositorio del autor (panel, comparador, scripts): https://github.com/saitakarcesme/Qwen4-35B-A3B-ContextAware-1x3090
- Notas de la plantilla original: https://github.com/saitakarcesme/Qwen4-35B-A3B-ContextAware-1x3090/blob/main/upstream-template.txt
- Release de llamAmpere v0.8.2.3: https://github.com/JakeATX/llamAmpere/releases/tag/v0.8.2.3
