# Me-Daniel/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen de Alibaba. Cuenta con aproximadamente 56.400 millones de parametros totales y 3.000 millones de parametros activos por token, lo que le permite ofrecer una calidad propia de un modelo denso de gran tamano con un coste computacional por token mucho menor. Incorpora una innovacion destacable: una tabla de n-gramas de 20.000 millones de parametros que llama.cpp lee desde el SSD, lo que reduce los requisitos de memoria GPU.

La ficha que nos ocupa no es el modelo original, sino una coleccion de cuantizaciones GGUF publicadas por el usuario Me-Daniel bajo el identificador Me-Daniel/Qwen4-35B-A3B-GGUF. Estas cuantizaciones estan optimizadas para GPUs de consumo (16 y 24 GB) y para Macs con Apple Silicon, y emplean una mezcla de bits propia denominada DMix, construida sobre los tensores ajustados de Unsloth. El autor reporta que sus ficheros quedan entre un 2,7 % y un 3,6 % mas cerca del modelo original BF16 (medido por divergencia KL) que las cuantizaciones equivalentes de Unsloth con el mismo consumo de memoria GPU.

El modelo es relevante porque demuestra que un MoE de 35B con 3B activos puede ejecutarse en hardware de consumo razonablemente moderno gracias a la combinacion de cuantizacion agresiva, atencion lineal en la mayoria de capas y offloading de la tabla de n-gramas al disco. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (1 de cada 4 capas con atencion sparse, 3 de cada 4 con atencion lineal) y tabla de n-gramas externa |
| Parametros totales | 56.376.690.560 (aprox. 56,4B) |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | 32.768 tokens (configuracion recomendada en llama.cpp); soporta al menos 16K con cuantizacion q8_0 del KV cache |
| Tipos de cuantizacion | DMix-IQ2_M (15 GB) y DMix-IQ4_XS (20 GB); tambien existen ficheros Unsloth UD-IQ2_M, UD-Q2_K_XL, UD-IQ4_XS y UD-IQ4_NL |
| Idiomas soportados | No disponible (la model card no los detalla; los tests de KL incluyen Wikipedia en ingles y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), dividido en dos ficheros: pesos GPU y tabla de n-gramas |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas. La innovacion arquitectonica principal es la atencion hibrida: una de cada cuatro capas emplea atencion sparse y las otras tres emplean atencion lineal, lo que reduce el coste cuadratico del contexto largo. Ademas, incorpora una tabla de n-gramas de 20.000 millones de parametros que actua como memoria externa y que llama.cpp puede leer desde el SSD en lugar de mantenerla en VRAM. El token embedding ocupa 0,5 GB y permanece en memoria de CPU.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. La model card de esta cuantizacion se centra en el proceso de cuantizacion, no en el entrenamiento del modelo base. El autor de la cuantizacion indica que los ficheros DMix se construyeron a partir de los tensores ajustados de Unsloth, redistribuyendo los bits hacia las zonas donde las mediciones mostraban mayor beneficio, y que las pruebas de divergencia KL se realizaron sobre texto reservado que no participo en la construccion de los ficheros.

## Capacidades

- Generacion de texto conversacional multi-turno con modo thinking activado por defecto (etiquetas think).
- Generacion de codigo: el autor reporta un rendimiento en HumanEval pass@1 del 96,3 % (15 GB) y 97,0 % (20 GB) en 164 problemas.
- Razonamiento y matemáticas: no se detallan resultados especificos en la informacion disponible, pero el modelo base esta orientado a tareas de razonamiento.
- Soporte de tool calling y function calling, con modo jinja activado en llama.cpp.
- Capacidades de agente y razonamiento multi-paso, segun la orientacion general del modelo base.
- Capacidades multilingues: la model card menciona evaluacion sobre Wikipedia en ingles y chino, lo que sugiere soporte al menos para esos idiomas; no se detalla la lista completa.
- Contexto largo: soporta 32K tokens en la configuracion recomendada y al menos 16K en las pruebas de divergencia KL.
- Compatible con endpoints de la API de Hugging Face (tag endpoints_compatible).

## Casos de uso

- Asistente de codigo en local para desarrolladores con GPU de 16 o 24 GB: el fichero DMix-IQ2_M cabe en 15,1 GiB de VRAM a 32K de contexto, lo que permite ejecutar un asistente de programacion con tool calling y HumanEval cercano al 96 % sin depender de la nube.
- Despliegue en Macs con Apple Silicon de 24 o 32 GB: el modelo se ejecuta con llama-server usando Metal, con la tabla de n-gramas en SSD y los pesos en memoria unificada, lo que facilita prototipado y uso personal en portatiles.
- Atencion al cliente automatizada con contexto largo: los 32K tokens de ventana permiten mantener conversaciones multi-turno con historial extenso y documentos adjuntos, y el modo thinking mejora la coherencia en respuestas complejas.
- Generacion de codigo en pipelines de CI/CD: el soporte de tool calling y la compatibilidad con jinja en llama.cpp permiten integrarlo en flujos de revision automatica de codigo, generacion de tests o documentacion tecnica.
- Procesamiento de documentacion tecnica bilingue (ingles y chino): las pruebas de KL sobre Wikipedia en ambos idiomas y el rendimiento en contexto largo lo hacen adecuado para resumen y extraccion de informacion en corpus mixtos.
- Investigacion sobre cuantizacion y eficiencia: el repositorio incluye mediciones detalladas de divergencia KL, HumanEval y consumo de memoria, lo que lo convierte en un caso de estudio util para quienes investigan tecnicas de cuantizacion mixta y offloading.
- Prototipado de agentes autonomos en hardware de consumo: la combinacion de MoE con 3B activos, tool calling y contexto de 32K permite construir agentes multi-paso en una sola GPU de 24 GB.

## Benchmarks y rendimiento

Los datos disponibles son los publicados por el autor de la cuantizacion, centrados en la fidelidad respecto al modelo original BF16 y en HumanEval.

| Metrica | DMix 15 GB | Unsloth UD-IQ2_M | DMix 20 GB | Unsloth UD-IQ4_XS |
|---|---|---|---|---|
| Memoria GPU | 14,30 GB | 14,31 GB | 19,56 GB | 19,56 GB |
| Divergencia KL global (menor es mejor) | 3,6 % inferior | referencia | 2,7 % inferior | referencia |
| KL en codigo | 6 % inferior | referencia | 6 % inferior | referencia |
| KL en libros | 3 % inferior | referencia | empate | referencia |
| KL en Wikipedia (ingles + chino) | 2 % inferior | referencia | 2 % inferior | referencia |
| KL en contexto largo (16K) | 2 % inferior | referencia | 1 % inferior (dentro del ruido) | referencia |
| HumanEval pass@1 (164 problemas) | 96,3 % | 93,3 % | 97,0 % | 96,3 % |
| Bucles de repeticion (20 prompts) | ninguno | — | ninguno | — |

El modelo original BF16 obtiene un 94,5 % en HumanEval segun la tabla del autor. Las diferencias en HumanEval entre cuantizaciones estan dentro del ruido estadistico. No se han publicado resultados de MMLU, GSM8K u otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 15,1 GiB para DMix-IQ2_M a 32K de contexto en GPU de 16 GB; 20,0 GiB para DMix-IQ4_XS a 32K en GPU de 24 GB; en Mac de 24 GB, 14,4 GiB; en Mac de 32 GB, aproximadamente 19,3 GiB.
- GPU recomendadas: NVIDIA con 16 GB (por ejemplo RTX 4060 Ti, RTX 4070 Ti Super) o 24 GB (RTX 4090, RTX 3090); Apple Silicon con 24 o 32 GB de memoria unificada.
- Cabe en GPU de consumo: si, tanto en 16 GB como en 24 GB, con la configuracion adecuada.
- Opciones de despliegue: llama.cpp (llama-server) con soporte Qwen4 a partir de la build b12973; compatible con endpoints de Hugging Face. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Ajustes de memoria: usar KV cache q8_0 con flash attention ahorra unos 340 MiB a 32K; reducir a 16K libera unos 0,4 GiB; en GPU de 16 GB que tambien alimenta pantalla, mover los expertos de las cuatro ultimas capas a CPU reduce de 15,1 a 13,9 GiB a costa de velocidad no medida.
- Latencia y throughput: no disponibles. El autor advierte que los primeros prompts tras la carga son mas lentos porque el sistema lee filas de la tabla de n-gramas desde el SSD hasta que las cachea.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 56,4B / 3B | 32K | Apache 2.0 | safetensors (BF16) | Referencia de calidad; HumanEval 94,5 % |
| Me-Daniel DMix-IQ2_M / IQ4_XS | 56,4B / 3B | 32K | Apache 2.0 | GGUF | Cuantizacion optimizada para 16-24 GB; KL 2,7-3,6 % mejor que Unsloth |
| Unsloth UD-IQ2_M / UD-IQ4_XS | 56,4B / 3B | 32K | Apache 2.0 | GGUF | Alternativa de cuantizacion con mismo consumo de memoria; referencia de comparacion del autor |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce divergencia respecto al modelo BF16 original; el autor reporta que es menor que la de Unsloth, pero no nula. En tareas sensibles a la precision (por ejemplo, matematicas avanzadas o generacion de codigo muy especifico) conviene validar con el modelo original.
- El rendimiento en HumanEval de las cuantizaciones esta dentro del ruido respecto al original, pero no se han publicado resultados de otros benchmarks (MMLU, GSM8K, tareas de razonamiento) en la informacion disponible.
- La tabla de n-gramas se lee desde el SSD, lo que provoca latencia adicional en los primeros prompts tras la carga y depende de la velocidad del disco. El autor recomienda no usar --no-mmap, que cargaria toda la tabla en RAM.
- En Macs, el limite de memoria cableada de macOS reduce la memoria disponible para GPU; se documenta un ajuste via sysctl que requiere reinicio.
- El modelo base puede presentar sesgos y alucinaciones habituales en modelos de lenguaje; no se detallan sesgos especificos en la informacion disponible.
- La lista completa de idiomas soportados no esta disponible; solo se confirma evaluacion en ingles y chino.
- La licencia Apache 2.0 permite uso comercial, pero el autor de la cuantizacion no ofrece garantias sobre el comportamiento en produccion.
- El modelo requiere llama.cpp con soporte Qwen4 (build b12973 o posterior); versiones anteriores no funcionaran.
- El modo thinking esta activado por defecto, lo que puede aumentar la latencia en respuestas simples si no se desactiva.

## Enlaces

- Repositorio Hugging Face de la cuantizacion: https://huggingface.co/Me-Daniel/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
