# Bizuayeu/edama-petit-0.1-31b-a3b-DFlash2

## Resumen

edama-petit-0.1-31b-a3b-DFlash2 es un modelo borrador (drafter) para decodificación especulativa publicado por el usuario Bizuayeu en Hugging Face. No es un modelo generativo generalista, sino un componente auxiliar de 494 millones de parámetros diseñado exclusivamente para acelerar la inferencia del modelo japonés-inglés edama-petit-0.1-31b-a3b de Third Intelligence. Propone bloques de hasta 7 tokens que el modelo objetivo verifica uno a uno, de modo que la salida final es idéntica a la de la inferencia sin borrador.

El modelo emplea arquitectura `DFlash2DraftModel` de 5 capas y ventana deslizante de 2.048 posiciones, que consume las salidas de las capas 20, 27, 34, 43 y 49 del target. Según las mediciones del autor en una GPU NVIDIA GB10, aporta una mejora media de 1,37x en velocidad de generación frente a la inferencia sin borrador, con ganancias que van de 1,61x en matemáticas a 1,13x en chat abierto.

Su relevancia está en que la decodificación especulativa sigue siendo una de las técnicas más efectivas para reducir latencia en modelos de razonamiento con modo thinking, y este borrador comunitario, publicado bajo Apache-2.0, demuestra que es viable entrenar drafters DFlash2 desde cero para modelos open source concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2DraftModel (borrador para decodificación especulativa): 5 capas, 32 cabezas, hidden size 2.688, ventana deslizante 2.048 |
| Parametros totales | 494.438.144 (494 M, en BF16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana deslizante de 2.048 tokens; lee las salidas de las capas 20, 27, 34, 43 y 49 del modelo objetivo |
| Tipos de cuantizacion | no disponible (distribuido en BF16, 989 MB) |
| Idiomas soportados | ja, en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo implementa un borrador DFlash2 de 5 capas transformer con 32 cabezas de atención, dimensión oculta 2.688 y atención con ventana deslizante de 2.048 posiciones. Opera sobre bloques de 8 posiciones, proponiendo 7 tokens por bloque, y condiciona sus predicciones sobre las representaciones intermedias del modelo objetivo extraídas de las capas 20, 27, 34, 43 y 49. Las capas de embedding y la cabeza de salida no se incluyen en el checkpoint: se reutilizan las del target. Su forma sigue el diseño de leventct para Nemotron Cascade 3, aunque los pesos se entrenaron desde cero y funciona únicamente con `edama-petit-0.1-31b-a3b`.

El entrenamiento se realizó a partir de 47.093 respuestas generadas por el propio edama-petit en cuantización NVFP4 con decodificación greedy, que suman 49 millones de tokens: 19.970 de chat, 8.063 de japonés, 6.783 de código, 6.536 de ciencia y 5.741 de matemáticas, con el 64 % en modo thinking. Los prompts proceden del dataset NVIDIA Nemotron-Post-Training-Dataset-v2 (solo filas marcadas CC BY 4.0), sin usar sus respuestas finales. Se ejecutaron cinco entrenamientos consecutivos en una GB10 con NVIDIA Model Optimizer; el último constó de 1.402 pasos de 32 respuestas y se conservó el export con mejor puntuación en respuestas reservadas.

## Capacidades

- Generación de borradores especulativos de hasta 7 tokens por bloque para el modelo `edama-petit-0.1-31b-a3b`.
- Preserva exactamente la salida del modelo objetivo: cada token propuesto es verificado por edama, por lo que solo cambia la velocidad, no el contenido.
- Funciona con el modo thinking activado y desactivado del modelo objetivo.
- Entrenado para prompts y respuestas en japonés e inglés.
- Optimizado para el pipeline de TensorFold con "prompt copies" (borrado propio del motor desde texto ya presente en el contexto).
- No es un modelo conversacional ni razona por sí mismo: no genera respuestas de forma autónoma ni dispone de tool calling, visión ni capacidades de agente propias.

## Casos de uso

- Aceleración de inferencia de edama-petit en producción: desplegar este drafter junto con `edama-petit-0.1-31b-a3b-nvfp4` en TensorFold reduce la latencia de generación entre 1,13x y 1,61x según el dominio, manteniendo idéntica la salida.
- Aplicaciones de razonamiento matemático de baja latencia: es el dominio con mayor ganancia (1,61x), por lo que es adecuado para asistentes que resuelven problemas paso a paso con modo thinking.
- Asistentes en japonés: la mejora de 1,49x en prompts japoneses lo hace útil para atención al cliente o generación de texto en ese idioma con el modelo base.
- Generación de código asistida en editores o pipelines: con 1,41x de aceleración en código, sirve para autocompletado y generación de funciones donde la latencia percibida importa.
- Evaluación y benchmarking interno: permite medir el impacto real de la decodificación especulativa con verificación exacta (mismos tokens que sin drafter) en entornos de desarrollo.
- Investigación sobre drafters DFlash2: su código de entrenamiento (NVIDIA Model Optimizer, 1.402 pasos, 49 M tokens) sirve como referencia reproducible para entrenar borradores para otros modelos open source.

## Benchmarks y rendimiento

Mediciones del autor con un NVIDIA GB10 (128 GB), `edama-petit-0.1-31b-a3b-nvfp4`, un solo stream, greedy, hasta 512 tokens nuevos, sobre 60 prompts no usados en entrenamiento, con thinking activado y desactivado:

| Tok/s (thinking on y off juntos) | Sin borrador | Prompt copies | Drafter + prompt copies | Mejora vs sin borrador |
|---|---|---|---|---|
| Matemáticas | 59,0 | 61,6 | 95,1 | 1,61x |
| Japonés | 58,8 | 60,7 | 87,7 | 1,49x |
| Código | 58,7 | 59,2 | 82,6 | 1,41x |
| Ciencia | 58,9 | 60,0 | 74,8 | 1,27x |
| Chat | 59,0 | 60,1 | 66,5 | 1,13x |
| Global | 58,9 | 60,3 | 80,6 | 1,37x |

Precisión de los borradores: en una estimación offline sobre 362 respuestas reservadas, un bloque acierta 3,54 tokens de media (2,78 en chat). En las ejecuciones servidas, la ronda rindió 2,58 tokens (1,77 en chat), porque el servidor reduce el número de borradores donde estos raramente aciertan. Con 4 u 8 streams concurrentes la mejora es 1,00x en ambos casos.

## Requisitos de hardware

- VRAM estimada para el drafter: 989 MB en BF16 (patas de embedding y cabeza de salida no incluidas, pues se reutilizan del target); el modelo objetivo `edama-petit-0.1-31b-a3b-nvfp4` necesita su propia memoria adicional, no especificada en la ficha.
- GPU medidas: NVIDIA GB10 con 128 GB, en Linux.
- Windows con tarjeta NVIDIA: se espera que funcione cuando TensorFold incluya el soporte, no probado.
- Mac: no soportado aún; TensorFold no tiene ruta Metal para DFlash2 con esta familia.
- Motor de despliegue: TensorFold (rama de desarrollo; el PR está en preparación, seguido en el issue #11130). No hay ningún motor publicado que ejecute este drafter junto con edama.
- Throughput medido: 80,6 tok/s globales (1 stream, greedy) frente a 58,9 tok/s sin drafter; con 4 u 8 streams no hay ganancia (1,00x). En chat abajo la peor respuesta tardó un 6 % más que sin borrador, y respuestas de pocos tokens añaden hasta unos 70 ms.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Target | Mejora de velocidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| edama-petit-0.1-31b-a3b-DFlash2 (este) | 494 M | Ventana 2.048 | edama-petit-0.1-31b-a3b | 1,37x global (hasta 1,61x) | Apache-2.0 | Hugging Face, requiere TensorFold (soporte en preparación) |
| Drafter DFlash2 de leventct para Nemotron Cascade 3 | no disponible | no disponible | Nemotron Cascade 3 30B-A3B | no disponible | no disponible | Hugging Face |
| edama-petit-0.1-31b-a3b (modelo base, sin drafter) | 31B (arquitectura no detallada en la ficha) | no disponible | no aplica | 1,00x | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Funciona únicamente con `edama-petit-0.1-31b-a3b`; no es intercambiable con otros modelos.
- No hay ningún motor publicado que ejecute este drafter actualmente; las mediciones se hicieron en una rama de desarrollo de TensorFold.
- Entrenado y medido con decodificación greedy; no se midió la velocidad con decodificación muestreada.
- Sin ganancias con múltiples streams: 1,00x con 4 y 8 streams.
- En chat abierto la ganancia es marginal (1,13x) y en respuestas cortas puede penalizar la latencia (hasta 70 ms extra; el peor caso de chat fue un 6 % más lento).
- No mejora la calidad ni la seguridad de las respuestas; hereda las limitaciones del modelo base.
- El autor advierte de que la publicación es comunitaria y no un lanzamiento oficial de Third Intelligence.
- El dataset de prompts (Nemotron-Post-Training-Dataset-v2) indica que un modelo entrenado con él puede estar sujeto a licencias de Qwen y DeepSeek, aunque los archivos enlazados son Apache-2.0 y MIT.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bizuayeu/edama-petit-0.1-31b-a3b-DFlash2
- Modelo base: https://huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b
- Dataset de prompts: https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v2
- Drafter de referencia (leventct): https://huggingface.co/leventct/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2
- TensorFold (repositorio): https://github.com/ashhart/TensorFold
- Issue de seguimiento en TensorFold: https://github.com/ashhart/TensorFold/issues/11130
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
