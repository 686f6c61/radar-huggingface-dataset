# Alwahsh/Inkling-2-Mini-sharar-tokenbutler

## Resumen
Inkling-2-Mini-sharar-tokenbutler es un checkpoint de predictores TokenButler entrenado por el usuario Alwahsh para el motor de inferencia Hibana, desarrollado en el laboratorio de Abdelfattah. No es un modelo de lenguaje completo, sino un conjunto de 24 tensores en BF16 (31.721.448 bytes) que guía la decodificación dispersa (sparse decode) del modelo base `thinkingmachines/Inkling-2-Mini` sobre una única GPU NVIDIA GB10 (DGX Spark).

El predictor resuelve el coste de atención en contextos largos: en cada una de las ocho visitas de atención completa del modelo base, selecciona qué posiciones intermedias leer (las primeras 128, las 1.024 más recientes y, entre ellas, las mejor rankeadas por cabeza KV) en lugar de atender a toda la secuencia. Es relevante porque permite decodificar con presupuestos de claves reducidos (por ejemplo, 4.096 de un contexto de 131.072 tokens) manteniendo buena fidelidad respecto a la decodificación densa.

El estado declarado por el autor es experimental. Las mediciones publicadas corresponden a la primera ruta del motor que leyó el fichero (decodificación simple de una petición, presupuesto fijo de claves y ranking mantenido durante un intervalo de pasos), y la precisión solo se sostiene cuando el ranking se recalcula en cada paso y el número de claves leídas crece con el contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Predictor de selección de claves (MLP de consulta por visita productora + proyección de claves por visita de atención completa) para un transformer con atención dispersa |
| Parametros totales | No disponible (fichero de 31.721.448 bytes, 24 tensores BF16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible para el predictor; el modelo base se evalúa en RULER v2 de 8K a 131K tokens, y la selección se activa desde 65.536 tokens por defecto (`HIBANA_INKLING_TOKENBUTLER_FROM`) |
| Tipos de cuantizacion | No disponible (pesos en BF16) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`tokenbutler-s4w16.safetensors`) |

## Arquitectura y entrenamiento
El predictor consta de dos bloques de tensores. Por un lado, `mlp.<producer>.up` de forma [512, 2304] y `mlp.<producer>.down` de forma [1536, 512] para las visitas productoras 4, 8, 16, 20, 28, 32, 40 y 44: un MLP de consulta por productor, leído como LayerNorm sin pesos, Linear, SiLU y Linear sin sesgos, que predice consultas de 16 valores para las visitas de atención completa posteriores. Por otro, `key.<visit>` de forma [8, 128, 16] para las visitas de atención completa 5, 11, 17, 23, 29, 35, 41 y 47: la proyección de 16 valores de las claves de cada cabeza KV. Una posición puntúa como el mejor de las tres consultas predichas de su cabeza KV frente a su clave proyectada.

El entrenamiento se realizó sobre `thinkingmachines/Inkling-2-Mini` en la revisión `c9d028302cd0f035fdf8e7e91f089a4ce94d2195` (los ficheros se obtuvieron inicialmente bajo la revisión `6e7c8248f75265bdd4fbab5273304243b5d8c2cb`, que el Hub ya no sirve). Se usaron 904 prompts construidos como los de evaluación (RULER v2 de 8K a 131K tokens, needles, many-shot), disjuntos de los ítems evaluados. Una implementación de referencia (transformers 5.25.1 con atención por trozos de consulta, BF16) ejecutó cada prompt y la respuesta greedy del propio modelo, registrando consultas, claves y estados ocultos de las ocho visitas de atención completa. El objetivo de entrenamiento fue la atención que cada posición intermedia recibe en los siguientes 16 pasos de decodificación, sumada sobre las tres cabezas de consulta de su cabeza KV. La pérdida combina una entropía cruzada listwise de la puntuación del motor contra ese objetivo y una regresión decreciente de las consultas predichas sobre las consultas reales leídas en la base de claves. Las proyecciones de claves parten de las direcciones principales de las claves. El entrenamiento duró 7 épocas, 6.328 pasos y 3.342 segundos en una B300; el forward del motor con este fichero coincide con el módulo del entrenador (coseno 1,00000 en las ocho visitas).

## Capacidades
- Selección dispersa de claves en decodificación y en verificación especulativa, con ranking recalculado en cada forward.
- Reducción del número de claves leídas por cabeza KV a una fracción configurable del contexto (`HIBANA_INKLING_TOKENBUTLER_SHARE`, por defecto 0,25).
- Aplicación solo a decodificación: el prefill y las visitas de ventana deslizante mantienen su atención existente.
- Umbral de activación configurable por longitud de contexto (`HIBANA_INKLING_TOKENBUTLER_FROM`, por defecto 65.536 tokens; 0 desactiva la selección).
- No es un modelo generativo: no produce texto, no tiene capacidades de código, matemáticas, visión, tool calling ni agentes por sí mismo; hereda las del modelo base cuando se usa dentro de Hibana.
- El motor rechaza cualquier fichero que contenga tensores distintos de los 24 descritos.

## Casos de uso
- Decodificación de Inkling-2-Mini en contextos de 32K a 131K tokens sobre una DGX Spark (GB10): el predictor permite leer un presupuesto fijo de claves (por ejemplo, 4.096) en lugar de todo el contexto, con una ganancia medida de 1,06x a 1,47x en tiempo por token de decodificación frente a decodificación densa emparejada.
- Servicio de una sola petición en un nodo GB10 con el perfil `fast` del motor Hibana: el autor midió precisión y velocidad en ese escenario exacto, lo que lo hace adecuado para prototipos locales de contexto largo.
- Evaluación de mecanismos de atención dispersa: el fichero permite reproducir los experimentos de RULER v2 a 32K y 128K con presupuestos de 4.096 y 16.384 claves y comparar contra decodificación densa.
- Investigación sobre predictores de atención: los tensores y el procedimiento de entrenamiento documentado (objetivo listwise, regresión de consultas, inicialización desde direcciones principales) sirven de base para entrenar predictores análogos en otros modelos.
- Integración en pipelines de decodificación especulativa: la selección se aplica también a la verificación especulativa, aunque el autor advierte de que un motor que decodifica en rondas de borrador y verificación gana menos velocidad.
- Ajuste del compromiso precisión-velocidad: los parámetros `FROM` y `SHARE` permiten activar la selección solo a partir de una longitud de contexto y regular la fracción de claves leídas según el requisito de calidad.

## Benchmarks y rendimiento
RULER v2 a 32K, 120 ítems, presupuesto de 4.096 claves (puntuación densa: 87,2):

| Pasos entre predicciones | Puntuacion | Diferencia frente a denso | Velocidad de decodificacion a 32.768 / 131.072 tokens de prompt |
|---:|---|---|---|
| 1 | 82,7 y 86,6 (dos ejecuciones) | -4,5 (-10,7 a +1,6) y -0,5 (-6,0 a +4,9) | 1,06x / 1,34x |
| 4 | 75,3 | -11,9 (-19,3 a -4,8) | 1,09x / 1,43x |
| 16 (valor por defecto del motor) | 66,1 | -21,1 (-29,1 a -13,0) | 1,11x / 1,47x |

Sin fichero, el motor ordena con ruido sembrado y obtiene 8,4 en los primeros 24 de estos ítems (denso: 83,0).

RULER v2 a 128K, 60 ítems de 103.601 a 137.205 tokens de prompt, predicción en cada paso (denso: 75,4):

| Presupuesto | Puntuacion | Diferencia frente a denso | Velocidad de decodificacion a 131.072 tokens de prompt |
|---:|---|---|---|
| 4.096 | 68,3 | -7,1 (-13,3 a -2,1) | 1,34x |
| 16.384 | 81,4 | +6,0 (-2,5 a +15,2) | 1,28x |

Las ejecuciones densas alcanzan el límite de 4.096 tokens de respuesta en 11 de los 60 ítems, y seis de los siete ítems que puntúan más alto con 16.384 están entre ellos, por lo que la mayor parte del +6,0 no se debe a una mejor lectura.

Fidelidad con los primeros 256 tokens de la respuesta densa introducidos (implementación de referencia, KL respecto a denso en nats): a 32K y presupuesto de 4.096, 0,0025 prediciendo en cada paso y 0,0510 cada 16 pasos, con el mismo token superior en el 98,95% y el 97,51% de 11.306 pasos (48 ítems). A 128K prediciendo en cada paso: 0,0164 / 0,0046 / 0,0030 con presupuestos de 4.096 / 8.192 / 16.384 (24 ítems).

Atención retenida en evaluación offline: al reproducir la planificación del motor sobre 137 prompts retenidos con presupuesto de 4.096 e intervalo por defecto, la selección conserva el 73,4% de la atención del modelo denso (el dato queda truncado en la información disponible).

## Requisitos de hardware
- Inferencia del predictor: fichero de 31,7 MB en BF16; el coste dominante es el del modelo base Inkling-2-Mini, no el del predictor.
- GPU objetivo: una NVIDIA GB10 (DGX Spark), escenario en el que se tomaron las mediciones con el perfil `fast` del motor Hibana.
- Entrenamiento: una NVIDIA B300, 7 épocas, 6.328 pasos, 3.342 segundos.
- No disponible: VRAM total estimada del modelo base, GPU de consumo compatibles, latencia absoluta por token y throughput en tokens por segundo.
- Despliegue: exclusivamente a través de un build del motor Hibana con soporte de TokenButler para Inkling, que descarga el fichero en la revisión fijada o lo toma de `HIBANA_INKLING_TOKENBUTLER_WEIGHTS`. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Velocidad relativa medida: de 1,06x a 1,47x en tiempo por token de decodificación frente a decodificación densa emparejada, según longitud de contexto y pasos entre predicciones.

## Comparativa con modelos similares
No se dispone de información sobre otros predictores TokenButler ni sobre alternativas comparables en la información proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-sharar-tokenbutler | No disponible (31,7 MB, 24 tensores BF16) | No disponible (evaluado hasta 131K en el base) | RULER v2 32K: 82,7-86,6 con presupuesto 4.096; 128K: 68,3 | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Estado experimental declarado por el autor; las mediciones corresponden a la primera ruta del motor que leyó el fichero y no garantizan el comportamiento en rutas posteriores.
- La precisión solo se sostiene si el ranking se recalcula en cada paso y el número de claves leídas crece con el contexto; con el intervalo por defecto de 16 pasos la caída es de -21,1 puntos a 32K.
- A 32K con presupuesto de 4.096, la diferencia frente a denso es de -4,5 y -0,5 puntos en dos ejecuciones, con intervalos de confianza que cruzan el cero en una de ellas.
- La ganancia aparente a 128K con presupuesto de 16.384 (+6,0) está contaminada por ítems en los que la ejecución densa agota el límite de respuesta.
- En motores que decodifican en rondas de borrador y verificación, la fracción de tiempo dedicada a atención es menor y la ganancia de velocidad disminuye.
- El fichero es específico del modelo base `thinkingmachines/Inkling-2-Mini` y de la revisión fijada por Hibana; el motor rechaza ficheros con tensores distintos.
- La selección no se aplica a prefill ni a las visitas de ventana deslizante.
- Licencia Apache 2.0, igual que el modelo base; no se documentan restricciones adicionales para uso comercial.
- No se dispone de información sobre sesgos, riesgo de alucinación ni cobertura idiomática del predictor, al no ser un modelo generativo.

## Enlaces
- Hugging Face: https://huggingface.co/Alwahsh/Inkling-2-Mini-sharar-tokenbutler
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio TokenButler: https://github.com/abdelfattah-lab/TokenButler
- Repositorio Sharar (motor Hibana): https://github.com/abdelfattah-lab/sharar
- Licencia: https://huggingface.co/Alwahsh/Inkling-2-Mini-sharar-tokenbutler/blob/main/LICENSE
