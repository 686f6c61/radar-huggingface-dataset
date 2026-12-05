# KSTRLAI/Colossus-2.2-Code

## Resumen

Colossus 2.2 Code es un modelo de generacion de codigo desarrollado por KSTRL (publicado bajo el identificador KSTRLAI en Hugging Face), con 4.022 millones de parametros en precision completa y una ventana de contexto declarada de hasta 262.144 tokens. Su especialidad son dos nichos concretos: el desarrollo para Roblox en Luau (scripts, ModuleScripts, GUIs, DataStores, networking, Fusion y React-Lua) y la construccion de interfaces web modernas con HTML, CSS, JavaScript, React y Tailwind. Ademas de estas areas, el autor indica que el modelo puede escribir codigo en otros lenguajes.

El modelo deriva de la familia Qwen3, segun las etiquetas del repositorio, y se distribuye con pesos fusionados en bf16 junto con dos cuantizaciones GGUF (Q4_K_M y Q8_0) pensadas para despliegue local en GPUs de consumo de 8 GB. Incorpora un modo de razonamiento por pasos que se activa en problemas complejos mediante etiquetas think, mientras que las peticiones simples reciben respuesta directa.

Su relevancia practica esta en cubrir un hueco poco atendido por los modelos generalistas: el ecosistema de Roblox y Luau, donde la mayoria de los modelos grandes no tienen entrenamiento especifico, y en ofrecer un tamano (4B) que cabe en hardware modesto manteniendo una ventana de contexto muy amplia para trabajar con ficheros y repositorios completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3, segun etiquetas del repo); detalles de capas y atencion no disponibles |
| Parametros totales | 4.022.468.096 (4,02 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 262.144 tokens (se recomienda 16K o mas para ficheros largos) |
| Tipos de cuantizacion | bf16 (16-bit fusionado), GGUF Q4_K_M, GGUF Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, dos shards) y GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 4.022 millones de parametros, construido sobre la familia Qwen3 segun las etiquetas del repositorio. El autor no detalla en la model card el numero de capas, la configuracion de atencion ni si emplea mecanismos como GQA o atencion lineal; tampoco especifica el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La configuracion declarada soporta contextos de hasta 262.144 tokens.

La innovacion destacable que si se documenta es el modo de razonamiento: en problemas dificiles el modelo genera un borrador de razonamiento dentro de etiquetas think antes de emitir la respuesta final, y en peticiones simples responde de forma directa. El repositorio incluye plantilla de chat (`chat_template.jinja`) compatible con `apply_chat_template` de Transformers y con el flag `--jinja` de llama.cpp, lo que permite separar el bloque de razonamiento de la respuesta final en el despliegue.

## Capacidades

- Generacion de codigo en Luau para Roblox: scripts, ModuleScripts, GUIs, DataStores, networking, Fusion y React-Lua.
- Generacion de codigo web: HTML, CSS, JavaScript, React y Tailwind.
- Escritura de codigo en otros lenguajes ademas de las especialidades declaradas.
- Razonamiento por pasos en problemas complejos mediante etiquetas think.
- Conversacion multi-turno con roles system, user y assistant a traves de la plantilla de chat incluida.
- Procesamiento de contexto largo (hasta 262.144 tokens) para trabajar con ficheros y repositorios extensos.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso autonomo: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision o audio: no disponibles.

## Casos de uso

- Desarrollo de sistemas para Roblox: el modelo puede generar ModuleScripts completos con logica de DataStore, cache con TTL y gestion de errores, un escenario donde los modelos generalistas suelen fallar por falta de familiaridad con las APIs de Roblox.
- Creacion de interfaces de usuario en React-Lua para Roblox: permite generar componentes de GUI con patrones de React adaptados al entorno de Roblox, aprovechando su entrenamiento especifico en Fusion y React-Lua.
- Prototipado rapido de interfaces web: con soporte de React y Tailwind, se puede usar para generar componentes de navbar, formularios o layouts responsivos directamente en el editor o en un pipeline de generacion.
- Asistencia en repositorios largos: gracias a la ventana de hasta 262.144 tokens, puede recibir varios ficheros de un proyecto y generar codigo coherente con el contexto existente, algo util para refactorizaciones o para anadir funcionalidad a un modulo grande.
- Despliegue local en estaciones de trabajo con GPU de 8 GB: las cuantizaciones Q4_K_M (2,5 GB) y Q8_0 (4,3 GB) permiten ejecutar el modelo en llama.cpp, Ollama o LM Studio sin infraestructura en la nube, util para equipos que no pueden enviar codigo a servicios externos.
- Generacion de scripts de automatizacion y utilidades en Lua: el conocimiento del lenguaje Lua subyacente a Luau sirve tambien para scripting general, herramientas de build o tareas de automatizacion fuera de Roblox.
- Educacion y revision de codigo: el modo de razonamiento por pasos permite obtener explicaciones del proceso seguido, util para revisar por que el modelo propone una solucion concreta en un problema de logica o de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M aproximadamente 2,5 GB de pesos; Q8_0 aproximadamente 4,3 GB; bf16 aproximadamente 8,0 GB, sin contar el espacio de cache KV para el contexto.
- GPU de 8 GB: Q4_K_M y Q8_0 caben con margen para una ventana de contexto util; bf16 es ajustado y suele requerir offload o mas memoria para contextos largos.
- GPU recomendadas: no se especifican modelos concretos; por tamano, cualquier GPU consumer con 8 GB o mas (gama RTX x060/x070 y superiores) es suficiente para las cuantizaciones GGUF.
- Cabe en GPU de consumo: si, con Q4_K_M o Q8_0 en 8 GB.
- Opciones de despliegue: Transformers (bf16), llama.cpp (`llama-cli`, `llama-server` con `--jinja`), Ollama (mediante Modelfile), LM Studio. El repo esta etiquetado como compatible con text-generation-inference y endpoints.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Colossus 2.2 Code | 4,02 B | 262.144 tokens | Luau/Roblox y web UI | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| Qwen3 (variantes pequenas) | no disponible en esta ficha | no disponible | Codigo y texto general | Apache 2.0 en varias variantes | Hugging Face |
| Modelos de codigo de 3-7B de proposito general | no disponible | no disponible | Codigo multilingue | variable | Hugging Face |

No se dispone de datos de benchmarks del modelo que permitan una comparacion cuantitativa con alternativas de la misma categoria; la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- El propio autor advierte de que el codigo generado puede contener errores, APIs obsoletas o patrones inseguros; todo debe revisarse y probarse antes de llevarlo a produccion.
- El bloque de razonamiento (etiquetas think) es un borrador y no garantiza una solucion correcta.
- No se documentan los idiomas soportados; el comportamiento fuera del ingles (idioma de la model card) es incierto.
- No se detalla la composicion del dataset de entrenamiento ni si hubo alineacion (RLHF/DPO), por lo que no se pueden evaluar sesgos conocidos.
- La ventana de 262.144 tokens es la soportada por la configuracion, pero el autor recomienda 16K o mas para ficheros largos; el rendimiento real en contextos muy largos no esta documentado.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las obligaciones de atribucion y las condiciones de los datos de entrenamiento, que no se detallan.
- El modelo tiene un volumen de descargas bajo (426) y ningun like en el momento de la consulta, lo que limita la evidencia de uso en produccion por terceros.
- No hay informacion sobre soporte de tool calling ni de agentes, capacidades relevantes si se pretende integrar en pipelines automatizados.

## Enlaces

- Hugging Face: https://huggingface.co/KSTRLAI/Colossus-2.2-Code
- No se han encontrado en la busqueda web otros enlaces (papers, blogs, repositorios o demos) asociados al modelo.
