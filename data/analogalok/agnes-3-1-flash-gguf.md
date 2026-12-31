# analogalok/Agnes-3.1-Flash-GGUF

## Resumen

Agnes-3.1-Flash-GGUF es la version cuantizada en formato GGUF del modelo Agnes-3.1-Flash, desarrollado por Agnes AI / Sapiens AI y empaquetado por el usuario analogalok para ejecutarse en `llama.cpp` mainline sin parches ni forks. El modelo es un MoE disperso de 48 capas con aproximadamente 42.000 millones de parametros totales y unos 4.400 millones activos por token, lo que permite un rendimiento cercano a un modelo de ese tamano con coste de inferencia de uno mucho menor. Ademas incorpora una tabla de embeddings n-gram por capa (PLE) de unos 20.000 millones de parametros que reside en RAM de sistema, y una cabeza nativa de prediccion multi-token (MTP) de una capa.

La cuantizacion principal disponible es `Q4_K_M`, que ocupa 35,08 GiB en disco. El paquete esta disenado para maximizar la compatibilidad con hardware convencional: puede residir por completo en GPU de 32 GB o mas, o distribuir el MoE en cache parcial sobre GPUs de 24 GB (RTX 4090) e incluso 8 GB (RTX 4060) mientras la tabla PLE se mantiene en RAM de sistema.

Su relevancia radica en que lleva un modelo agentico y de razonamiento de escala ~42B a equipos de consumo mediante decodificacion especulativa MTP-2 nativa y un backend `qwen4exp` que ya forma parte de `llama.cpp` estandar. La licencia Apache 2.0 heredada del modelo base facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE disperso de 48 capas con tabla n-gram PLE por capa y cabeza MTP de 1 capa (backend `qwen4exp` en llama.cpp) |
| Parametros totales | ~42.000 millones (modelo base); 63.175.741.952 en los pesos del repositorio GGUF |
| Parametros activos | ~4.400 millones por token |
| Longitud de contexto | Hasta 262.144 tokens (256K) segun la configuracion de `llama-server` documentada |
| Tipos de cuantizacion | Q4_K_M (`token_embd=Q4_K`, `output=Q6_K`); tabla PLE en `IQ4_NL` (~10,5 GiB en RAM CPU) |
| Idiomas soportados | Ingles y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible para esta version) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE disperso de 48 capas con ~42B de parametros totales y ~4,4B activos por token. Ademas del MoE, incorpora una tabla de embeddings n-gram por capa (PLE, *per-layer n-gram embedding*) de ~20B de parametros que se consulta por token a nivel de capa y que el empaquetado recomienda mantener en RAM de CPU (`per_layer_token_embd=CPU`, `token_embd.weight=CPU`) para no consumir VRAM. La cabeza de prediccion multi-token (MTP) es de una sola capa y permite decodificacion especulativa nativa con `--spec-type draft-mtp --spec-draft-n-max 2`, lo que segun la model card da una mejora de ~27% en velocidad de decodificacion frente a no usar especulacion, con una tasa de aceptacion de 69,1% en una generacion de 37K tokens.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. La model card menciona razonamiento configurable via `chat_template_kwargs` con `enable_thinking` y `reasoning_effort` (`low`, `medium`, `high`, `xhigh`), lo que sugiere un entrenamiento orientado a razonamiento y modo agente.

## Capacidades

- Generacion de texto conversacional y multi-turno con plantilla Jinja oficial (`--jinja`).
- Razonamiento con esfuerzo configurable (`enable_thinking`, `reasoning_effort` de `low` a `xhigh`) mediante etiquetas think.
- Generacion de codigo, incluyendo simulaciones complejas en un solo archivo (la model card cita una simulacion 3D y verificacion de 0 errores JS).
- Capacidades agenticas y de razonamiento multi-paso (etiquetas `agentic`, `reasoning`).
- Soporte multilingue limitado a ingles y chino.
- Decodificacion especulativa nativa mediante la cabeza MTP-1 con `draft-mtp`.
- Compatibilidad con endpoints conversacionales (`endpoints_compatible`).
- No se documentan capacidades de vision, audio ni tool calling/function calling explicitas en la informacion disponible.

## Casos de uso

- Asistente agentico local en GPU de 24 GB: combina el MoE con cache parcial (`--ncmoe 48`, `--moe-cache-mib 14336`) y contexto de 65.536 tokens para gestionar conversaciones largas y tareas de varios pasos sin salir del equipo.
- Generacion de codigo en escritorio: con `presence_penalty = 1.0` y MTP-2, se pueden generar archivos de decenas de miles de tokens (la model card reporta 37K tokens con 0 errores JS) en una RTX 4090.
- Razonamiento con ventana de 256K en GPUs de 32 GB o mas: convierte el modelo en candidato para analisis de repositorios, documentos extensos o trazado de planes agenticos largos con KV `q8_0`.
- Servidores de inferencia autoalojados: `llama-server` con `--parallel 1` y plantilla Jinja ofrece una API compatible con endpoints de chat, apta para prototipos de producto en entornos sin nube.
- Despliegue en maquinas con solo GPU de 8 GB: la configuracion documentada para RTX 4060 + 32 GB de RAM permite ejecutar el modelo con contexto de 65.536 tokens y KV `q4_0`, util para entornos de pruebas y evaluacion.
- Investigacion sobre MoE y PLE: permite reproducir el comportamiento de una tabla n-gram de ~20B en RAM combinada con un MoE de ~4,4B activos, util para estudiar el compromiso entre memoria y latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas internas de la cuantizacion: aceptacion de MTP-2 del 69,1% en 37K tokens, 0 errores JS en una simulacion 3D y una mejora del 27% de velocidad de decodificacion con `--spec-type draft-mtp --spec-draft-n-max 2` frente a inferencia sin especulacion.

## Requisitos de hardware

- VRAM minima practica: 8 GB (RTX 4060) con al menos 32 GB de RAM de sistema, segun la configuracion documentada.
- VRAM recomendada: 24 GB (RTX 4090) con 32-64 GB de RAM, usando cache MoE parcial (`--moe-cache-mib 14336`, `--moe-cache-cpu-share 0.00`).
- VRAM para residencia completa: 32 GB o mas, que permite KV `q8_0` en 256K y `--cache-ram 0`.
- GPU recomendadas: RTX 4060 (8 GB), RTX 4090 (24 GB), GPUs de 32 GB o mas; no se especifican modelos A100/H100 en la informacion, aunque entran en el rango de >=32 GB.
- RAM de sistema: >=32 GB, con ~10,5 GiB dedicados a la tabla PLE `IQ4_NL` en CPU.
- Opciones de despliegue: `llama.cpp` mainline con backend `qwen4exp` (builds `b13852+` o `HEAD`) mediante `llama-server`; el resto de runtimes (vLLM, Ollama, TGI) no se documentan en la informacion disponible.
- Latencia y throughput: no disponibles; solo se reporta la mejora relativa del 27% con MTP-2 frente a sin especulacion.

## Comparativa con modelos similares

No disponible. En la informacion proporcionada no se citan modelos comparables de la misma categoria (MoE ~42B/4,4B activos con PLE y MTP) ni resultados de benchmarks que permitan establecer comparacion cuantitativa.

## Limitaciones y advertencias

- Idiomas: solo ingles y chino; no hay soporte declarado para castellano.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible.
- Alucinacion: no se aportan tasas ni controles de alucinacion; los modelos cuantizados a Q4_K_M pueden degradar levemente la precision frente a los pesos originales.
- Ciclos de razonamiento: la model card advierte de que con `presence_penalty = 0.0` y prompts muy largos de razonamiento o codigo pueden aparecer bucles repetitivos en las etiquetas think; se recomienda `--presence-penalty 1.0`.
- Requisito de version: necesita una version reciente de `llama.cpp` con soporte `qwen4exp` (`b13852+` o `HEAD`); builds antiguos no funcionaran.
- Gestión de memoria: es critico mantener `per_layer_token_embd=CPU` y `token_embd.weight=CPU` con `--load-mode mmap`; si la tabla PLE de ~10,5 GiB se carga en GPU, el modelo no cabe en 24 GB o 8 GB.
- Licencia: Apache 2.0 permite uso comercial y modificacion, pero exige mantener avisos de atribucion a Agnes AI / Sapiens AI y al empaquetador.
- Madurez del repositorio: 0 descargas y 0 likes en el momento de la ficha, creado y actualizado el mismo dia; conviene validar la calidad del empaquetado antes de usarlo en produccion.
- Contexto 256K: alcanzarlo con KV `q8_0` exige >=32 GB de VRAM; en 24 GB se recomienda bajar a KV `q4_0`, lo que puede afectar a la calidad en contextos muy largos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/analogalok/Agnes-3.1-Flash-GGUF
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-3.1-Flash
- Perfil del empaquetador: https://x.com/analogalok
- Enlaces adicionales (paper, blog, demos, repos de `llama.cpp` concretos): no disponibles en la informacion proporcionada.
