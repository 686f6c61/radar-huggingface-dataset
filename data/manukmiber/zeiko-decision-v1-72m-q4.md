# Manukmiber/Zeiko-Decision-V1-72M-Q4

## Resumen

Zeiko Decision V1 72M Q4 es la version cuantizada a 4 bits del modelo Zeiko Decision V1 72M, un modelo de clasificacion zero-shot entrenado desde cero por el autor Manukmiber. Su funcion es recibir un texto, una pregunta y una lista de opciones, y devolver una probabilidad por cada opcion, lo que lo convierte en una herramienta de decision y clasificacion ligera en lugar de un generador de texto libre.

El modelo original tiene 72 millones de parametros y soporta 64 idiomas, con un enfoque claro en eficiencia: la version Q4 ocupa 40,5 MB frente a los 143 MB del original en fp16, y esta disenada para ejecutarse en CPU. La cuantizacion usa una tabla de palabras de 4 bits y capas de 4 bits con una escala por cada 32 pesos, y segun el autor la mayor caida en sus examenes (mas de 500 preguntas cada uno) es de 1,2 puntos, manteniendo la misma respuesta top en el 92,0% de 300 preguntas.

Es relevante porque demuestra que un modelo de decision multilingue de 64 idiomas puede desplegarse en entornos sin GPU y con un peso de descarga minimo, aunque el archivo se descomprime a tamano completo al cargarse, por lo que ahorra almacenamiento y descarga, no memoria ni tiempo de ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de decision/clasificacion zero-shot entrenado desde cero) |
| Parametros totales | 72M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (tabla de palabras de 4 bits, capas de 4 bits con una escala por cada 32 pesos); original en fp16 |
| Idiomas soportados | 64: en, id, ms, jv, af, am, ar, az, bn, cy, da, de, el, es, fa, fi, fr, he, hi, hu, hy, is, it, ja, ka, km, kn, ko, lv, ml, mn, my, nb, nl, pl, pt, ro, ru, sl, sq, sv, sw, ta, te, th, tl, tr, ur, vi, zh, ca, sk, hr, lt, lo, uk, cs, bg, kk, mr, gu, pa, ne, si |
| Licencia | CC BY-SA 4.0 (pesos); codigo `zeiko_decision.py` bajo Apache 2.0 |
| Formato de pesos | `.npz` (`zeiko-decision-e4-b4.npz`, 40,5 MB); el original en fp16 ocupa 143 MB |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo (tipo de transformer, atencion, capas) ni el numero de tokens de entrenamiento, la composicion del dataset o si se aplicaron tecnicas de RLHF o DPO. El autor indica que el modelo esta entrenado desde cero y que los datos de entrenamiento se documentan en el archivo `DATASETS.md` del repositorio principal.

La innovacion tecnica destacable de esta version es la cuantizacion a 4 bits: una tabla de palabras de 4 bits y capas de 4 bits con una escala por cada 32 pesos. Segun el autor, la mayor caida en sus examenes es de 1,2 puntos y la puntuacion S1MB promedio pasa de 23,95 en el original a 23,55 en la version Q4. El archivo se descomprime a tamano completo al cargarse, por lo que el ahorro es de almacenamiento y descarga, no de memoria ni de tiempo de inferencia.

## Capacidades

- Clasificacion zero-shot: recibe un texto, una pregunta y una lista de opciones, y devuelve una probabilidad por opcion.
- Toma de decisiones basada en probabilidades sobre opciones discretas.
- Soporte multilingue en 64 idiomas, incluyendo espanol, ingles, indonesio, malayo, javanes, arabe, chino, hindi y muchos otros.
- Ejecucion en CPU, sin necesidad de GPU.
- Entrenado desde cero como modelo de decision, no como generador de texto libre.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades de vision o audio.

## Casos de uso

- Clasificacion de tickets de soporte: el modelo puede asignar cada ticket a una categoria (facturacion, tecnico, comercial) devolviendo probabilidades por opcion, lo que permite umbralizar y derivar automaticamente los casos de baja confianza a revision humana.
- Moderacion de contenido: dado un texto y una lista de categorias (spam, ofensivo, seguro), el modelo devuelve la probabilidad de cada una y se puede usar como filtro previo en pipelines de moderacion en 64 idiomas.
- Enrutamiento de consultas en asistentes virtuales: clasificar la intencion del usuario entre un conjunto de opciones para dirigir la conversacion al flujo adecuado, ejecutandose en CPU en entornos sin GPU.
- Etiquetado de datos a escala: preclasificar grandes volumenes de textos en categorias predefinidas antes de una revision humana, aprovechando el bajo coste de despliegue (40,5 MB de descarga).
- Analisis de encuestas abiertas: asignar respuestas de texto libre a opciones predefinidas (satisfaccion, tema, sentimiento) en encuestas multilingues.
- Clasificacion en dispositivos con recursos limitados: al ejecutarse en CPU y ocupar 40,5 MB en disco, es adecuado para entornos edge o contenedores ligeros donde no hay GPU disponible.
- Filtrado de idioma o tema en ingestion de datos: decidir entre opciones como "musik", "cuaca" o "alarm" en el ejemplo de la model card, aplicable a pipelines de catalogacion.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| S1MB promedio (ejecucion propia del autor) | 23,55 (original: 23,95) |
| Mayor caida en examenes del autor (500+ preguntas cada uno) | 1,2 puntos |
| Misma respuesta top que el original (300 preguntas) | 92,0% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo esta disenado para ejecutarse en CPU.
- GPU recomendadas: no aplica; el autor indica ejecucion en CPU (`device="cpu"`).
- Cabe en consumer GPU: no disponible, aunque por tamano (72M de parametros, 40,5 MB en disco) es previsible que quepa en cualquier GPU consumer, si bien no se documenta.
- Opciones de despliegue: paquete Python `zeiko_decision` con `Decider`, dependencias `torch`, `tokenizers`, `numpy` y `huggingface_hub`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor advierte que el archivo se descomprime a tamano completo al cargarse, por lo que la cuantizacion no reduce memoria ni tiempo de ejecucion "todavia".

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia interna, la version original Zeiko Decision V1 72M (fp16, 143 MB) es la alternativa directa: misma funcionalidad, mayor tamano y puntuacion S1MB de 23,95 frente a 23,55 en la Q4, con un 92,0% de coincidencia en la respuesta top.

## Limitaciones y advertencias

- La cuantizacion Q4 introduce una perdida de precision: hasta 1,2 puntos en los examenes del autor y un 8,0% de respuestas top distintas respecto al original en 300 preguntas.
- El archivo se descomprime a tamano completo al cargarse, por lo que no ahorra memoria ni tiempo de inferencia, solo almacenamiento y descarga.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado desde cero y multilingue, es previsible que el rendimiento varie entre idiomas; no hay datos por idioma.
- Riesgo de alucinacion: no aplica en el sentido de generacion libre, pero las probabilidades por opcion pueden estar mal calibradas; no se documenta calibracion.
- La licencia CC BY-SA 4.0 de los pesos exige atribucion y compartir igual, lo que puede condicionar el uso comercial derivado; el codigo `zeiko_decision.py` es Apache 2.0.
- No se documentan longitud de contexto, arquitectura interna ni datos de entrenamiento en esta ficha; el autor remite a la model card principal y a `DATASETS.md`.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Manukmiber/Zeiko-Decision-V1-72M-Q4
- Modelo base (original): https://huggingface.co/Manukmiber/Zeiko-Decision-V1-72M
- Datos de entrenamiento: https://huggingface.co/Manukmiber/Zeiko-Decision-V1-72M/blob/main/DATASETS.md
