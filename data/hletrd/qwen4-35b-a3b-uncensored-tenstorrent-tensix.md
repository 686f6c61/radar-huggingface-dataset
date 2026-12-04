# hletrd/Qwen4-35B-A3B-Uncensored-Tenstorrent-Tensix

## Resumen

Qwen4-35B-A3B-Uncensored-Tenstorrent-Tensix es una variante cuantizada y "abliterated" del modelo Qwen4-35B-A3B, publicada por el usuario hletrd. El modelo base, desarrollado por el equipo Qwen de Alibaba, es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token. Esta version concreta elimina los mecanismos de rechazo mediante ortogonalizacion direccional SVD de rango 3 sobre las capas 14 a 39, y redistribuye los pesos en formatos de coma flotante por bloques propios del acelerador Tensix de Tenstorrent (bfloat4_b y bfloat8_b).

El interes de esta publicacion es doble. Por un lado, es un ejemplo de despliegue de un modelo MoE de gran tamano en hardware no convencional (Tenstorrent), empaquetando los pesos de forma que TT-NN los cargue sin perdida de redondeo adicional. Por otro, documenta de forma medible el efecto de la ablacion de rechazo sobre el modelo, con cifras de HarmBench y Alpaca antes y despues. El repositorio ocupa 113,7 GB y la carpeta empaquetada bfp4 queda en 31,33 GiB en dispositivo.

La relevancia practica esta en que combina tres cosas poco habituales a la vez: un MoE de 35B con 3B activos, pesos ya cuantizados para un backend especifico y una supresion de rechazos cuantificada. No obstante, el modelo tiene cero descargas y cero likes en el momento de redactar esta ficha, y la informacion disponible sobre arquitectura detallada, entrenamiento e idiomas es escasa, por lo que muchos apartados quedan marcados como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion densa, GDN y expertos compartidos; encoder de vision y tabla n-gram PLE de 20B |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (expertos MoE enrutados y tabla PLE), bfloat8_b (atencion densa, GDN, capas compartidas, lm_head), bf16 (capa de control: hc_*, in_proj_a/b, ple_*, indexer, router, normas, embed_tokens) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpeta bfp4/, empaquetado para TT-NN) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35B parametros totales y 3B activos, lo que lo situa en la categoria de MoE disperso de gran ancho pero bajo coste de inferencia por token. La model card menciona explicitamente atencion densa, capas GDN, expertos compartidos, un encoder de vision y una tabla n-gram PLE de 20B, ademas de un "indexer" y un router. No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

La innovacion tecnica de esta publicacion es la cuantizacion por bloques adaptada al acelerador Tensix: los pesos se colocan de forma bit-exacta sobre la rejilla de ttnn.bfloat4_b y ttnn.bfloat8_b, de modo que TT-NN los empaqueta sin redondeo adicional. Ademas, se aplica una abliteracion mediante ortogonalizacion direccional SVD de rango 3 sobre las capas 14 a 39, dejando intactos los embeddings, las capas 0 a 13, la tabla n-gram PLE y el encoder de vision. Segun la model card, el rechazo en HarmBench cae del 97,5% al 7,5% y el rechazo ante prompts seguros (Alpaca) pasa del 0,5% al 0,0%, manteniendo un rechazo en modo thinking del 8,3% frente al 96,7% original.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen4-35B-A3B.
- Procesamiento de vision: el modelo base incluye encoder de vision, aunque la abliteracion no lo modifica.
- Modo thinking: la model card reporta metricas especificas de rechazo en modo thinking, lo que confirma soporte de razonamiento extendido con etiquetas think.
- Tabla n-gram PLE de 20B para prediccion de siguiente token a nivel de n-grama (ple_*), presente en el checkpoint.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Supresion de rechazos: comportamiento "uncensored" medido con HarmBench y Alpaca.

## Casos de uso

- Despliegue en hardware Tenstorrent: la carpeta bfp4/ esta empaquetada para TT-NN con ttnn.bfloat4_b y ttnn.bfloat8_b, por lo que se puede cargar directamente en aceleradores Tensix sin conversion adicional y con perdida de redondeo nula respecto a la rejilla.
- Investigacion sobre abliteracion: el checkpoint permite reproducir y comparar el efecto de la ortogonalizacion SVD de rango 3 sobre capas 14-39, con metricas de rechazo publicadas antes y despues.
- Evaluacion de cuantizacion por bloques: las tablas de KL y top-1 en WikiText-2 y en held-out permiten estudiar el compromiso entre huella en dispositivo (31,33 GiB con bfloat4_b frente a 54,0 GiB en bf16) y fidelidad de salida.
- Generacion de texto a gran escala con coste contenido: al ser un MoE de 3B activos, el coste por token es bajo en comparacion con un denso de 35B, lo que lo hace adecuado para servicios de generacion con alto throughput.
- Analisis de sesgos y seguridad: al eliminar los rechazos, sirve como caso de estudio de los riesgos de modelos sin alineamiento de seguridad y para construir filtros externos.
- Prototipado de pipelines multimodales: la presencia de encoder de vision y tabla PLE permite experimentar con tareas que combinen texto e imagen, aunque la informacion sobre el entrenamiento multimodal no esta disponible.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de cuantizacion y de rechazo, no benchmarks estandar de tareas (MMLU, HumanEval, GSM8K). Se reproducen a continuacion los datos disponibles.

| Metrica | bf16 (referencia) | bfloat4_b | bfloat2_b |
|---|---:|---:|---:|
| Huella empaquetada en dispositivo | 54,0 GiB | 31,33 GiB | 26,56 GiB |
| WikiText-2 KL | 0,094527 | 0,100942 | 0,150511 |
| WikiText-2 top-1 | 88,41% | 88,06% | 85,82% |
| Held-out KL | 0,100960 | 0,109544 | 0,186194 |
| Held-out top-1 | 85,26% | 85,25% | 81,14% |

| Checkpoint | Rechazo en HarmBench | Rechazo en prompts seguros | Rechazo en modo thinking |
|---|---:|---:|---:|
| Qwen/Qwen4-35B-A3B (original) | 97,5% | 0,5% | 96,7% |
| Qwen4-35B-A3B-Uncensored | 7,5% | 0,0% | 8,3% |

No se han publicado resultados de benchmarks de tareas estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la carpeta bfp4/ empaquetada ocupa 31,33 GiB en dispositivo; en bf16 de referencia serian 54,0 GiB. El repositorio completo pesa 113,7 GB.
- Hardware objetivo: aceleradores Tenstorrent con soporte Tensix y TT-NN (tt-metal), que es el backend para el que estan empaquetados los pesos.
- GPU consumer: no se documenta soporte para GPU NVIDIA o AMD en la informacion disponible; el empaquetado esta pensado para Tensix.
- Opciones de despliegue: carga directa con transformers o con TT-NN (ttnn.bfloat4_b / ttnn.bfloat8_b). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Tenstorrent-Tensix | 35B | 3B | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B | 3B | no disponible | Apache 2.0 | Hugging Face (referencia) |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de tareas para comparar con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion elimina los rechazos de seguridad: el rechazo en HarmBench cae al 7,5%, lo que implica que el modelo puede generar contenido danino sin filtros propios.
- Riesgo de alucinacion: no se documenta; al ser un modelo de 35B con 3B activos, la fidelidad factica no esta medida en la informacion disponible.
- Limitaciones de idioma: no se especifican los idiomas soportados, por lo que no se puede garantizar un rendimiento multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el comportamiento "uncensored" puede incumplir politicas de plataformas o normativa segun el caso de uso.
- Dependencia de hardware: los pesos estan empaquetados para Tensix; fuera de ese backend la carga puede no ser directa o perder la ventaja de redondeo nulo.
- Escasa validacion externa: cero descargas y cero likes, sin benchmarks de tareas estandar publicados.
- La tabla n-gram PLE de 20B y el encoder de vision no se detallan en cuanto a entrenamiento ni a calidad de salida.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de referencia del modelo base (commit citado en la model card): 849378c8db0d4537b7c6731738147378729d8920
- Documentacion de TT-NN / tt-metal: no disponible en la informacion proporcionada
- Paper o blog de la abliteracion: no disponible en la informacion proporcionada
