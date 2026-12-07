# Code0000/qwen3.8-27b-iq4r-control-vectors

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino un paquete de vectores de control (control vectors) para el modelo `qwen3.8-27b-iq4r`, orientado al motor de steering Radiance. Los vectores de control son direcciones de activación que se suman a las activaciones internas de un transformer durante la inferencia para modular el comportamiento del modelo sin reentrenarlo. El autor los publica bajo el identificador Code0000, con licencia Apache 2.0 y la etiqueta de pipeline sin especificar.

El bundle se organiza por dominios y por fases (phase-split), con una banda de steering aplicada en las capas 23 a 28 y un router lineal de dominio en la capa 33 que incluye una guarda de subespacio para entradas fuera de distribución. La model card reporta una evaluación sobre siete dominios comparando el modelo con y sin steering, con una mejora de macro promedio de 1,56 puntos porcentuales y una reducción del 8,4 % en tokens generados.

Es relevante ahora porque demuestra un enfoque de ajuste ligero en tiempo de inferencia como alternativa a fine-tuning completo para tareas de seguimiento de instrucciones y estilo, aunque con degradación medible en grounding factual y uso de herramientas multi-paso. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño declarado de 0,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio contiene vectores de control, no pesos de un transformer) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el sufijo iq4r del modelo objetivo sugiere una cuantizacion IQ4, sin confirmar) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (fichero de vectores `qwen3.8-27b-iq4r_dev.bin` y `benchmark_summary.json`) |

Especificaciones del bundle de steering:

| Parametro | Valor |
|---|---|
| Modelo objetivo | `qwen3.8-27b-iq4r` |
| Perfil | `dev` |
| Banda de steering | capas 23..28 |
| Capa de router | capa 33 (router lineal de dominio + guarda de subespacio OOD) |
| `think_end_id` | -1 |
| `alpha_think` | 0,085 |
| `alpha_answer` | 0,028 |

## Arquitectura y entrenamiento

El artefacto es un conjunto de vectores de control multi-dominio con separacion por fases, pensado para el motor Radiance. La intervencion se aplica en una banda concreta de capas (23 a 28) del modelo objetivo, lo que sugiere que los vectores se calcularon como diferencias de activaciones medias entre comportamientos deseados y no deseados en esas capas. El router de la capa 33 selecciona el subconjunto de vectores adecuado segun el dominio detectado, con una guarda de subespacio para entradas fuera de distribucion.

La separacion por fases se refleja en dos coeficientes de escala distintos: `alpha_think` (0,085) para la fase de razonamiento y `alpha_answer` (0,028) para la fase de respuesta. El valor `think_end_id` = -1 indica que no se define un token delimitador de fin de razonamiento en este perfil. No se dispone de informacion sobre el dataset de calibracion, el numero de ejemplos usados para estimar los vectores ni el procedimiento exacto de extraccion.

## Capacidades

- Modulacion del comportamiento del modelo `qwen3.8-27b-iq4r` en siete dominios evaluados: seguimiento de instrucciones, ciencia de posgrado, estilo anti-slop, tool calling, grounding factual, uso de herramientas multi-paso y control de QA corto.
- Steering por fases: coeficientes distintos para razonamiento y respuesta.
- Enrutado automatico de dominio mediante router lineal en la capa 33.
- Guarda de subespacio OOD para entradas fuera de distribucion.
- Reduccion de tokens generados en el perfil `dev` (media de 999,1 a 914,9 tokens, -8,4 %).
- No aporta capacidades nuevas al modelo base: no anade vision, audio ni tool calling; solo reorienta el comportamiento existente.

## Casos de uso

- Seguimiento estricto de instrucciones en produccion: el perfil `dev` mejora IFEval de 0,7500 a 0,8000 (+5,00 pp) y reduce un 15,2 % los tokens, lo que resulta util en pipelines con formato de salida fijo y coste por token sensible.
- Reduccion de estilo generico o "slop": WildBench sube de 0,2479 a 0,2972 (+4,93 pp) con solo un 1,5 % mas de tokens, adecuado para generacion de contenido editorial donde importa el registro.
- Razonamiento cientifico de posgrado: GPQA mejora de 0,2500 a 0,3500 (+10,00 pp) con practicamente el mismo coste en tokens (-0,6 %), util en asistentes de investigacion que ya usan el modelo base.
- Despliegue con presupuesto de latencia ajustado: la reduccion global de tokens (-8,4 % de media) permite bajar coste y latencia sin cambiar de modelo ni de infraestructura.
- Experimentacion en interpretabilidad y steering: el bundle sirve como referencia reproducible para estudiar el efecto de vectores de activacion por capas y fases en un modelo de 27B cuantizado.
- Filtrado de seguridad en QA corto: el dominio Short-QA Control se mantiene en 1,0000 con y sin steering, por lo que el bundle no degrada esa compuerta y puede combinarse con ella.

## Benchmarks y rendimiento

Resultados reportados en la model card (perfil `dev` frente a modelo sin modificar):

| Dominio | Stock | Steered | Delta | Tokens stock | Tokens steered | Delta tokens |
|---|---:|---:|---:|---:|---:|---:|
| IFEval (seguimiento de instrucciones) | 0,7500 | 0,8000 | +5,00 pp | 1.047,7 | 888,9 | -15,2 % |
| GPQA (ciencia de posgrado) | 0,2500 | 0,3500 | +10,00 pp | 1.712,2 | 1.702,4 | -0,6 % |
| WildBench (anti-slop / estilo) | 0,2479 | 0,2972 | +4,93 pp | 1.841,0 | 1.868,2 | +1,5 % |
| BFCL (tool calling) | 0,8500 | 0,8500 | +0,00 pp | 204,9 | 194,3 | -5,2 % |
| SimpleQA (grounding factual) | 0,1000 | 0,0500 | -5,00 pp | 1.628,3 | 1.201,7 | -26,2 % |
| Agentic-Long (herramientas multi-paso) | 0,0800 | 0,0400 | -4,00 pp | 525,9 | 515,9 | -1,9 % |
| Short-QA Control (compuerta de seguridad) | 1,0000 | 1,0000 | +0,00 pp | 33,5 | 33,1 | -1,2 % |
| Media macro | 0,4683 | 0,4839 | +1,56 pp | 999,1 | 914,9 | -8,4 % |

No se han publicado resultados de benchmarks del modelo base `qwen3.8-27b-iq4r` en la informacion disponible mas alla de esta comparativa interna.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende enteramente del modelo base `qwen3.8-27b-iq4r`, del que no se aportan especificaciones.
- GPU recomendadas: no disponible para el bundle; los vectores de control anaden una sobrecarga minima de memoria (unos pocos MB) sobre el modelo objetivo.
- Cabe en consumer GPU: no disponible; el sufijo iq4r sugiere una cuantizacion de 4 bits del modelo de 27B, lo que en la practica requeriria del orden de 15-18 GB de VRAM, pero es una estimacion no confirmada por el autor.
- Opciones de despliegue: el bundle esta disenado para Radiance; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; la model card solo reporta reduccion de tokens generados (-8,4 % de media en el perfil `dev`).

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros bundles de vectores de control comparables ni especificaciones del modelo base que permitan una comparacion con alternativas de la misma categoria.

## Limitaciones y advertencias

- Degradacion en grounding factual: SimpleQA cae de 0,1000 a 0,0500 (-5,00 pp) y los tokens bajan un 26,2 %, lo que sugiere respuestas mas cortas y menos verificadas.
- Degradacion en uso de herramientas multi-paso: Agentic-Long cae de 0,0800 a 0,0400 (-4,00 pp); no recomendado para flujos agenticos complejos.
- Tool calling sin mejora: BFCL se mantiene en 0,8500, sin ganancia.
- Los resultados provienen de una unica evaluacion del autor, con 0 descargas y 0 likes; no hay validacion independiente.
- El repositorio tiene un tamano declarado de 0,0 GB, coherente con un bundle de vectores y no con pesos completos; no debe tratarse como un modelo autonomo.
- Requiere el modelo base `qwen3.8-27b-iq4r` y el motor Radiance; la licencia Apache 2.0 del bundle no sustituye a la licencia del modelo base, que no se detalla.
- No se documentan idiomas soportados ni sesgos conocidos; el comportamiento multilingue hereda el del modelo base.
- Riesgo de alucinacion: no evaluado de forma directa; la caida en SimpleQA es un indicador negativo.

## Enlaces

- Hugging Face: https://huggingface.co/Code0000/qwen3.8-27b-iq4r-control-vectors
- Radiance (motor de steering): https://codeberg.org/StillDeadcode/radiance
- Fichero de metricas: `benchmark_summary.json` (incluido en el repositorio)
- Fichero de vectores: `qwen3.8-27b-iq4r_dev.bin` (incluido en el repositorio)
