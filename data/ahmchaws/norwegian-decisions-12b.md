# ahmchaws/norwegian-decisions-12b

## Resumen

Norwegian Decisions 12B es un modelo especializado en clasificación zero-shot y enrutamiento de decisiones sobre texto e imágenes en noruego (bokmål y nynorsk) e inglés. Lo desarrolla el autor independiente ahmchaws y se construye sobre Borealis 12B, el modelo noruego de la Biblioteca Nacional de Noruega (NbAiLab). El modelo no genera texto libre: recibe un texto o una imagen junto con una pregunta y un conjunto de opciones (entre 2 y 26), y devuelve la opción elegida, una puntuación de confianza calibrada entre 0 y 1 y una ruta de decisión (`auto` si supera el umbral de confianza, `review` si debe revisarlo una persona).

La relevancia práctica está en su diseño para producción: calibración de confianza sobre 2.576 preguntas de práctica, doble consulta en dos órdenes para eliminar el sesgo de posición de las opciones, y una política de abstención explícita con umbral configurable (por defecto 0,91). Con 11.766.034.176 parámetros y unos 8 GB de pesos cuantizados, está pensado para ejecutarse en local sobre una GPU de 12 GB o más mediante llama.cpp, sin enviar datos a ningún servicio externo.

El modelo se distribuye con la librería propia `norwegian_decisions` (versión 2.1.0) y admite también conexión a un servidor llama.cpp o vLLM propio. Su caso de uso principal es la clasificación y el triaje de documentos, correos o capturas en contextos noruegos, con una latencia declarada de unos 0,14 segundos por pregunta en una RTX 5070 Ti.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Borealis 12B (base Gemma 3); el modelo publicado es una adaptación de clasificación con lectura de logprobs sobre letras de opción |
| Parametros totales | 11.766.034.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 20.000 caracteres por texto (unas 3.000 palabras); los textos más largos se truncan y se envían a revisión humana |
| Tipos de cuantizacion | pesos cuantizados a ~8 GB (GGUF, ejecutable con llama.cpp); no se detallan otros niveles de cuantización |
| Idiomas soportados | nb (bokmål), nn (nynorsk), no, en |
| Licencia | Gemma Terms of Use (uso privado y comercial permitido, con Gemma Prohibited Use Policy); el código y los ajustes propios son Apache 2.0 |
| Formato de pesos | GGUF (ejecución vía llama.cpp); repositorio de 9,3 GB |
| Preguntas soportadas | elección entre 2 y 26 opciones, sí/no, puntuación ordinal |
| Salida | respuesta, confianza calibrada (0-1), ruta `auto`/`review`, conjunto de predicción |
| Umbral de revisión | 0,91 por defecto, configurable |
| Latencia declarada | ~0,14 s por pregunta en RTX 5070 Ti |
| Requisito de GPU | 12 GB o más |

## Arquitectura y entrenamiento

El modelo parte de Borealis 12B, un modelo noruego de la Biblioteca Nacional de Noruega con arquitectura de la familia Gemma 3 (transformer multimodal con capacidad de lectura de imágenes). Norwegian Decisions no reentrena el modelo base: lo comprime a unos 8 GB y lo envuelve en un procedimiento de clasificación. Las opciones de respuesta se etiquetan con letras y el sistema lee la probabilidad asignada a cada letra como respuesta, en lugar de generar texto libre. La consulta se realiza dos veces con el orden de las opciones invertido, de modo que el resultado no dependa de la posición de cada opción.

La innovación principal es la calibración de la confianza: los valores brutos se ajustan sobre 2.576 preguntas de práctica para que una confianza declarada del 90 % corresponda aproximadamente a un 90 % de acierto real. A partir de esa confianza calibrada se aplica la política de abstención: por encima del umbral (0,91 por defecto) la respuesta se marca como `auto`; por debajo, como `review` y se deriva a una persona. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset de ajuste ni si hubo RLHF o DPO; el autor advierte además que los datos de entrenamiento de Borealis no son completamente públicos y que las métricas se midieron sobre el modelo Borealis completo, no sobre la versión comprimida de 8 GB.

## Capacidades

- Clasificación zero-shot con opciones definidas por el usuario: entre 2 y 26 alternativas por pregunta.
- Preguntas booleanas (sí/no) y preguntas de puntuación ordinal (por ejemplo, "poco", "algo", "mucho").
- Lectura de imágenes además de texto (multimodal), útil para capturas de pantalla, formularios o documentos escaneados.
- Salida de confianza calibrada entre 0 y 1, con umbral de decisión configurable.
- Política de abstención integrada: ruta `auto` o `review` según la confianza.
- Conjunto de predicción (`prediction_set`) para los casos en que varias opciones son plausibles.
- Soporte multilingüe limitado a bokmål, nynorsk, noruego genérico e inglés.
- Ejecución local sin envío de datos a servicios externos.
- Compatible con servidores propios llama.cpp y vLLM mediante el parámetro `server`.
- No es un modelo generativo de texto libre ni un motor de razonamiento multi-paso; su función es la decisión clasificatoria.

## Casos de uso

- Triaje de correos y mensajes de clientes en noruego: clasificar cada mensaje en categorías como fraude, tarjetas o préstamos, con derivación automática a la cola correcta cuando la confianza supera el umbral y revisión humana en caso contrario. El ejemplo de la model card muestra exactamente este flujo.
- Enrutamiento de tickets en atención al cliente: asignar cada caso a un equipo mediante preguntas de elección con hasta 26 opciones, aprovechando la doble consulta para que el orden de las categorías no sesgue el resultado.
- Clasificación de documentos administrativos: determinar el tipo de documento, su urgencia o su departamento responsable a partir de textos de hasta 20.000 caracteres, con abstención automática en los casos dudosos.
- Análisis de capturas de pantalla y formularios: usar la entrada de imagen para clasificar pantallazos de banca, facturas o formularios escaneados en noruego.
- Moderación y control de calidad con abstención: aplicar preguntas booleanas ("¿contiene datos personales?", "¿es urgente?") y dejar en revisión humana los casos con confianza baja, reduciendo el riesgo de decisiones automáticas erróneas.
- Encuestas y codificación de respuestas abiertas: convertir respuestas de texto libre en categorías o escalas ordinales con una medida de confianza asociada, útil en investigación con corpus noruegos.
- Despliegue en entornos con requisitos de privacidad: ejecución local en una GPU de 12 GB sin salida de datos, adecuada para sector público o sanitario que no puede enviar textos a la nube.

## Benchmarks y rendimiento

| Prueba | norwegian-decisions-12b | laya-multilingual (0,3B) |
|---|---|---|
| Acierto en pruebas noruegas (conjunto de 17 pruebas públicas) | 70 % | 34 % |
| Porcentaje de respuestas automáticas con umbral por defecto | 26 % | no disponible |
| Tasa de error entre las respuestas automáticas | 4,2 % | no disponible |

Los resultados proceden de la model card y se midieron, según el autor, sobre el modelo Borealis completo; la versión comprimida de 8 GB puede puntuar de forma ligeramente distinta. No se publican resultados de MMLU, HumanEval, GSM8K ni de benchmarks generativos, ya que el modelo no está orientado a esas tareas.

## Requisitos de hardware

- VRAM estimada: 12 GB o más para la inferencia con los pesos cuantizados de ~8 GB y el contexto de trabajo.
- GPU recomendadas: RTX 5070 Ti (medición declarada de ~0,14 s por pregunta), RTX 4090, A100 y H100 para mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más (por ejemplo, RTX 4070 Ti, RTX 4080, RTX 5070 Ti, RTX 4090).
- Opciones de despliegue: llama.cpp (descargado y gestionado automáticamente por la librería `norwegian_decisions`), servidor llama.cpp propio o servidor vLLM propio mediante el parámetro `server`.
- Latencia: ~0,14 s por pregunta en RTX 5070 Ti según el autor; el throughput no se detalla en la información disponible.
- Primera ejecución: descarga de unos 8 GB del modelo más llama.cpp.

## Comparativa con modelos similares

| Modelo | Tamaño | Entradas | Ejecución local | Uso comercial | Notas |
|---|---|---|---|---|---|
| norwegian-decisions-12b | 12B | Texto e imágenes | Sí, con GPU de 12 GB | Sí (licencia Gemma) | Calibración y abstención integradas; ~0,14 s/pregunta |
| laya-multilingual | 0,3B | Texto | Sí, también sin GPU | Sí | 34 % de acierto en las pruebas noruegas frente al 70 % de este modelo |
| Zuse 9B / 27B | 9B y 27B | Texto | No, servicio online de pago | Sí, de pago | No probado por el autor |
| Aplomb 1 | 5,3B | Texto, imágenes, vídeo y audio | Sí | Solo con ingresos inferiores a 1 M USD | No probado por el autor |
| nirnay-multilingual | Pequeño | Texto | Sí, también sin GPU | Sí | No probado por el autor |

## Limitaciones y advertencias

- El análisis de sentimiento es su punto débil: se equivoca aproximadamente 1 de cada 5 veces en positivo/negativo, incluso con confianza alta.
- No es una fuente de hechos ni un detector autónomo de amenazas o fraude; no debe usarse como única barrera en esos casos.
- Es más lento que los modelos pequeños: unos 0,14 s por pregunta en RTX 5070 Ti.
- Las métricas se midieron sobre el Borealis completo, no sobre la versión comprimida de 8 GB, que puede puntuar de forma distinta.
- Los datos de entrenamiento de Borealis no son completamente públicos, por lo que puede haber visto parte de las pruebas de evaluación.
- Los textos de más de 20.000 caracteres se truncan y se envían a revisión humana.
- El soporte de idiomas se limita a bokmål, nynorsk, noruego genérico e inglés; no se garantiza su comportamiento en otras lenguas.
- Licencia Gemma: el uso comercial está permitido, pero sujeto a la Gemma Prohibited Use Policy; el código propio es Apache 2.0.
- Proyecto independiente, no respaldado por la Biblioteca Nacional de Noruega ni por Google.
- Recomendación explícita del autor: probar el modelo con textos propios antes de dejarlo decidir de forma autónoma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahmchaws/norwegian-decisions-12b
- Modelo base Borealis 12B: https://huggingface.co/NbAiLab/borealis-open-12b
- Resultados de evaluación: https://huggingface.co/ahmchaws/norwegian-decisions-12b/blob/main/evaluation/RESULTS.md
- Rueda de instalación: https://huggingface.co/ahmchaws/norwegian-decisions-12b/resolve/main/norwegian_decisions-2.1.0-py3-none-any.whl
- Licencia Gemma: https://huggingface.co/ahmchaws/norwegian-decisions-12b/blob/main/LICENSE-GEMMA.md
- Política de uso prohibido de Gemma: https://gemma.ai/resources/prohibited-use/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Modelo comparable laya-multilingual: https://huggingface.co/convaiinnovations/laya-multilingual
- Modelo comparable Zuse 9B: https://huggingface.co/bineric/Zuse-9B
- Modelo comparable Aplomb 1: https://huggingface.co/empiriolabsai/aplomb-1
- Modelo comparable nirnay-multilingual: https://huggingface.co/nandukmelath/nirnay-multilingual
