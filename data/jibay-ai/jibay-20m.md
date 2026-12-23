# Jibay-Ai/jibay-20m

## Resumen

Jibay-20M es un prototipo de investigación publicado por Jibay-Ai que demuestra una tubería de procesamiento de entrada de 20.000.000 de tokens mediante un tokenizador orientado a Unicode y un mecanismo de memoria recurrente comprimida. No es un modelo de lenguaje entrenado: sus pesos están inicializados aleatoriamente y el autor registra `training_steps = 0`, sin ajuste supervisado, instrucciones ni optimización de preferencias.

El interés técnico reside en la arquitectura de procesamiento, no en sus capacidades lingüísticas. Con un tamaño de pesos de 8.897.664 parámetros (aproximadamente 8,9 M), una dimensión oculta de 4 y un vocabulario de 1.112.065 identificadores de token, el modelo procesa la secuencia en fragmentos de 65.536 tokens y agrupa la entrada con un paso de 256 tokens por ranura de memoria, generando 78.125 ranuras para la secuencia completa. Este diseño evita construir una matriz de autoatención cuadrática sobre los 20 millones de posiciones.

Es relevante ahora como referencia metodológica para quienes investigan ventanas de contexto extremas con memoria comprimida, y como advertencia sobre la diferencia entre "procesar" una entrada larga y "retener" cada posición a resolución completa. La licencia es Apache 2.0 y el repositorio ocupa 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embedding compacto con procesamiento por fragmentos y memoria recurrente comprimida (no es un transformer de contexto completo) |
| Parametros totales | 8.897.664 (aproximadamente 8,9 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 20.000.000 tokens demostrados como longitud de entrada procesada; no es una ventana de contexto con atención completa |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tokenizador orientado a Unicode; sin evaluación multilingüe) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers, con `custom_code`) |

Otras especificaciones declaradas por el autor:

| Parametro | Valor |
|---|---|
| Tamano de vocabulario | 1.112.065 |
| Dimension oculta | 4 |
| Paso de agrupacion de memoria | 256 tokens de entrada por ranura |
| Tamano de fragmento de procesamiento | 65.536 tokens |
| Ranuras de memoria a 20 M de tokens | 78.125 |
| Fragmentos procesados | 306 (incluido el fragmento final parcial) |
| Inicializacion de pesos | Aleatoria |
| Pasos de entrenamiento registrados | 0 |
| Secuencia de demostracion | 20.000.000 tokens Unicode sinteticos |

## Arquitectura y entrenamiento

La arquitectura no es un stack transformer convencional. Consta de un tokenizador con vocabulario Unicode de 1.112.065 identificadores, una capa de embeddings que proyecta cada token a una representación de dimensión 4, un procesador por fragmentos de hasta 65.536 tokens y un codificador de memoria recurrente que agrupa la corriente con paso de 256 tokens. Cada grupo contribuye a una ranura de memoria; para la entrada completa de 20 M se obtienen 78.125 ranuras. El prototipo usa una base posicional compacta asociada a la agrupación de 256 tokens y agrega las representaciones de cada fragmento al estado de memoria recurrente, que se almacena en representación reducida en lugar de una caché KV token a token.

La ruta forward implementada expone logits desde el estado final procesado. El autor advierte explícitamente que no debe asumirse compatibilidad con `generate()` ni el comportamiento de un modelo autorregresivo causal estándar, salvo que esas interfaces se implementen y prueben por separado.

En cuanto al entrenamiento, no hay ninguno: los pesos son de inicialización aleatoria con `training_steps = 0`. No se declara entrenamiento supervisado específico de tarea, ajuste por instrucciones, optimización de preferencias ni entrenamiento de dominio. La secuencia de 20 M de tokens Unicode sintéticos es el dato de demostración usado para validar el tokenizador, la longitud de entrada, el troceado y la ruta de procesamiento de memoria; procesar esa secuencia no equivale a entrenar los pesos con 20 M de tokens. La innovación destacable es, por tanto, el esquema de compresión de memoria recurrente con paso fijo, no una mejora de calidad lingüística.

## Capacidades

- Procesamiento de entradas de hasta 20.000.000 de tokens a través de la tubería de memoria recurrente comprimida.
- Tokenización orientada a Unicode con un vocabulario de 1.112.065 identificadores.
- Troceado de la entrada en fragmentos de 65.536 tokens con agregación del estado entre fragmentos.
- Exposición de logits desde el estado final procesado.
- Generación de texto: no disponible como capacidad fiable; el prototipo no está entrenado y no garantiza compatibilidad con `generate()`.
- Razonamiento, matemáticas y generación de código: no disponibles; el autor indica que el modelo no está orientado a comprensión del lenguaje, seguimiento de instrucciones ni resolución de tareas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; no hay evaluación de idiomas.
- Modo de pensamiento, visión o audio: no disponibles.
- Recuperación exacta de detalles arbitrarios en cualquier posición: no establecida por la demostración.

## Casos de uso

- Validación de tuberías de tokenización a gran escala: el prototipo sirve para comprobar que un tokenizador Unicode de 1,1 M de identificadores puede recorrer una secuencia sintética de 20 M de tokens y contabilizarla correctamente, algo útil antes de invertir en modelos entrenados con vocabularios grandes.
- Investigación sobre memoria comprimida: permite experimentar con el paso de agrupación (256 tokens por ranura) y el tamaño de fragmento (65.536) para medir coste de memoria y tiempo de procesamiento sin la factura de una atención cuadrática sobre 20 M de posiciones.
- Referencia para diseño de arquitecturas híbridas: los equipos que planean combinar atención local con estado recurrente pueden usar este código como banco de pruebas para la interfaz de estado y la agregación entre fragmentos.
- Docencia y divulgación sobre ventanas de contexto: ilustra de forma reproducible la diferencia entre longitud de entrada procesada, ranuras de memoria y posiciones retenidas a resolución completa, con cifras verificables (78.125 ranuras, 306 fragmentos).
- Pruebas de estrés de infraestructura: la ejecución de 306 fragmentos sobre una secuencia de 20 M de tokens sirve para medir el rendimiento de entrada/salida y de gestión de memoria del entorno de ejecución en un caso de carga extrema y controlada.
- Línea base para comparativas de compresión: al exponer logits desde el estado final, puede actuar como referencia mínima frente a codificadores de memoria más elaborados, siempre que se documente que los pesos son aleatorios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor no reporta MMLU, HumanEval, GSM8K ni ninguna otra métrica de calidad, y los pesos son de inicialización aleatoria con cero pasos de entrenamiento, por lo que tales métricas carecerían de sentido. El único resultado registrado es de procesamiento: entrada procesada 20.000.000 / 20.000.000 tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 8,9 M de parámetros en precisión de 32 bits, los pesos ocupan aproximadamente 36 MB; en 16 bits, unos 18 MB. La memoria adicional depende del estado recurrente (78.125 ranuras de dimensión 4 en el caso completo) y del fragmento de 65.536 tokens, cuyo consumo no está documentado.
- GPU recomendadas: no disponible. Por tamaño de pesos, cualquier GPU con unos pocos cientos de MB libres podría alojar el modelo; no se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, por tamaño de pesos; no hay datos publicados de ejecución en tarjetas concretas.
- Opciones de despliegue: transformers con `custom_code` (el autor indica que no debe asumirse compatibilidad con `generate()`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El autor solo registra que la demostración completa requirió 306 fragmentos.

## Comparativa con modelos similares

No hay modelos comparables directos en la información disponible: se trata de un prototipo sin entrenamiento y con una dimensión oculta de 4, por lo que la comparación con modelos de lenguaje de tamaño parecido no es significativa en calidad. La comparación relevante es arquitectónica:

| Modelo | Parametros | Contexto | Entrenado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jibay-20M | 8,9 M | 20 M tokens procesados con memoria comprimida | No (0 pasos) | Apache 2.0 | Hugging Face, prototipo |
| Modelos transformer de ~8-10 M | ~8-10 M | Habitualmente 512-2.048 tokens | Sí | Variable | Disponible |
| Modelos con memoria recurrente/SSM de tamano similar | Variable | Variable, sin atención cuadrática | Sí | Variable | Disponible |

No se dispone de datos de benchmarks que permitan comparar rendimiento con alternativas concretas.

## Limitaciones y advertencias

- Pesos inicializados aleatoriamente y `training_steps = 0`: el modelo no produce texto coherente ni sigue instrucciones; no debe usarse como asistente.
- La cifra de 20 M de tokens describe la longitud de entrada procesada por la tubería; la memoria está comprimida y no se ha establecido la recuperación exacta de detalles arbitrarios de cada posición.
- No es una ventana de contexto con atención completa ni una caché KV a resolución completa de 20 M de posiciones.
- El recuento de 20 M se refiere a tokens del tokenizador, no a palabras ni a bytes; son medidas distintas.
- La ruta forward expone logits desde el estado final; no debe asumirse compatibilidad con `generate()` ni estados ocultos por posición.
- La dimensión oculta de 4 limita severamente la capacidad de representación; no es apta para producción.
- No hay evaluación multilingüe ni de sesgos; no se han publicado análisis de alucinación porque no hay generación entrenada.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, pero el estado de prototipo hace inviable su uso en producción.
- El autor la clasifica como experimental y research-prototype; cualquier integración debe tratarse como código de investigación no validado.

## Enlaces

- Hugging Face: https://huggingface.co/Jibay-Ai/jibay-20m
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
