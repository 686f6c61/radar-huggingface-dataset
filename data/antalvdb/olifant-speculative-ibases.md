# antalvdb/olifant-speculative-ibases

## Resumen

Olifant es un modelo de lenguaje basado en memoria que actúa como **modelo borrador (draft)** dentro de un esquema de decodificación especulativa. Lo desarrolla Antal van den Bosch y se publica en Hugging Face bajo el identificador `antalvdb/olifant-speculative-ibases`. En lugar de una red neuronal transformer, utiliza un árbol de decisión IGTree de TiMBL que predice el siguiente token a partir de una ventana de cuatro tokens, con latencias inferiores a 0,3 ms en CPU.

El repositorio no contiene un modelo generativo completo, sino cuatro bases de instancias entrenadas (instance bases) más el código de integración: un método `custom_generate` para Transformers y un adaptador para `llama-cpp-python`. La idea es que Olifant proponga varios tokens por adelantado y un modelo grande (por ejemplo Mistral-7B-v0.1) los verifique en una sola pasada, aceptando el prefijo coincidente. El objetivo declarado es reducir el consumo energético de la generación de texto, con resultados publicados de hasta 2,43× de throughput y 2,51× menos energía por token en texto legal de la UE sin KV cache.

Es relevante ahora porque propone una alternativa no neuronal y muy ligera a los draft models habituales (como TinyLlama), con licencia Apache 2.0 y despliegue en CPU, aunque su rendimiento depende fuertemente de que el corpus de entrenamiento coincida con el dominio del texto generado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TiMBL IGTree (`-a1`), modelo basado en memoria con ventana de contexto de 4 tokens |
| Parametros totales | No aplica (no es una red neuronal; el tamano se mide por base de instancias: de 138 MB a 4,2 GB) |
| Parametros activos | No aplica |
| Longitud de contexto | 4 tokens (ventana de prediccion del draft) |
| Tipos de cuantizacion | No disponible (el modelo borrador no se cuantiza; el modelo grande verificado puede estar en float16 o GGUF Q4_K_M) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Ficheros `.ibase` y `.wgt` de TiMBL, mas `olifant_config.json` |

Bases de instancias incluidas en el repositorio:

| Directorio | Corpus de entrenamiento | Tokens | Tamano | Uso recomendado |
|---|---|---|---|---|
| `olifant-fineweb` | FineWeb-Edu (1 shard) | 1.089B | 4,2 GB | texto general |
| `olifant-pubmed` | PubMed Summarization train | 536M | 1,1 GB | texto medico |
| `olifant-wikitext` | WikiText-103 train | 130M | 547 MB | texto enciclopedico |
| `olifant-eurlex` | LexGLUE EurLex train | 94M | 138 MB | texto legal de la UE |

## Arquitectura y entrenamiento

Olifant no es un transformer ni un modelo MoE: es un clasificador basado en memoria implementado con el algoritmo IGTree de TiMBL (`timbl -a1`), sin distribuciones de clase. Predice el siguiente token a partir de una ventana de cuatro tokens previos, tokenizada con el tokenizador de `mistralai/Mistral-7B-v0.1`. Por tanto, solo es compatible con Mistral-7B-v0.1 y con modelos que compartan exactamente ese vocabulario.

Cada base de instancias se entrena sobre un corpus distinto (FineWeb-Edu, PubMed Summarization, WikiText-103 y LexGLUE EurLex) almacenando ventanas de cuatro tokens con sus etiquetas de siguiente token. El pipeline de entrenamiento (tokenizar, construir ventanas y ejecutar `timbl -a1`) y los scripts de benchmark y medicion de energia estan en el repositorio de GitHub del autor. No hay datos sobre RLHF, DPO ni etapas de ajuste por preferencias, ya que no es un modelo generativo entrenado de forma convencional.

La innovacion tecnica principal es el uso de un draft model no neuronal y de muy baja latencia (menos de 0,3 ms por prediccion en CPU) dentro de un bucle de decodificacion especulativa: Olifant propone entre 3 y 8 tokens por paso y el modelo grande los verifica en una unica pasada de forward. La decodificacion es voraz (greedy) y, en teoria, cada token aceptado es la eleccion top del modelo grande; no obstante, el autor advierte que con modelos cuantizados en CPU la verificacion de varios tokens a la vez puede producir logits ligeramente distintos a la decodificacion token a token, por lo que la salida puede divergir del greedy puro cuando dos candidatos estan casi empatados.

## Capacidades

- Prediccion de siguiente token como modelo borrador en decodificacion especulativa (3 a 8 tokens por paso).
- Integracion con Hugging Face Transformers mediante `custom_generate` y el parametro `olifant_subfolder`.
- Adaptador `OlifantLlamaDraft` y bucle `speculative_generate` para `llama-cpp-python` con modelos GGUF en CPU.
- Seleccion de base de instancias por dominio (general, medico, enciclopedico, legal de la UE).
- Devolucion de estadisticas de aceptacion mediante `return_stats=True`.
- Soporte de `streamer` en el metodo de generacion de Transformers.
- Decodificacion voraz con tamano de lote 1.
- No es un modelo generativo autonomo: no produce texto por si mismo ni tiene capacidades de razonamiento, codigo, matematicas, vision, tool calling ni agentes.
- Solo ingles.

## Casos de uso

- Aceleracion de inferencia de Mistral-7B-v0.1 en CPU: usar `olifant-eurlex` o `olifant-fineweb` como draft con `llama-cpp-python` y un GGUF Q4_K_M para reducir el numero de pasadas del modelo grande, aprovechando que el borrador predice en menos de 0,3 ms.
- Generacion de texto legal de la UE con bajo consumo energetico: el modelo `olifant-eurlex` esta entrenado sobre LexGLUE EurLex y alcanza un 38,1% de aceptacion sin KV cache en el estudio del autor, lo que lo hace adecuado para pipelines de redaccion o resumen de normativa comunitaria.
- Resumen de literatura biomedica: `olifant-pubmed` esta entrenado sobre PubMed Summarization y puede servir como borrador para tareas de resumen medico donde el dominio coincide con el corpus.
- Generacion enciclopedica o de referencia: `olifant-wikitext` esta entrenado sobre WikiText-103 y es adecuado para continuaciones de texto enciclopedico en ingles con un modelo grande compatible con el tokenizador de Mistral.
- Entornos con restricciones de memoria o energia: al ser un modelo basado en memoria de entre 138 MB y 4,2 GB y ejecutarse en CPU, permite desplegar decodificacion especulativa en equipos sin GPU dedicada, como estaciones Mac con Apple Silicon.
- Investigacion en decodificacion especulativa: el repositorio incluye el pipeline de entrenamiento y los scripts de benchmark, lo que permite reproducir experimentos, entrenar bases de instancias propias sobre otros corpus y comparar tasas de aceptacion y consumo energetico.
- Integracion en pipelines de Transformers existentes: mediante `custom_generate` se puede anadir el borrador a un `model.generate` ya existente sin cambiar el modelo grande, siempre que se use decodificacion greedy y lote de 1.

## Benchmarks y rendimiento

Resultados publicados en el articulo del autor, con Mistral-7B-v0.1 como modelo grande en un Apple M1 Max (Mac Studio, 32 GB), float16 en GPU, decodificacion greedy, lote de 1 y 100 prompts por dominio:

| Configuracion | Aceptacion | Throughput | Energia por token |
|---|---|---|---|
| Sin KV cache, texto legal UE (`olifant-eurlex`) | 38,1% | 2,43× | 2,51× menor que el modelo grande solo |
| Con KV cache, texto legal UE (`olifant-eurlex`) | No disponible | 1,25× | 93 J por 100 tokens (la mas baja del estudio) |
| Con KV cache, TinyLlama como draft | No disponible | 0,5× (mitad) | 3× mayor |
| Con KV cache, texto general | No disponible | Ganancias pequenas | No disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que el modelo no es un generador autonomo.

## Requisitos de hardware

- VRAM para el borrador: no requiere GPU; TiMBL se ejecuta en CPU con latencias inferiores a 0,3 ms por prediccion.
- Memoria para la base de instancias: entre 138 MB (`olifant-eurlex`) y 4,2 GB (`olifant-fineweb`) en disco y en memoria del proceso `timblserver`.
- GPU recomendadas: no aplica al borrador; el modelo grande verificado (Mistral-7B-v0.1) puede ejecutarse en A100, H100, RTX 4090 o en CPU con GGUF cuantizado.
- Cabe en GPU de consumo: el borrador si, al ejecutarse en CPU; el modelo grande en float16 necesita aproximadamente 14-16 GB de VRAM, por lo que cabe en RTX 4090 (24 GB) y en GPUs de 16 GB o mas; en cuantizacion Q4_K_M puede caber en GPUs de 8 GB.
- Opciones de despliegue: Hugging Face Transformers con `custom_generate`, `llama-cpp-python` con `OlifantLlamaDraft` y `speculative_generate`, y `timblserver` como proceso auxiliar (instalable con `brew install timblserver` en macOS o `apt install timblserver` en Debian/Ubuntu).
- Latencia y throughput estimados: 2,43× de throughput sin KV cache y 1,25× con KV cache en texto legal de la UE, segun el estudio del autor en Apple M1 Max.
- Tiempo de carga: unos segundos para la base mas pequena y hasta aproximadamente un minuto para la mas grande.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Rendimiento como draft | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Olifant (`olifant-eurlex`) | Basado en memoria (IGTree) | 138 MB | 4 tokens | 38,1% aceptacion sin KV cache; 1,25× throughput con KV cache en legal UE | Apache 2.0 | Hugging Face |
| Olifant (`olifant-fineweb`) | Basado en memoria (IGTree) | 4,2 GB | 4 tokens | Ganancias pequenas en texto general con KV cache | Apache 2.0 | Hugging Face |
| TinyLlama | Transformer | 1,1B parametros | 2.048 tokens | Mitad de throughput y 3× mas energia con KV cache en el estudio del autor | Apache 2.0 | Hugging Face |
| Mistral-7B-v0.1 (sin draft) | Transformer | 7,3B parametros | 32.768 tokens | Referencia base (1×) | Apache 2.0 | Hugging Face |

La ventaja de Olifant frente a TinyLlama es el menor consumo de recursos y energia en CPU; su desventaja es que solo funciona con el tokenizador de Mistral-7B-v0.1 y que su tasa de aceptacion depende de la coincidencia entre el corpus de entrenamiento y el dominio del texto.

## Limitaciones y advertencias

- No es un modelo generativo autonomo: solo predice el siguiente token como borrador; la calidad del texto depende del modelo grande verificado.
- Compatibilidad restringida: el borrador y el modelo grande deben compartir exactamente el tokenizador de `mistralai/Mistral-7B-v0.1`.
- Solo soporta ingles.
- Solo decodificacion greedy y tamano de lote 1; no soporta sampling ni lotes mayores.
- La tasa de aceptacion cae drasticamente cuando el dominio del texto no coincide con el corpus de entrenamiento; en texto general con KV cache las ganancias son pequenas.
- Con modelos cuantizados en CPU, la verificacion de varios tokens a la vez puede producir logits ligeramente distintos a la decodificacion token a token, por lo que la salida puede divergir del greedy puro cuando dos candidatos estan casi empatados.
- La ruta de `llama-cpp-python` esta marcada como experimental por el autor.
- Requiere instalar `timblserver` como dependencia externa.
- Riesgo de alucinacion: no aplica directamente al borrador, pero la divergencia respecto al greedy puro puede introducir diferencias en la salida del modelo grande.
- Licencia Apache 2.0 para el modelo y el codigo; los corpus de entrenamiento tienen sus propias licencias (FineWeb-Edu ODC-By, WikiText CC BY-SA, PubMed y LexGLUE segun sus distribuciones), lo que puede afectar al uso comercial de las bases de instancias derivadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica un proyecto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/antalvdb/olifant-speculative-ibases
- Repositorio de codigo y pipeline de entrenamiento: https://github.com/antalvdb/olifant-speculative
- Articulo principal (INLG 2026): https://2026.inlgmeeting.org/static/proceedings/long/watermarked_pdfs/25.pdf
- Articulo principal (arXiv): https://arxiv.org/abs/2611.16714
- Articulo de seguimiento (arXiv): https://arxiv.org/abs/2611.19455
- `llama-cpp-python`: https://github.com/abetlen/llama-cpp-python
- Otro articulo referenciado en los tags: https://arxiv.org/abs/2510.22317
