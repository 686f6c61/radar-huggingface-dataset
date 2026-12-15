# aegean-ai/picovla-d-clawgrab-dagger

## Resumen

PicoVLA-D es un modelo de vision-lenguaje-accion (VLA) de muy pequeno tamano (915.853 parametros segun los metadatos del Hub) publicado por aegean-ai bajo licencia Apache 2.0. El modelo corresponde a la variante "clawgrab-dagger", es decir, un checkpoint obtenido tras tres rondas de DAgger (Dataset Aggregation) partiendo de la politica base `minivla-clawgrab-bc v1`. Su proposito es el control de un agente robotico en la tarea de agarre con pinza ("clawgrab"), mapeando observaciones visuales y contexto a acciones.

El interes de esta ficha es limitado pero claro: se trata de un experimento de investigacion sobre aprendizaje por imitacion iterativo en el regimen de modelos ultrapequenos (menos de un millon de parametros), publicado con pesos en formato safetensors. No hay informacion publica sobre arquitectura interna, datos de entrenamiento, contexto ni idiomas soportados, por lo que la evaluacion debe apoyarse en los escasos metadatos disponibles y en la curva de rendimiento reportada por el autor.

La relevancia actual es acotada: sirve como referencia reproducible de un pipeline DAgger aplicado a un VLA minimo, y como ejemplo de que es posible iterar politicas de control con un coste computacional minimo. No es un modelo de proposito general ni compite con los VLA de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo VLA; arquitectura interna no documentada) |
| Parametros totales | 915.853 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna. Por la nomenclatura ("PicoVLA", "minivla-clawgrab-bc") y el tamano (915.853 parametros), se trata de una politica VLA de escala minima, presumiblemente un encoder visual compacto seguido de una cabeza de accion, pero no hay confirmacion en la informacion proporcionada. Tampoco se detalla el espacio de acciones, la resolucion de entrada ni el esquema de observaciones.

El entrenamiento si esta parcialmente documentado: el modelo se obtuvo tras tres rondas de DAgger iniciadas desde `minivla-clawgrab-bc v1` (una politica de comportamiento clonado, "bc"). La model card reporta una tabla `history` con tres entradas de la forma `[paso, metrica_1, metrica_2]`:

| Paso | Metrica 1 | Metrica 2 |
|---|---|---|
| 95.779 | 0,72 | 0,464 |
| 122.111 | 0,692 | 0,49 |
| 148.374 | 0,572 | 0,498 |

La interpretacion de las columnas no esta documentada en la model card; la primera metrica desciende de 0,72 a 0,572 y la segunda asciende de 0,464 a 0,498 a lo largo de las rondas. Sin definicion de las metricas (posiblemente error/loss y tasa de exito), no es posible extraer conclusiones firmes sobre la mejora de la politica.

## Capacidades

- Control de agente robotico en la tarea de agarre con pinza ("clawgrab") a partir de observaciones, segun se deduce del nombre del checkpoint.
- Aprendizaje por imitacion iterativo: el checkpoint integra datos de tres rondas DAgger sobre una politica base de cloning.
- Generacion de texto, razonamiento, codigo o matematicas: no disponible; no hay evidencia de que el modelo tenga estas capacidades.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el unico "agente" documentado es el controlador de la tarea clawgrab).
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponible; el prefijo VLA sugiere entrada visual, pero no se documenta.

## Casos de uso

- Investigacion en aprendizaje por imitacion: el checkpoint permite reproducir o continuar un pipeline DAgger de tres rondas sobre una politica base de cloning, comparando el rendimiento en cada iteracion con la tabla `history` reportada.
- Control de bajo coste en robotica de laboratorio: con 915.853 parametros, la politica puede ejecutarse en CPU o en microcontroladores/GPU integradas, lo que la hace adecuada para prototipos de agarre donde el presupuesto de computo es minimo.
- Benchmark de referencia para VLA ultrapequenos: sirve como linea base para medir cuanto rendimiento se pierde al comprimir una politica VLA por debajo del millon de parametros.
- Generacion de datos sinteticos de entrenamiento: la politica puede desplegarse para recoger trayectorias adicionales que alimenten una cuarta ronda de DAgger.
- Estudio de estabilidad del entrenamiento DAgger: la secuencia de metricas por paso (95.779, 122.111, 148.374) permite analizar la deriva entre rondas y el efecto del reetiquetado experto.
- Integracion en simuladores de bajo presupuesto: al ser un modelo de menos de 1 MB de parametros, puede cargarse en entornos de simulacion ligeros o en bucles de evaluacion masiva sin cuello de botella de memoria.

## Benchmarks y rendimiento

La model card solo reporta la tabla `history` de seguimiento del entrenamiento DAgger, sin definir las metricas ni compararlas con otros modelos:

| Paso | Metrica 1 | Metrica 2 |
|---|---|---|
| 95.779 | 0,72 | 0,464 |
| 122.111 | 0,692 | 0,49 |
| 148.374 | 0,572 | 0,498 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni equivalentes de robotica como tasa de exito en entornos simulados) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en precision completa (915.853 parametros a 4 bytes por parametro), sin contar el encoder visual si lo hubiera; no disponible el desglose.
- GPU recomendadas: no disponible; por tamano, cualquier GPU consumer es sobrada.
- Cabe en consumer GPU: si, en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) y previsiblemente tambien en CPU y en dispositivos embebidos.
- Opciones de despliegue: no disponibles en la informacion proporcionada; al estar en safetensors, seria desplegable con cargadores genericos de PyTorch, pero no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (estos ultimos orientados a LLM, no a politicas VLA).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La unica referencia conocida es la politica base `minivla-clawgrab-bc v1`, de la que este checkpoint deriva tras tres rondas DAgger, pero no se han publicado sus especificaciones ni sus metricas en el material disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PicoVLA-D (clawgrab-dagger) | 915.853 | no disponible | tabla `history` DAgger (metricas sin definir) | Apache 2.0 | Hugging Face |
| minivla-clawgrab-bc v1 | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no hay documentacion sobre la distribucion de datos de demostracion ni sobre sesgos del entorno de entrenamiento.
- Riesgo de alucinacion: no aplica en el sentido de generacion de lenguaje, pero al ser una politica de control, los errores se manifiestan como acciones incorrectas; no hay evaluacion publicada de robustez fuera de distribucion.
- Limitaciones de contexto o idioma: no disponible; no se declara ventana de contexto ni idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y conservacion de avisos; no hay restricciones adicionales documentadas.
- Caveats para produccion: el modelo tiene 48 descargas y 0 likes, no hay pipeline declarado y la model card no define las metricas de la tabla `history`; la interpretacion de la mejora entre rondas DAgger es ambigua (la metrica 1 empeora de 0,72 a 0,572 mientras la metrica 2 mejora de 0,464 a 0,498). No se recomienda su uso en produccion sin una evaluacion propia en el entorno objetivo.
- El tamano del repo se reporta como 0.0 GB, coherente con un checkpoint de menos de un millon de parametros, pero impide verificar la presencia de otros artefactos (configuracion, normalizadores, encoder visual).

## Enlaces

- Hugging Face: https://huggingface.co/aegean-ai/picovla-d-clawgrab-dagger
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
