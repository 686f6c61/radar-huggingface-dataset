# Manukmiber/Zeiko-Decision-V1-72M-Q8

## Resumen

Zeiko Decision V1 72M Q8 es la versión cuantizada a 8 bits del modelo Zeiko Decision V1 72M, desarrollado por Manukmiber. Se trata de un modelo de clasificación zero-shot entrenado desde cero, diseñado para recibir un texto, una pregunta y una lista de opciones, y devolver una probabilidad por cada opción. Con 72 millones de parámetros y soporte para 64 idiomas, su principal valor diferencial es que puede ejecutarse íntegramente en CPU, lo que lo hace adecuado para entornos con recursos muy limitados.

La cuantización reduce el tamaño del fichero de pesos de 143 MB (fp16) a 71,9 MB mediante una tabla de palabras de 8 bits y capas de 8 bits con una escala por fila. Según la model card, la pérdida máxima en las pruebas del autor (más de 500 preguntas por examen) es de 0,2 puntos, y el modelo coincide con la respuesta principal del original en el 99,7 % de 300 preguntas. El modelo está pensado para tareas de decisión y clasificación ligera, no para generación de texto abierta.

Su relevancia radica en la combinación de tamaño reducido, multilingüismo amplio (64 idiomas) y ejecución en CPU, lo que permite desplegar clasificadores zero-shot en dispositivos sin GPU. No obstante, el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el modelo es muy reciente (creado el 16 de diciembre de 2026), por lo que la validación comunitaria es todavía inexistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de decisión/clasificación entrenado desde cero; no se detalla la arquitectura interna) |
| Parametros totales | 72M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (tabla de palabras de 8 bits, capas de 8 bits con una escala por fila); original en fp16 |
| Idiomas soportados | 64 idiomas: en, id, ms, jv, af, am, ar, az, bn, cy, da, de, el, es, fa, fi, fr, he, hi, hu, hy, is, it, ja, ka, km, kn, ko, lv, ml, mn, my, nb, nl, pl, pt, ro, ru, sl, sq, sv, sw, ta, te, th, tl, tr, ur, vi, zh, ca, sk, hr, lt, lo, uk, cs, bg, kk, mr, gu, pa, ne, si |
| Licencia | CC BY-SA 4.0 (pesos); Apache 2.0 (código `zeiko_decision.py`) |
| Formato de pesos | `.npz` (`zeiko-decision-e8-b8.npz`, 71,9 MB) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo más allá de indicar que está entrenado desde cero ("trained-from-scratch") y que su tarea es la clasificación zero-shot con salida de probabilidades por opción. No se especifican el número de capas, la dimensión del modelo, el mecanismo de atención ni la longitud de contexto. Tampoco se documenta en la model card de esta versión cuantizada el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; la model card remite a la documentación del modelo base para esos detalles.

La innovación técnica destacable de esta versión es el esquema de cuantización: los pesos se almacenan como una tabla de palabras de 8 bits y capas de 8 bits con una escala por fila, lo que reduce el fichero a la mitad (de 143 MB a 71,9 MB). Según el autor, la pérdida máxima en sus exámenes es de 0,2 puntos y la coincidencia con la respuesta principal del original es del 99,7 % en 300 preguntas. Un caveat explícito de la model card: el fichero se descomprime a tamaño completo al cargarse, por lo que el ahorro es de almacenamiento y descarga, no de memoria ni de tiempo de ejecución.

## Capacidades

- Clasificación zero-shot: recibe un texto, una pregunta y una lista de opciones, y devuelve una probabilidad por opción.
- Tarea de decisión: el pipeline declarado es `zero-shot-classification` y el modelo se presenta como "decision-model".
- Multilingüe: soporte declarado para 64 idiomas, incluidos español, inglés, indonesio, malayo, árabe, hindi, chino, japonés, coreano, entre otros.
- Ejecución en CPU: el modelo está etiquetado con `cpu` y la model card muestra un ejemplo de uso con `device="cpu"`.
- No se declaran capacidades de generación de texto, razonamiento multi-paso, tool calling, agentes, visión ni audio.
- No se menciona modo de razonamiento ni etiquetas think.

## Casos de uso

- Enrutamiento de peticiones en atención al cliente: dado un mensaje del usuario y una lista de categorías (facturación, soporte técnico, reclamación, etc.), el modelo devuelve la probabilidad de cada categoría para dirigir el ticket al departamento adecuado. Es adecuado por su tamaño reducido y su ejecución en CPU, que permite desplegarlo en el mismo servidor de aplicación sin GPU.
- Moderación de contenido ligera: clasificar textos cortos en categorías como spam, ofensivo, legítimo o dudoso mediante zero-shot, sin necesidad de entrenar un clasificador específico. La ventana de contexto no está documentada, por lo que conviene limitarse a textos cortos.
- Etiquetado automático de documentos en pipelines de datos: asignar una o varias etiquetas a registros de un dataset (por ejemplo, tipo de consulta o tema) usando una lista de opciones predefinida, aprovechando el soporte multilingüe para corpus en varios idiomas.
- Clasificación de intenciones en asistentes de voz o chatbots: determinar la intención del usuario entre un conjunto cerrado de opciones antes de invocar una acción concreta, con la ventaja de que el modelo cabe en 72 MB y puede ejecutarse en dispositivos embebidos o servidores modestos.
- Filtrado previo en sistemas de búsqueda o recomendación: puntuar si un texto pertenece a una temática concreta (por ejemplo, "música", "deporte", "tecnología") para prefiltrar candidatos antes de un modelo más costoso.
- Análisis de encuestas y feedback multilingüe: clasificar respuestas abiertas en categorías de sentimiento o temática en 64 idiomas con un único modelo, lo que simplifica el mantenimiento frente a tener un clasificador por idioma.
- Prototipado rápido de clasificadores: al ser zero-shot, permite validar una taxonomía de etiquetas sin datos etiquetados ni entrenamiento, útil en fases exploratorias de proyectos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo incluye métricas propias del autor sobre la cuantización:

| Metrica | Valor |
|---|---|
| Tamano del fichero | 71,9 MB (original fp16: 143 MB) |
| Mayor caida en los examenes del autor (500+ preguntas cada uno) | 0,2 puntos |
| S1MB promedio, ejecucion propia | no medido (original: 23,95) |
| Misma respuesta principal que el original (300 preguntas) | 99,7 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en GPU; el modelo está diseñado para CPU. El fichero de pesos ocupa 71,9 MB en disco y se descomprime a tamaño completo en memoria al cargarse (el autor no especifica el pico de memoria, pero el original fp16 es de 143 MB).
- GPU recomendadas: no se especifican; el modelo está etiquetado para CPU y no requiere GPU.
- Cabe en cualquier equipo consumer: sí, por su tamaño de 72M de parámetros y su ejecución en CPU.
- Opciones de despliegue: el autor proporciona el paquete `zeiko_decision` con la clase `Decider`, que carga el fichero `.npz` desde Hugging Face mediante `huggingface_hub`. Dependencias: `torch`, `tokenizers`, `numpy` y `huggingface_hub`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card advierte explícitamente de que la cuantización ahorra almacenamiento y descarga, no memoria ni tiempo de ejecución.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. La comparativa se limita a los datos objetivos disponibles del propio modelo y de su versión original:

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zeiko Decision V1 72M Q8 | 72M | no disponible | `.npz` (8 bits) | CC BY-SA 4.0 (pesos), Apache 2.0 (codigo) | Hugging Face, 0 descargas |
| Zeiko Decision V1 72M (original) | 72M | no disponible | fp16 (143 MB) | CC BY-SA 4.0 | Hugging Face |
| Otros modelos de clasificacion zero-shot | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: al ser un modelo de clasificación que devuelve probabilidades por opción, el riesgo principal es la asignación errónea de probabilidad a opciones no pertinentes, no la generación de texto inventado. No obstante, no se han publicado evaluaciones independientes de calibración.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada, lo que impide conocer el límite de texto de entrada. Aunque se declaran 64 idiomas, no se proporcionan métricas de rendimiento por idioma.
- Restricciones de licencia: los pesos están bajo CC BY-SA 4.0, lo que implica atribución y compartir bajo la misma licencia las obras derivadas; el código `zeiko_decision.py` está bajo Apache 2.0. Para uso comercial conviene revisar las obligaciones de CC BY-SA 4.0.
- Caveat de producción: el fichero se descomprime a tamaño completo al cargarse, por lo que el ahorro de la cuantización es solo de almacenamiento y descarga, no de memoria ni de tiempo. El repositorio no tiene descargas ni likes, y el modelo es muy reciente, por lo que no existe validación comunitaria.
- Dependencia de un paquete propio (`zeiko_decision`) y de un formato de pesos no estándar (`.npz`), lo que puede dificultar la integración con herramientas estándar de despliegue.

## Enlaces

- Repositorio Hugging Face (versión Q8): https://huggingface.co/Manukmiber/Zeiko-Decision-V1-72M-Q8
- Repositorio Hugging Face (modelo base): https://huggingface.co/Manukmiber/Zeiko-Decision-V1-72M
- Documentación de datasets del modelo base: https://huggingface.co/Manukmiber/Zeiko-Decision-V1-72M/blob/main/DATASETS.md
