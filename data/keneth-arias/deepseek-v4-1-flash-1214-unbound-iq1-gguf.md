# keneth-arias/DeepSeek-V4.1-Flash-1214-Unbound-IQ1-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Unbound-IQ1-GGUF es una cuantizacion extrema en formato GGUF de un modelo base de DeepSeek (deepseek-ai/DeepSeek-V4.1-Flash-1214) que ha pasado por un overlay comunitario de "Unbound" (nokeepai), orientado a modificar el comportamiento de rechazo del modelo. El repositorio lo publica el usuario keneth-arias y esta pensado para un despliegue respaldado por SSD con dos GPU de 16 GB, mediante el runtime Basalt.

El modelo es un transformer de tipo mixture-of-experts (MoE) con vision (pipeline image-text-to-text) y alrededor de 748.500 millones de parametros totales segun los metadatos del Hub. La cuantizacion IQ1_S, con 94 tensores en UD-IQ1_M de mayor precision, reduce el peso a cinco shards GGUF de 217,73 GiB mas dos ficheros auxiliares (proyector de vision BF16 y drafter DSpark Q8_0) de 8,33 GiB.

Su relevancia es fundamentalmente practica: demuestra que un MoE de este tamano puede ejecutarse en hardware de consumo (dos RTX 5070 Ti de 16 GB) si se acepta acceso continuo a SSD y una calidad numerica degradada. No es un modelo para produccion sin evaluacion previa: el propio autor advierte de que la cuantizacion introduce ruido considerable y de que el overlay altera el comportamiento de rechazo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE) con vision y drafter DSpark; compatible con la arquitectura DeepSeek 4.1 |
| Parametros totales | 748.494.643.824 (~748,5 mil millones) |
| Parametros activos | no disponible (la model card indica 384 expertos por capa y 6 seleccionados por token en 40 capas, pero no el total de parametros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S base con 94 tensores UD-IQ1_M; Q8_0 en proyecciones y drafter; F32 en sesgos de routing; IQ4_NL en la tabla Engram; MXFP4 en expertos del drafter; BF16 en el proyector de vision |
| Idiomas soportados | no disponible |
| Licencia | other (mit-and-apache-2-0) |
| Formato de pesos | GGUF en 5 shards (217,73 GiB) + mmproj-BF16.gguf + dspark Q8_0 (8,33 GiB adicionales); tamano total del repo 242,7 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de DeepSeek con 40 capas y 384 expertos por capa, de los cuales se seleccionan 6 por token. El pool de expertos ocupa 107,31 GiB y la tabla IQ4_NL Engram otros 103 GiB. Incluye un proyector de vision BF16 de 298 tensores (pipeline image-text-to-text) y un drafter DSpark de tres etapas con 78 tensores para decodificacion especulativa (matrices Q8_0, expertos MXFP4 y tensores BF16/F32).

El proceso de cuantizacion parte de Unsloth UD-IQ1_S y sustituye 94 tensores por UD-IQ1_M (embedding de tokens, proyecciones de atencion seleccionadas y expertos compartidos), anadiendo unos 412 MiB. El overlay Unbound se aplico en CUDA sobre los tensores originales de DeepSeek: cambiaron 1.941 tensores objetivo y las 1.912 escalas acompanantes quedaron identicas byte a byte. El GGUF codifica 27 salidas de atencion y 29 proyecciones down compartidas como Q8_0, mantiene 29 sesgos de routing de texto en F32 y reemplaza 64 slices de expert down en cada una de las capas 10-38 (el resto de los 320 slices quedan iguales a S). No se requantizo ningun GGUF de baja precision.

No hay datos disponibles sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO. La decodificacion especulativa con DSpark es la innovacion tecnica destacable: en la prueba de hardware acepto 54 de 60 tokens propuestos.

## Capacidades

- Generacion de texto conversacional (tag `conversational`).
- Procesamiento de imagen y texto (pipeline image-text-to-text, con proyector de vision BF16).
- Razonamiento con modo de pensamiento (thinking): la model card menciona pruebas con thinking off y low reasoning effort.
- Reconocimiento de texto en imagenes (verificado en las pruebas funcionales locales).
- Aritmetica y codigo Python basicos (con fallos documentados en conteo de teclas y slices de cadenas).
- Decodificacion especulativa mediante el drafter DSpark.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia de un MoE de ~748.500 millones de parametros en estaciones de trabajo con dos GPU de 16 GB: el modelo esta empaquetado para un runtime Basalt con lectura directa de NVMe y colocacion de expertos en SSD (7.320 expertos, 51,1 GiB, en el disco en la prueba del autor).
- Experimentacion con cuantizacion extrema IQ1: util para investigar el impacto de la cuantizacion en modelos MoE grandes, comparando la reconstruccion de tensores (error L2 relativo mediano del 3,65 % para S y 1,73 % para M frente al modelo nativo).
- Evaluacion de overlays de comportamiento: el overlay Unbound modifica el comportamiento de rechazo, por lo que el modelo sirve para estudiar tecnicas de ajuste de politicas de seguridad, siempre con evaluacion previa a exposicion a usuarios.
- Procesamiento de imagenes y texto en local: el pipeline image-text-to-text con proyector BF16 permite tareas de descripcion de imagenes y OCR en entornos sin acceso a API externa.
- Pruebas de decodificacion especulativa: el drafter DSpark Q8_0 permite medir tasas de aceptacion de borradores (54/60 en la prueba del autor) en entornos con memoria limitada.
- Investigacion de arquitecturas DeepSeek 4.1: los cinco shards y los ficheros auxiliares permiten inspeccionar la estructura de expertos, la tabla Engram y las proyecciones de atencion de un modelo de este tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si documenta comprobaciones funcionales locales:

| Prueba | Resultado |
|---|---|
| Functional checks locales, greedy, thinking off | 9 de 11 correctos |
| Reintento de fallos con low reasoning effort | 2 de 2 correctos |
| Preguntas adicionales con thinking off | 5 de 6 correctos |
| Aceptacion de borradores DSpark | 54 de 60 tokens propuestos |
| Error L2 relativo mediano vs. 1214 nativo (94 tensores donantes) | 3,65 % (S) y 1,73 % (M) |
| Error L2 relativo menor en M frente a S | 94 de 94 posiciones |
| Proyeccion mediana del cambio desplegado sobre el nativo (1.856 ediciones enrutadas) | 0,937 |
| Coseno mediano de las ediciones enrutadas | 0,120 |
| Residual relativo mediano de las ediciones enrutadas | 8,11 |

El autor indica explicitamente que estas muestras son demasiado pequenas para establecer calidad general, que no habia referencia BF16 matched de 1214 Unbound y que KLD, top-1 agreement y ratio de perplejidad no se midieron.

## Requisitos de hardware

- VRAM: el modelo no cabe en VRAM; requiere acceso continuo a SSD. En la prueba del autor con dos RTX 5070 Ti de 16 GB (32 GB combinados) y 64 GB de RAM, Basalt coloco 7.320 expertos (51,1 GiB) en el SSD.
- GPU recomendadas: el autor probo dos RTX 5070 Ti de 16 GB con limites de potencia de 300 W y colocacion peer de expertos; no hay datos para A100, H100 u otras GPU.
- GPU de consumo: si cabe en dos RTX 5070 Ti de 16 GB, con acceso a NVMe como tier de almacenamiento; no se indica compatibilidad con una sola GPU.
- RAM: 59,37 GiB totales de Linux RAM en la prueba del autor; el servicio de prueba uso cero swap.
- Despliegue: runtime Basalt (repositorio github.com/jesdga95/basalt, commit 7b464b7274e017b09860ffa774bef4b0ef018c71) con conversion mediante tools/convert/convert.py; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; el autor indica que no se realizo comparacion de velocidad controlada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Unbound-IQ1-GGUF (este) | ~748,5 mil millones totales | no disponible | IQ1_S con 94 tensores UD-IQ1_M | other (mit-and-apache-2-0) | GGUF en 5 shards + 2 auxiliares |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | pesos originales | no disponible | Hugging Face |
| unsloth/DeepSeek-V4.1-Flash-1214-GGUF | no disponible | no disponible | UD-IQ1_S de partida | no disponible | Hugging Face |
| nokeepai/DeepSeek-V4.1-Flash-1214-Unbound | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes; el autor senala que no habia referencia BF16 matched de 1214 Unbound.

## Limitaciones y advertencias

- La cuantizacion anade ruido considerable: coseno mediano de 0,120 y residual relativo mediano de 8,11 en las 1.856 ediciones enrutadas; el comportamiento puede diferir sustancialmente del overlay original.
- El overlay Unbound cambia el comportamiento de rechazo; el autor recomienda evaluar el modelo antes de exponerlo a usuarios.
- No hay mediciones de KLD, top-1 agreement ni ratio de perplejidad frente a una referencia BF16 matched.
- Las pruebas funcionales son muestras pequenas (11 + 6 preguntas) y no establecen calidad general; fallaron conteo de teclas, aritmetica Python y un slice de cadena.
- Con 32 GB de VRAM nominal combinada y 64 GB de RAM nominal, se debe esperar acceso continuo a SSD; los fallos de tier dependen del prompt y del hardware.
- Requiere un runtime que soporte la arquitectura DeepSeek 4.1 y el layout de shards; el autor solo documenta Basalt.
- Licencia "other" con nombre mit-and-apache-2-0: las condiciones exactas de uso comercial no estan detalladas en la informacion disponible.
- Idiomas soportados y sesgos conocidos: no disponible.
- Los ficheros auxiliares (proyector BF16 y drafter Q8_0) deben mantenerse emparejados con el modelo 1214.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/keneth-arias/DeepSeek-V4.1-Flash-1214-Unbound-IQ1-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Variante Unbound: https://huggingface.co/nokeepai/DeepSeek-V4.1-Flash-1214-Unbound
- GGUF de Unsloth: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF
- Repositorio Basalt: https://github.com/jesdga95/basalt/tree/7b464b7274e017b09860ffa774bef4b0ef018c71
- Sitio de nokeep: https://nokeep.ai
- Politica de tensores: https://huggingface.co/yoshua994/DeepSeek-V4.1-Flash-1214-Unbound-IQ1-GGUF/blob/main/tensor-policy.csv
- Registro de construccion: https://huggingface.co/yoshua994/DeepSeek-V4.1-Flash-1214-Unbound-IQ1-GGUF/blob/main/build.json
- Informe de validacion: https://huggingface.co/yoshua994/DeepSeek-V4.1-Flash-1214-Unbound-IQ1-GGUF/blob/main/validation.json
- Checksums SHA-256: https://huggingface.co/yoshua994/DeepSeek-V4.1-Flash-1214-Unbound-IQ1-GGUF/blob/main/SHA256SUMS
- Repositorio Basalt en Hugging Face: https://huggingface.co/yoshua994/DeepSeek-V4.1-Flash-1214-Unbound-IQ1-GGUF-Basalt
