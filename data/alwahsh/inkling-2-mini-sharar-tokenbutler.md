# Alwahsh/Inkling-2-Mini-sharar-tokenbutler

## Resumen

Inkling-2-Mini-sharar-tokenbutler es un artefacto experimental publicado por el usuario Alwahsh: no es un modelo de lenguaje completo, sino un predictor entrenado de TokenButler para la ruta de decodificación dispersa (sparse decode) del motor Sharar/Hibana aplicada al modelo base thinkingmachines/Inkling-2-Mini. El fichero contiene únicamente 24 tensores BF16 (31,7 MB) que implementan un mecanismo de selección de posiciones clave para las visitas de atención completa del modelo base, permitiendo reducir el coste de atención en prompts largos sobre una única GPU NVIDIA GB10 (DGX Spark).

El problema que aborda es el coste cuadrático de la atención completa en contextos largos: en lugar de que cada visita de atención completa lea todas las posiciones, el predictor selecciona las primeras 128 posiciones, las 1.024 más recientes y, entre las intermedias, las que puntúa más alto hasta un presupuesto configurable por cabeza KV. El repositorio tiene 0 descargas y 0 likes, el tamaño es de 0,0 GB según Hugging Face (el fichero pesa 31,7 MB) y la licencia es Apache 2.0, heredada del modelo base.

Es relevante ahora como ejemplo temprano de predictores de atención aprendidos para inferencia eficiente en hardware consumer de gama alta (GB10), aunque su estado es explícitamente experimental: la ruta dispersa es opt-in, la carga de ficheros entrenados está en un pull request en borrador del motor y la compuerta con pérdida del motor no se ha ejecutado sobre él. La precisión solo se mantiene cuando la selección se predice en cada paso y el presupuesto crece con el prompt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Predictor MLP por productor (LayerNorm sin pesos -> Linear -> SiLU -> Linear) sobre atención de transformer del modelo base |
| Parametros totales | 31.721.448 bytes en BF16 (24 tensores); recuento de parámetros no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en el artefacto; evaluado sobre RULER v2 a 32K y 128K tokens en el modelo base |
| Tipos de cuantizacion | BF16 (único formato del fichero) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`tokenbutler-s4w16.safetensors`) |

## Arquitectura y entrenamiento

El fichero contiene 24 tensores BF16 organizados en dos grupos. Por un lado, ocho MLPs de query (`mlp.<producer>.up` [512, 2304] y `mlp.<producer>.down` [1536, 512]) para los productores 4, 8, 16, 20, 28, 32, 40 y 44, que predicen queries de 16 valores para las visitas de atención completa siguientes; se leen como LayerNorm sin pesos, Linear, SiLU y Linear, sin sesgos. Por otro, ocho proyecciones de claves (`key.<visit>` [8, 128, 16]) para las visitas 5, 11, 17, 23, 29, 35, 41 y 47, que proyectan las claves de cada cabeza KV a 16 valores. Una posición puntúa como el mejor de las tres queries predichas de su cabeza KV contra su clave proyectada.

El entrenamiento usó 904 prompts construidos como los de la evaluación (RULER v2 de 8K a 131K tokens, needles, many-shot) a partir de splits de entrenamiento y otras semillas, disjuntos de los ítems evaluados. Una implementación de referencia (transformers 5.25.1 con atención por chunks de query, BF16) ejecutó cada prompt y la respuesta greedy del propio modelo, registrando queries, claves y estados ocultos de las ocho visitas de atención completa. El objetivo era la atención que cada posición intermedia recibe durante los siguientes 16 pasos de decodificación, sumada sobre las tres cabezas de query de su cabeza KV. La pérdida combina una entropía cruzada listwise de la puntuación del motor contra ese objetivo y una regresión decreciente de las queries predichas sobre las verdaderas leídas en la base de claves. Las proyecciones de claves parten de las direcciones principales de las claves. El run fue de 7 épocas, 6.328 pasos y 3.342 s en una B300. El forward del motor sobre este fichero iguala al módulo del entrenador (coseno 1,00000 en las ocho visitas).

## Capacidades

- Predicción de selección de posiciones clave para las ocho visitas de atención completa de Inkling-2-Mini, con presupuesto configurable por cabeza KV.
- Puntuación de posiciones intermedias mediante queries de 16 valores contra claves proyectadas de 16 valores, agregando el mejor de tres queries por cabeza KV.
- Compatible con la ruta de decodificación dispersa opt-in del motor Sharar/Hibana, activable mediante variables de entorno (`HIBANA_INKLING_TOKENBUTLER_WEIGHTS`, `HIBANA_INKLING_TOKENBUTLER_BUDGET`, `HIBANA_INKLING_TOKENBUTLER_INTERVAL`).
- No genera texto, razonamiento, código ni matemáticas por sí mismo: es un componente auxiliar del motor de inferencia.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso de forma nativa.
- Sin capacidades multilingües, de visión o de audio.
- No implementa modo thinking.

## Casos de uso

- Aceleración de decodificación en contextos largos: sobre prompts de 131.072 tokens con presupuesto 4.096 y predicción cada paso, el decode alcanza 1,34x respecto a dense en una DGX Spark, útil para servir consultas de documentos extensos en hardware de un solo nodo.
- Evaluación de mecanismos de atención dispersa aprendida: investigadores pueden reproducir las mediciones RULER v2 a 32K y 128K y comparar estrategias de selección (predicción aprendida frente a ruido sembrado o ranking por atención real).
- Prototipado de inferencia eficiente en GB10: sirve como banco de pruebas para medir el equilibrio entre presupuesto de atención, intervalo de predicción y pérdida de precisión antes de desplegar variantes en producción.
- Análisis de fidelidad de decodificación: la métrica de KL respecto a dense (0,0025 a 4.096 de presupuesto prediciendo cada paso, 0,0510 cada 16 pasos) permite estudiar cuánto se desvía la salida dispersa de la densa con 98,95% y 97,51% de coincidencia en el token top.
- Investigación sobre recuperación de agujas en needles: los prompts de entrenamiento y evaluación con needles y many-shot permiten analizar qué posiciones intermedias retiene el predictor en tareas de retrieval.
- Estudio de límites de presupuesto: con 128K tokens, un presupuesto de 4.096 pierde precisión mientras que 16.384 la recupera parcialmente; útil para calibrar políticas de presupuesto adaptativo en sistemas de contexto largo.

## Benchmarks y rendimiento

Mediciones en una Spark, perfil `fast`, una petición, sin especulación, greedy, emparejadas ítem a ítem con decode dense. La velocidad es tiempo por token de decode frente a un run dense emparejado.

RULER v2 32K, 120 ítems, presupuesto 4.096 (dense: 87,2):

| Pasos entre predicciones | Puntuacion | Diferencia vs dense | Velocidad decode a 32.768 / 131.072 tokens de prompt |
|---:|---|---|---|
| 1 | 82,7 y 86,6 (dos runs) | -4,5 (-10,7 a +1,6) y -0,5 (-6,0 a +4,9) | 1,06x / 1,34x |
| 4 | 75,3 | -11,9 (-19,3 a -4,8) | 1,09x / 1,43x |
| 16 (por defecto del motor) | 66,1 | -21,1 (-29,1 a -13,0) | 1,11x / 1,47x |

RULER v2 128K, 60 ítems de 103.601 a 137.205 tokens de prompt, predicción cada paso (dense: 75,4):

| Presupuesto | Puntuacion | Diferencia vs dense | Velocidad decode a 131.072 tokens |
|---:|---|---|---|
| 4.096 | 68,3 | -7,1 (-13,3 a -2,1) | 1,34x |
| 16.384 | 81,4 | +6,0 (-2,5 a +15,2) | 1,28x |

Fidelidad con los primeros 256 tokens de la respuesta dense inyectados (KL respecto a dense en nats): a 32K y presupuesto 4.096, 0,0025 prediciendo cada paso y 0,0510 cada 16 pasos, con el mismo token top en el 98,95% y 97,51% de 11.306 pasos (48 ítems). A 128K prediciendo cada paso: 0,0164 / 0,0046 / 0,0030 con presupuestos de 4.096 / 8.192 / 16.384 (24 ítems). Atención retenida en offline: reproduciendo el esquema del motor sobre 137 prompts reservados con presupuesto 4.096 e intervalo por defecto, la selección conserva el 73,4% de la atención dense en posiciones intermedias (ruido sembrado 19,5%, ranking por la propia atención 82,8%); prediciendo cada paso conserva el 79,1%.

## Requisitos de hardware

- GPU: una NVIDIA GB10 (DGX Spark) para las mediciones publicadas; el entrenamiento se ejecutó en una B300.
- VRAM: el fichero ocupa 31,7 MB en BF16; la memoria real la determina el modelo base Inkling-2-Mini, cuyo tamaño no está disponible en la información proporcionada.
- No se especifica si cabe en GPU consumer distintas de GB10; no disponible.
- Despliegue: motor Sharar/Hibana con la ruta sparse opt-in, configurando las variables de entorno indicadas. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: medidos como cociente frente a dense (1,06x a 1,47x según intervalo y longitud de prompt); valores absolutos de latencia y tokens por segundo no disponibles.
- Sin aceleración por debajo de unos 8K tokens de prompt.

## Comparativa con modelos similares

| Artefacto | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Inkling-2-Mini-sharar-tokenbutler | Predictor de atención dispersa | 31,7 MB BF16 | no disponible | RULER v2 32K: 82,7-86,6 con presupuesto 4.096; 1,06x-1,47x vs dense | Apache 2.0 | Hugging Face (0 descargas) |
| Ruido sembrado del motor (sin fichero) | Selección aleatoria | no aplica | no disponible | 8,4 en los primeros 24 ítems (dense 83,0) | no disponible | Integrado en el motor |
| Ranking por la propia atención dense | Selección oracle offline | no aplica | no disponible | Retiene 82,8% de atención vs 73,4% del predictor | no disponible | Solo referencia offline |

No se dispone de otros predictores TokenButler comparables en la información proporcionada.

## Limitaciones y advertencias

- Estado experimental: la ruta sparse es opt-in y está desactivada por defecto; la carga de ficheros entrenados está en un pull request en borrador (#410) del motor y la compuerta con pérdida del motor no se ha ejecutado sobre este fichero.
- Solo se ha puntuado de extremo a extremo RULER v2 a 32K y 128K; los prompts de entrenamiento son del mismo tipo que los de evaluación y no se ha puntuado ninguna otra clase de tarea.
- Un presupuesto de 4.096 pierde precisión a 128K; solo alrededor del 13% del prompt mantuvo precisión en ambas longitudes.
- Por debajo de unos 8K tokens de prompt no hay aceleración.
- La puntuación dispersa es una sola extracción: el top-k del ranking se ejecuta en modo no determinista y los dos runs a intervalo 1 difieren entre sí (82,7 y 86,6).
- La selección solo se aplica a decode de una petición sobre prompts mayores que el presupuesto; prefill, visitas de ventana deslizante, verificación especulativa y decode por lotes usan su atención existente.
- El motor rechaza ficheros que contengan tensores distintos de los 24 especificados.
- El +6,0 a 16.384 en 128K está contaminado: los runs dense llegaron al tope de 4.096 tokens de respuesta en 11 de los 60 ítems y seis de los siete ítems que puntúan más alto están entre ellos, por lo que la mayor parte de la mejora no refleja mejor lectura.
- Riesgo de alucinación y sesgos: no evaluados en la información proporcionada; dependen del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el carácter experimental y la falta de validación fuera de RULER v2 desaconsejan producción sin evaluación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Alwahsh/Inkling-2-Mini-sharar-tokenbutler
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio TokenButler: https://github.com/abdelfattah-lab/TokenButler
- Motor Sharar/Hibana: https://github.com/abdelfattah-lab/sharar
- Pull request de carga de ficheros entrenados: https://github.com/abdelfattah-lab/sharar/pull/410
- Licencia: https://huggingface.co/Alwahsh/Inkling-2-Mini-sharar-tokenbutler/blob/main/LICENSE
