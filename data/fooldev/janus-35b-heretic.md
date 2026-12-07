# FoolDev/Janus-35B-HERETIC

## Resumen

Janus-35B-HERETIC es un empaquetado en formato GGUF del modelo `llmfan46/Qwen3.6-35B-A3B-uncensored-heretic`, una variante "abliterada" (con el comportamiento de rechazo atenuado en la capa base) del Qwen 3.6 35B-A3B, un transformer de mezcla de expertos (MoE) desarrollado originalmente por el equipo Qwen de Alibaba. El autor del repositorio, FoolDev, no entrena ni modifica los pesos: redistribuye byte a byte una cuantización Q4_K_M del modelo base y le añade una plantilla de chat corregida, un puente para Ollama y un proyector de visión, de modo que el modelo funcione "a la primera" en herramientas de inferencia locales.

El interés practico del modelo reside en su relacion capacidad/coste: con unos 34.700 millones de parametros totales pero solo unos 3000 millones activos por token, ofrece un rendimiento propio de un modelo denso de 35B con el coste de computo de uno mucho mas pequeno. Su contexto nativo de 262.144 tokens y una cache KV inusualmente reducida lo hacen atractivo para tareas de contexto largo en hardware de consumo, algo poco habitual en esta categoria.

La etiqueta "HERETIC" y "uncensored" indica que el modelo ha sido sometido a un proceso de abliteracion de estilo MPOA que reduce las respuestas de rechazo. Esto lo hace relevante para investigadores que estudian alineamiento, comportamiento de rechazo y seguridad en modelos abiertos, pero tambien implica riesgos de uso que conviene tener presentes en cualquier despliegue en produccion. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), linaje Qwen 3.6 35B-A3B; etiqueta GGUF `qwen35moe` |
| Parametros totales | 34.660.610.688 (~34,7B) |
| Parametros activos | ~3B por token (8 expertos enrutados + 1 compartido de 256, en 40 capas) |
| Longitud de contexto | 262.144 tokens nativos; extensible hacia ~1.010.000 con YaRN (no habilitado en el bundle) |
| Tipos de cuantizacion | Q4_K_M (~21,23 GB); otras cuantizaciones disponibles en el repo GGUF upstream |
| Idiomas soportados | en, zh, ru, es, fr, it, ja, ko, de, ar, tr, pl, sv, nl, he, id, uk, fa, pt, ms, fi, el (22 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp/Ollama); proyector de vision `mmproj-BF16.gguf` separado |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos con 40 capas, de las cuales 10 son de atencion completa y 30 de atencion lineal. Cada token activa 8 expertos enrutados mas 1 compartido de un total de 256, lo que da los ~3B parametros activos sobre los ~34,7B totales. La dimension de cabeza de atencion es 256, con 2 cabezas KV y un vocabulario de 248.320 tokens. La cache KV es notablemente pequena en relacion al tamano del modelo, lo que abarata el contexto largo respecto a los pesos. El modelo incluye un proyector de vision (`mmproj-BF16.gguf`) para entrada de imagenes, por lo que la pipeline declarada es `image-text-to-text`.

Sobre el entrenamiento, la model card es explicita: este repositorio no entrena nada. Se trata de una redistribucion de una cuantizacion Q4_K_M del modelo base de llmfan46, que a su vez es una abliteracion de estilo MPOA del Qwen 3.6 35B-A3B original. Los datasets listados en el frontmatter (Creative_Writing_ShareGPT_Enhanced, rStar-Coder, dataclaw, Opus-4.7-Reasoning, UltraData-Math, Crow-Heretic-TeichAI-Unified) y la atribucion "Teacher: Claude Fable 5" proceden de revisiones anteriores de la ficha y el propio autor los marca como no verificados: el modelo base no los nombra ni el repositorio los reproduce o mide. Deben tratarse como atribucion, no como registro de entrenamiento. La innovacion tecnica destacable es la abliteracion upstream y el empaquetado MTP-clean (sin bloque de prediccion multi-token, por lo que no requiere recorte).

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 262.144 tokens.
- Razonamiento y modo "thinking" (etiquetas think), segun la herencia del modelo base.
- Generacion de codigo, con soporte declarado por los datasets upstream (rStar-Coder).
- Matematicas, con soporte declarado por UltraData-Math.
- Entrada de imagenes (image-text-to-text) mediante el proyector de vision incluido.
- Soporte de tool calling / function calling y uso como agente multi-paso (tags `agent`, `endpoints_compatible`).
- Capacidades multilingues en 22 idiomas, con especial cobertura de en, zh, ru, es, fr e it.
- Comportamiento de rechazo atenuado (uncensored / heretic), orientado a investigacion de alineamiento.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus 262.144 tokens de ventana, manteniendo el hilo de casos complejos sin truncar el historial; la cache KV reducida permite servir sesiones largas en una sola GPU.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para revision de parches, generacion de tests o documentacion tecnica, con coste de computo bajo por token (~3B activos).
- Agente de automatizacion con herramientas: su soporte de function calling y razonamiento multi-paso permite construir agentes que consultan APIs, ejecutan comandos y encadenan decisiones sobre el resultado.
- Analisis de documentos e imagenes: con el proyector de vision puede extraer informacion de capturas, diagramas o formularios y combinarla con texto en un mismo prompt.
- Investigacion sobre alineamiento y seguridad: la variante abliterada permite estudiar el comportamiento de rechazo, medir sesgos y comparar respuestas frente al modelo base sin censura, en un entorno controlado.
- Procesamiento de corpus multilingues: con 22 idiomas cubiertos puede clasificar, resumir o traducir contenido en espanol, chino, ruso, arabe, etc., dentro de un mismo pipeline.
- Despliegue local en estaciones de trabajo: el GGUF Q4_K_M (~21 GB) se ejecuta en Ollama o llama.cpp en equipos con una sola GPU de 24 GB, lo que facilita prototipado sin infraestructura en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas comparativas; solo declara la procedencia del modelo y las instrucciones de despliegue.

## Requisitos de hardware

- VRAM estimada: el Q4_K_M ocupa ~21,23 GB de pesos; con cache KV y overhead, el consumo ronda los 22-24 GB en contexto corto y crece con la longitud de contexto (aunque la cache KV es reducida).
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M en contexto moderado; A100 40/80 GB o H100 para contexto completo de 262K y vision; RTX 3090 (24 GB) como opcion economica.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con Q4_K_M; cuantizaciones menores (Q3, Q2) permiten bajar a 16 GB, con perdida de calidad.
- Opciones de despliegue: Ollama (`ollama run hf.co/FoolDev/Janus-35B-HERETIC:latest`), llama.cpp (`llama-server --jinja`, con `--mmproj` para vision), LM Studio, Jan, llama-cpp-python, Open WebUI, KoboldCpp.
- Latencia y throughput: no disponibles en la informacion proporcionada; al activar solo ~3B parametros por token, se espera un throughput superior al de un denso de 35B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Janus-35B-HERETIC | ~34,7B | ~3B | 262.144 | Apache 2.0 | GGUF Q4_K_M, uncensored, vision |
| Qwen 3.6 35B-A3B (base) | ~34,7B | ~3B | 262.144 | Apache 2.0 | Modelo original con alineamiento estandar |
| Qwen3.6-35B-A3B-uncensored-heretic | ~34,7B | ~3B | 262.144 | Apache 2.0 | Abliteracion upstream, sin empaquetado Ollama |
| Thanatos-27B-HERETIC (hermano) | ~27B | denso | no disponible | Apache 2.0 | Alternativa densa del mismo autor |

La comparativa con modelos de otros linajes (por ejemplo, densos de 27-35B como Llama o Mistral) no esta disponible en la informacion proporcionada; no se aportan cifras de rendimiento porque no se han publicado.

## Limitaciones y advertencias

- La abliteracion reduce el rechazo, pero no elimina sesgos ni garantiza respuestas seguras; puede generar contenido ofensivo o inapropiado.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluaciones publicadas que lo cuantifiquen.
- Los datasets y la atribucion "Teacher: Claude Fable 5" figuran como no verificados por el propio autor; no deben citarse como registro de entrenamiento.
- El contexto extendido con YaRN (~1M) no esta habilitado en el bundle; usarlo requiere configuracion manual y puede degradar la calidad.
- El soporte multilingue de 22 idiomas es declarado, pero no se aportan metricas por idioma; el rendimiento en lenguas minoritarias puede ser inferior.
- La licencia Apache 2.0 permite uso comercial, pero el caracter uncensored traslada al desplegador la responsabilidad sobre el contenido generado y su moderacion.
- El repositorio ocupa 176,9 GB por incluir multiples cuantizaciones; conviene descargar solo el archivo necesario.
- Es una redistribucion de cuantizacion: no incorpora mejoras de entrenamiento propias y su calidad depende integramente del modelo base upstream.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FoolDev/Janus-35B-HERETIC
- Modelo base: https://huggingface.co/llmfan46/Qwen3.6-35B-A3B-uncensored-heretic
- GGUF upstream: https://huggingface.co/llmfan46/Qwen3.6-35B-A3B-uncensored-heretic-GGUF
- Modelo hermano: https://huggingface.co/FoolDev/Thanatos-27B-HERETIC
- Modelo Qwen original: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
