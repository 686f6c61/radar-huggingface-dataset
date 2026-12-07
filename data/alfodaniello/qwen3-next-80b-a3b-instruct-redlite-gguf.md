# alfodaniello/Qwen3-Next-80B-A3B-Instruct-RedLite-GGUF

## Resumen

Qwen3-Next-80B-A3B-Instruct-RedLite-GGUF es una coleccion de cuantizaciones GGUF de 2 y 3 bits del modelo Qwen3-Next-80B-A3B-Instruct de Alibaba Qwen, publicadas por el usuario alfodaniello. El modelo base es un transformer con arquitectura MoE (mixture of experts) de 79.674.391.296 parametros totales (aproximadamente 80B), del que solo se activa una fraccion por token (la designacion A3B indica unos 3B parametros activos). El repositorio contiene tres ficheros GGUF: dos variantes de 2 bits de aproximadamente 19,3 GB (F2 y E3) y una variante de 3 bits de 33,54 GB (G2) pensada para Macs de 48 GB.

La aportacion principal de este repositorio no es el modelo en si, sino el esquema de cuantizacion denominado Red Lite, que asigna los bits de forma no uniforme segun la importancia de cada tensor medida con una matriz de importancia (imatrix). El autor afirma que su fichero F2, con el mismo tamano que el IQ2_XXS de Bartowski (19,30 GB), obtiene una perplejidad de 15,379 frente a 16,370 del esquema de referencia, es decir, una mejora del 6,1 %. Ademas, los ficheros estan optimizados para DwarfStar Red Lite, un runtime nativo de Metal para Apple Silicon, aunque son GGUFs estandar y cargan en llama.cpp.

El interes actual de esta ficha es practico: demuestra que es posible ejecutar un modelo MoE de 80B en un Mac de 24 GB de memoria unificada con una perdida de calidad medible y acotada, y en un Mac de 48 GB con mayor fidelidad. El modelo base esta publicado bajo licencia Apache 2.0, lo que permite uso comercial. La fecha de creacion del repositorio es el 3 de octubre de 2026 y la ultima actualizacion el 9 de octubre de 2026, con 649 descargas acumuladas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) del modelo base Qwen3-Next; incluye capas DeltaNet y de atencion segun la model card |
| Parametros totales | 79.674.391.296 (aproximadamente 80B) |
| Parametros activos | aproximadamente 3B (designacion A3B del modelo base); no se detalla el reparto exacto en la informacion disponible |
| Longitud de contexto | no disponible (no se especifica en la model card del repositorio) |
| Tipos de cuantizacion | GGUF: mezcla de IQ2_XS, IQ1_M, IQ2_XXS, Q2_K, Q4_K, Q5_K, Q6_K, Q8_0, IQ3_XXS e IQ3_S segun la variante (F2, E3, G2) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

Ficheros incluidos en el repositorio:

| Fichero | Tamano | Perplejidad (111 chunks, contexto 512) | SHA-256 |
|---|---:|---:|---|
| Qwen3-Next-80B-A3B-Instruct-RedLite-F2.gguf (recomendado) | 19,32 GB | 15,379 | d22dbbc4e96ede01a028789d281992b758b817742d2842b82f2e3ce5a9a948c5 |
| Qwen3-Next-80B-A3B-Instruct-RedLite-E3.gguf | 19,30 GB | 16,216 | b62067d6f28c52c07f8fca55196e8a63916264e40c6641f6a8d2e710768d291c |
| Qwen3-Next-80B-A3B-Instruct-RedLite-G2.gguf (Macs de 48 GB) | 33,54 GB | 14,199 | f0b05ae3cd98946fb35d0d5412253920cf3da14664159c026fa9f4deed321c1f |

## Arquitectura y entrenamiento

El modelo base Qwen3-Next-80B-A3B-Instruct es un transformer con mezcla de expertos: 79.674.391.296 parametros totales y aproximadamente 3B activos por token. La model card del repositorio menciona explicitamente capas DeltaNet y proyecciones de atencion, lo que sugiere una arquitectura hibrida con mecanismos de atencion lineal o de estado recurrente combinados con atencion clasica, aunque no se detalla la proporcion ni la disposicion exacta de estas capas. El modelo base incorpora 512 expertos por capa segun la descripcion del esquema de cuantizacion (un token lee 10 de 512 expertos por capa), ademas de expertos compartidos (shared experts).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base, ya que la model card del repositorio de cuantizacion no los reproduce. La innovacion tecnica documentada en este repositorio es el esquema de cuantizacion Red Lite, que se apoya en una matriz de importancia (imatrix.gguf de Bartowski) para decidir que capas de expertos reciben mayor precision. El autor observa que la energia de entrada de las proyecciones down crece de 1,3 en la capa 0 a 565 en la capa 47, y en consecuencia concentra los tipos de mayor precision (IQ2_XS, 2,31 bits por peso) en las capas superiores (37-47 en E3, 40-47 en F2) en lugar de aplicar una regla fija. En F2, ademas, los tensores densos que en el esquema de Bartowski eran IQ2_XXS pasan a Q4_K, ya que cada token los lee siempre mientras que solo accede a 10 de 512 expertos por capa. La cuantizacion se realizo desde el Q8_0 de Bartowski con su imatrix y la misma version de llama.cpp. El modelo base soporta decodificacion especulativa MTP (multi-token prediction), que el runtime Red Lite aprovecha para acelerar la generacion.

## Capacidades

- Generacion de texto conversacional en formato instruct, segun la designacion Instruct del modelo base.
- Razonamiento multi-paso y modo de pensamiento del modelo base Qwen3-Next, aunque la model card del repositorio no detalla el funcionamiento de las etiquetas think.
- Generacion de codigo: el autor evalua la perplejidad sobre un corpus de codigo de 90 chunks en la variante G2, lo que confirma el soporte del dominio.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no se documenta explicitamente en la model card del repositorio, aunque es una capacidad esperable del modelo base Qwen3-Next Instruct; se indica como no verificada.
- Soporte de agentes y razonamiento multi-paso: no documentado en el repositorio.
- Vision y audio: no disponibles; el repositorio solo etiqueta text-generation.
- Decodificacion especulativa MTP integrada en el runtime Red Lite, que acelera la generacion en Apple Silicon.

## Casos de uso

- Ejecucion local de un modelo de 80B en un Mac de 24 GB: con el fichero F2 (19,32 GB) y el runtime Red Lite, un Mac con 24 GiB de memoria unificada puede mantener residente el modelo completo y conversar con el. Es el caso de uso central del repositorio y el que justifica el esquema de cuantizacion no uniforme.
- Mac de 48 GB con mayor fidelidad: el fichero G2 (33,54 GB) aprovecha el espacio disponible en un Mac de 48 GB para subir los expertos enrutados a IQ3_S en las capas 24-47 y las proyecciones ffn_down de todas las capas, con una perplejidad de 14,199 frente a 14,292 del IQ3_XXS de Bartowski.
- Asistente de codigo en local: el autor mide perplejidad sobre un corpus de codigo (1,948 en G2 frente a 1,975 del IQ3_XXS), lo que respalda su uso como asistente de programacion en un entorno sin conexion, con la ventaja de privacidad de no enviar codigo a una API externa.
- Prototipado de agentes conversacionales: el modelo base es Instruct y esta pensado para dialogos multi-turno; con Red Lite se puede desplegar un agente local en Apple Silicon para pruebas de integracion antes de pasar a produccion en GPU.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio documenta el metodo, las perplejidades y los tests pareados por chunk, por lo que sirve como referencia reproducible para investigadores que estudien asignacion no uniforme de bits en modelos MoE.
- Despliegue en llama.cpp sobre hardware no Apple: los ficheros son GGUFs estandar y cargan en llama.cpp, lo que permite usarlos en servidores Linux con CPU o GPU siempre que la memoria alcance para el tamano del fichero.
- Investigacion sobre decodificacion especulativa: el runtime Red Lite y los datos de velocidad con MTP (hasta 108,4 tok/s en un M4 Max con F2) permiten estudiar el impacto del MTP en modelos MoE cuantizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica metricas de perplejidad, tests pareados por chunk y comparaciones de velocidad, que se recogen a continuacion.

Calidad de cuantizacion (perplejidad sobre 111 chunks, contexto 512):

| Metrica | Esquema Bartowski reproducido | E3 | F2 |
|---|---:|---:|---:|
| Tamano | 19,30 GB | 19,30 GB | 19,32 GB |
| Perplejidad | 16,370 | 16,216 | 15,379 (−6,1 %) |
| Test pareado por chunk | — | t = −3,91, mejor en 72/111 | t = −14,9, mejor en 103/111 |
| Respuestas greedy identicas a la API de Qwen | 2 | 4 | 5 |
| Proporcion media de palabras coincidentes con la API desde el inicio | 12,6 % | 13,6 % | 15,2 % |

Variante G2 frente a IQ3_XXS de Bartowski:

| Metrica | Bartowski IQ3_XXS | G2 |
|---|---:|---:|
| Tamano | 31,73 GB | 33,54 GB |
| Perplejidad texto (111 chunks) | 14,292 | 14,199 (−0,65 %, t = −3,5) |
| Perplejidad codigo (90 chunks) | 1,975 | 1,948 (−1,4 %, t = −5,5) |
| Decodificacion con MTP, M4 Max (mediana de seis prompts) | 89,3 tok/s | 90,7 tok/s |

Velocidad de decodificacion (Red Lite 0.9.2-0.9.5, todos los expertos residentes):

| Configuracion | Red Lite 0.9.1 | Red Lite 0.9.3 |
|---|---:|---:|
| F2, M4 Max 48 GiB | 94,3 tok/s | 108,4 tok/s |
| IQ2_XXS de Bartowski, M4 Max | 83,5 tok/s | 90,9 tok/s |
| IQ2_XXS de Bartowski, M4 Pro 24 GiB, expertos residentes | 46,3 tok/s | 53,3 tok/s |
| IQ2_XXS de Bartowski, M4 Pro 24 GiB, cache de 4 GiB | 33,9 tok/s | 37,6 tok/s |

Otras mediciones del autor: F2 es un 3 % mas lento que E3 en decodificacion simple (82,8 frente a 85,2 tok/s en M4 Max; 44,5 frente a 45,8 en M4 Pro de 24 GiB), pero con decodificacion especulativa MTP en el M4 Pro resulta igual o mas rapido (54,8 / 58,2 / 48,9 frente a 50,8 / 58,0 / 47,0 tok/s en tres prompts).

## Requisitos de hardware

- VRAM o memoria unificada estimada: F2 y E3 requieren aproximadamente 19,3 GB solo para los pesos, mas overhead de contexto y cache; encajan en Macs de 24 GiB de memoria unificada. G2 requiere aproximadamente 33,5 GB y esta pensado para Macs de 48 GB.
- GPU recomendadas: el runtime objetivo es DwarfStar Red Lite sobre Apple Silicon (M4 Max 48 GiB y M4 Pro 24 GiB son las maquinas medidas). En el ecosistema NVIDIA no hay datos de rendimiento publicados en la informacion disponible, aunque los GGUFs cargan en llama.cpp.
- Cabe en GPU de consumo: en el caso de Apple Silicon, si, en Macs de 24 GiB (F2/E3) y 48 GiB (G2). Para GPUs NVIDIA de consumo no se aportan datos; un fichero de 19,3 GB podria caber en GPUs con 24 GB de VRAM, pero no se confirma en la informacion disponible.
- Opciones de despliegue: DwarfStar Red Lite (runtime nativo de Metal, comandos `redlite download 24gb` para F2 y `redlite download 48gb-g2` para G2, seguido de `redlite chat`), y llama.cpp como cargador alternativo de los GGUFs estandar. No se documenta soporte en vLLM, TGI u Ollama.
- Latencia y throughput: en M4 Max 48 GiB, F2 alcanza 108,4 tok/s con Red Lite 0.9.3 y todos los expertos residentes; en M4 Pro 24 GiB, 44,5 tok/s en decodificacion simple y hasta 58,2 tok/s con MTP. G2 alcanza 90,7 tok/s con MTP en M4 Max. La ingestion de prompts largos en G2 sobre un Mac de 48 GB vario de 401 a 676 tok/s con prompts de 25K tokens, frente a 596-638 tok/s del IQ3_XXS, que es mas estable en ese escenario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (texto) | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| Qwen3-Next-80B-A3B-Instruct-RedLite F2 (este repositorio) | 80B totales, ~3B activos | no disponible | 15,379 | Apache 2.0 | GGUF, 19,32 GB |
| Qwen3-Next-80B-A3B-Instruct IQ2_XXS de Bartowski | 80B totales, ~3B activos | no disponible | 16,370 | Apache 2.0 (modelo base) | GGUF, 19,30 GB |
| Qwen3-Next-80B-A3B-Instruct-RedLite G2 (este repositorio) | 80B totales, ~3B activos | no disponible | 14,199 | Apache 2.0 | GGUF, 33,54 GB |
| Qwen3-Next-80B-A3B-Instruct IQ3_XXS de Bartowski | 80B totales, ~3B activos | no disponible | 14,292 | Apache 2.0 (modelo base) | GGUF, 31,73 GB |

La comparativa se limita a las variantes de cuantizacion del mismo modelo base documentadas por el autor. No se dispone de datos de benchmarks estandar ni de comparaciones con modelos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion de 2 bits implica una perdida de calidad medible: solo 5 de 235 respuestas greedy de F2 coinciden exactamente con la API de Qwen, y la coincidencia media de palabras con la API desde el inicio es del 15,2 %. Para tareas que exijan alta fidelidad al modelo original, conviene usar G2 o una cuantizacion mayor.
- Riesgo de alucinacion: inherente al modelo base y acentuado por la cuantizacion agresiva; no se han publicado evaluaciones de factualidad en la informacion disponible.
- Sesgos: no documentados en la model card del repositorio; el modelo base Qwen3-Next puede heredar sesgos de sus datos de entrenamiento, que no se detallan.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no se especifican en la informacion disponible. El autor advierte que con prompts de 25K tokens en un Mac de 48 GB con otras aplicaciones abiertas el sistema puede hacer swap y la ingestion de G2 se vuelve inestable (401-676 tok/s), por lo que para prompts muy largos el IQ3_XXS es mas regular.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor del repositorio no ofrece garantias sobre el comportamiento del modelo cuantizado; conviene verificar la licencia del modelo base Qwen3-Next-80B-A3B-Instruct por si impone condiciones adicionales.
- Dependencia del runtime: las cifras de velocidad optimizadas se obtienen con DwarfStar Red Lite en Apple Silicon; en llama.cpp u otras plataformas el rendimiento puede diferir y no se documenta.
- El repositorio tiene 1 like y 649 descargas, por lo que la validacion por parte de la comunidad es limitada; los resultados de calidad proceden del propio autor.
- La model card menciona que en un Mac de 24 GiB el texto se interrumpe; no se dispone del contenido completo de esa seccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/alfodaniello/Qwen3-Next-80B-A3B-Instruct-RedLite-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-Next-80B-A3B-Instruct
- Runtime DwarfStar Red Lite: https://github.com/alfofire2/dwarfstar-red-lite
- Documentacion del esquema de cuantizacion (dev54): https://github.com/alfofire2/dwarfstar-red-lite/blob/main/docs/REDLITE_DEV54_QUANT_MIX.md
- Documentacion de precision densa (dev58): https://github.com/alfofire2/dwarfstar-red-lite/blob/main/docs/REDLITE_DEV58_DENSE_PRECISION.md
- Documentacion de la variante para 48 GB (dev64): https://github.com/alfofire2/dwarfstar-red-lite/blob/main/docs/REDLITE_DEV64_48GB.md
- Documentacion de kernels de decodificacion (dev74): https://github.com/alfofire2/dwarfstar-red-lite/blob/main/docs/REDLITE_DEV74_DECODE_KERNELS.md
