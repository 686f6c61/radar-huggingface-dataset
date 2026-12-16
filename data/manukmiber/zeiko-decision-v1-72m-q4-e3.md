# Manukmiber/Zeiko-Decision-V1-72M-Q4-E3

## Resumen

Zeiko Decision V1 72M Q4-E3 es una version cuantizada del modelo Zeiko Decision V1 (72M), desarrollado por Manukmiber, un modelo de clasificacion zero-shot disenado para recibir un texto, una pregunta y una lista de opciones y devolver una probabilidad por cada opcion. No es un modelo generativo al uso, sino un "decision model" entrenado desde cero para tareas de seleccion y clasificacion.

La variante Q4-E3 reduce el peso original en fp16 (143 MB) a 36,3 MB mediante una tabla de palabras de 3 bits y capas de 4 bits con una escala por cada 32 pesos. Segun el autor, la mayor caida en sus pruebas (mas de 500 preguntas por examen) es de 1,8 puntos, y en 300 preguntas el modelo coincide con el original en el 85,0 % de las respuestas principales.

Su relevancia radica en que ofrece clasificacion zero-shot multilingue (64 idiomas) en CPU con un modelo de apenas 72 millones de parametros, lo que lo hace apto para entornos con recursos muy limitados donde no es viable desplegar un LLM generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de decision entrenado desde cero; detalles en la model card principal) |
| Parametros totales | 72M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4-E3: tabla de palabras de 3 bits, capas de 4 bits, una escala por cada 32 pesos |
| Idiomas soportados | 64 idiomas (en, id, ms, jv, af, am, ar, az, bn, cy, da, de, el, es, fa, fi, fr, he, hi, hu, hy, is, it, ja, ka, km, kn, ko, lv, ml, mn, my, nb, nl, pl, pt, ro, ru, sl, sq, sv, sw, ta, te, th, tl, tr, ur, vi, zh, ca, sk, hr, lt, lo, uk, cs, bg, kk, mr, gu, pa, ne, si) |
| Licencia | CC BY-SA 4.0 (pesos); Apache 2.0 (codigo `zeiko_decision.py`) |
| Formato de pesos | `.npz` (archivo `zeiko-decision-e3-b4.npz`, 36,3 MB) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (tipo de transformer, numero de capas, dimensiones, mecanismo de atencion). Lo que si se indica es que se trata de un modelo entrenado desde cero ("trained-from-scratch") para la tarea de decision/clasificacion zero-shot, con un pipeline de `zero-shot-classification`.

La cuantizacion Q4-E3 emplea una tabla de palabras de 3 bits y capas de 4 bits con una escala compartida por cada 32 pesos. El archivo se descomprime a tamano completo al cargarse, por lo que el ahorro es de almacenamiento y descarga, no de memoria ni de tiempo de ejecucion. Los datos de entrenamiento se documentan en `DATASETS.md` del repositorio principal, no disponible en la informacion proporcionada. No se mencionan detalles sobre RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Clasificacion zero-shot: recibe un texto, una pregunta y una lista de opciones, y devuelve una probabilidad por opcion.
- Multilingue: soporte declarado para 64 idiomas, incluyendo espanol, ingles, indonesio, malayo, javanes, arabe, chino, hindi, entre otros.
- Ejecucion en CPU: disenado para correr sin GPU.
- Uso ligero: el archivo cuantizado ocupa 36,3 MB, adecuado para dispositivos con almacenamiento reducido.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, tool calling ni agentes.

## Casos de uso

- Clasificacion de intenciones en chatbots: dado un mensaje del usuario y una lista de intenciones predefinidas, el modelo devuelve la probabilidad de cada una, permitiendo enrutar la conversacion sin necesidad de un LLM generativo.
- Etiquetado de tickets de soporte: clasificar automaticamente incidencias en categorias (facturacion, red, cuenta, etc.) en entornos con recursos limitados.
- Moderacion de contenido en multiples idiomas: evaluar si un texto pertenece a categorias como spam, ofensivo o seguro, aprovechando el soporte de 64 idiomas.
- Enrutamiento de consultas en buscadores internos: decidir a que departamento o base de conocimiento corresponde una pregunta.
- Clasificacion de resenas o comentarios: asignar polaridad o tematica a textos cortos en distintos idiomas.
- Filtrado previo en pipelines de datos: descartar o etiquetar documentos antes de pasarlos a modelos mas costosos, reduciendo el coste computacional.
- Demos educativas y prototipado: por su tamano reducido y ejecucion en CPU, es adecuado para ensenar conceptos de clasificacion zero-shot y cuantizacion.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Mayor caida en examenes propios (500+ preguntas cada uno) | 1,8 puntos |
| S1MB promedio (ejecucion propia del autor) | 23,24 (original: 23,95) |
| Coincidencia con la respuesta principal del original (300 preguntas) | 85,0 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo esta pensado para ejecutarse en CPU.
- Memoria: el archivo cuantizado ocupa 36,3 MB en disco, pero se descomprime a tamano completo (equivalente al original fp16 de 143 MB) al cargarse, por lo que el consumo en memoria es mayor que el tamano del archivo.
- GPU recomendadas: no aplica; el modelo esta orientado a CPU.
- Cabe en cualquier equipo consumer, incluso en dispositivos con poca memoria.
- Opciones de despliegue: el autor proporciona el modulo `zeiko_decision` con la clase `Decider`, con dependencias `torch`, `tokenizers`, `numpy` y `huggingface_hub`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. Como referencia estructural, se trata de un modelo de 72M parametros para clasificacion zero-shot multilingue en CPU, una categoria poco comun frente a los clasificadores basados en modelos tipo BERT o los LLM generativos usados para clasificacion. No se han encontrado comparativas publicadas en la informacion disponible.

## Limitaciones y advertencias

- El ahorro de la cuantizacion es solo de almacenamiento y descarga; al cargarse, el archivo se descomprime a tamano completo, por lo que no reduce memoria ni tiempo de ejecucion.
- La coincidencia con el modelo original es del 85,0 % en 300 preguntas, lo que implica un 15 % de respuestas principales distintas.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado desde cero con datos no detallados en esta ficha, el riesgo de sesgo no puede evaluarse.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si puede asignar probabilidades erroneas a opciones mal formuladas.
- Limitaciones de contexto e idioma: no se especifica la longitud de contexto; el soporte de 64 idiomas esta declarado pero no se detalla su calidad por idioma.
- Licencia CC BY-SA 4.0 para los pesos: permite uso comercial con atribucion y compartir bajo la misma licencia; el codigo `zeiko_decision.py` es Apache 2.0.
- Para produccion, conviene validar el rendimiento en el dominio concreto, dado que no hay benchmarks estandar publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Manukmiber/Zeiko-Decision-V1-72M-Q4-E3
- Modelo base: https://huggingface.co/Manukmiber/Zeiko-Decision-V1-72M
- Datasets de entrenamiento: https://huggingface.co/Manukmiber/Zeiko-Decision-V1-72M/blob/main/DATASETS.md
