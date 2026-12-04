# caseyallard/uor-r4-m2-question-reader

## Resumen

UOR-R4 M2 question reader es un artefacto de investigación del proyecto UOR-R4, desarrollado por el autor independiente caseyallard (R4-Laboratories). No es un transformer: se presenta como un modelo de lenguaje construido a partir de geometría y memoria exacta, servido como un fichero entero de solo lectura. Su alcance es deliberadamente estrecho: recibe dos hechos con una redacción fija, se le formula una pregunta sobre uno de ellos y devuelve el hecho correspondiente.

El artefacto es un único fichero `UORLUT01` de 122.111.038 bytes que contiene una cabecera JSON de 240 bytes, un lector de preguntas (`UORRDR04`, 35.574.650 bytes) y el artefacto M1 seed-1 sin modificar (86.536.132 bytes). El lector se describe como memoria exacta: la respuesta se lee de filas guardadas, sin tipos de coma flotante en la ruta de respuesta según la lectura del autor. El tronco M1 no participa en la lectura, por lo que no constituye un modelo unificado.

Se distribuye en estado pre-alpha, con licencia MIT, solo en inglés y con 0 descargas en el momento de la consulta. Es relevante únicamente como pieza de investigación sobre alternativas a la arquitectura transformer y sobre serving entero determinista, no como modelo de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No transformer; lector de memoria exacta sobre formato `UORLUT01`, esquema `uor-r4.lut-discrete-question-reader/1` |
| Parámetros totales | No disponible (el artefacto se mide en bytes: 122.111.038) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; entrenado y evaluado sobre conversaciones de dos afirmaciones y una pregunta |
| Tipos de cuantización | No disponible; serving entero nativo (sin coma flotante en la ruta de respuesta, según el autor) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | Fichero binario propio `UORLUT01` (`.d11`); tokenizador en JSON (`tokenizer-seed-1.json`) |

## Arquitectura y entrenamiento

El modelo no emplea atención ni capas transformer. El lector `UORRDR04` funciona como una tabla de consulta discreta: la respuesta se recupera de filas guardadas, y el autor afirma haber revisado el código de la ruta de respuesta sin encontrar tipos de coma flotante (lo califica explícitamente como lectura, no como medición). El artefacto incluye además el tronco M1 seed-1, que no interviene en la lectura y solo comparte fichero y vocabulario con el lector.

El entrenamiento se realizó sobre 20.000 conversaciones sintéticas (seed 1) generadas con la herramienta `conjunction-probe m2-format` a partir de una única familia de redacciones: cuatro aperturas de afirmación, doce preguntas y dos aperturas de respuesta. Los valores se extrajeron de 2.534 tokens de palabra completa no usados en casos de desarrollo. El ajuste consistió en una pasada de conteo de unos dos segundos en CPU con las opciones de lectura `pair open precise,across`; los registros del proyecto indican que kernels CUDA en una RTX 4090 reprodujeron los mismos bytes del lector dos veces. No se entrenó sobre el corpus del proyecto.

## Capacidades

- Responder preguntas sobre un hecho previamente afirmado, exclusivamente dentro de la familia de redacciones de entrenamiento (cuatro aperturas, doce preguntas, dos aperturas de respuesta).
- Devolver la respuesta leyendo filas de memoria exacta, sin generación autoregresiva.
- Serving entero determinista: los mismos identificadores de respuesta se obtuvieron en cuatro hosts distintos (x86_64 Linux, motor `wasm32` bajo Node, worker de Studio bajo Node y Chrome headless 157), con SHA-256 del flujo de identificadores `4554ffd949cfa82a4026619701d3f64e36b615f0aca5d05b383408d7ffe2a1f6`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidad multilingüe: solo inglés.

## Casos de uso

- Investigación sobre alternativas a transformers: el artefacto permite estudiar un modelo de lenguaje sin atención ni parámetros flotantes en la ruta de inferencia, comparando su comportamiento con el de modelos convencionales en una tarea acotada.
- Estudio de determinismo en serving: al producir flujos de identificadores idénticos en CPU, WASM y navegador, sirve para validar pipelines de inferencia reproducible entre plataformas.
- Pruebas de motores de inferencia enteros: útil como banco de pruebas para validar un runtime que sirva ficheros `UORLUT01` y verifique hashes SHA-256 de cabecera al cargar.
- Evaluación de memorización exacta frente a generación: permite medir si una tabla de consulta discreta recupera hechos con precisión del 100 % en su dominio, como referencia para estudiar alucinación en modelos generativos.
- Docencia sobre arquitecturas no transformer: ejemplo mínimo y de pequeño tamaño (0,1 GB de repo) para explicar serving entero y memoria exacta en un curso o taller.
- Verificación de integridad de artefactos: el fichero incluye hashes SHA-256 del lector y del artefacto M1, lo que lo convierte en un caso práctico de cadena de custodia de pesos en un repositorio de modelos.

## Benchmarks y rendimiento

| Medida | Resultado | Qué se midió |
|---|---|---|
| `m2-reply512`, respuestas idénticas al token de referencia | 512 de 512 | Este artefacto en CPU, y el fichero del lector con respuestas escritas por kernel CUDA; panel de desarrollo en la redacción de entrenamiento |
| `m2-fresh256`, valores nuevos, misma redacción, pares completos y distintos | 128 de 128 | El fichero del lector contenido byte a byte en este artefacto, en una lectura preregistrada con respuestas en CPU; el artefacto no se leyó en este panel y el panel está agotado; el registro de hitos no lo cuenta por haberse computado en CPU |
| `m2-fresh256b`, segundo sorteo con valores nuevos | 124 de 128 pares | No es el lector de este fichero: un lector hermano (SHA-256 que empieza por `9db7e834`) con respuestas por kernel CUDA; un segundo hermano de otra semilla dio 126. El registro lo anota como 96 % redondeado a la baja |
| Mismos identificadores de respuesta desde cuatro hosts en `m2-reply512` | 512 de 512 filas, 6.664 identificadores | Este artefacto en x86_64 Linux, motor `wasm32` bajo Node, worker de Studio bajo Node y Chrome headless 157 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el artefacto ocupa 122.111.038 bytes (unos 0,12 GB), por lo que cabe holgadamente en cualquier GPU consumer, aunque el serving es entero y puede ejecutarse en CPU.
- GPU recomendadas: no se especifican; los registros del proyecto mencionan kernels CUDA en una RTX 4090 para escribir los bytes del lector, y el entrenamiento se hizo en CPU en unos dos segundos.
- Cabe en cualquier GPU consumer y en CPU; también se ejecutó en `wasm32` bajo Node y en Chrome headless.
- Opciones de despliegue: motor propio del proyecto UOR-R4 (CLI en x86_64 Linux, motor `wasm32`, worker de Studio); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables de la misma categoría (lectores de memoria exacta no transformer servidos como fichero entero) en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de chat: fue entrenado y evaluado solo con conversaciones de dos afirmaciones y una pregunta; fuera de esa forma sus respuestas no están medidas.
- Responde cuando nadie pregunta: en chat en vivo, la segunda afirmación recibió una respuesta no solicitada en 512 de 1.024 turnos; los otros 512 recibieron un aviso de que no se reconoció ninguna pregunta.
- No mantiene conversación: con sus propias respuestas previas en el historial acertó la referencia en 36 de 512; el Studio escribe cada respuesta anterior como vacía antes de preguntar, y en ese modo la misma pregunta repetida acertó en 254 de 512.
- Otras redacciones no están probadas: todas las mediciones usan la familia de redacciones de entrenamiento; un lector posterior de la misma línea, con otra tabla lateral, falló el umbral del proyecto (52 de 128 pares) con 0 pares y 34 con tabla lateral posterior.
- Hechos cambiados no probados: ningún panel informa un hecho y luego un valor nuevo para él.
- Sesgo de origen: el generador de datos de entrenamiento y los paneles posteriores provienen de un mismo laboratorio; los valores de entrenamiento no se contrastaron con los paneles frescos.
- Estado pre-alpha con 0 descargas y 0 likes: sin validación externa ni uso en producción documentado.
- Licencia MIT: permite uso comercial, pero el artefacto no ofrece garantías ni métricas de rendimiento fuera de su dominio acotado.
- El tronco M1 no participa en la lectura; no debe interpretarse como un modelo unificado ni como evidencia sobre modelos mayores.

## Enlaces

- Hugging Face: https://huggingface.co/caseyallard/uor-r4-m2-question-reader
- Repositorio del proyecto UOR-R4: https://github.com/R4-Laboratories/uor-r4
- Modelo M1 relacionado: https://huggingface.co/caseyallard/uor-r4-m1-model
