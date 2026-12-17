# kineticforge/Particle-Swift-Qwen4-35B-A3B-IQ2_XXS-Q1-GGUF

## Resumen

Particle-Swift-Qwen4-35B-A3B-IQ2_XXS-Q1-GGUF es una cuantizacion GGUF en formato IQ2_XXS + Q1 del modelo Swift-Qwen4-35B-A3B, publicado por el usuario kineticforge (organizacion UkisAI en el modelo original). Se trata de una variante MoE (mixture-of-experts) orientada a generacion de texto y programacion, con 35B parametros totales y aproximadamente 3B activos (segun la nomenclatura A3B). Su principal propuesta de valor es reducir el peso en disco a 14,76 GB frente a los 23,40 GB del GGUF IQ2_XXS original de UkisAI, un ahorro del 37% (8,64 GB), manteniendo un rendimiento muy cercano en tareas de codigo con agente.

El modelo esta disenado para ejecutarse en llama.cpp con soporte para Qwen4, Q1_0 y carga perezosa de tablas (lazy table loading). La model card documenta experimentos detallados en una RTX 5090 y en un Mac mini M4 de 16 GB, con tasas de decodificacion de ~191 tok/s en GPU y ~30 tok/s en el Mac, y una ventana de contexto configurable de hasta 65.536 tokens. Es relevante porque demuestra que un MoE de 35B puede caber en hardware de consumo con cuantizaciones extremas (IQ2_XXS + Q1) y aun asi resolver tareas reales de programacion con razonamiento activado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) basada en Qwen4, con atencion hibrida (segun resultados de busqueda sobre el modelo base) |
| Parametros totales | 56.376.690.560 (metadatos del Hub); ~35B segun nomenclatura del modelo |
| Parametros activos | ~3B (indicado por el sufijo A3B) |
| Longitud de contexto | Hasta 65.536 tokens (configurado en pruebas con RTX 5090); 40.960 con cache Q8 en Mac M4; 16.384 en modo corto |
| Tipos de cuantizacion | IQ2_XXS + Q1 (PLE, tabla de lookup integrada en el archivo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es Swift-Qwen4-35B-A3B, una arquitectura MoE derivada de Qwen4 con atencion hibrida y 256 expertos segun la informacion disponible en resultados de busqueda (referencia a ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF). La nomenclatura 35B-A3B indica 35B parametros totales y aproximadamente 3B activos por token, lo que reduce el coste computacional por token frente a un modelo denso equivalente.

Esta ficha corresponde a una cuantizacion, no a un entrenamiento nuevo. El autor aplica cuantizacion IQ2_XXS combinada con Q1 sobre el modelo base, con una tabla de lookup (PLE) embebida en el propio archivo GGUF. La model card menciona que se uso imatrix (etiqueta presente en el repo) para guiar la cuantizacion. No se dispone de informacion sobre el dataset de entrenamiento original, numero de tokens, ni si hubo RLHF/DPO. La model card indica que el modelo base original fue entrenado por UkisAI y que esta variante solo cambia el proceso de cuantizacion.

## Capacidades

- Generacion de texto conversacional y multi-turno.
- Programacion: resolvio 28 de 50 tareas Python en un test de agente de codigo del autor.
- Razonamiento con modo de esfuerzo configurable (`reasoning_effort: high`), necesario para reproducir los resultados; con razonamiento desactivado fallo 3 de 3 prompts de comprobacion.
- Soporte de plantilla de chat Jinja con `preserve_thinking`, lo que permite conservar el campo de razonamiento entre turnos.
- Capacidad de agente y ejecucion multi-paso en tareas de codigo (el test de 50 tareas Python se ejecuto con un agente).
- Contexto largo: probado con documentos sinteticos de hasta 30.009 tokens en Mac M4 y sesiones de 8K-50K en RTX 5090.
- Capacidad de razonamiento cientifico: 138/198 en GPQA Diamond.
- No se documentan capacidades de vision, audio ni tool calling explicito en la informacion disponible.

## Casos de uso

- Agente de programacion local: el modelo resuelve tareas Python de forma autonoma (28/50 en el test del autor) y puede integrarse en flujos de edicion de codigo con llama-server y plantilla Jinja, aprovechando el campo de razonamiento persistente entre turnos.
- Asistente de codigo en equipos con GPU de 16 GB: con `--n-cpu-moe 16` el uso de GPU baja de 13,92 GiB a 10,76 GiB, permitiendo ejecutar el modelo en tarjetas de gama media manteniendo 86 tok/s de decodificacion.
- Procesamiento de documentos largos en Mac mini M4 de 16 GB: con cache KV Q8 y ventana de 40.960 tokens, el modelo recupera datos de documentos de 30.000 tokens con 30,2 tok/s de decodificacion y 12,39 GiB de RSS pico.
- Chat conversacional con contexto largo: la ventana de 65.536 tokens y el cache de prompt (solo 41 tokens nuevos procesados en follow-ups) permiten conversaciones extensas con respuestas rapidas en turnos posteriores.
- Razonamiento cientifico y tecnico: con GPQA Diamond 138/198, es adecuado para preguntas de dominio cientifico donde se requiera razonamiento explicito activado en modo high.
- Despliegue en entornos con disco limitado: el archivo unico de 14,76 GB facilita mover el modelo entre maquinas y reduce el espacio en disco frente al GGUF original de 23,40 GB.
- Servidor local compatible con API OpenAI: llama-server expone localhost:8080 con endpoints compatibles, util para integrar en pipelines internos sin depender de la nube.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Tareas Python con agente (50 tareas) | 28/50 | 46,0 s por resolucion; el original Swift IQ2_XXS obtuvo 28/50 a 42,1 s |
| GPQA Diamond (198 preguntas) | 138/198 | Frente a 148/198 de Particle IQ2 y Q4 publico |
| Throughput RTX 5090 (30K tokens, default) | 191 tok/s decode | 13,92 GiB GPU pico, primera respuesta 6,87 s |
| Throughput RTX 5090 (CPU experts, 16 capas) | 86 tok/s decode | 10,76 GiB GPU pico, primera respuesta 18,66 s |
| Throughput Mac mini M4 16 GB (Q8 cache, 30K tokens) | 30,2 tok/s decode | 12,39 GiB RSS pico, primera respuesta 115,83 s |
| Throughput Mac mini M4 16 GB (short, 8K tokens) | 31,3 tok/s decode | 11,74 GiB RSS pico, primera respuesta 32,73 s |

Nota del autor: los resultados de codigo corresponden a una unica ejecucion y el propio autor advierte de las limitaciones de esas puntuaciones. Con razonamiento desactivado el modelo fallo 3 de 3 prompts de comprobacion y con razonamiento alto aun erro un problema aritmetico (devolvio 56 en lugar de 105).

## Requisitos de hardware

- VRAM estimada: ~14 GiB en RTX 5090 con carga completa en GPU (incluyendo uso de escritorio); ~10,76 GiB con 16 capas de expertos en CPU.
- GPU recomendadas: RTX 5090 (32 GB) probada por el autor; el autor indica que en tarjetas mas pequenas hay que elegir el reparto explicitamente porque `-ngl 99` puede saltarse el ajuste automatico.
- Cabe en consumer GPU: si, en tarjetas de 16 GB o mas con reparto de expertos en CPU; en Mac mini M4 de 16 GB con cache KV Q8 y ventana de 40.960 tokens.
- Opciones de despliegue: llama.cpp (build b12977 probado, con soporte Qwen4, Q1_0 y lazy table loading), llama-server con plantilla Jinja. No se documentan vLLM, Ollama ni TGI para esta cuantizacion.
- Latencia y throughput: 191 tok/s en RTX 5090 (default), 86 tok/s con CPU experts; 30-31 tok/s en Mac M4 16 GB; primera respuesta entre 6,87 s y 115,83 s segun configuracion y longitud de entrada.
- Memoria de sistema: con CPU experts, llama.cpp reporto 6.334 MiB de buffers de host; el autor menciona un aviso de apagado sobre el buffer de computo GPU excediendo la estimacion inicial en 32 MiB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Particle Swift Qwen4 35B A3B IQ2_XXS+Q1 (este) | 35B totales, ~3B activos | Hasta 65.536 | 28/50 Python, 138/198 GPQA | Apache 2.0 | GGUF, 14,76 GB |
| Original Swift IQ2_XXS (UkisAI) | 35B totales, ~3B activos | No disponible | 28/50 Python, 42,1 s/resolucion | Apache 2.0 | GGUF, 23,40 GB |
| Particle IQ2 (kineticforge) | 35B totales, ~3B activos | No disponible | 31/50 Python, 33,7 s/resolucion | Apache 2.0 | GGUF, 3,22 GB mas que este |
| Qwen4-35B-A3B Q4 publico | 35B totales, ~3B activos | No disponible | 148/198 GPQA | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo falla con razonamiento desactivado: en la comprobacion de arranque fallo 3 de 3 prompts. Es necesario activar `reasoning_effort: high` para reproducir los resultados.
- Errores aritmeticos: con razonamiento alto aun devolvio 56 en lugar de 105 en un problema de palabras.
- La cuantizacion IQ2_XXS + Q1 es extremadamente agresiva; el propio autor advierte de que los resultados de codigo provienen de una unica ejecucion y no deben tomarse como benchmark robusto.
- Con `-ngl 99`, llama.cpp b12977 puede saltarse el ajuste automatico aunque `--fit on` este activo; en tarjetas pequenas hay que configurar el reparto manualmente.
- Con CPU experts, llama.cpp emite un aviso de apagado por exceso de 32 MiB en el buffer de computo GPU.
- El uso de cache KV por defecto en Mac M4 provoca OOM a 40.960 tokens; es necesario usar cache Q8 (`-ctk q8_0 -ctv q8_0`).
- No se dispone de informacion sobre sesgos, idiomas soportados ni evaluaciones de seguridad del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base original es de terceros (UkisAI) y no se detallan restricciones adicionales.
- El modelo base Qwen4-35B-A3B tiene 256 expertos y atencion hibrida segun fuentes de terceros; no se confirma en la model card de esta cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kineticforge/Particle-Swift-Qwen4-35B-A3B-IQ2_XXS-Q1-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- GGUF original de UkisAI: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF
- Variante Particle IQ2: https://huggingface.co/kineticforge/Particle-Qwen4-35B-A3B-IQ2-Q1-PLE
- Ficha en Hugging Peers: https://huggingpeers.co/models/kineticforge/Particle-Swift-Qwen4-35B-A3B-IQ2_XXS-Q1-GGUF
- Estadisticas en OpenModelStats: https://openmodelstats.com/models/kineticforge/particle-swift-qwen4-35b-a3b-iq2_xxs-q1-gguf
- Cuantizaciones GSQ-RCO de Qwen4-35B-A3B (referencia arquitectura): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Variante abliterada de Swift-Qwen4-35B-A3B: https://www.abliteratedmodels.org/swift-qwen4-35b-a3b-abliterated/
