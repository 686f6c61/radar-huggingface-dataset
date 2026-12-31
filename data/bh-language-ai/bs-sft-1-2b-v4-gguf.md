# BH-Language-AI/bs-sft-1.2b-v4-GGUF

## Resumen

`BH-Language-AI/bs-sft-1.2b-v4-GGUF` es la distribucion en formato GGUF de `bs-sft-1.2b-v4`, un modelo de lenguaje de 1.234 millones de parametros entrenado desde cero por BH-Language-AI para bosnio (codigo de idioma `bs`). El modelo combina un pretrenamiento de 20.000 millones de tokens con una fase posterior de ajuste supervisado (SFT), y se publica en cuantizaciones Q4_K_M (745 MB) y Q8_0 (1,3 GB) listas para ejecutarse en `llama.cpp`, `ollama` y LM Studio.

Su relevancia practica esta en que cubre una lengua de bajos recursos con un modelo pequeno, desplegable en portatiles de 2 a 4 GB de RAM, y con una evaluacion publica reproducible sobre BosnianBench v3 (2.704 items, decodificacion greedy), que separa el rendimiento segun el runtime (transformers frente a ggml) y la cuantizacion. La licencia Apache 2.0 permite uso comercial sin restricciones de atribucion no comercial.

La ficha se centra en el artefacto GGUF; los detalles de arquitectura interna no declarados en la model card se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (deducido de los tensores listados: `token_embd`, `attn_q`, `attn_k`, `attn_v`, `attn_output`, `ffn_down`, `output_norm`); configuracion exacta no disponible |
| Parametros totales | 1.233.992.448 (1,23 B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 1024 tokens (`ctx 1024` en metadatos) |
| Tipos de cuantizacion | Q4_K_M (745 MB), Q8_0 (1,3 GB), f16 (usado solo para evaluacion) |
| Idiomas soportados | Bosnio (`bs`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Head count / head dim | 18 cabezas, dimension de cabeza 128 |
| RoPE freq base / rms eps | 10000 / 1e-5 |
| Tokenizer | bs-65k (vocabulario propio de 65k) |
| Tamano del repo | 2,1 GB |

## Arquitectura y entrenamiento

El modelo es un transformer causal de 1,23 B de parametros entrenado desde cero (no es un fine-tuning de un modelo existente) sobre 20.000 millones de tokens de bosnio, seguido de una fase de ajuste supervisado (SFT). La model card no especifica el numero de capas, la dimension del modelo ni la composicion exacta del dataset de pretrenamiento; si documenta que el tokenizer es un vocabulario propio de 65.000 entradas denominado `bs-65k`.

La publicacion incluye una verificacion explicita de la conversion a GGUF: los IDs del tokenizer coinciden con los de la version de Hugging Face, los tensores `token_embd`, `attn_v`, `attn_output`, `ffn_down` y `output_norm` son identicos al origen, y las matrices `attn_q` y `attn_k` estan en el orden interleaved que espera llama.cpp para el layout de RoPE (diferencia maxima 0,00000). La model card documenta ademas que la discrepancia de alrededor del 10 % de predicciones entre la version de transformers y la GGUF no procede de la conversion sino de diferencias de runtime (ggml frente a torch), visible sobre todo en tareas de coincidencia estricta como `tool_call`.

## Capacidades

- Generacion de texto en bosnio, con la variante ijekavica evaluada de forma especifica (88,75 puntos sobre 100 en BosnianBench v3).
- Clasificacion de texto: 79,80 puntos en la tarea `classification` con el modelo en transformers.
- Tool calling: 74,00 puntos en `tool_call` con transformers y 62,33 con GGUF Q8_0.
- Manejo de diacriticos bosnios (c, c, s, z): 70,86 puntos en la metrica `diacritics`.
- Comprension lectora: tarea `reading` con un valor de 0,83.
- Clasificacion de temas: 76,47 puntos en `topic_sib200`.
- Sin capacidades declaradas de vision, audio, razonamiento extendido ni modo thinking.
- No se documenta soporte nativo de agentes multi-paso ni de function calling estructurado mas alla de la tarea `tool_call` del benchmark.

## Casos de uso

- Generacion de texto en bosnio para sitios web y aplicaciones: el modelo produce texto en registro bosnio con la grafia correcta y cabe en 2-4 GB de RAM con Q4_K_M, lo que permite servirlo junto a una aplicacion web sin GPU dedicada.
- Clasificacion de documentos y tickets: la puntuacion de 79,20 en `classification` con GGUF f16 lo hace util para etiquetar reclamaciones, correos o formularios en bosnio en un pipeline de backend.
- Normalizacion de diacriticos y variantes: la metrica `diacritics` (69-70 puntos) y la de ijekavica (88,5) permiten enrutar tareas de limpieza ortografica y estandarizacion de texto antes de indexarlo.
- Prototipado de asistentes conversacionales restringidos: con un contexto de 1024 tokens sirve para interacciones cortas de una o pocas preguntas, por ejemplo un bot de preguntas frecuentes en un ayuntamiento o una administracion local.
- Enrutado y extraccion de parametros en tool calling: la tarea `tool_call` evaluada indica que puede emitir llamadas simples a funciones, por lo que es adecuado para un router ligero que decida que accion ejecutar a partir de una peticion del usuario.
- Evaluacion comparativa y reproduccion de benchmarks: al publicarse las predicciones item a item (2.704 por fichero) y las instrucciones de ejecucion en `llama.cpp` y `ollama` con temperatura 0, sirve como linea base reproducible para experimentos de NLP en bosnio.
- Despliegue embebido o en equipos modestos: con Q4_K_M (745 MB) y unos 2-3 GB de RAM efectivos, puede correr en un portatil o en un contenedor pequeno para inferencia por lotes sin GPU.

## Benchmarks y rendimiento

Resultados publicados por el autor en BosnianBench v3 (2.704 items, decodificacion greedy, 128 tokens de salida). Los valores son puntuaciones sobre 100 en las metricas indicadas, salvo `reading`, que se expresa con tres decimales.

| Runtime | Overall | tool_call | classification | ijekavica | reading | topic_sib200 | diacritics |
|---|---|---|---|---|---|---|---|
| transformers (mismo modelo) | 60,39 | 74,00 | 79,80 | 88,75 | 0,83 | 76,47 | 70,86 |
| GGUF f16 (sin cuantizar) | 58,65 | 63,00 | 79,20 | 88,25 | 0,83 | 76,96 | 69,43 |
| GGUF Q8_0 | 58,58 | 62,33 | 78,60 | 88,75 | 0,83 | 76,47 | 69,71 |
| GGUF Q4_K_M | 57,10 | 59,67 | 73,60 | 88,50 | 0,50 | 76,47 | 69,14 |

Observaciones declaradas por el autor:

| Comparacion | Diferencia |
|---|---|
| Q4_K_M frente a Q8_0 | 1,5 puntos de overall |
| GGUF f16 frente a Q8_0 | coinciden en el 96 % de las predicciones |
| GGUF frente a transformers | aproximadamente el 10 % de predicciones distintas, atribuido al runtime (ggml frente a torch) |

No hay datos de MMLU, HumanEval, GSM8K ni de benchmarks en otros idiomas. Las cifras anteriores son mediciones del propio autor, no de un tercero independiente, y se limitan al conjunto BosnianBench v3.

## Requisitos de hardware

- VRAM o RAM estimada para inferencia: Q4_K_M aproximadamente 745 MB de pesos y entre 2 y 4 GB de RAM totales segun la model card; Q8_0 aproximadamente 1,3 GB de pesos y entre 3 y 6 GB de RAM.
- Cabe en GPU de consumo (cualquier tarjeta con 4 GB o mas de VRAM), aunque no se publican mediciones especificas sobre RTX 4090 ni similares.
- Runtimes soportados: `llama.cpp` (`llama-cli`), `ollama`, LM Studio y cualquier lector de GGUF. Compatible con endpoints estandar segun las etiquetas del Hub.
- Velocidad medida por el autor: en una L40S (46 GB) con Q4_K_M y `ollama` con 8 slots en paralelo se procesaron unos 18 items por segundo (2.704 items en aproximadamente 150 s). En CPU con 14 nucleos sobre un VPS compartido, la misma evaluacion tardo aproximadamente 1,5 h.
- Latencia por peticion: no disponible; las cifras de throughput dependen fuertemente de la maquina y de los parametros de muestreo.
- Aviso de parametros de muestreo: las cifras de benchmark se obtuvieron con `temperature 0`, `top_k 1` y `repeat_penalty 1.0`; con los valores por defecto de `ollama` (`repeat_penalty 1.1`, `top_p 0.9`) la decodificacion no es greedy y los resultados no son comparables.
- Con 1024 tokens de contexto, el coste de KV cache es bajo (18 cabezas x 128 de dimension por capa; el numero de capas no esta declarado).

## Comparativa con modelos similares

No se ha publicado en la informacion disponible una comparacion con modelos comparables. Como referencias de categoria, un modelo de 1,23 B en GGUF Q4_K_M se situa en el rango de pesos de 745 MB, y la licencia Apache 2.0 es mas permisiva que las licencias con restricciones de uso comercial frecuentes en modelos abiertos de mayor tamano. No obstante, no hay datos de rendimiento frente a alternativas como modelos multilingues pequenos (por ejemplo de la familia Qwen o Llama) sobre bosnio en la informacion proporcionada, por lo que no se puede establecer una comparativa cuantitativa.

| Criterio | bs-sft-1.2b-v4-GGUF | Alternativas de la misma categoria |
|---|---|---|
| Parametros | 1,23 B | no disponible |
| Contexto | 1024 tokens | no disponible |
| Rendimiento en bosnio | 58,58 (Q8_0) / 57,10 (Q4_K_M) en BosnianBench v3 | no disponible |
| Licencia | Apache 2.0 | no disponible |
| Disponibilidad | GGUF en Hugging Face, uso con llama.cpp y ollama | no disponible |

## Limitaciones y advertencias

- Ventana de contexto muy corta (1024 tokens): no es apto para documentos largos, recuperacion aumentada con muchos fragmentos ni conversaciones multi-turno extensas.
- Entrenado solo en bosnio (`bs`): no hay garantia de calidad en otros idiomas ni en tareas de transliteracion al croata o al serbio, aunque son idiomas cercanos.
- Riesgo de alucinacion: al ser un modelo de 1,2 B entrenado desde cero con 20.000 millones de tokens, la generacion de hechos es poco fiable; la model card no documenta tasas de alucinacion.
- Sensibilidad al runtime: hay aproximadamente un 10 % de predicciones diferentes entre transformers y GGUF, concentrado en `tool_call`; las puntuaciones publicadas no son transferibles entre runtimes ni entre configuraciones de muestreo.
- La cuantizacion Q4_K_M degrada la tarea `reading` (0,50 frente a 0,83) y `classification` (73,60 frente a 79,80) mas que el overall, que solo baja 1,5 puntos respecto a Q8_0.
- Licencia Apache 2.0: no impone restricciones al uso comercial, pero el aviso de exencion de garantia sigue siendo aplicable.
- No se documentan sesgos, datos personales del corpus de entrenamiento ni filtros de contenido aplicados durante la SFT; conviene auditar el modelo antes de exponerlo a usuarios finales.
- El modelo tiene 0 likes y 501 descargas en el momento de la informacion, con creacion el 10 de diciembre de 2026: es un artefacto muy reciente y poco validado por terceros.
- No se ha publicado ficha tecnica de la arquitectura original (numero de capas, dimension, recipe de SFT) fuera del repositorio base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/BH-Language-AI/bs-sft-1.2b-v4-GGUF
- Repositorio del modelo original: https://huggingface.co/BH-Language-AI/bs-sft-1.2b-v4
- Dataset del benchmark: https://huggingface.co/datasets/BH-Language-AI/bosnianbench-retrieval
- Predicciones Q4_K_M: https://huggingface.co/datasets/BH-Language-AI/bosnianbench-retrieval/blob/main/predictions/1p2b-gguf-q4km.jsonl
- Predicciones Q8_0: https://huggingface.co/datasets/BH-Language-AI/bosnianbench-retrieval/blob/main/predictions/1p2b-gguf-q8.jsonl
- Predicciones f16: https://huggingface.co/datasets/BH-Language-AI/bosnianbench-retrieval/blob/main/predictions/1p2b-gguf-f16.jsonl
- Predicciones transformers: https://huggingface.co/datasets/BH-Language-AI/bosnianbench-retrieval/blob/main/predictions/1p2b-hf128.jsonl
- Proyecto llama.cpp: https://github.com/ggml-org/llama.cpp
- Proyecto ollama: https://ollama.com
