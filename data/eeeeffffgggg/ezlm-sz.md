# eeeeffffgggg/EZLM-SZ

## Resumen
EZLM-SZ es un modelo de lenguaje de caracteres en chino tradicional, de un solo turno y pensado para ejecutarse en local. Lo publica el usuario eeeeffffgggg en Hugging Face. El proyecto, denominado MyAI en su model card, resuelve tareas cortas de texto: preguntas y respuestas breves, extracción de campos, transformaciones de texto, redacción de avisos formateados, conversación trivial y conocimiento acotado.

El interés técnico del modelo no reside en su escala, sino en haber sido construido desde cero: el autor implementa la red, el codificador de caracteres, el entrenamiento y la decodificación sin usar pesos preentrenados, tokenizadores externos ni salidas de modelos maestros. Con unos 730.904 parámetros entrenables (730.910 según los metadatos del Hub), es un ejercicio de arquitectura híbrida muy compacta: codificador bidireccional con desplazamientos locales, decodificador GRU y un mecanismo de atención móvil con puerta de copia que permite reutilizar caracteres del propio enunciado.

Es relevante como referencia didáctica de diseño de arquitecturas mínimas, de entrenamiento reproducible con datos propios en formato JSONL y de inferencia en CPU con un solo hilo. No es un sustituto de modelos generativos de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: codificador bidireccional de 4 bloques de desplazamiento local (shift blocks) con atención móvil (movable attention) y puerta de copia, más decodificador GRU unidireccional de una capa |
| Parámetros totales | 730.904 entrenables según la model card (730.910 en metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrada limitada a 128 puntos de código Unicode por petición; sin memoria entre turnos |
| Tipos de cuantización | No disponible (se distribuyen pesos en coma flotante; FP32 mencionado en el cálculo de ahorro de parámetros) |
| Idiomas soportados | Chino tradicional (con pares de traducción chino-inglés en las tareas de ejemplo); resto no disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors (tags del Hub); el repositorio incluye cuatro archivos de modelo en `model/` y no consulta datos de entrenamiento ni servicios externos en inferencia |

Otros datos relevantes de la model card: vocabulario de 1.486 entradas (incluidas 6 simbologías reservadas), anchura oculta de 128, desplazamientos de 1, 1, 2 y 4 posiciones en las cuatro capas, 6 cabezas de ponderación aprendida sobre el origen, cuantización propia ausente y decodificación voraz por defecto con opción de muestreo (`--temperature`, `--top-k`, `--seed`).

## Arquitectura y entrenamiento

El modelo combina un codificador bidireccional con un decodificador recurrentes y mecanismos de copia. La entrada se codifica con una representación de caracteres individuales (cada punto de código Unicode recibe un identificador) más una señal de pares repetidos: por cada posición se marca si el par de vecinos izquierdo y derecho del carácter aparece en otra parte de la entrada, dos valores booleanos proyectados sobre el vector de 128 dimensiones con 2 × 128 parámetros. Sobre esa secuencia se aplican cuatro bloques de desplazamiento local que mueven un cuarto de canales a la izquierda y otro cuarto a la derecha, con distancias 1, 1, 2 y 4 respectivamente, usando normalización, unidad lineal con compuerta (GLU) y conexiones residuales. El resumen del origen se obtiene mediante seis conjuntos de pesos aprendidos que ponderan la secuencia, algunos sesgados a la instrucción inicial y otros capaces de leer el enunciado completo.

La decodificación empieza con un resumen de la entrada y, en cada paso, estima una nueva posición de contenido y aplica tres pesos que deciden recolocar (recolocar), avanzar o retroceder en la secuencia de origen. La distribución de posición se actualiza como `a_t(i) = s(i) + (1 − Σⱼ s(j)) × b(i)`, donde `b` es la probabilidad de recolocación y `s` agrega los movimientos desde posiciones adyacentes. La probabilidad del siguiente carácter combina generación desde el vocabulario y copia: `P_t(c) = (1 − g_t) × P_vocab(c) + g_t × Σ a_t(i)` para los `i` cuyo carácter de origen es `c`. Las embeddings de entrada están atadas a la proyección de salida, lo que ahorra 1.486 × 128 = 190.208 parámetros (743 KiB en FP32). El coste de un paso es `O(SD + D² + VD)` y el estado cruzado entre pasos es `O(S + D)`.

En cuanto al entrenamiento, los datos son elaborados por el autor: preguntas y respuestas escritas manualmente más ejemplos sintetizados por programa, almacenados en `training/dataset.jsonl` con particiones `train`, `refine`, `valid` y `test`. No se emplean pesos preentrenados, tokenizadores de otros modelos, vectores precomputados ni probabilidades de un modelo maestro; la inicialización de pesos es aleatoria. El optimizador es AdamW con calentamiento de tasa de aprendizaje, decaída coseno, recorte de gradientes y lotes agrupados por longitud. La pérdida principal es la log-verosimilitud negativa media sobre los caracteres de la respuesta y el símbolo de fin, sin modelar la pregunta como objetivo. Se añade una pérdida auxiliar de clasificación de dirección (peso 0,3) cuando una secuencia de tres caracteres de la respuesta aparece en el origen en una única dirección. Tras la fase inicial se ejecuta una fase de refinamiento con vocabulario fijo, tasa de aprendizaje máxima de 0,0004 y remuestreo de hasta 10.000 ejemplos por época, cubriendo puntuación mixta, nombres desconocidos, fronteras de campos, variantes de formulación y aritmética no soportada.

## Capacidades

- Generación de texto en chino tradicional para respuestas cortas de un solo turno.
- Extracción de campos: recupera valores etiquetados dentro de un enunciado (por ejemplo, `編號=QX-4017`).
- Transformaciones de texto deterministas: conversión a mayúsculas y reversión de caracteres.
- Redacción de avisos y notificaciones formateadas a partir de campos de entrada.
- Nivel básico de traducción chino a inglés para frases cortas.
- Comprensión lectora muy acotada sobre enunciados breves (preguntas de seguimiento sobre hechos contiguos).
- Copia de alta fidelidad de subcadenas del origen mediante la puerta de copia, con seguimiento de atribución visible con `--trace`.
- Decodificación controlada: voraz por defecto y opcionalmente con muestreo (`--temperature`, `--top-k`, `--seed`), con `--max-new-tokens`.
- Inferencia por lotes con compactación de estado en CPU (`ai.batch`) y detección de finalización temprana que reduce el trabajo restante.
- Capacidades ausentes: tool calling o function calling, uso de agentes, razonamiento multi-paso dirigido, visión, audio, contexto largo y memoria entre turnos.

## Casos de uso

- Atención al cliente en Python: el modelo gestiona respuestas breves y de un solo turno, con la ventaja de que cada petición es independiente y reproducible; la ventana de entrada está fijada en 128 puntos de código, por lo que encaja en saludos, confirmaciones y respuestas a preguntas muy concretas.
- Extracción de campos en pipelines de datos: con una instrucción del tipo `擷取編號：姓名=林雨，編號=QX-4017`, el modelo devuelve el valor exacto solicitado; sirve como demostración de cómo una puerta de copia evita errores de transcripción en identificadores cortos.
- Redacción automática de avisos: a partir de un formato `寫通知：時間=..., 地點=..., 活動=...` se obtiene una frase completa en chino tradicional, útil para prototipar generadores de notificaciones con plantillas estructuradas.
- Normalización y transformaciones de texto: convertir una cadena a mayúsculas o revertirla carácter a carácter resultan aplicables en validación de entrada y en tests de regresión, siempre que la longitud no exceda el límite de 128 puntos de código.
- Traducción elemental chino-inglés en entornos sin conectividad: el modelo no consulta servicios externos ni internet, así que puede ejecutarse en estaciones aisladas para traducir frases cortas de campo.
- Enseñanza y experimentación en arquitecturas mínimas: dado que el repositorio incluye el código de entrenamiento desde cero, sirve para estudiar la interacción entre codificación local, atención móvil y copia en un modelo de menos de 1 millón de parámetros.
- Evaluación de infraestructura de CPU de bajo coste: el tiempo de arranque y el consumo de memoria son despreciables comparados con modelos de miles de millones de parámetros, lo que permite integrar el modelo en servicios de manera muy sencilla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card documenta únicamente ejemplos cualitativos de entrada y salida, así como la comparación de atribución de probabilidad entre generación y copia (tabla de `--trace`), pero no incluye métricas cuantitativas de validación o test.

## Requisitos de hardware

- Memoria de vídeo estimada para inferencia: insignificante en GPU, dado que el modelo tiene aproximadamente 730.904 parámetros. En FP32 ocupa del orden de 2,92 MB de pesos (730.904 × 4 bytes), más el estado de atención y los búferes de entrada. Para FP16 sería del orden de 1,46 MB. No se publican cifras oficiales de VRAM.
- GPU recomendadas: el proyecto está diseñado para CPU y no requiere acelerador; el código usa PyTorch y permite `--device cuda` si la instalación incluye soporte CUDA, pero no se especifican tarjetas recomendadas.
- Cabeza en GPU de consumo: sí, en cualquier GPU de consumo, incluidos portátiles modem; el cuello de botella es el lanzamiento de kernels, no la memoria.
- Opciones de despliegue: el autor distribuye un lanzador propio (`python main.py`) con `--device`, `--temperature`, `--top-k`, `--seed`, `--max-new-tokens`, `--check`, `--benchmark`, `--stress` y `--evaluate`; la interfaz de Python `inference.Engine` permite carga y lotes. No se describe soporte de vLLM, llama.cpp, Ollama ni TGI; el formato safetensors está presente, pero no hay conversión a GGUF documentada.
- Latencia y rendimiento: el autor indica que la configuración por defecto es CPU, un solo hilo y decodificación voraz, y que la inferencia por lotes con compactación de estado reduce el trabajo al completarse la mitad de los elementos, sin publicar cifras de latencia o tokens por segundo. El coste por paso es `O(SD + D² + VD)` con S la longitud del origen (con bordes), D = 128 y V = 1.486.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EZLM-SZ (eeeeffffgggg/EZLM-SZ) | 730.904 | Entrada de hasta 128 puntos de código, sin memoria entre turnos | Chino tradicional (y pares chino-inglés) | No disponible | Safetensors en Hugging Face, código de entrenamiento e inferencia propio |
| Modelos de lenguaje caracteres de juguete tipo Karpathy nanoGPT | No disponible | Configurable | Depende de los datos | No disponible | Repositorios de código, no modelos publicados con este formato |
| Modelos preentrenados pequeños de chino (por ejemplo familia Qwen delicadas o situaciones) | No disponible en esta búsqueda | No disponible | No disponible | No disponible | No disponible |

No se dispone de alternativas comparables confirmadas en la información proporcionada; la tabla anterior es referencial. La comparación directa no está disponible.

## Limitaciones y advertencias

- Riesgo de alucinación elevado fuera del dominio: la model card advierte explícitamente de que las preguntas fuera de su ámbito pueden recibir respuestas erróneas, irrelevantes o incompletas.
- Vocabulario cerrado: no puede emitir caracteres fuera de los 1.486 identificadores del vocabulario salvo copiándolos del propio enunciado; emojis multi-punto de código, marcas combinadas y racimos de grafemas pueden dividirse al reversar.
- Contexto limitado: entradas de más de 128 puntos de código Unicode producen error; no hay memoria multi-turno y cada entrada es independiente.
- Idiomas: la model card es de xiangxin-tradition (chino tradicional) y los ejemplos de traducción son chino-inglés; no se acreditan otros idiomas.
- Alucinación en copia: la model card subraya que la tabla de atribución de probabilidad describe la contribución de las ramas de generación y copia al carácter, pero no permite juzgar si el contenido es correcto.
- Licencia no especificada: al no publicarse condiciones de uso, no puede certificarse la idoneidad para explotación comercial ni para reanudar el entrenamiento con nuevos datos.
- Verificaciones sin métricas: no hay resultados cuantitativos de benchmarks; los ejemplos de la model card no equivalen a evaluación de generalización.
- Dependencia de una única formulación: el autor advierte de que los cambios de formulación o los nombres desconocidos exigen datos de refinamiento; sin ellos, los fallos de dominio aumentan.
- Restricciones de despliegue: no se documenta soporte de motores estándar como vLLM, llama.cpp, Ollama o TGI; la integración debe realizarse con el código proporcionado o con el formato safetensors.
- Riesgo de sesgo: los datos son de elaboración propia y no se describe su distribución ni proceso de revisión; el autor no publica auditoría de sesgos.

## Enlaces

- Hugging Face: https://huggingface.co/eeeeffffgggg/EZLM-SZ
- Repositorio de código, datos y pesos: se distribuye junto con el modelo en el mismo repositorio citado por la model card (no se encontró enlace adicional en la información disponible)
- Paper, blog, demo oficiales: no disponible
