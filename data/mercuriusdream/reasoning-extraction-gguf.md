# MercuriusDream/reasoning-extraction-gguf

## Resumen

`reasoning-extraction-gguf` es la distribucion cuantizada en GGUF (y FP8 en SafeTensors) de `reasoning_extraction`, un decodificador de 97.573.632 parametros entrenado por MercuriusDream para seleccionar evidencia dentro de pasajes cortos en ingles. El modelo no es un generador de texto general: su tarea es, dada una pregunta y un pasaje breve, extraer la frase que responde a la pregunta. Se publica en cinco ramas (`main`, `base`, `plain-control`, `tight-kl`, `unpinned-rep1`) que comparten el checkpoint Foundation-005 y difieren en el entrenamiento posterior de citacion.

La relevancia practica de esta ficha es doble. Por un lado, documenta un modelo de nicho con arquitectura propia (ID `reasoning-extraction`, con 24 mezcladores de profundidad aprendidos y 49 matrices cuantizables) y un limite de contexto de solo 192 tokens. Por otro, advierte de un caveat critico: estos pesos **no cargan como modelos Llama ordinarios en llama.cpp, Ollama ni LM Studio**, sino que requieren el decodificador Python nativo incluido en el repositorio. El repositorio ocupa 8,8 GB y las variantes van de 56 MB (Q4_0) a 391 MB (FP32).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador propio con ID `reasoning-extraction`; 49 matrices y 73 vectores, con 24 mezcladores de profundidad aprendidos |
| Parametros totales | 97.573.632 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 192 tokens de entrada (incluye instruccion y marcadores integrados) |
| Tipos de cuantizacion | FP32, FP16, Q8_0, Q6_K, Q4_0 (GGUF) y FP8 E4M3FN (SafeTensors, una escala FP32 por matriz) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF y SafeTensors (FP8); tokenizer en `reasoning-extraction.tokenizer_json` o `tokenizer.json` separado de 1,15 MB |

## Arquitectura y entrenamiento

El modelo es un decodificador autorregresivo de 97,5 millones de parametros con un grafo de computo propio, no compatible con la pila estandar de Transformers. La arquitectura se identifica como `reasoning-extraction` e incorpora 24 mezcladores de profundidad aprendidos cuyos parametros permanecen en FP32 en todas las variantes cuantizadas, junto con los 73 vectores del modelo. Solo las 49 matrices se someten a cuantizacion, lo que explica que las versiones comprimidas no reduzcan proporcionalmente el tamano de los tensores restaurados.

El entrenamiento parte del checkpoint Foundation-005 de la ejecucion 005. La rama `base` contiene ese checkpoint antes del entrenamiento de citacion; las otras cuatro ramas (`main`, `plain-control`, `tight-kl`, `unpinned-rep1`) continuan desde el sobre ejemplos sinteticos. Las cinco comparten tokenizer y grafo de computo. En la evaluacion original, `main` respondio correctamente ambas preguntas en 162 de 768 pares ficticios, frente a 412 de una regla de solapamiento de palabras, lo que situa al modelo por debajo de una heuristica simple en esa prueba. No se han publicado resultados de las copias comprimidas sobre ese test sellado.

## Capacidades

- Extraccion de evidencia: selecciona la frase de un pasaje corto que responde a una pregunta dada.
- Generacion autoregresiva con decodificacion greedy y un maximo de 64 pasos reservados, incluyendo el token de parada.
- Procesamiento de entradas de hasta 192 tokens, contando la instruccion y los marcadores internos.
- Trabajo en ingles unicamente.
- Ejecucion offline tras la instalacion, mediante el runner Python nativo (`run.py` + `native_model.py`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento extendido.
- No es un modelo de chat ni de instrucciones generales: la model card advierte de que puede repetir texto, devolver la frase equivocada o inventar una respuesta.

## Casos de uso

- Extraccion de respuestas en QA extractivo sobre documentos cortos: se pasa una pregunta y un pasaje de dos frases y el modelo devuelve la sentencia candidata; encaja en pipelines donde el pasaje ya viene previamente recuperado y acotado a menos de 192 tokens.
- Verificacion de citas en corpus sinteticos: al estar entrenado sobre ejemplos sinteticos de citacion, sirve para probar si una frase concreta respalda una afirmacion en conjuntos de evaluacion controlados.
- Investigacion sobre cuantizacion: el repositorio incluye `precision.json`, `probes.json` y el script `measure.py`, que permiten reproducir la comparacion entre FP32 y las variantes comprimidas midiendo cambios en las elecciones de siguiente token (de 0 en FP32/FP16/Q8_0 a 16 en Q4_0 sobre 1.342 decisiones).
- Estudio de arquitecturas con mezcladores de profundidad: los 24 mezcladores aprendidos y el grafo propio lo convierten en un banco de pruebas para analizar el efecto de mantener vectores en FP32 mientras se cuantizan matrices.
- Docencia y divulgacion: el proyecto publica diagramas de arquitectura, un working paper, figuras interactivas y una system card, utiles para explicar decodificadores pequenos y sus compromisos de precision.
- Evaluacion de reglas heuristicas frente a modelos: al compararse contra una regla de solapamiento de palabras (412/768 frente a 162/768), sirve como caso de estudio de cuando una heuristica supera a un modelo pequeno.
- Integracion en herramientas de escritorio con Python: la model card menciona una herramienta opcional para LM Studio que ejecuta Python por separado, pensada para entornos donde no se puede cargar el GGUF de forma nativa.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Pares ficticios resueltos correctamente (`main`, evaluacion original) | 162 de 768 |
| Regla de solapamiento de palabras (referencia) | 412 de 768 |
| Cambios en elecciones de siguiente token sobre 1.342 (FP32) | 0 |
| Cambios en elecciones de siguiente token sobre 1.342 (FP16) | 0 |
| Cambios en elecciones de siguiente token sobre 1.342 (Q8_0) | 0 |
| Cambios en elecciones de siguiente token sobre 1.342 (FP8 escalado) | 3 |
| Cambios en elecciones de siguiente token sobre 1.342 (Q6_K) | 2 |
| Cambios en elecciones de siguiente token sobre 1.342 (Q4_0) | 16 |
| Pares exactos sobre 48 (FP32) | 11 |
| Pares exactos sobre 48 (FP16) | 11 |
| Pares exactos sobre 48 (Q8_0) | 11 |
| Pares exactos sobre 48 (FP8 escalado) | 12 |
| Pares exactos sobre 48 (Q6_K) | 11 |
| Pares exactos sobre 48 (Q4_0) | 13 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La prueba de precision abierta usa 24 pasajes ficticios de dos frases, dos ordenes y dos preguntas; el autor indica que las diferencias pequenas pueden ir en cualquier direccion y no establecen una precision preferida.

## Requisitos de hardware

- El modelo completo en FP32 ocupa 391,46 MB, por lo que cabe en cualquier GPU consumer y en CPU.
- Variantes: FP16 196,42 MB, Q8_0 105,00 MB, FP8 97,76 MB, Q6_K 81,38 MB y Q4_0 56,24 MB.
- El repositorio completo ronda los 4,65 GB segun la model card, aunque la metadata de Hugging Face indica 8,8 GB de tamano de repo.
- No se dispone de datos de VRAM especificos ni de latencia o throughput medidos; la model card solo menciona 64 pasos reservados para generacion greedy incluyendo parada.
- No hay soporte de despliegue en vLLM, TGI, llama.cpp, Ollama ni LM Studio de forma nativa: la ejecucion requiere Python 3.12, el CLI de Hugging Face y los scripts `run.py`, `native_model.py` y `requirements.txt`.
- Existe una publicacion separada de pesos para Apple Silicon en formato MLX (`MercuriusDream/reasoning-extraction-mlx`).
- La inferencia es offline tras la instalacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Despliegue |
|---|---|---|---|---|---|
| reasoning-extraction-gguf | 97,57 M | 192 tokens | Extraccion de evidencia en pasajes cortos | CC-BY-4.0 | Python nativo; no compatible con llama.cpp/Ollama |
| MercuriusDream/reasoning_extraction | 97,57 M (mismo modelo base) | 192 tokens | Igual | CC-BY-4.0 | SafeTensors originales con decodificador Python |
| MercuriusDream/reasoning-extraction-mlx | No disponible | 192 tokens | Igual | CC-BY-4.0 | Apple Silicon MLX |
| Regla de solapamiento de palabras | No aplica | No aplica | Extraccion por coincidencia lexica | No aplica | Cualquiera |

No se dispone de comparativas con modelos de la misma categoria y tamano en la informacion proporcionada; la unica referencia de rendimiento es la heuristica de solapamiento de palabras, que supera al modelo en la evaluacion original.

## Limitaciones y advertencias

- Los pesos no cargan como modelos Llama ordinarios en llama.cpp, Ollama ni LM Studio; requieren el decodificador Python nativo del repositorio.
- Las copias comprimidas no reducen el tamano de los tensores restaurados: todas las variantes se restauran a FP32 en CPU para su evaluacion.
- El modelo puede repetir texto, devolver la frase equivocada o inventar una respuesta; la comprobacion del autor solo verifica que la respuesta aparezca literalmente, no que responda a la pregunta.
- Rendimiento por debajo de una regla de solapamiento de palabras en la evaluacion original (162/768 frente a 412/768).
- Contexto muy limitado: 192 tokens de entrada, incluyendo instruccion y marcadores internos.
- Solo ingles.
- No es un checkpoint estandar de Transformers; la variante FP8 necesita el archivo `tokenizer.json` de 1,15 MB junto al SafeTensors.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero no se documentan condiciones adicionales de uso responsable.
- No hay datos publicados sobre sesgos, tasas de alucinacion medidas ni evaluaciones en dominios reales.
- El recuento de parametros de la metadata de Hugging Face esta sin verificar; el dato de 97.573.632 parametros proviene de la model card.
- El autor recomienda revisar los archivos Python y los requisitos antes de ejecutarlos.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/MercuriusDream/reasoning-extraction-gguf
- Modelo base: https://huggingface.co/MercuriusDream/reasoning_extraction
- Pesos MLX para Apple Silicon: https://huggingface.co/MercuriusDream/reasoning-extraction-mlx
- Diagramas de arquitectura: https://github.com/MercuriusDream/reasoning_extraction/tree/main/docs/mechanisms
- Working paper (PDF): https://huggingface.co/MercuriusDream/reasoning-extraction-gguf/blob/main/paper.pdf
- Figuras interactivas: https://extraction.mercuriusdream.com/paper/
- Descargas por rama: https://extraction.mercuriusdream.com/paper/#downloads
- Metodologia de compresion: https://extraction.mercuriusdream.com/paper/#compression
- System card: https://extraction.mercuriusdream.com/system-card/
- Mediciones de precision: https://huggingface.co/MercuriusDream/reasoning-extraction-gguf/blob/main/precision.json
- Sondas: https://huggingface.co/MercuriusDream/reasoning-extraction-gguf/blob/main/probes.json
