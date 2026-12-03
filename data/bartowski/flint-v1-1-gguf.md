# bartowski/flint-v1.1-GGUF

## Resumen

Flint v1.1 es un modelo de generación de texto de tipo mixture-of-experts (MoE) desarrollado por RecursiveSI, orientado especificamente a agentes de programacion. El modelo parte del mismo checkpoint preentrenado que la version anterior de Flint y ha sido post-entrenado para tareas de investigacion de bases de codigo, correccion de bugs, implementacion de funcionalidades, escritura de tests y uso de herramientas en multiples turnos con razonamiento. Cuenta con 40 000 millones de parametros en el checkpoint original (39 785 287 456 segun los pesos en safetensors) y soporta exclusivamente entrada de texto.

La ficha que nos ocupa corresponde a la cuantizacion GGUF realizada por bartowski mediante llama.cpp (release b12843), que pone el modelo al alcance de entornos de inferencia local y despliegues con llama.cpp u Ollama. El repositorio incluye un amplio abanico de cuantizaciones, desde bf16 completo (79,63 GB) hasta IQ3_XS (18,32 GB), con el formato Q4_K_M (25,35 GB) como opcion por defecto recomendada por el autor de la cuantizacion.

La relevancia del modelo reside en su enfoque: no es un modelo generalista, sino un modelo post-entrenado especificamente para flujos de trabajo de agentes sobre codigo, con un formato de prompt definido y soporte explicito de llamadas a funciones mediante etiquetas XML. La licencia Apache 2.0 facilita su adopcion tanto en investigacion como en produccion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) transformer; detalles de capas y atencion no disponibles |
| Parametros totales | 39 785 287 456 (aprox. 40B, checkpoint original) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K_L, Q6_K, Q6_K_S, Q5_K_M, Q5_K_S, Q4_K_L, Q4_K_M, IQ4_NL, Q4_1, Q4_K_S, Q4_0, IQ4_XS, IQ3_M, Q3_K_L, Q3_K_M, Q3_K_S, IQ3_XS (con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado con llama.cpp b12843); safetensors en el modelo base |

## Arquitectura y entrenamiento

Flint v1.1 es un modelo de mezcla de expertos (MoE) construido sobre el mismo checkpoint preentrenado que la version anterior de Flint, segun indica la model card. El modelo ha sido post-entrenado especificamente para tareas de ingenieria de software: investigacion de bases de codigo, correccion de bugs, implementacion de funcionalidades, escritura de tests y uso de herramientas en multiples turnos con razonamiento. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La model card indica explicitamente que el modelo no utiliza decodificacion especulativa. La cuantizacion se ha realizado con llama.cpp b12843 empleando imatrix, una tecnica que calibra la cuantizacion con estadisticas de activacion para preservar mejor la calidad en las capas mas sensibles. El formato de prompt es un esquema de tokens especiales (`<|system|>`, `<|user|>`, `<|assistant|>`) y el soporte de herramientas se articula mediante bloques XML `<tools>` y `<tool_call>` con pares `<arg_key>`/`<arg_value>`.

## Capacidades

- Generacion de texto y razonamiento orientado a tareas de ingenieria de software.
- Investigacion y navegacion de bases de codigo existentes.
- Correccion de bugs e implementacion de nuevas funcionalidades.
- Escritura de tests automatizados.
- Uso de herramientas (tool calling / function calling) mediante un formato XML documentado.
- Razonamiento en multiples turnos (multi-step reasoning) con contexto conversacional.
- Soporte de agentes de codigo con definiciones de funciones inyectadas en el system prompt.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio o thinking mode explicito: no disponibles; la entrada es exclusivamente texto.

## Casos de uso

- Agente de correccion de bugs en repositorios: el modelo puede recibir el arbol de un proyecto, localizar el origen de un fallo y proponer un parche, gracias a su post-entrenamiento especifico en investigacion de codigo.
- Implementacion de funcionalidades en pipelines de desarrollo: integrado en un flujo de CI/CD o en un asistente de IDE, genera codigo nuevo a partir de especificaciones y tests existentes.
- Generacion y mantenimiento de tests: dado un modulo, el modelo puede escribir tests unitarios y de regresion, una de las tareas para las que fue post-entrenado explicitamente.
- Agente conversacional con tool calling: usando el formato `<tools>`/`<tool_call>`, se puede conectar a APIs externas (por ejemplo, consulta de precios de acciones como en el ejemplo de la model card) para resolver peticiones del usuario en varios pasos.
- Automatizacion de revision de codigo: el modelo puede analizar diffs y senalar problemas, integrandose en flujos de pull request mediante un servidor de inferencia local con llama.cpp.
- Despliegue local en estaciones de trabajo: con la cuantizacion Q4_K_M (25,35 GB) puede ejecutarse en equipos con suficiente memoria unificada o VRAM, permitiendo asistentes de codigo sin dependencia de la nube.
- Investigacion sobre agentes de software: al ser Apache 2.0 y estar disponible en GGUF, sirve como base reproducible para experimentos academicos sobre razonamiento y uso de herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada segun cuantizacion: bf16 ~79,63 GB; Q8_0 ~42,35 GB; Q6_K ~35,20 GB; Q5_K_M ~30,81 GB; Q4_K_M ~25,35 GB; IQ4_XS ~22,45 GB; Q3_K_M ~19,53 GB; IQ3_XS ~18,32 GB.
- GPU recomendadas: para bf16 y Q8_0 se requiere una GPU de 80 GB (A100/H100) o varias GPUs; para Q4_K_M y cuantizaciones inferiores puede caber en GPUs consumer de gran capacidad de VRAM o en sistemas con memoria unificada.
- Cabe en GPU consumer: las cuantizaciones de 4 bits (Q4_K_M, IQ4_XS) de ~22-25 GB pueden ejecutarse en GPUs con 24 GB de VRAM solo si se descargan capas a CPU; en equipos Apple Silicon con memoria unificada de 32 GB o mas es viable.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama, y servidores compatibles con la API de endpoints (el repo incluye la etiqueta `endpoints_compatible`). vLLM y TGI no estan confirmados para este formato GGUF en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia cualitativa, se trata de un MoE de ~40B orientado a agentes de codigo, con licencia Apache 2.0 y distribucion en GGUF, lo que lo situa en la categoria de modelos de codigo de gran tamano ejecutables localmente; la comparacion con alternativas concretas queda como no disponible.

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos; se desconoce su comportamiento en dominios sensibles.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en tareas de codigo donde puede inventar APIs o funciones inexistentes.
- Longitud de contexto no documentada, lo que impide garantizar el manejo de repositorios grandes en una sola pasada.
- Idiomas soportados no documentados; el rendimiento fuera del ingles no esta verificado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y sus derivados deben cumplir las condiciones de atribucion correspondientes.
- La model card indica que el modelo no emplea decodificacion especulativa, lo que puede afectar al throughput en comparacion con modelos que si la implementan.
- Las cuantizaciones de 3 bits (Q3_K_S, IQ3_XS) estan marcadas como de baja calidad por el autor de la cuantizacion; no se recomiendan para produccion.
- El formato de prompt y de tool calling es especifico; usarlo con plantillas incorrectas degrada notablemente los resultados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bartowski/flint-v1.1-GGUF
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Release de llama.cpp usado para la cuantizacion: https://github.com/ggml-org/llama.cpp/releases/tag/b12843
- Cuantizacion Q4_K_M: https://huggingface.co/bartowski/flint-v1.1-GGUF/blob/main/flint-v1.1-Q4_K_M.gguf
