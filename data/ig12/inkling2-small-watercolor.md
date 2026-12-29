# ig12/inkling2-small-watercolor

## Resumen

Inkling 2 Small Watercolor es un adaptador LoRA (rango 32, alpha 32) sobre el modelo base thinkingmachines/Inkling-2-Small, publicado por el usuario ig12. En lugar de generar imágenes directamente, el adaptador enseña al modelo a escribir programas de pintura: una instrucción de pincel por línea, que un renderizador externo convierte en una acuarela. El entrenamiento se realizó únicamente con intentos propios del modelo (aprendizaje iterativo y GRPO), sin ejemplos de pinturas reales.

El adaptador es relevante como demostración de síntesis de programas mediante refuerzo con recompensas multimodales: el reward combina dos reconocedores de imagen (SigLIP2) y una puntuación estética. Sobre el conjunto final de prueba de 34 objetos apartados, el reconocimiento sube del 23,5 % (base sin entrenar) al 63,5 %; en 93 objetos adicionales, del 18,0 % al 50,0 %.

La ficha se publica sin pesos: la model card indica que los pesos se están liberando desde el servicio de entrenamiento y todavía no están en el repositorio. Además, el adaptador solo se ha entrenado y probado en Fireworks, con nombres de módulos diana propios de esa plataforma, por lo que su carga sobre los pesos públicos del base con bibliotecas habituales no está confirmada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 32, alpha 32) sobre el transformer Inkling-2-Small de thinkingmachines; el adaptador emite programas de pintura textuales que procesa un renderizador externo |
| Parametros totales | No disponible (adaptador LoRA; se desconoce el número de parámetros del adaptador y del base) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (en las pruebas se limita la generación a 640 tokens nuevos) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (los pesos aún no están en el repositorio; el tamaño del repo es 0,0 GB) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre thinkingmachines/Inkling-2-Small con rango 32 y alpha 32. Su tarea es la síntesis de programas de pintura: el modelo genera líneas como `wash lemon 30 12 40 300 140 ...` o `dry 3`, cada una correspondiente a un paso de pincel, y un renderizador descargado por `replicate/setup.sh` las convierte en una acuarela. Los módulos diana llevan los nombres de Fireworks (`w1`, `w2`, `w3`, `wk_dv`, `wo_ud`, `wq_du`, `wv_dv`). El entrenamiento consta de tres fases: (1) tres rondas de aprendizaje a partir de los mejores intentos propios del modelo, que en 40 objetos de desarrollo subieron el reconocimiento del 35,6 % al 53,9 % (una cuarta ronda no ayudó y se descartó); (2) refuerzo con GRPO, 100 actualizaciones, 16 peticiones × 8 intentos por actualización, tasa de aprendizaje 5e-5, con un reward que combina dos reconocedores de imagen y una pequeña puntuación de belleza (puntuación de desarrollo: 62,5 %); y (3) una prueba final con reglas fijadas de antemano y un examinador (SigLIP2-base) que no participó en el entrenamiento.

No se usaron pinturas de ejemplo en ningún momento. El prompt de sistema que explica el lenguaje de pintura es el mensaje `system` de cada fila de `replicate/data/sft.jsonl`. Se recomienda desactivar el pensamiento y abrir la respuesta con las etiquetas de mensaje y contenido de texto para evitar que el modelo base planifique y agote los tokens; con temperatura 1.0 y un máximo de 640 tokens nuevos.

## Capacidades

- Generación de programas de pintura en un lenguaje de pincel propio (pasos `wash`, `dry`, etc.) a partir de una descripción textual de la imagen.
- Síntesis de procedimientos: traduce una descripción en color, vista y partes principales a una secuencia de pasos ejecutables por un renderizador.
- Capacidad de seguir instrucciones ricas: añadir color, punto de vista y partes principales de la escena mejora el resultado (un "Paint a ..." escueto cuesta 15,2 puntos).
- Multilingüe: solo inglés.
- Tool calling, agentes, razonamiento multi-paso, visión, audio: no disponible, no se describe ninguna de estas capacidades.
- Conserva las habilidades generales del base en la prueba de 40 preguntas generales (40 aciertos en ambos casos).

## Casos de uso

- Generación procedural de ilustraciones a partir de descripciones textuales: el modelo produce el programa de pincel y un renderizador lo convierte en acuarela, lo que permite integrar la generación en pipelines de diseño sin un modelo de difusión de imágenes.
- Investigación en síntesis de programas con RL: sirve como caso reproducible de entrenamiento GRPO con recompensas multimodales (reconocedores de imagen + estética) y de aprendizaje iterativo a partir de intentos propios.
- Evaluación de bases de código de entrenamiento: el repositorio permite recalcular las cifras publicadas con `python replicate/s7_verify.py` y `python replicate/s8_stress.py report` sin clave ni GPU.
- Docencia y divulgación sobre LoRA y RLHF/GRPO: el proyecto incluye logs de entrenamiento, respuestas de prueba con su puntuación y el código de cada ronda en `runs/` y `replicate/`.
- Generación de variantes por muestreo: dado que se recomienda muestrear varias respuestas y elegir, encaja en flujos que generan N propuestas por petición y seleccionan la mejor mediante un reconocedor de imagen.
- Experimentos de renderizado vectorial o procedural: el formato de programa de pincel es un sustrato editable y determinista, útil para generar arte reproducible o parcheable línea a línea.
- Estudio de alineamiento con recompensas indirectas: el caso ilustra cómo la puntuación de recompensa puede seguir subiendo mientras la métrica del examinador se estanca (desde la actualización 66).

## Benchmarks y rendimiento

| Test | Untrained | Este modelo |
|---|---|---|
| 34 objetos apartados, prueba final, 24 intentos cada uno (base: 8) | 23,5 % | 63,5 % (52,7 a 73,5) |
| 93 objetos apartados adicionales, prueba final, 24 intentos cada uno (base: 8) | 18,0 % | 50,0 % (43,3 a 56,6) |
| 60 objetos nuevos, enunciado corto, 8 intentos cada uno | 3,8 % (2,1 a 5,4) | 31,5 % (23,5 a 39,8) |
| 40 preguntas generales, no sobre pintura | 40 correctas | 40 correctas |

"Reconocido" significa que SigLIP2-base, no usado en entrenamiento, elige el nombre correcto de la pintura entre una lista de varios cientos; los corchetes son intervalos del 95 %. Mejoras en prueba final: +40,0 puntos (30,9 a 48,9) en los 34 objetos y +32,0 puntos (26,6 a 37,4) en los 93. Repetibilidad con nuevos intentos: 64,0 % (52,6 a 74,6) y 51,1 % (44,0 a 58,2). Un segundo examinador (SigLIP2-large) da 62,1 %, 52,0 % y 30,6 % en los 60 objetos nuevos. Casi todas las respuestas pintan: 96,7 % y 96,2 % en la prueba final. Puntuación de desarrollo tras GRPO: 62,5 %.

## Requisitos de hardware

- VRAM para inferencia: no disponible; no se publican requisitos ni pesos, por lo que no es posible estimar el consumo con cuantizaciones.
- GPU recomendadas: no disponibles; el entrenamiento y las pruebas se hicieron en el servicio Fireworks.
- GPU de consumo: no disponible; no se confirma que el adaptador cargue en los pesos públicos del base.
- Despliegue: no se ha probado fuera de Fireworks; no se proporciona código de carga. El renderizador se descarga con `replicate/setup.sh`.
- Latencia y throughput: no disponibles.
- Reproducción de resultados: requiere Python 3.11 o superior y ninguna GPU para recalcular las cifras publicadas a partir de las respuestas crudas; reentrenar requiere una clave de API de Fireworks.

## Comparativa con modelos similares

No disponible. No se han encontrado en la información proporcionada modelos comparables de la misma categoría (adaptadores LoRA de síntesis de programas de pintura para modelos de lenguaje).

## Limitaciones y advertencias

- Los pesos no están publicados en el repositorio en el momento de redactar esta ficha; el tamaño del repo es 0,0 GB.
- El adaptador solo se ha entrenado y probado en Fireworks, con nombres de módulos diana propios de esa plataforma; la carga sobre los pesos públicos del base con bibliotecas habituales está sin confirmar y no se ofrece código de carga.
- Débil en muchos animales y en objetos definidos por detalles: de los 60 objetos nuevos, 21 nunca se reconocieron en 8 intentos (microscopio, telescopio, pelícano, tucán, iguana, kayak, dónut); en la prueba final flojeó en dragón, saco de dormir, rinoceronte y violín.
- "Reconocido" es la opinión de un solo modelo de imagen, con criterio estricto (un reloj de bolsillo leído como "reloj" cuenta como fallo); no hay evaluación sistemática por personas.
- El modelo sin entrenar a menudo no escribía ningún programa en peticiones cortas (278 de 480 respuestas), por lo que parte de la mejora es de formato y no de dibujo.
- Las 40 preguntas generales eran fáciles y solo detectarían daños graves en otras habilidades.
- Más recompensa no implicó mejor puntuación: desde la actualización 66, el reward siguió subiendo mientras el examinador se mantenía en 61-62 %.
- Requiere prompt de sistema específico y desactivar el pensamiento; con un "Paint a ..." escueto se pierden 15,2 puntos (9,6 a 20,6).
- Licencia Apache 2.0, sin restricciones comerciales declaradas en la model card.
- El idioma del adaptador es únicamente inglés.
- Los nombres de cuenta y ejecución en los logs están sustituidos por marcadores de posición.

## Enlaces

- [Hugging Face: ig12/inkling2-small-watercolor](https://huggingface.co/ig12/inkling2-small-watercolor)
- Modelo base: [thinkingmachines/Inkling-2-Small](https://huggingface.co/thinkingmachines/Inkling-2-Small)
- Informes y código en el repo: `results/REPORT.md`, `results/STRESS_TEST.md`, `results/ROUNDS.md`, `replicate/pipeline.py`, `replicate/setup.sh`, `replicate/s7_verify.py`, `replicate/s8_stress.py`, `replicate/data/sft.jsonl`, `replicate/wcfw/opened.py`
