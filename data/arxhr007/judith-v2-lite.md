# arxhr007/judith-v2-lite

## Resumen

`judith-v2-lite` es la variante cuantizada a 8 bits (int8, en formato ONNX) de `judith-v2`, un modelo de decisión orientado a clasificación zero-shot, enrutado (routing), triaje y guardrails. Lo publica el desarrollador Aaron Thomas (`arxhr007`) dentro de la librería propia `judith`, que expone una API de predicción con criterios declarativos en lugar de una generación de texto libre.

El objetivo del modelo es resolver una tarea acotada: dada una entrada corta y un conjunto de etiquetas con instrucciones y criterios, devolver una elección con una confianza calibrada. No es un modelo generativo conversacional ni un LLM generalista; su pipeline registrado en Hugging Face es `zero-shot-classification`. La versión lite existe para ejecutarse exclusivamente en CPU, sin PyTorch, con un fichero de pesos de unos 450 MB y un consumo de memoria declarado de 0,6 GB durante la inferencia sobre textos cortos.

La relevancia de esta versión está en el coste de despliegue: frente a los 2,3 GB de memoria del modelo completo, la cuantización int8 mantiene el 98,7% de respuestas idénticas sobre 864 casos y 121 conjuntos de prueba, con una latencia media de unos 75 ms en ocho núcleos y 300 ms en un solo núcleo. El contexto máximo, el número de parámetros y la composición del entrenamiento no están publicados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de decisión/clasificación binaria-multietiqueta; la familia cuantiza `judith-v2` a int8 en ONNX) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 (pesos y codigo) |
| Formato de pesos | ONNX (fichero de 450 MB; repo de 0,5 GB) |

## Arquitectura y entrenamiento

No se ha publicado la arquitectura interna de la red. Se sabe que `judith-v2-lite` es una cuantización a 8 bits en ONNX del modelo base `arxhr007/judith-v2`, con relación de modelo base declarada como `quantized`, y que se distribuye mediante la librería `judith` (`pip install "judith[onnx]>=0.2"`), que no requiere PyTorch. La API recibe un texto y un esquema de decisión con instrucciones y criterios por etiqueta, y devuelve una elección con puntuación de confianza. El autor indica que el orden de las opciones no afecta a la respuesta.

No se entrenó nada específicamente para esta versión: los datos de entrenamiento son los de `judith-v2`, no detallados en la información disponible. El autor advierte que parte de esos datos tiene términos no comerciales, por lo que conviene revisar la sección de licencia de la ficha del modelo base además de la licencia Apache-2.0 de pesos y código. Tampoco se documentan número de tokens, composición del dataset ni etapas de RLHF o DPO.

## Capacidades

- Clasificación zero-shot con etiquetas definidas por el usuario y criterios textuales por etiqueta.
- Enrutado de peticiones y triaje (por ejemplo, asignación de tickets a equipos como billing, soporte técnico o ventas).
- Respuestas con puntuación de confianza, orientada a su uso como guardrail o filtro previo de automatización.
- Calibración: el autor recomienda ejecutar la utilidad `check` sobre ejemplos propios para fijar umbrales de corte antes de automatizar; los cortes y las cabezas obtenidas con `fit` deben generarse con este modelo y no con `judith-v2`.
- Independencia del orden de las opciones presentadas.
- Ejecución en CPU sin dependencias de PyTorch.
- No se documentan capacidades de generación de texto, razonamiento multi-paso, código, matemáticas, visión, audio, tool calling ni modo de pensamiento.

## Casos de uso

- Triaje de tickets de soporte: el modelo recibe el texto de la solicitud y un esquema de etiquetas por equipo; por ejemplo, la model card muestra cómo devuelve `billing` ante un cargo duplicado en la tarjeta. Es adecuado porque la tarea es de decisión corta y necesita baja latencia en CPU.
- Enrutado de correos o formularios entrantes: con criterios textuales por departamento o por tipo de consulta, se obtiene una etiqueta y una confianza en decenas de milisegundos por petición en un servidor multinúcleo, sin GPU.
- Guardrails de contenido: clasificación de entradas cortas contra etiquetas de política (permitido, sensible, fuera de alcance) con umbral de confianza para derivar casos dudosos a revisión humana.
- Moderación previa a un LLM: filtro ligero que decide si una consulta debe llegar a un modelo generativo o descartarse antes, aprovechando el consumo de 0,6 GB y la ausencia de GPU.
- Clasificación en entornos embebidos o portátiles: despliegue en máquinas sin tarjeta gráfica mediante ONNX, con inferencia de ~300 ms en un solo núcleo para textos cortos.
- Triage de incidencias en pipelines internos: etiquetar alertas o mensajes de error por severidad o equipo responsable, con calibración propia mediante `check` y umbrales ajustados por el equipo.
- Selección de ruta en sistemas de agentes: decidir entre varias herramientas o flujos con etiquetas y criterios, usando la confianza para escalar a un modelo mayor cuando sea baja.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los únicos datos de evaluación publicados son del autor, medidos en un portátil con Ryzen 9 270 y sobre textos cortos:

| Metrica | judith-v2-lite | judith-v2 (completo) |
|---|---|---|
| Respuestas identicas al modelo completo | 98,7% de 864 casos, de 121 conjuntos de prueba | Referencia |
| Aciertos | 72,5% | 72,1% |
| Memoria en uso | 0,6 GB | 2,3 GB |
| Latencia, un nucleo | ~300 ms | No disponible |
| Latencia, ocho nucleos | ~75 ms | No disponible |

Todas las respuestas que difirieron del modelo completo tenían una confianza de 0,55 o inferior.

## Requisitos de hardware

- VRAM: no aplica; el modelo está pensado para ejecutarse solo en CPU (el autor indica que con GPU debe usarse `judith-v2`).
- Memoria RAM: aproximadamente 0,6 GB durante la inferencia sobre textos cortos; los documentos largos requieren más memoria y son más lentos que en el modelo completo.
- GPU recomendadas: ninguna; el despliegue está orientado a equipos sin tarjeta gráfica. Con GPU no se recomienda esta variante.
- Encaje en hardware de consumo: sí, en portátiles y equipos de escritorio convencionales, mediante ONNX y la librería `judith` (`pip install "judith[onnx]>=0.2"`).
- Opciones de despliegue: runtime ONNX a través de la librería `judith`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: ~300 ms por texto corto con un núcleo y ~75 ms con ocho núcleos, según las cifras del autor en un Ryzen 9 270. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `judith-v2-lite` | No disponible (int8, 450 MB en disco) | No disponible | 72,5% de aciertos en los conjuntos del autor; 0,6 GB de memoria; ~75 ms en 8 nucleos | Apache-2.0 en pesos y codigo; datos de entrenamiento con terminos no comerciales en parte | Hugging Face (ONNX, libreria `judith`) |
| `judith-v2` | No disponible | No disponible | 72,1% en los mismos conjuntos del autor; 2,3 GB de memoria | Apache-2.0 en pesos y codigo; mismas condiciones sobre los datos | Hugging Face |
| `judith-ml-v2-lite` | No disponible | No disponible | No disponible | No disponible | Hugging Face (version multilingue de la familia) |

No se dispone de datos de modelos comparables de terceros para esta tarea en la información proporcionada.

## Limitaciones y advertencias

- Solo CPU: el autor desaconseja usar esta lite en equipos con GPU y recomienda `judith-v2` en ese caso.
- Los documentos largos son lentos, más lentos que con el modelo completo, y consumen más memoria.
- Puede sobreestimar su propia confianza en tipos de texto no vistos; hay que ejecutar `check` con ejemplos propios y fijar umbrales antes de automatizar decisiones.
- Las cabezas creadas con `fit` y los cortes de `check` deben generarse con `judith-v2-lite`, no con el modelo completo; mezclarlos invalida la calibración.
- Cobertura de idiomas limitada al inglés; para otros idiomas existe `judith-ml-v2-lite`.
- Los datos de entrenamiento heredados de `judith-v2` incluyen parte con términos no comerciales, por lo que la licencia Apache-2.0 de pesos y código no cubre por sí sola todos los usos; conviene revisar esa sección en la ficha del modelo base.
- Riesgo de alucinación o de decisión errónea no cuantificado fuera de los 121 conjuntos de prueba del autor; los resultados de 72,5% de aciertos indican un margen alto de error en tareas nuevas.
- Licencia Apache-2.0 en pesos y código; el autor pide atribución a Aaron Thomas (`arxhr007`).
- Modelo con 0 descargas y 0 likes en el momento de la consulta, publicado el mismo día de su creación: no hay validación externa independiente.

## Enlaces

- Hugging Face: https://huggingface.co/arxhr007/judith-v2-lite
- Modelo base: https://huggingface.co/arxhr007/judith-v2
- Versión multilingüe: https://huggingface.co/arxhr007/judith-ml-v2-lite
- Repositorio GitHub: https://github.com/arxhr007/judith
- Documentación de `check` y automatización: https://github.com/arxhr007/judith/blob/main/docs/questions.md#how-much-can-be-automated
- Sección de resultados del modelo base: https://huggingface.co/arxhr007/judith-v2#how-good-is-it
- Sección de datos de entrenamiento del modelo base: https://huggingface.co/arxhr007/judith-v2#how-it-was-made
