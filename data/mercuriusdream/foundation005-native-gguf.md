# MercuriusDream/foundation005-native-gguf

## Resumen

`foundation005-native-gguf` es una release cuantizada del modelo `reasoning_extraction` (rama Foundation-005, checkpoint de la ejecución de entrenamiento 005) publicado por MercuriusDream. Se trata de un decodificador de 97.573.632 parámetros entrenado para una tarea muy concreta: seleccionar la evidencia relevante dentro de pasajes cortos en inglés y responder preguntas sobre ellos. No es un modelo conversacional generalista, sino un modelo de extracción de razonamiento con cinco ramas de publicación (`base`, `main`, `plain-control`, `tight-kl` y `unpinned-rep1`) que comparten tokenizador y grafo de cómputo.

La relevancia de esta release es doble. Por un lado, ofrece seis formatos de almacenamiento (FP32, FP16, Q8_0, FP8 escalado, Q6_K y Q4_0) con mediciones abiertas de fidelidad frente a la referencia FP32. Por otro, documenta explícitamente una limitación crítica: los pesos requieren un decodificador Python nativo (`native_model.py`) y no cargan como modelos Llama estándar en llama.cpp, Ollama o LM Studio. El repositorio ocupa 8,8 GB e incluye las 30 variantes (5 ramas x 6 formatos).

El contexto de entrada está limitado a 192 tokens (incluyendo instrucción y marcadores) y la generación es greedy con un máximo de 64 pasos. Los resultados publicados son modestos: en la evaluación original, la rama `main` respondió correctamente ambas preguntas en 162 de 768 pares ficticios, frente a 412 de una regla de solapamiento de palabras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador transformer con 24 mezcladores de profundidad aprendidos (arquitectura ID `reasoning-extraction`); grafo de cómputo propio, no compatible con Llama estándar |
| Parametros totales | 97.573.632 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 192 tokens de entrada (incluyendo instrucción y marcadores); 64 pasos de generación greedy |
| Tipos de cuantizacion | FP32, FP16, Q8_0, FP8 E4M3FN escalado (un scale FP32 por matriz), Q6_K, Q4_0 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF (5 formatos) y SafeTensors (FP8 E4M3FN con `tokenizer.json` separado) |

## Arquitectura y entrenamiento

El modelo es un decodificador de ~97,6 M de parámetros con un grafo de cómputo propio identificado como `reasoning-extraction`. Incluye 49 matrices y 73 vectores; los vectores permanecen en FP32 en todas las variantes cuantizadas, incluidos los parámetros de los 24 mezcladores de profundidad aprendidos. El tokenizador se almacena bajo la clave `reasoning-extraction.tokenizer_json` y el runner acepta también las cabeceras originales `foundation005`.

Las cinco ramas comparten el checkpoint Foundation-005 de la ejecución de entrenamiento 005. La rama `base` contiene ese checkpoint antes del entrenamiento de citación; las otras cuatro (`main`, `plain-control`, `tight-kl`, `unpinned-rep1`) continúan desde él con ejemplos sintéticos. La tarea de entrenamiento es seleccionar evidencia de pasajes cortos en inglés y responder preguntas sobre ellos. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

La innovación técnica destacable de esta release es el protocolo de verificación de precisión: el autor restauró cada variante a FP32 en CPU antes de evaluar, verificó todos los valores FP32 GGUF y el tokenizador contra la release SafeTensors pública, y publicó mediciones abiertas (`precision.json`, `probes.json`) con 24 pasajes ficticios nuevos, dos órdenes y dos preguntas (48 pares) comparando la elección de siguiente token frente a la predicción FP32.

## Capacidades

- Extracción de evidencia: selecciona la frase o fragmento relevante dentro de un pasaje corto en inglés para responder una pregunta dada.
- Respuesta a preguntas sobre pasajes: genera una respuesta corta a partir del pasaje y la pregunta, con instrucción y marcadores incluidos en el límite de 192 tokens.
- Generación greedy determinista: el runner reserva 64 pasos de generación incluyendo el token de parada.
- Ejecución offline: la inferencia funciona sin red tras la instalación.
- No soporta tool calling ni function calling (no documentado).
- No soporta agentes ni razonamiento multi-paso (no documentado).
- No soporta visión, audio ni modo de pensamiento extendido.
- Multilingüe: solo inglés.

## Casos de uso

- Extracción de evidencia en pipelines de QA extractivo: dado un pasaje corto y una pregunta, el modelo devuelve la frase candidata; útil como componente de un sistema mayor que verifica después si la respuesta aparece literalmente en el pasaje.
- Filtrado de citas en bases documentales pequeñas: para pasajes de dos frases, el modelo puede señalar qué oración respalda una afirmación, con la advertencia de que el autor comprueba solo la presencia literal de la respuesta, no su corrección.
- Evaluación de técnicas de cuantización: la release incluye mediciones abiertas de fidelidad (cambios en la elección de siguiente token sobre 1.342 y pares exactos sobre 48) que permiten reproducir el protocolo con `measure.py` y comparar FP32 frente a Q8_0, Q6_K, Q4_0 y FP8.
- Investigación sobre mezcladores de profundidad: los 24 mezcladores aprendidos y los 73 vectores en FP32 hacen del modelo un banco de pruebas para estudiar el efecto de la cuantización solo en matrices.
- Prototipado educativo de decodificadores nativos: el repositorio incluye `run.py`, `native_model.py` y `requirements.txt`, lo que permite estudiar un grafo de cómputo no estándar en Python 3.12.
- Experimentos controlados de ramas: las cinco ramas (`base`, `main`, `plain-control`, `tight-kl`, `unpinned-rep1`) permiten comparar el efecto del entrenamiento de citación frente al checkpoint base con el mismo tokenizador y grafo.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Pares ficticios respondidos correctamente (ambas preguntas), rama `main` | 162 / 768 |
| Regla de solapamiento de palabras (referencia) | 412 / 768 |
| Cambios en elección de siguiente token / 1.342 (FP32) | 0 |
| Cambios en elección de siguiente token / 1.342 (FP16) | 0 |
| Cambios en elección de siguiente token / 1.342 (Q8_0) | 0 |
| Cambios en elección de siguiente token / 1.342 (FP8 escalado) | 3 |
| Cambios en elección de siguiente token / 1.342 (Q6_K) | 2 |
| Cambios en elección de siguiente token / 1.342 (Q4_0) | 16 |
| Pares exactos / 48 (FP32, FP16, Q8_0, Q6_K) | 11 |
| Pares exactos / 48 (FP8 escalado) | 12 |
| Pares exactos / 48 (Q4_0) | 13 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor advierte que las diferencias pequeñas pueden ir en cualquier dirección y no establecen una precisión preferida; FP32 es la referencia. Ninguna copia comprimida tiene una puntuación nueva en el test sellado original.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 97,6 M de parámetros; en FP32 ocupa 391,46 MB de pesos, en FP16 196,42 MB, en Q8_0 105,00 MB, en FP8 97,76 MB, en Q6_K 81,38 MB y en Q4_0 56,24 MB. El autor indica que las descargas más pequeñas no reducen el tamaño de los tensores restaurados, porque cada variante se restaura a FP32 en CPU antes de evaluar.
- GPU recomendadas: no disponible. El modelo se ejecuta en CPU con Python nativo; no se documenta soporte GPU.
- Cabe en cualquier GPU consumer y en CPU; el cuello de botella es el decodificador Python, no la VRAM.
- Opciones de despliegue: exclusivamente el runner nativo (`run.py` + `native_model.py`). No carga en llama.cpp, Ollama ni LM Studio como modelo Llama estándar. Existe una herramienta opcional de LM Studio que ejecuta Python por separado. Hay pesos MLX para Apple Silicon en un repositorio aparte.
- Latencia y throughput: no disponible. El autor menciona que `precision.json` incluye tiempos, pero no se proporcionan cifras en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `foundation005-native-gguf` (MercuriusDream) | 97,6 M | 192 tokens | Extracción de evidencia en pasajes cortos | CC-BY-4.0 | GGUF y SafeTensors FP8, decodificador Python nativo |
| `reasoning-extraction` (MercuriusDream) | 97,6 M | 192 tokens | Igual, formato original | CC-BY-4.0 | SafeTensors original |
| `reasoning-extraction-mlx` (MercuriusDream) | 97,6 M | 192 tokens | Igual, para Apple Silicon | CC-BY-4.0 | Pesos MLX |
| Regla de solapamiento de palabras | No aplica | No aplica | Referencia heurística | No aplica | Implementación trivial |

No se dispone de modelos comparables de terceros en la misma categoría (extracción de evidencia con decodificador nativo de ~100 M de parámetros) en la información proporcionada. Frente a la regla de solapamiento de palabras, la rama `main` obtiene 162/768 frente a 412/768 en la evaluación original, es decir, rinde por debajo de la heurística en ese test.

## Limitaciones y advertencias

- El modelo puede repetir texto, devolver la frase equivocada o inventar una respuesta; el autor lo advierte explícitamente.
- La verificación de corrección es débil: se comprueba si la respuesta aparece literalmente en el pasaje, lo que no verifica que responda a la pregunta.
- Contexto muy limitado: 192 tokens de entrada incluyendo instrucción y marcadores; 64 pasos de generación greedy.
- Solo inglés.
- No es un modelo conversacional ni generalista; está entrenado para una tarea de extracción concreta.
- Los pesos no cargan en llama.cpp, Ollama ni LM Studio como modelo Llama estándar; requieren el decodificador Python nativo.
- Las copias cuantizadas no reducen el tamaño de los tensores restaurados en evaluación; el ahorro es solo de descarga y almacenamiento.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero no se documentan restricciones adicionales.
- El autor indica que el recuento de parámetros no está verificado y no debe inferirse tamaño de pesos ni VRAM a partir de él.
- No se han publicado resultados de benchmarks estándar; las únicas métricas son las del test propio del autor.
- La fecha de creación del repositorio (2026-12-13) es posterior a la fecha actual en algunos contextos; conviene verificar la vigencia de los enlaces.

## Enlaces

- Hugging Face: https://huggingface.co/MercuriusDream/foundation005-native-gguf
- Modelo base: https://huggingface.co/MercuriusDream/reasoning_extraction
- Pesos MLX para Apple Silicon: https://huggingface.co/MercuriusDream/reasoning-extraction-mlx
- Diagramas de arquitectura: https://github.com/MercuriusDream/reasoning_extraction/tree/main/docs/mechanisms
- Working paper (PDF): https://huggingface.co/MercuriusDream/foundation005-native-gguf/blob/main/paper.pdf
- Figuras interactivas: https://extraction.mercuriusdream.com/paper/
- Mediciones de precisión: https://huggingface.co/MercuriusDream/foundation005-native-gguf/blob/main/precision.json
- Sondas: https://huggingface.co/MercuriusDream/foundation005-native-gguf/blob/main/probes.json
- System card: https://extraction.mercuriusdream.com/system-card/
- Descargas por rama: https://extraction.mercuriusdream.com/paper/#downloads
- Métodos de compresión: https://extraction.mercuriusdream.com/paper/#compression
