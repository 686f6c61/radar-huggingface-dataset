# bartowski/j4n4_Flux-35B-A3B-CyberAgent-GGUF

## Resumen

Flux-35B-A3B-CyberAgent es un modelo de lenguaje y vision (image-text-to-text) especializado en ciberseguridad, desarrollado por el usuario j4n4 y cuantizado a GGUF por bartowski. Se construye mediante un ajuste fino con LoRA sobre el modelo Qwen4 35B-A3B, una arquitectura de mezcla de expertos (MoE) que activa aproximadamente 3.000 millones de parametros por token de un total de unos 57.000 millones en el checkpoint original. El modelo esta orientado a tareas de pentesting autorizado, trabajo de red team y blue team, auditoria de seguridad y agentes con tool calling.

La relevancia de esta version GGUF radica en que permite ejecutar un modelo MoE de gran tamano en hardware de consumo mediante cuantizacion, con soporte de decodificacion especulativa (MTP) y cuantizacion con imatrix para preservar calidad. El modelo es multimodal (acepta texto e imagen mediante un fichero mmproj), soporta un modo de respuesta directa rapida y un modo de razonamiento profundo (hibrido-thinking), y ha sido sometido a un proceso de "abliteration" que elimina las restricciones de rechazo, lo que lo hace "uncensored".

La ficha se centra en la version cuantizada GGUF publicada por bartowski, que constituye el artefacto practico para despliegue local. La informacion disponible sobre arquitectura interna detallada, contexto maximo y datos de entrenamiento es limitada; se indica explicitamente cuando un dato no esta disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), base Qwen4 35B-A3B; multimodal image-text-to-text |
| Parametros totales | 56.376.690.560 (dato real de safetensors); el autor indica 57B en el checkpoint fuente |
| Parametros activos | Aproximadamente 3B (denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K_L, Q6_K, Q6_K_S, Q5_K_M, Q4_K_L, Q4_K_M, Q4_1, IQ4_NL, IQ4_XS, Q4_0, Q3_K_L, IQ3_M, Q3_K_M, Q3_K_S, IQ3_XS (y sucesivos) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, release b13019); mmproj separado para vision |
| Tamano del repo | 880,3 GB |
| Decodificacion especulativa | Si (MTP) |
| Imatrix | Si |

## Arquitectura y entrenamiento

El modelo se basa en Qwen4 35B-A3B, una arquitectura de mezcla de expertos con aproximadamente 57.000 millones de parametros totales y unos 3.000 millones activos por token, lo que permite un coste de inferencia mucho menor que un modelo denso de tamano equivalente. Sobre esta base se aplico un ajuste fino con LoRA orientado a ciberseguridad, tool calling y tareas de agente. El pipeline es image-text-to-text, por lo que incorpora capacidad de vision mediante un fichero mmproj independiente en la distribucion GGUF.

Los datos de entrenamiento citados en la model card incluyen los conjuntos cyberstrike-sft-120k (oyildirim), cyber-security (Vyber07), agentic-tool-call-dataset-12k (pyromind), hermes-function-calling-v1 (NousResearch) y agent_trajectories (cx-cmu). No se especifica el numero total de tokens de entrenamiento ni la composicion exacta del dataset. El modelo incorpora un modo hibrido de razonamiento (hibrido-thinking) con modo directo rapido y modo de pensamiento profundo, y ha sido sometido a abliteration para eliminar rechazos. Soporta decodificacion especulativa mediante MTP, lo que acelera la generacion en llama.cpp. La cuantizacion de bartowski emplea imatrix para mejorar la calidad de los formatos de baja precision.

## Capacidades

- Generacion de texto y razonamiento en el dominio de ciberseguridad (red team, blue team, auditoria).
- Capacidad multimodal de vision: acepta imagenes junto con texto mediante el fichero mmproj.
- Tool calling y function calling, con entrenamiento especifico en trayectorias de agente.
- Razonamiento multi-paso y comportamiento agentico para tareas de seguridad.
- Modo hibrido de pensamiento: respuesta directa rapida o razonamiento profundo (etiquetas think).
- Capacidades de pentesting y analisis de seguridad ofensiva y defensiva.
- Soporte de decodificacion especulativa (MTP) para acelerar la inferencia.
- Modelo "uncensored" (abliterated): no aplica rechazos de seguridad convencionales.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Pentesting autorizado: el modelo puede asistir en la enumeracion de servicios, analisis de vulnerabilidades y redaccion de informes de prueba de intrusion, aprovechando su entrenamiento especifico en dominios de seguridad ofensiva.
- Auditoria de seguridad de codigo: analisis de fragmentos de codigo y configuraciones en busca de patrones inseguros, con soporte de tool calling para integrarse en pipelines automatizados.
- Agente de triaje de alertas (blue team): procesamiento de eventos de seguridad y generacion de resumenes y recomendaciones de respuesta, gracias a su entrenamiento en trayectorias de agente.
- Analisis de capturas de pantalla y diagramas de red: al aceptar imagenes, puede interpretar capturas de herramientas de seguridad o diagramas de arquitectura para contextualizar el analisis.
- Automatizacion de tareas de reconocimiento: integracion en flujos agenticos que invocan herramientas externas (escaneo, consulta de bases de datos de vulnerabilidades) mediante function calling.
- Formacion y simulacion de escenarios: generacion de escenarios de ataque y defensa para entrenamiento de equipos, con el modo de razonamiento profundo para explicaciones detalladas.
- Asistente de documentacion de seguridad: redaccion de politicas, procedimientos y guias tecnicas a partir de contexto largo en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: bf16 requiere unos 112,81 GB; Q8_0 unos 60 GB; Q6_K unos 53,34 GB; Q5_K_M unos 41,46 GB; Q4_K_M unos 36,13 GB; IQ4_XS unos 32,23 GB; Q3_K_M unos 29,28 GB.
- Al ser un modelo MoE con unos 3B parametros activos, el throughput es comparativamente alto respecto a modelos densos del mismo tamano total, aunque requiere memoria para los pesos completos.
- GPU recomendadas: para Q4_K_M (36,13 GB) se necesita al menos una GPU de 48 GB (A6000, L40S) o dos GPU de 24 GB; para Q8_0 o bf16 se requieren A100 80 GB o H100.
- En GPU de consumo: Q4_K_M no cabe en una RTX 4090 (24 GB) en su totalidad; podria ejecutarse con offload parcial a RAM o en configuraciones con multiples GPU. Las cuantizaciones Q3 (28-30 GB) siguen superando los 24 GB de una RTX 4090.
- Opciones de despliegue: llama.cpp (release b13019 o posterior), Ollama, y servidores compatibles con endpoints; el formato GGUF es compatible con llama.cpp y derivados.
- Para vision se requiere ademas el fichero mmproj correspondiente.
- Latencia y throughput exactos: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Flux-35B-A3B-CyberAgent (este) | ~57B totales, ~3B activos | no disponible | apache-2.0 | Especializado en ciberseguridad, multimodal, uncensored |
| Qwen4 35B-A3B (base) | ~57B totales, ~3B activos | no disponible | no disponible | Modelo base generalista, sin especializacion ni abliteration |
| Alternativas de ciberseguridad de tamano similar | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion disponible.

## Limitaciones y advertencias

- Modelo "uncensored" (abliterated): no aplica rechazos de seguridad, lo que supone un riesgo elevado de generar contenido danino si se usa sin supervision. Debe emplearse exclusivamente en contextos autorizados.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede inventar vulnerabilidades, comandos o referencias; requiere verificacion humana.
- Idioma: solo se declara soporte de ingles, lo que limita su uso en castellano y otros idiomas.
- Longitud de contexto: no disponible en la informacion proporcionada; no debe asumirse una ventana grande.
- Licencia apache-2.0: permite uso comercial, pero el modelo base Qwen4 puede tener condiciones propias que deben verificarse.
- El proceso de abliteration puede degradar capacidades generales y de razonamiento en comparacion con el modelo base.
- Uso dual: las capacidades ofensivas exigen cumplimiento estricto de marcos legales y eticos (pentesting autorizado).
- Tamano del repo (880,3 GB) y de los pesos: el despliegue requiere planificacion de almacenamiento y memoria.
- Fecha de creacion del repositorio (2026-12-08) y ausencia de descargas/likes: modelo muy reciente y sin validacion comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bartowski/j4n4_Flux-35B-A3B-CyberAgent-GGUF
- Modelo original: https://huggingface.co/j4n4/Flux-35B-A3B-CyberAgent
- llama.cpp release b13019: https://github.com/ggml-org/llama.cpp/releases/tag/b13019
- Dataset cyberstrike-sft-120k: https://huggingface.co/datasets/oyildirim/cyberstrike-sft-120k
- Dataset cyber-security: https://huggingface.co/datasets/Vyber07/cyber-security
- Dataset agentic-tool-call-dataset-12k: https://huggingface.co/datasets/pyromind/agentic-tool-call-dataset-12k
- Dataset hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Dataset agent_trajectories: https://huggingface.co/datasets/cx-cmu/agent_trajectories
