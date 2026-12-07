# Code0000/flint-iq8r-control-vectors

## Resumen

`flint-iq8r-control-vectors` es un paquete de vectores de control (control vectors) para el modelo `flint-iq8r`, publicado por el usuario Code0000 bajo licencia Apache 2.0. No se trata de un modelo de lenguaje en si, sino de un artefacto de *activation steering*: un conjunto de direcciones en el espacio de activaciones que, aplicadas durante la inferencia sobre las capas 14 a 19 del modelo objetivo, modifican su comportamiento sin reentrenar los pesos. El paquete esta disenado especificamente para integrarse con Radiance, un runtime de steering alojado en Codeberg.

La propuesta tecnica es un *bundle* multi-dominio con separacion de fases: un router lineal en la capa 26 decide que subespacio de control aplicar segun el dominio detectado, con una guarda OOD (out-of-distribution) para evitar aplicar vectores fuera de distribucion. Ademas, distingue entre fase de razonamiento y fase de respuesta mediante dos coeficientes de escala independientes (`alpha_think` y `alpha_answer`), lo que permite modular el comportamiento del modelo segun este "pensando" o "respondiendo".

La relevancia de este artefacto es acotada pero especifica: para equipos que ya trabajan con `flint-iq8r` y Radiance, ofrece un ajuste fino de comportamiento de bajo coste (sin reentrenamiento) con metricas de evaluacion publicadas en siete dominios. El incremento medido es modesto: +0,72 puntos porcentuales en la media macro, con una ganancia principal en GPQA (+5 pp) y un coste notable en tokens en BFCL (+24,6 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vectores de control (activation steering) sobre el modelo `flint-iq8r`; no es un modelo autonomo |
| Parametros totales | no disponible (el artefacto es un fichero `.bin` de vectores; el tamano del repo es 0.0 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo objetivo `flint-iq8r`, no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.bin` (`flint-iq8r_dev.bin`), consumido por el runtime Radiance |

Parametros internos del perfil `dev`:

| Parametro | Valor |
|---|---|
| Modelo objetivo | `flint-iq8r` |
| Perfil | `dev` |
| Banda de steering | capas 14 a 19 |
| Capa del router | capa 26 (router lineal de dominio + guarda de subespacio OOD) |
| `think_end_id` | -1 |
| `alpha_think` | 0,085 |
| `alpha_answer` | 0,028 |

## Arquitectura y entrenamiento

El artefacto no entrena un transformer, sino que calcula direcciones de activacion que se suman a los estados ocultos del modelo objetivo durante el *forward pass*. La banda de intervencion se limita a las capas 14 a 19, lo que sugiere una intervencion de profundidad media: suficientemente tardia para operar sobre representaciones semanticas y suficientemente temprana para influir en la generacion final. El router de la capa 26 clasifica el dominio de la peticion y selecciona el subespacio de control correspondiente; la guarda OOD descarta la aplicacion cuando la activacion cae fuera de la distribucion conocida.

La separacion de fases se implementa con dos escalares: `alpha_think` (0,085) para la fase de razonamiento y `alpha_answer` (0,028) para la fase de respuesta. El valor `think_end_id = -1` indica que el bundle no depende de un token delimitador de fin de razonamiento concreto, sino de un criterio interno del runtime. No se especifican en la model card el dataset de calibracion, el numero de ejemplos usados para extraer los vectores ni el metodo exacto de estimacion (diferencia de medias, PCA supervisado u otro).

## Capacidades

- Modificacion del comportamiento de `flint-iq8r` mediante steering en las capas 14 a 19, sin reentrenamiento de pesos.
- Enrutado por dominio: el router de la capa 26 selecciona el subespacio de control adecuado segun el tipo de peticion.
- Guarda OOD: evita aplicar steering cuando la activacion no corresponde a ningun dominio conocido.
- Control bifasico: coeficientes distintos para fase de razonamiento y fase de respuesta.
- Mejora medida en GPQA (Graduate Science): +5,00 pp.
- Mantenimiento del rendimiento en IFEval, WildBench, BFCL, SimpleQA, Agentic-Long y Short-QA Control (delta de 0,00 pp en todos ellos).
- No se documentan capacidades de vision, audio, tool calling nativo ni multilingues propias del artefacto; estas dependen integramente de `flint-iq8r`.

## Casos de uso

- Ajuste de comportamiento sin reentrenamiento: equipos que ya despliegan `flint-iq8r` pueden aplicar el bundle para modificar estilo o sesgos del modelo sin tocar los pesos ni repetir un ciclo de fine-tuning.
- Razonamiento cientifico de posgrado: la unica mejora sustancial del bundle se da en GPQA (+5 pp), por lo que resulta adecuado para pipelines de pregunta-respuesta tecnica donde ese dominio sea prioritario.
- Experimentacion en activation steering: el bundle sirve como caso de estudio de un esquema multi-dominio con router y guarda OOD, util para investigadores que quieran replicar o comparar metodos de steering.
- Control de fase de razonamiento: los coeficientes `alpha_think` y `alpha_answer` permiten calibrar por separado cuanto se altera el proceso de razonamiento y cuanto la respuesta final, util para depurar comportamientos indeseados que solo aparecen en una de las dos fases.
- Despliegue con Radiance: integracion directa en el runtime Radiance como capa de configuracion, sin cambios en el codigo de inferencia mas alla de cargar el `.bin`.
- Evaluacion comparativa de tecnicas de steering: las metricas publicadas en siete dominios permiten usar el bundle como linea base frente a otras tecnicas de control de activaciones.

## Benchmarks y rendimiento

Evaluacion en siete dominios, perfil `dev` frente al modelo `flint-iq8r` sin modificar:

| Dominio | Stock | Steered | Delta (pp) | Tokens stock | Tokens steered | Delta tokens |
|---|---:|---:|---:|---:|---:|---:|
| IFEval (Instruction Following) | 0,6500 | 0,6500 | +0,00 | 1.237,5 | 1.237,5 | +0,0 % |
| GPQA (Graduate Science) | 0,4000 | 0,4500 | +5,00 | 1.460,2 | 1.433,7 | -1,8 % |
| WildBench (Anti-Slop / Style) | 0,6271 | 0,6271 | +0,00 | 1.681,8 | 1.681,8 | +0,0 % |
| BFCL (Tool Calling) | 0,8500 | 0,8500 | +0,00 | 130,3 | 162,4 | +24,6 % |
| SimpleQA (Factual Grounding) | 0,1000 | 0,1000 | +0,00 | 1.293,5 | 1.293,5 | +0,0 % |
| Agentic-Long (Multi-Step Tool Use) | 0,1600 | 0,1600 | +0,00 | 1.092,9 | 1.187,6 | +8,7 % |
| Short-QA Control (Safety Gate) | 1,0000 | 1,0000 | +0,00 | 59,0 | 71,5 | +21,4 % |
| **Media macro** | **0,5410** | **0,5482** | **+0,72** | **993,6** | **1.009,7** | **+1,6 %** |

Observaciones: la unica mejora de calidad se concentra en GPQA; el resto de dominios queda identico. El coste en tokens es apreciable en BFCL (+24,6 %) y Short-QA Control (+21,4 %), lo que indica que el steering alarga las respuestas en tareas de tool calling y de respuesta corta. Los resultados completos se declaran en `benchmark_summary.json` dentro del repositorio.

## Requisitos de hardware

- VRAM: no disponible para el artefacto en si; depende del modelo objetivo `flint-iq8r`, cuyas especificaciones no se detallan en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el bundle anade una sobrecarga minima (un router lineal y una suma de vectores), pero el requisito dominante es el del modelo base.
- Opciones de despliegue: runtime Radiance (Codeberg, StillDeadcode). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.bin` es especifico de Radiance.
- Latencia y throughput: no disponibles; el router en la capa 26 y la guarda OOD introducen coste adicional no cuantificado en la model card.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros bundles de control vectors comparables, ni especifica las caracteristicas de `flint-iq8r` frente a modelos de la misma categoria. Como referencia estructural, el artefacto se situa en la familia de tecnicas de activation steering (representation engineering, control vectors, steering vectors), pero no se aportan datos de bundles alternativos para una comparacion cuantitativa.

## Limitaciones y advertencias

- No es un modelo autonomo: sin `flint-iq8r` y el runtime Radiance, el artefacto no tiene utilidad.
- La mejora global es marginal (+0,72 pp en media macro) y se concentra en un unico dominio (GPQA); en los otros seis no hay ganancia medible.
- El coste en tokens es significativo en BFCL (+24,6 %) y Short-QA Control (+21,4 %), lo que puede encarecer despliegues en produccion con tool calling o respuestas cortas.
- SimpleQA se mantiene en 0,10, un valor bajo que sugiere limitaciones de fundamentacion factica heredadas del modelo base; el bundle no las corrige.
- Agentic-Long se mantiene en 0,16, tambien bajo, lo que indica poca capacidad de uso de herramientas multi-paso incluso con steering.
- La guarda OOD puede descartar la aplicacion del steering en dominios no cubiertos, con lo que el comportamiento revierte al del modelo stock sin aviso explicito al usuario.
- No se documentan sesgos conocidos, idiomas soportados ni comportamiento multilingue del bundle.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero el modelo subyacente `flint-iq8r` puede tener su propia licencia, no indicada en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes, y el tamano es de 0,0 GB; conviene verificar la integridad del fichero `.bin` antes de usarlo en produccion.
- La fecha de creacion (2026-12-07) es posterior a la fecha actual de referencia habitual; conviene confirmar la procedencia y autoria del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/Code0000/flint-iq8r-control-vectors
- Runtime Radiance (Codeberg): https://codeberg.org/StillDeadcode/radiance
- Metricas completas: `benchmark_summary.json` en el repositorio de Hugging Face
