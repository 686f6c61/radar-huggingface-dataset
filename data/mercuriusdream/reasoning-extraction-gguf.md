# MercuriusDream/reasoning-extraction-gguf

## Resumen

`reasoning-extraction-gguf` es una release de pesos cuantizados del modelo `MercuriusDream/reasoning_extraction`, un decodificador de 97.573.632 parámetros entrenado para una tarea muy acotada: seleccionar la evidencia relevante dentro de pasajes cortos en inglés. Lo publica el usuario MercuriusDream bajo licencia CC-BY-4.0 y se distribuye en cinco ramas (`base`, `main`, `plain-control`, `tight-kl`, `unpinned-rep1`) que comparten el checkpoint Foundation-005 del run de entrenamiento 005.

La particularidad principal es que estos pesos **no cargan como modelos Llama convencionales** en llama.cpp, Ollama o LM Studio: requieren un decodificador Python nativo incluido en el repositorio (`run.py`, `native_model.py`). El formato GGUF se usa aquí como contenedor de matrices cuantizadas, no como artefacto compatible con el ecosistema GGUF estándar. El modelo base parte del checkpoint antes del entrenamiento de citación; las otras cuatro ramas continúan desde él con ejemplos sintéticos.

El modelo es relevante como caso de estudio de extracción de evidencia y de evaluación de compresión de precisión, no como modelo de propósito general. Su ventana de entrada está limitada a 192 tokens (incluyendo instrucción y marcadores) y reserva 64 pasos de generación greedy. Los resultados de la evaluación original son modestos: la rama `main` acertó ambas preguntas en 162 de 768 pares ficticios, frente a 412 de una regla de solapamiento de palabras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador transformer con decodificador Python nativo; 24 mezcladores de profundidad aprendidos (learned depth mixers) |
| Parametros totales | 97.573.632 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 192 tokens de entrada (incluye instrucción y marcadores); 64 pasos de generación greedy |
| Tipos de cuantizacion | FP32, FP16, Q8_0, FP8 (E4M3FN con una escala FP32 por matriz), Q6_K, Q4_0 |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF (f32, f16, q8_0, q6_k, q4_0) y SafeTensors (FP8 E4M3FN) |

## Arquitectura y entrenamiento

El modelo es un decodificador de 97,5 M de parámetros con un grafo de cómputo propio que incluye 49 matrices y 73 vectores, de los cuales 24 parámetros corresponden a mezcladores de profundidad aprendidos. Las cinco ramas de la release comparten el mismo tokenizador y el mismo grafo de cómputo. La rama `base` contiene el checkpoint Foundation-005 antes del entrenamiento de citación; las ramas `main`, `plain-control`, `tight-kl` y `unpinned-rep1` continúan el entrenamiento desde ese checkpoint sobre ejemplos sintéticos. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

La innovación técnica destacable es el esquema de compresión y verificación: cada variante cuantizada modifica únicamente las 49 matrices, mientras que los 73 vectores permanecen en FP32. El autor verificó todos los valores FP32 GGUF y el tokenizador contra la release pública en SafeTensors. La compresión se evalúa con un test de precisión abierto sobre 24 pasajes ficticios de dos frases, dos órdenes y dos preguntas, comparando el token permitido de mayor puntuación con la predicción FP32 en cada prefijo de respuesta solicitada. No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Extracción de evidencia: selecciona la frase o fragmento relevante de un pasaje corto en inglés para responder a una pregunta.
- Generación de texto limitada: produce respuestas cortas en modo greedy con un máximo de 64 pasos, incluyendo token de parada.
- Respuesta a preguntas de comprensión literal sobre pasajes de dos frases.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés.
- Capacidades especiales: modo de evaluación de precisión por rama y formato (FP32 como referencia), exportación GGUF y FP8 desde los pesos originales, y un runner offline tras la instalación.

## Casos de uso

- Extracción de citas en pipelines de documentación: dado un pasaje corto y una pregunta, el modelo devuelve la frase que contiene la evidencia; útil para prototipos de atribución de respuestas en inglés.
- Evaluación de compresión de precisión: comparar FP32, FP16, Q8_0, FP8, Q6_K y Q4_0 sobre el mismo checkpoint para medir cuántas decisiones de siguiente token cambian (0, 0, 0, 3, 2 y 16 sobre 1.342, respectivamente).
- Investigación sobre control de entrenamiento: las ramas `plain-control`, `tight-kl` y `unpinned-rep1` permiten estudiar el efecto de distintas continuaciones sintéticas desde un mismo checkpoint base.
- Banco de pruebas de extracción de evidencia: usar los 48 pares exactos y las 24 pasajes ficticios como conjunto de validación reproducible para métodos de selección de frases.
- Docencia y reproducción de experimentos: el repositorio incluye `measure.py` para recalcular todas las variantes contra los ficheros FP32 sin descargar nada más.
- Integración en herramientas de escritorio vía LM Studio: el tool opcional ejecuta Python por separado, lo que permite probar el modelo en local sin depender de llama.cpp.
- Conversión de formatos: el runner permite exportar un `model.safetensors` original a GGUF (`--export-gguf`) o a FP8 (`--export-fp8`) para experimentar con otras precisiones.

## Benchmarks y rendimiento

Los datos disponibles son de evaluación propia del autor, no de benchmarks estándar (MMLU, HumanEval, GSM8K). Se presentan a continuación:

| Metrica | Resultado |
|---|---|
| Pares exactos acertados por `main` (evaluación original, 768 pares) | 162 |
| Pares acertados por regla de solapamiento de palabras | 412 |
| Cambios de siguiente token / 1.342 (FP32) | 0 |
| Cambios de siguiente token / 1.342 (FP16) | 0 |
| Cambios de siguiente token / 1.342 (Q8_0) | 0 |
| Cambios de siguiente token / 1.342 (FP8 escalado) | 3 |
| Cambios de siguiente token / 1.342 (Q6_K) | 2 |
| Cambios de siguiente token / 1.342 (Q4_0) | 16 |
| Pares exactos / 48 (FP32) | 11 |
| Pares exactos / 48 (FP16) | 11 |
| Pares exactos / 48 (Q8_0) | 11 |
| Pares exactos / 48 (FP8 escalado) | 12 |
| Pares exactos / 48 (Q6_K) | 11 |
| Pares exactos / 48 (Q4_0) | 13 |

El autor advierte que las diferencias pequeñas pueden ir en cualquier dirección y no establecen una precisión preferida; FP32 es la referencia. No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo completo en FP32 ocupa 391,46 MB; en FP16, 196,42 MB; en Q8_0, 105,00 MB; en FP8, 97,76 MB; en Q6_K, 81,38 MB; en Q4_0, 56,24 MB. Cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con al menos 1 GB de VRAM libre es suficiente, e incluso la inferencia en CPU es viable.
- Cabe en consumer GPU: sí, en todas las GPU consumer actuales; también en CPU.
- Opciones de despliegue: decodificador Python nativo del repositorio (`run.py` + `native_model.py`); no es compatible con vLLM, llama.cpp, Ollama, TGI ni LM Studio de forma estándar. LM Studio solo mediante el tool opcional que ejecuta Python por separado.
- Latencia y throughput: no disponibles. La generación usa decodificación greedy con 64 pasos reservados y la inferencia es offline tras la instalación.

## Comparativa con modelos similares

No se dispone de modelos comparables directos en la información proporcionada. La tarea (extracción de evidencia en pasajes cortos en inglés) y el tamaño (97,5 M de parámetros) no coinciden con las familias de modelos de propósito general habituales, y el autor no ofrece comparaciones con otros modelos, solo con una regla de solapamiento de palabras como baseline.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| reasoning-extraction-gguf | 97,5 M | 192 tokens de entrada | CC-BY-4.0 | Hugging Face, requiere runner Python |
| Baseline de solapamiento de palabras | no aplica | no aplica | no aplica | referencia del autor |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los pesos no cargan como modelos Llama estándar en llama.cpp, Ollama ni LM Studio; requieren el decodificador Python nativo.
- Ventana de entrada muy limitada: 192 tokens incluyendo instrucción y marcadores.
- Solo inglés; no hay soporte multilingüe.
- Riesgo alto de alucinación y repetición: el autor advierte que el modelo puede repetir texto, devolver la frase equivocada o inventar una respuesta.
- La verificación de acierto se basa en coincidencia literal de la respuesta, lo que no comprueba que responda a la pregunta.
- Rendimiento modesto: 162 de 768 pares acertados frente a 412 de una regla de solapamiento de palabras.
- Las copias comprimidas no tienen nueva puntuación en el test sellado original; la evaluación de compresión usa un conjunto abierto de 24 pasajes.
- La exportación a Q6_K requiere una librería GGML local de confianza con `quantize_row_q6_K_ref` (build 11669 de llama.cpp); la carga no la requiere.
- FP8 es SafeTensors E4M3FN con una escala FP32 por matriz y necesita el `tokenizer.json` separado de 1,15 MB; no es un checkpoint estándar de Transformers.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero conviene revisar las condiciones del modelo base y del system card antes de producción.
- Descargas y likes nulos en el momento de la consulta; el proyecto es muy reciente y sin validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/MercuriusDream/reasoning-extraction-gguf
- Modelo base: https://huggingface.co/MercuriusDream/reasoning_extraction
- Working paper: https://extraction.mercuriusdream.com/paper/
- Figuras interactivas: https://extraction.mercuriusdream.com/paper/
- Mediciones de precisión: https://extraction.mercuriusdream.com/paper/precision.json
- Probes: https://extraction.mercuriusdream.com/paper/probes.json
- System card: https://extraction.mercuriusdream.com/system-card/
- Descargas por rama: https://extraction.mercuriusdream.com/paper/#downloads
- Métodos de compresión: https://extraction.mercuriusdream.com/paper/#compression
- Repositorio de pesos nativos GGUF: https://huggingface.co/MercuriusDream/reasoning_extraction-native-gguf
