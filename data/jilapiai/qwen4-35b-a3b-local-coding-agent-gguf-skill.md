# JilapiAi/Qwen4-35B-A3B-Local-Coding-Agent-GGUF-Skill

## Resumen

JilapiAi/Qwen4-35B-A3B-Local-Coding-Agent-GGUF-Skill es un envoltorio de distribucion para uso local del modelo Qwen4-35B-A3B de Qwen, publicado en formato GGUF y acompanado de una skill de agente de programacion y de un Modelfile para Ollama. El objetivo es convertir un modelo MoE de codigo abierto en un agente de programacion privado y sin coste por token, que pueda conectarse a herramientas como Claude Code, OpenCode, Cline, Roo Code o Cursor en lugar de una API de pago.

El modelo base es un transformer de mezcla de expertos (MoE) de 35.000 millones de parametros totales con 3.000 millones activos por token, y una tabla de embeddings de n-gramas de unos 20.000 millones de parametros (denominada "engram") que puede leerse desde SSD. Declara una longitud de contexto nativa de 1.048.576 tokens y soporte de entrada de imagen mediante un proyector visual opcional (pipeline image-text-to-text). La licencia es Apache 2.0.

Su relevancia actual radica en la combinacion de un modelo orientado a agentes de codigo de larga duracion con un empaquetado en archivos GGUF unicos, cuantizados por bartowski y verificados por el autor del repositorio el 25 de diciembre de 2026, lo que permite ejecutarlo en equipos de consumo con entre 16 y 48 GB de memoria combinada (RAM y VRAM) y sin factura de API. El repositorio registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con tabla de embeddings de n-gramas ("engram") de unos 20.000 millones de parametros |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | IQ2_XS, IQ2_M, IQ3_XXS, Q3_K_M, IQ4_XS, Q4_K_M, Q5_K_M; proyector visual F16 (mmproj) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo unico `.gguf`), mas proyector multimodal `mmproj` en GGUF F16 |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos dispersa: 35B de parametros totales con solo 3B activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. Ademas incorpora una tabla de embeddings de n-gramas de aproximadamente 20B de parametros ("engram") que los runtimes pueden mantener en disco y leer bajo demanda mediante mmap, de modo que no ocupa RAM de forma permanente. La model card describe el modelo como orientado a agentes de larga duracion, con refuerzo en programacion de frontend, 3D y desarrollo de videojuegos, y con capacidad de entrada de imagen mediante un proyector visual opcional (pipeline image-text-to-text). El contexto nativo declarado es de 1.048.576 tokens.

Los detalles de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO y tecnicas de post-entrenamiento) no estan disponibles en la informacion proporcionada para el modelo base ni para este derivado. Este repositorio concreto no re-entrena pesos: empaqueta las cuantizaciones GGUF publicadas por bartowski (que a su vez derivan de los pesos oficiales de Qwen) y anade material de integracion como el Modelfile de Ollama y una skill de agente de programacion en `skill/SKILL.md`.

## Capacidades

- Generacion de texto y razonamiento orientado a programacion, con enfasis declarado en frontend, 3D y desarrollo de videojuegos.
- Agente de programacion de larga duracion: la model card lo describe como modelo agentico de horizonte largo y la skill incluida cubre tareas de codigo y depuracion de pila completa.
- Entrada de imagen (image-text-to-text): permite pasar capturas de interfaz o dialogos de error cuando se carga el proyector visual `mmproj` de 0,90 GB.
- Uso como backend de agentes de codigo de terceros: Claude Code, OpenCode, Cline, Roo Code y Cursor.
- Integracion en Ollama mediante Modelfile con la skill de agente incorporada, y ejecucion en LM Studio, Jan y llama.cpp.
- Contexto extenso (1.048.576 tokens nativos) para sesiones de agente y archivos completos, aunque la propia model card recomienda empezar con contextos mas pequenos en local.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte de tool calling, function calling y modo de razonamiento explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Agente de programacion local sin coste de API: el modelo se conecta a Cline, Roo Code, OpenCode o Claude Code como backend y ejecuta tareas de edicion de codigo y depuracion de pila completa con la skill incluida en `skill/SKILL.md`, eliminando el gasto de suscripcion de unos 20 USD al mes o de 100-200 USD al mes en uso intensivo de API.
- Depuracion de errores a partir de capturas: con el proyector visual F16 (0,90 GB) se le puede pasar una captura de un dialogo de error o de una interfaz rota para que identifique el fallo y proponga el parche en la misma sesion de agente.
- Asistencia a equipos con requisitos de privacidad: al ejecutarse offline en portatil o sobremesa, el codigo fuente no sale de la maquina, lo que encaja en entornos con politicas estrictas de confidencialidad.
- Trabajo sobre repositorios y archivos completos: el contexto nativo de 1.048.576 tokens permite cargar archivos enteros o sesiones largas de agente sin trocear el contenido, siempre que la memoria disponible lo permita.
- Despliegue rápido en Ollama con una skill ya preparada: el repositorio incluye un Modelfile que integra el agente de programacion, de modo que basta con descargar el GGUF recomendado (IQ4_XS, 32,23 GB) y arrancar en Ollama, LM Studio o Jan.
- Ahorro en estaciones de trabajo modestas mediante cuantizacion agresiva: la cuantizacion IQ2_XS (23,59 GB) y la lectura del engram desde SSD permiten operar en maquinas de 16 GB de memoria combinada para tareas de contexto corto.
- Generacion de prototipos de frontend, escenas 3D y videojuegos: es el area de refuerzo declarada por Qwen para el modelo base, util para iteraciones rápidas en local sin consumir cuota de API.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion proporcionada son los citados por la guia de Unsloth para el modelo base Qwen4-35B-A3B. No se dispone de resultados completos de MMLU, HumanEval, GSM8K ni de otros benchmarks en la informacion disponible.

| Benchmark | Resultado | Fuente |
|---|---|---|
| DeepSWE v1.1 | 61,8 | Guia de ejecucion de Unsloth, citada en la model card |
| Terminal-Bench 4.1 | 21,2 | Guia de ejecucion de Unsloth, citada en la model card |

## Requisitos de hardware

- Memoria combinada (RAM + VRAM) estimada por Unsloth, con el engram en SSD: 1 bit 10-11 GB; 2 bits 12-16 GB; 3 bits 17-19 GB; 4 bits 21-25 GB; 5 bits 26-28 GB; 6 bits 29-31 GB.
- Tamanos de archivo GGUF por cuantizacion: IQ2_XS 23,59 GB; IQ2_M 25,52 GB; IQ3_XXS 27,92 GB; Q3_K_M 29,72 GB; IQ4_XS 32,23 GB (recomendada); Q4_K_M 37,31 GB; Q5_K_M 43,15 GB. Proyector visual F16: 0,90 GB.
- Recomendacion de memoria segun la model card: 16 GB para IQ2_XS; 16-24 GB para IQ2_M; 24 GB para IQ3_XXS; 24-32 GB para Q3_K_M; 32 GB para IQ4_XS; 32-48 GB para Q4_K_M; 48 GB o mas para Q5_K_M.
- Cabe en GPU de consumo, pero la tabla de la model card esta expresada en memoria combinada RAM + VRAM y no desglosa VRAM pura por GPU concreta. No se especifican modelos de GPU (A100, H100, RTX 4090) en la informacion disponible.
- Los archivos son mayores que la RAM disponible porque cada GGUF incluye la tabla de embeddings de n-gramas de unos 20 GB; los runtimes pueden mantenerla en disco y leerla bajo demanda. En llama.cpp los parametros indicados son `--load-mode mmap --lazy-mode on -ot per_layer_token_embd=CPU`; Unsloth Desktop lo aplica de forma automatica.
- Se recomienda reservar como minimo el tamano del archivo en espacio libre en disco y usar SSD.
- Opciones de despliegue soportadas: Ollama (etiqueta `qwen4:35b-a3b` del modelo base), llama.cpp, LM Studio, Jan y Unsloth Desktop. No se mencionan vLLM ni TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

La informacion proporcionada no incluye datos de otros modelos de la misma categoria ni de los modelos comparados, salvo la referencia a las cuantizaciones de bartowski y de unsloth del mismo modelo base. Se indica "no disponible" en los campos sin dato.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JilapiAi/Qwen4-35B-A3B-Local-Coding-Agent-GGUF-Skill | 35B totales, 3B activos (MoE) | 1.048.576 tokens | DeepSWE v1.1: 61,8; Terminal-Bench 4.1: 21,2 (del modelo base) | Apache 2.0 | GGUF en Hugging Face; 0 descargas y 0 likes en la consulta |
| bartowski/Qwen4-35B-A3B-GGUF | Mismo modelo base | Mismo contexto | Mismo modelo base | Apache 2.0 (heredada) | Cuantizaciones de referencia enlazadas por el repositorio |
| unsloth/Qwen4-35B-A3B-GGUF | Mismo modelo base | Mismo contexto | Mismo modelo base | Apache 2.0 (heredada) | Unos 43,3 millones de descargas segun la model card |
| Modelos comparables de otros fabricantes | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y el material de integracion (skill, prompts y Modelfile) procede de un autor unico sin validacion externa publicada.
- Los tamanos de archivo son grandes (23,59 GB en IQ2_XS hasta 43,15 GB en Q5_K_M) porque cada GGUF arrastra la tabla de engram de unos 20 GB; con memoria insuficiente el rendimiento dependera de la velocidad del SSD.
- La cuantizacion IQ2_XS esta orientada a memoria minima y a contexto corto, lo que puede degradar la calidad frente a IQ4_XS o Q4_K_M.
- bartowski marca su IQ1_M (21,80 GB) como "not recommended"; el repositorio lo excluye de la tabla.
- Riesgo de alucinacion en codigo y comandos de terminal: no hay datos publicados de tasas de error ni de evaluacion especifica de la variante GGUF.
- El contexto nativo declarado es de 1.048.576 tokens, pero la propia model card recomienda empezar con contextos mas pequenos en local; no se detalla la degradacion de calidad segun la longitud real usada.
- Idiomas soportados no disponibles; no hay informacion sobre el comportamiento en castellano.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el repositorio no documenta terminos adicionales ni restricciones de uso aceptable.
- No se han publicado datos de benchmarks de esta variante concreta; los valores de DeepSWE y Terminal-Bench citados corresponden al modelo base y proceden de una guia de terceros (Unsloth).
- No hay informacion sobre soporte de tool calling, function calling ni sobre el formato de plantilla de chat para agentes, lo que debe verificarse antes de usarlo en produccion con herramientas en bucle.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JilapiAi/Qwen4-35B-A3B-Local-Coding-Agent-GGUF-Skill
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones de bartowski: https://huggingface.co/bartowski/Qwen4-35B-A3B-GGUF
- Cuantizaciones de unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Skill de agente: https://huggingface.co/JilapiAi/Qwen4-35B-A3B-Local-Coding-Agent-GGUF-Skill/blob/main/skill/SKILL.md
- Modelfile para Ollama: https://huggingface.co/JilapiAi/Qwen4-35B-A3B-Local-Coding-Agent-GGUF-Skill/blob/main/Modelfile
- Prompts de programacion: https://huggingface.co/JilapiAi/Qwen4-35B-A3B-Local-Coding-Agent-GGUF-Skill/blob/main/prompts.md
- Descarga recomendada IQ4_XS: https://huggingface.co/bartowski/Qwen4-35B-A3B-GGUF/resolve/main/Qwen4-35B-A3B-IQ4_XS.gguf?download=true
- Proyector visual F16: https://huggingface.co/bartowski/Qwen4-35B-A3B-GGUF/resolve/main/mmproj-Qwen4-35B-A3B-f16.gguf?download=true
