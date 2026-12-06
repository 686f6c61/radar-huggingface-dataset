# johnsonshi/Joey-1-Compact-Loop

## Resumen

Joey-1-Compact-Loop es una variante compacta e independiente de Joey-1, el modelo de decisión de 2B parámetros que Base Labs (Baseten) post-entrenó a partir de Qwen3.5-2B. No es un lanzamiento oficial de Base Labs ni de Baseten. En lugar de generar respuestas de chat token a token, un modelo de decisión lee un contexto, una pregunta y una lista de opciones con nombre, y devuelve la opción ganadora junto con una probabilidad por opción. Este modelo elimina cuatro capas del checkpoint original, lo que reduce el archivo de pesos un 8,4 %, y aplica retroalimentación directa (naive): ejecuta las mismas cuatro capas medias congeladas sobre su propia salida actualizada una segunda vez, sin puerta aprendida entre pasadas.

El interés técnico está en que demuestra cuánta precisión se recupera solo con reutilización de capas, sin entrenamiento adicional para el bucle. Sobre el archivo compacto de 20 capas, repetir las capas 8-11 elevó la precisión de enrutamiento en un conjunto retenido de 229/480 (47,7 %) a 328/480 (68,3 %), frente a 365/480 (76,0 %) del Joey-1 completo de 24 capas. El modelo almacena 2.492.923.744 parámetros y ocupa 5,0 GB en el repositorio.

La ruta de inferencia validada es un runner propio en Python, solo texto, que usa el `DecisionEngine` de OneJev/`qev` parcheado y las capas Qwen3.5 de Hugging Face Transformers sobre PyTorch con CUDA, evaluado en GPU NVIDIA A100. Cargar el checkpoint con `transformers` estándar ejecuta las 20 capas una sola vez sin activar el bucle. No se ha validado en vLLM, SGLang, `llama.cpp` ni MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido basado en Qwen3.5, con capas causales `GatedDeltaNet` y atención completa con máscara de bloque; variante de modelo de decisión con reutilización de capas |
| Parametros totales | 2.492.923.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | mit-and-apache-2.0 (licencia compuesta, ver LICENSE) |
| Formato de pesos | safetensors (`model.safetensors`, archivo de 20 capas) |

## Arquitectura y entrenamiento

El checkpoint es una variante del Joey-1 de Base Labs, post-entrenado desde Qwen3.5-2B. Físicamente elimina las capas de texto 12-15 del Joey-1 original: las 20 capas restantes son copias exactas del checkpoint `baselabs/joey-1` (revisión `db5c2a631f2da93c4173378438d8246966e25159`), reindexadas de 0 a 19 (las capas fuente 16-23 pasan a ser las físicas 12-19). El archivo resultante pesa un 8,4 % menos que el original.

La innovación es el horario de dos pasadas con retroalimentación directa, ejecutado por `run_joey.py` con `k=2` y `method="naive"` sobre el slice `[8, 12)` (capas 8-11 en base cero). Un forward se divide en prelude, block y coda: el prelude ejecuta las capas 0-7 una vez; el block ejecuta las capas 8-11 dos veces, alimentando la salida numérica de la primera pasada directamente como entrada de la segunda; la coda ejecuta las capas restantes (físicas 12-19) y termina con normalización y una puntuación de elección por opción, sin módulo ni pasada adicional. Esto da 24 visitas de capa a partir de 20 capas almacenadas, sin duplicar pesos. Las capas 8-11 contienen tres capas causales `GatedDeltaNet` preentrenadas y una capa de atención completa con máscara de bloque; las puertas internas originales de Joey-1 se mantienen intactas y no hay puerta aprendida entre pasadas. El modelo nunca reinicia, repite el prompt ni realimenta una primera respuesta: los tokens del prompt, posiciones, máscaras y pesos permanecen fijos, mientras la caché de secuencia y los estados de atención, convolución corta y recurrente se reinician en cada visita.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO para este modelo; el autor solo documenta la evaluación de enrutamiento descrita en la sección de benchmarks.

## Capacidades

- Modelo de decisión: dado un contexto, una pregunta y opciones con nombre, devuelve la opción ganadora y una probabilidad por opción, en lugar de generar texto libre token a token.
- Enrutamiento y selección entre candidatos: la tarea evaluada consiste en decidir qué estación candidata puede alcanzar un destino.
- Reutilización de capas en inferencia: el bucle de dos pasadas sobre las capas 8-11 mejora la precisión sin pesos adicionales ni entrenamiento específico.
- Solo texto: el runner publicado es text-only.
- Idioma: inglés (`en`).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad documentada; el bucle interno de capas no equivale a razonamiento agéntico.
- Capacidades especiales: no disponible (sin visión, audio ni modo thinking documentados).

## Casos de uso

- Enrutamiento de peticiones en pipelines internos: el modelo recibe el contexto de la petición y una lista de destinos candidatos con nombre y devuelve la elección con probabilidad, adecuado porque su salida es una puntuación por opción en lugar de texto libre.
- Selección entre herramientas o endpoints en un orquestador: se le presentan las opciones como candidatos con nombre y se usa la probabilidad devuelta para decidir o para umbralizar y escalar a un humano.
- Clasificación con opciones explícitas en lugar de etiquetas fijas: al aceptar opciones con nombre en la propia pregunta, permite reutilizar el mismo checkpoint para conjuntos de categorías cambiantes sin reentrenar.
- Evaluación de investigación sobre reutilización de capas: sirve como referencia reproducible para medir cuánta precisión recupera la retroalimentación directa frente a un bucle entrenado, con los mismos 480 casos sintéticos.
- Enrutamiento en grafos sintéticos de conectividad: el escenario evaluado (qué estación candidata alcanza un destino) se traslada a problemas de alcanzabilidad en grafos pequeños de infraestructura o redes.
- Experimentación en investigación con presupuesto de memoria ajustado: el archivo de 20 capas reduce el peso un 8,4 % frente a Joey-1, útil cuando se quiere estudiar el comportamiento del modelo de decisión con menos memoria de pesos, asumiendo la pérdida de precisión.
- Prototipado de selectores de bajo coste en A100: el runner publicado se ejecutó en NVIDIA A100 con PyTorch y CUDA, por lo que encaja en entornos de laboratorio con esa GPU.

## Benchmarks y rendimiento

Los resultados publicados corresponden a una evaluación de enrutamiento con 480 preguntas sintéticas sobre 60 grafos nuevos. Cada pregunta pide qué estación candidata puede alcanzar un destino. Las tres primeras filas usan los pesos originales de 24 capas; las dos últimas, el mismo archivo compacto de 20 capas.

| Modelo / ejecución | Qué se ejecutó | Visitas de capa | Correctas de 480 | Precisión | Neto frente a una pasada con los mismos pesos |
|---|---|---:|---:|---:|---:|
| `Joey-1` (una pasada, bucle off) | Las 24 capas una vez | 24 | 365 | 76,0 % | Línea base |
| `Joey-1` (dos ejecuciones completas, bucle off) | Las 24 capas dos veces de forma independiente; invertir las elecciones de la segunda y promediar probabilidades | 48 | 366 | 76,25 % | +1 |
| **`Joey-1-Loop` (bucle on)** | Las mismas 24 capas; repetir solo 8-11 antes de una decisión | 28 | **412** | **85,8 %** | **+47** |
| `Joey-1-Compact-Loop` (una pasada, bucle off) | Las 20 capas retenidas una vez | 20 | 229 | 47,7 % | Línea base |
| **`Joey-1-Compact-Loop` (bucle on)** | El mismo archivo de 20 capas; repetir solo 8-11 antes de una decisión | 24 | **328** | **68,3 %** | **+99** |

El bucle produjo 99 respuestas correctas netas más (105 de incorrectas a correctas y 6 de correctas a incorrectas), una ganancia de 20,6 puntos porcentuales. La fila compacta de una pasada es el mismo archivo de 20 capas con el bucle desactivado, no un lanzamiento separado. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia de orden de magnitud, el repositorio ocupa 5,0 GB en safetensors, de modo que cargar los pesos en FP16 requiere en torno a 5 GB de VRAM más el estado de activaciones y caché, sin cifra publicada.
- GPU recomendadas: la ruta validada se evaluó en NVIDIA A100 con PyTorch y CUDA.
- GPU de consumo: no disponible; no se ha validado en tarjetas consumer.
- Opciones de despliegue: runner propio `run_joey.py` con el `DecisionEngine` de OneJev/`qev` parcheado y capas Qwen3.5 de Transformers. Cargar con `transformers` estándar ejecuta las 20 capas una vez sin bucle. No validado en vLLM, SGLang, `llama.cpp` ni MLX.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión de enrutamiento (480 casos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Joey-1-Compact-Loop (bucle on) | 2,49B | no disponible | 328/480 (68,3 %) | mit-and-apache-2.0 | Hugging Face |
| Joey-1 (bucle off) | no disponible (24 capas) | no disponible | 365/480 (76,0 %) | no disponible | Hugging Face (`baselabs/joey-1`) |
| Joey-1-Loop (bucle on) | no disponible (24 capas) | no disponible | 412/480 (85,8 %) | no disponible | no disponible en la información |
| Inkling 2 Mini (Thinking Machines / Hugging Face) | no disponible | no disponible | no disponible | no disponible | Referencia citada como inspiración, no replicada |

La comparación con Inkling 2 Mini es solo conceptual: el autor la cita como inspiración del bucle entrenado, no como arquitectura replicada ni comparación de precisión.

## Limitaciones y advertencias

- No es un lanzamiento oficial de Base Labs ni de Baseten; es una variante independiente del autor johnsonshi.
- Precisión notablemente inferior al Joey-1 completo: 68,3 % frente a 76,0 % en el conjunto de enrutamiento retenido.
- El bucle solo está implementado y validado en el runner propio; cargar el checkpoint con `transformers` estándar no activa la reutilización de capas.
- No validado en vLLM, SGLang, `llama.cpp` ni MLX; no hay soporte de cuantización documentado.
- Solo texto y solo inglés.
- La evaluación se limita a 480 preguntas sintéticas de enrutamiento sobre 60 grafos; no hay benchmarks estándar ni validación en dominios reales.
- Licencia compuesta mit-and-apache-2.0 con nombre `other`; conviene revisar el archivo LICENSE antes de uso comercial.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Longitud de contexto no documentada, lo que impide planificar despliegues con entradas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/johnsonshi/Joey-1-Compact-Loop
- Modelo base Joey-1: https://huggingface.co/baselabs/joey-1
- Revisión del checkpoint base usada: https://huggingface.co/baselabs/joey-1/tree/db5c2a631f2da93c4173378438d8246966e25159
- Anuncio de Inkling 2 Mini (Thinking Machines): https://thinkingmachines.ai/news/inkling-2-mini/
- Explicación de Inkling 2 Mini (Hugging Face): https://huggingface.co/blog/inkling2mini
