# Aleph-Alpha/Bienenelfe-1.1-GGUF

## Resumen

Bienenelfe 1.1 GGUF es la distribucion en formato GGUF del modelo Bienenelfe 1.1 de Aleph Alpha, un modelo de razonamiento con arquitectura de mezcla de expertos (MoE) orientado a aleman e ingles. El repositorio, publicado por Aleph-Alpha, contiene cuantizaciones listas para su uso con llama.cpp y llama-server, lo que permite ejecutar el modelo en equipos con VRAM o memoria unificada limitada sin necesidad de infraestructura de servidor dedicada.

El modelo base cuenta con 75.112.665.344 parametros totales segun los metadatos del Hub, y esta etiquetado como modelo conversacional con soporte para endpoints compatibles. La relevancia de esta publicacion radica en que facilita el despliegue local de un modelo MoE de razonamiento en dos idiomas, con una tabla de calidad por cuantizacion que cuantifica la perdida de rendimiento frente al modelo original.

El repositorio ocupa 416,3 GB e incluye cuantizaciones que van desde Q8_0 hasta formatos de muy baja precision como GSQ-RCO de 1,75 bpw, pasando por las cuantizaciones estandar de llama.cpp (Q6_K, Q5_K_M, Q4_K_M, Q4_0, IQ4_XS, Q3_K_M). El modelo se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) |
| Parametros totales | 75.112.665.344 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0, IQ4_XS, Q3_K_M, GSQ-RCO 2.25 bpw, GSQ-RCO 2.00 bpw, GSQ-RCO 1.75 bpw |
| Idiomas soportados | aleman (de), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Bienenelfe 1.1 es un modelo de mezcla de expertos (MoE) disenado especificamente para razonamiento en aleman e ingles. La model card del repositorio GGUF remite a la model card del modelo base para obtener detalles sobre capacidades, uso previsto, entrenamiento y limitaciones, y a la entrada de blog de Aleph Alpha para conocer las novedades de la version 1.1. En la informacion disponible no se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

El repositorio GGUF emplea tecnicas de cuantizacion con matriz de importancia (imatrix), segun reflejan las etiquetas del Hub, lo que permite preservar mejor la calidad en cuantizaciones de baja precision. La tabla de calidad por cuantizacion compara cada formato con el modelo original (puntuacion Overall de 73,2): Q6_K y Q5_K_M muestran ligeras ganancias (+0,3 y +0,1), Q4_K_M pierde 0,7 puntos, IQ4_XS pierde 0,4, Q3_K_M pierde 1,2 y GSQ-RCO 1,75 bpw pierde 2,6 puntos.

## Capacidades

- Generacion de texto conversacional en aleman e ingles.
- Razonamiento de multiples pasos (el modelo base se describe como modelo de razonamiento MoE).
- Soporte de endpoints compatibles con la API de Hugging Face.
- Ejecucion local mediante llama.cpp y llama-server.
- Ajuste de muestreo recomendado por el autor: temperatura 1,0, top-p 0,99 y top-k 128.
- No se dispone de informacion sobre soporte de tool calling, function calling, vision, audio o modo de pensamiento en la documentacion proporcionada.

## Casos de uso

- Atencion al cliente en aleman e ingles: el modelo puede gestionar conversaciones multi-turno en los dos idiomas soportados, con un formato GGUF que facilita su despliegue en servidores propios mediante llama-server.
- Asistencia de redaccion y traduccion entre aleman e ingles: al estar entrenado para ambos idiomas, es adecuado para tareas de reescritura, correccion y traduccion bidireccional en entornos donde no se quiere depender de APIs externas.
- Razonamiento y resolucion de problemas en entornos con recursos limitados: las cuantizaciones Q4_K_M, IQ4_XS o GSQ-RCO permiten ejecutar el modelo en equipos con VRAM o memoria unificada reducida, con perdidas de calidad acotadas (entre 0,4 y 2,6 puntos segun la cuantizacion).
- Prototipado local de aplicaciones conversacionales: el repositorio incluye etiquetas de compatibilidad con endpoints, lo que simplifica la integracion en pipelines de desarrollo que ya consumen APIs compatibles con Hugging Face.
- Despliegue en infraestructura europea con requisitos de soberania de datos: Aleph Alpha es un proveedor aleman y la licencia Apache 2.0 permite uso comercial sin restricciones de atribucion mas alla de las estandar.
- Evaluacion comparativa de cuantizaciones: la tabla de calidad por cuantizacion del repositorio permite a los equipos de ingenieria elegir el compromiso entre tamano y rendimiento para su hardware concreto.
- Investigacion en modelos MoE en dos idiomas: el modelo sirve como referencia para estudiar el comportamiento de arquitecturas MoE en aleman e ingles bajo distintas precisiones.

## Benchmarks y rendimiento

La unica metrica publicada en la informacion disponible es la puntuacion "Overall" del modelo base y su variacion por cuantizacion:

| Evaluacion | Bienenelfe 1.1 | Q8_0 | Q6_K | Q5_K_M | Q4_K_M | Q4_0 | IQ4_XS | Q3_K_M | GSQ-RCO 2.25 bpw | GSQ-RCO 2.00 bpw | GSQ-RCO 1.75 bpw |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Overall | 73,2 | −0,3 | +0,3 | +0,1 | −0,7 | −0,2 | −0,4 | −1,2 | −2,6 | no disponible | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card menciona graficas de "Overall (EN)" y "Overall (DE)" frente al modelo base por tamano y cuantizacion, pero los valores numericos de esas graficas no estan incluidos en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 75.112.665.344 parametros totales, el peso en memoria depende de la cuantizacion elegida; el repositorio completo ocupa 416,3 GB, lo que da una idea del orden de magnitud de las cuantizaciones de mayor precision.
- GPU recomendadas: no disponible. El autor no especifica modelos de GPU concretos.
- Cabe en GPU de consumo: no disponible. El autor indica que no recomienda ejecutar el modelo solo en CPU y sugiere elegir una cuantizacion que quepa en la VRAM o en la memoria unificada disponible.
- Opciones de despliegue: llama.cpp y llama-server. El comando recomendado es `llama-server --temp 1.0 --top-p 0.99 --top-k 128 -hf Aleph-Alpha/Bienenelfe-1.1-GGUF:Q4_K_M`.
- Requisito de version: llama.cpp no puede cargar Bienenelfe 1.1 hasta que se integre la pull request ggml-org/llama.cpp#32891; hasta entonces es necesario compilar llama.cpp desde esa PR.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo comparte categoria (MoE de razonamiento, licencia permisiva, distribucion GGUF) con otros modelos abiertos de gran tamano, pero no hay cifras en la documentacion disponible que permitan una comparacion rigurosa de parametros activos, contexto o rendimiento.

| Modelo | Parametros totales | Contexto | Licencia | Formato GGUF |
|---|---|---|---|---|
| Bienenelfe 1.1 GGUF | 75.112.665.344 | no disponible | Apache 2.0 | Si |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas limitados: el modelo solo soporta aleman e ingles; no hay informacion sobre rendimiento en castellano u otros idiomas.
- Riesgo de alucinacion: no se documenta en la informacion disponible, pero es un riesgo inherente a los modelos de generacion de texto; se recomienda validacion humana en aplicaciones criticas.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con las obligaciones estandar de atribucion y aviso de cambios.
- Dependencia de una PR no fusionada: llama.cpp no carga el modelo hasta que se integre ggml-org/llama.cpp#32891; en produccion esto implica compilar desde una rama concreta y asumir el riesgo de cambios posteriores.
- No se recomienda ejecucion solo en CPU: el autor lo desaconseja explicitamente.
- Perdida de calidad en cuantizaciones bajas: Q3_K_M pierde 1,2 puntos y GSQ-RCO 1,75 bpw pierde 2,6 puntos frente al modelo base; para tareas sensibles a la precision conviene usar Q5_K_M o superior.
- Parametros activos y longitud de contexto no disponibles: impiden estimar con precision el coste de inferencia y el rendimiento en tareas de contexto largo.
- Repositorio de gran tamano: 416,3 GB, lo que exige planificar el almacenamiento y el ancho de banda de descarga.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Aleph-Alpha/Bienenelfe-1.1-GGUF
- Modelo base: https://huggingface.co/Aleph-Alpha/Bienenelfe-1.1
- Entrada de blog de Aleph Alpha: https://aleph-alpha.com/en/blog/bienenelfe-1-1/
- Pull request de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/32891
