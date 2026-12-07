# Code0000/qwen3.6-35b-a3b-iq8r-control-vectors

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino un paquete de vectores de control (control vectors) para el modelo `qwen3.6-35b-a3b-iq8r`. Los vectores de control son direcciones en el espacio de activaciones de un transformer que, sumadas a las activaciones internas durante la inferencia, modifican el comportamiento del modelo sin reentrenarlo. El autor, Code0000, los publica bajo licencia Apache 2.0 y los orienta especificamente a Radiance, una herramienta de steering por activaciones.

El bundle se denomina `universal` y aplica un esquema de phase-split: usa dos intensidades distintas segun el modelo este en fase de razonamiento o de respuesta (`alpha_think = 0.085` y `alpha_answer = 0.024`). La banda de intervencion abarca las capas 10 a 21, con un router lineal por dominio y una guarda de subespacio para entradas fuera de distribucion (OOD) en la capa 21. El modelo objetivo declarado tiene 35 mil millones de parametros totales con 3 mil millones activos, lo que sugiere una arquitectura de mezcla de expertos.

La relevancia practica es que el autor reporta mejoras medibles en instrucciones, estilo y anclaje factual sobre el modelo base sin modificar los pesos, con una reduccion del 3,0 por ciento en tokens generados en promedio. El repositorio, sin embargo, tiene un tamano de 0,0 GB y cero descargas en el momento de la consulta, por lo que la evidencia disponible se limita a lo declarado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vectores de control (activation steering) para un transformer MoE; no es un modelo con pesos propios |
| Parametros totales | No aplica al artefacto; modelo objetivo: 35B (segun su nombre) |
| Parametros activos | No aplica al artefacto; modelo objetivo: 3B (segun su nombre) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El modelo objetivo se distribuye en formato IQ8 (IQ8_R, segun el nombre); el artefacto es un fichero `.bin` |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | `.bin` (bundle de vectores de control, `qwen3.6-35b-a3b-iq8r_universal.bin`) |

Parametros adicionales del bundle:

| Parametro | Valor |
|---|---|
| Perfil | `universal` |
| Banda de steering | Capas 10 a 21 |
| Capa de router | Capa 21 (router lineal de dominio + guarda de subespacio OOD) |
| `think_end_id` | -1 |
| `alpha_think` | 0,085 |
| `alpha_answer` | 0,024 |

## Arquitectura y entrenamiento

El artefacto es un conjunto de vectores de direccion calculados sobre las activaciones internas del modelo objetivo. El esquema phase-split separa la intervencion en dos regimenes: una intensidad mayor durante la fase de razonamiento (`alpha_think = 0,085`) y una mucho mas suave durante la fase de respuesta (`alpha_answer = 0,024`). La banda de capas 10 a 21 concentra la intervencion en la parte media de la red, donde se ha observado que las representaciones semantico-estilisticas son mas linealmente separables.

El bundle incorpora un router lineal por dominio en la capa 21 y una guarda de subespacio para detectar entradas fuera de distribucion, de modo que el steering se module segun la tarea detectada. El valor `think_end_id = -1` indica que no se ha configurado un identificador de fin de razonamiento explicito. No se documentan en la informacion disponible el dataset de entrenamiento, el numero de tokens ni el procedimiento de extraccion de los vectores (contraste de pares, diferencias de medias, etc.).

## Capacidades

- Modificacion del comportamiento del modelo objetivo sin reentrenamiento ni cambios en los pesos.
- Steering multi-dominio con enrutado por dominio: instrucciones, estilo, anclaje factual y uso de herramientas.
- Control bifasico de intensidad segun se este en razonamiento o en respuesta.
- Guarda OOD para limitar la aplicacion del steering en entradas atipicas.
- Reduccion del consumo de tokens: -3,0 por ciento de media en la evaluacion declarada.
- Integracion con Radiance como herramienta de aplicacion.
- No aporta capacidades nuevas al modelo base (vision, audio, tool calling nativo): solo modula las existentes.

## Casos de uso

- Ajuste de seguimiento de instrucciones en produccion: aplicar el perfil `universal` sobre el modelo base para elevar la adherencia a formatos y restricciones, segun la mejora declarada de +15 puntos porcentuales en IFEval.
- Reduccion de estilo generico o "slop": el incremento de +15 puntos en WildBench sugiere utilidad para asistentes conversacionales donde la calidad estilistica importa.
- Anclaje factual en respuestas cortas: la mejora de +5 puntos en SimpleQA lo hace candidato para sistemas de QA donde la precision prima sobre la cobertura.
- Agentes multi-paso: la mejora de +4 puntos en Agentic-Long y la reduccion del 8,2 por ciento de tokens en esa tarea justifican su uso en pipelines de agentes con presupuesto de contexto ajustado.
- Control de coste por tokens: la reduccion media del 3,0 por ciento en tokens generados se traduce en menor coste de inferencia en despliegues de alto volumen.
- Experimentacion en investigacion de interpretabilidad: el bundle sirve como caso de estudio reproducible de steering por capas con router de dominio y guarda OOD.
- Despliegue con Radiance: cualquier pipeline que ya use esta herramienta puede cargar el `.bin` y alternar entre perfil aplicado y stock para comparar.

## Benchmarks y rendimiento

Resultados declarados por el autor (perfil `universal` frente al modelo stock):

| Dominio | Stock | Steered | Delta | Tokens stock | Tokens steered | Delta tokens |
|---|---:|---:|---:|---:|---:|---:|
| IFEval (seguimiento de instrucciones) | 0,3000 | 0,4500 | +15,00 pp | 1.865,5 | 1.693,7 | -9,2% |
| GPQA (ciencia de posgrado) | 0,0000 | 0,0000 | +0,00 pp | 2.048,0 | 2.048,0 | +0,0% |
| WildBench (estilo) | 0,2490 | 0,3990 | +15,00 pp | 2.030,1 | 2.016,2 | -0,7% |
| BFCL (tool calling) | 0,7500 | 0,7500 | +0,00 pp | 677,6 | 680,3 | +0,4% |
| SimpleQA (anclaje factual) | 0,2000 | 0,2500 | +5,00 pp | 1.454,0 | 1.422,5 | -2,2% |
| Agentic-Long (herramientas multi-paso) | 0,2000 | 0,2400 | +4,00 pp | 460,5 | 422,5 | -8,2% |
| Short-QA control (puerta de seguridad) | 1,0000 | 1,0000 | +0,00 pp | 243,5 | 234,8 | -3,6% |
| Media macro | 0,3856 | 0,4413 | +5,57 pp | 1.254,2 | 1.216,9 | -3,0% |

No se han publicado resultados de benchmarks adicionales en la informacion disponible. Destaca que GPQA se mantiene en 0,0000 en ambos casos, lo que indica que el steering no aporta capacidad de razonamiento cientifico y que la evaluacion en ese dominio esta en el suelo.

## Requisitos de hardware

- El artefacto en si es un fichero `.bin` de vectores; su huella en disco es minima (el repo figura con 0,0 GB, posiblemente por no haberse subido los pesos).
- Los requisitos reales vienen del modelo objetivo `qwen3.6-35b-a3b-iq8r`: al ser MoE con 3B activos, la VRAM necesaria para inferencia depende de cuantos expertos se mantengan en memoria.
- En cuantizacion IQ8, un modelo de 35B ocupa del orden de 35-37 GB de pesos; con atencion y cache de contexto, se recomienda al menos 40-48 GB de VRAM para una ventana moderada.
- GPU recomendadas: A100 80 GB, H100 80 GB, L40S 48 GB o dos RTX 4090 de 24 GB en paralelo. Una unica RTX 4090 de 24 GB no es suficiente para IQ8 completo.
- Opciones de despliegue: Radiance para aplicar los vectores; el modelo base en llama.cpp u Ollama si se dispone de soporte IQ8, o vLLM/TGI si se sirve en precision completa.
- No se dispone de datos de latencia ni throughput medidos para el bundle.

## Comparativa con modelos similares

| Artefacto | Tipo | Modelo objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|
| Code0000/qwen3.6-35b-a3b-iq8r-control-vectors | Vectores de control | qwen3.6-35b-a3b-iq8r | Apache 2.0 | Hugging Face, 0 descargas |
| Vectores de control genericos (p. ej. repE, CAA) | Vectores de control | Multiples | Variable | Repos de investigacion |
| Modelo base qwen3.6-35b-a3b-iq8r sin steering | Modelo MoE | No aplica | Segun el modelo base | Hugging Face |

No se dispone de informacion sobre otros bundles de control vectors especificos para este modelo objetivo ni de comparaciones publicadas con alternativas equivalentes. La comparativa cuantitativa frente al modelo stock esta en la seccion de benchmarks.

## Limitaciones y advertencias

- El repositorio figura con 0,0 GB de tamano: es posible que el fichero `.bin` no este realmente disponible o que la subida este incompleta. Conviene verificar antes de integrarlo.
- Cero descargas y cero likes: no hay evidencia de uso independiente ni validacion externa de los resultados declarados.
- Los benchmarks son autodeclarados y no se especifican semillas, numero de muestras ni version exacta del modelo objetivo.
- GPQA permanece en 0,0000: el steering no mejora el razonamiento cientifico y podria estar enmascarando carencias del modelo base.
- El steering por activaciones puede degradar la coherencia en entradas fuera del subespacio cubierto; la guarda OOD mitiga pero no elimina este riesgo.
- No se declaran idiomas soportados; el comportamiento en castellano no esta verificado.
- El bundle esta disenado para un modelo objetivo muy concreto (`qwen3.6-35b-a3b-iq8r`); aplicarlo a otra variante o cuantizacion puede producir resultados impredecibles.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base puede tener sus propias restricciones que deben revisarse por separado.
- Riesgo de alucinacion: el steering eleva el anclaje factual solo marginalmente (+5 pp en SimpleQA); no sustituye a verificacion externa en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Code0000/qwen3.6-35b-a3b-iq8r-control-vectors
- Radiance (herramienta de steering): https://codeberg.org/StillDeadcode/radiance
- `benchmark_summary.json`: incluido en el repositorio, ruta relativa `./benchmark_summary.json`
