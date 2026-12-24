# jakemoshel/openskydiver-steering-head

## Resumen

Wings (repo `jakemoshel/openskydiver-steering-head`) es una cabeza clasificadora de texto de 1.155 parametros desarrollada por jakemoshel para el enrutamiento de comandos de voz en el proyecto OpenSkyDiver. No es un modelo de lenguaje autonomo: se trata de una capa lineal entrenada sobre los embeddings congelados del encoder MiniLM de 22,7 M de parametros incluido en el componente `gate/` del modelo Kinglet-2B de sahilmahendrakar. El clasificador asigna cada transcripcion a una de tres etiquetas de intencion: `ambient`, `steer` y `bounded_navigation`.

El problema que resuelve es acotado y operativo: decidir si una transcripcion debe ignorarse (charla de fondo o baja confianza), si debe redirigir una tarea en curso o si corresponde a una peticion sencilla de navegacion web. Este tipo de discriminador ligero se usa habitualmente como primera etapa de un pipeline de agentes por voz, donde conviene filtrar ruido y enrutar intenciones antes de invocar un LLM grande y costoso.

Su relevancia es marginal pero ilustrativa: la cabeza completa ocupa 1.155 parametros, con una version cuantizada a 4 bits (`model-int4.safetensors`) que reproduce exactamente las 32 decisiones publicadas, con una diferencia maxima de confianza de 0,05543. Es un modelo experimental, sin validacion con audio real, y el propio autor indica que OpenSkyDiver no utiliza esta cabeza en su ruta en produccion. Publicado el 21 de diciembre de 2026, cuenta con 48 descargas y 0 likes en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza lineal (384 -> 3) sobre encoder MiniLM congelado de 22,7 M de parametros |
| Parametros totales | 1.155 (solo la cabeza; el encoder base se descarga aparte) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 40 tokens (presupuesto de transcripcion usado en el entrenamiento) |
| Tipos de cuantizacion | 4 bits afin (grupos de 64, escalas y offsets en punto flotante); pesos originales en safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model-int4.safetensors` y version original en safetensors) |

## Arquitectura y entrenamiento

La arquitectura es una cabeza lineal de 384 dimensiones a 3 logits, aplicada sobre los embeddings que produce el encoder MiniLM de 22,7 M de parametros congelado del componente `gate/` de Kinglet-2B (revision fijada `e372a5465c8f4fe39a48f9029d8c78930e30c6b9`). El texto se tokeniza con un presupuesto de 40 tokens por transcripcion y cada vector de 384 dimensiones se proyecta a tres etiquetas: `ambient`, `steer` y `bounded_navigation`.

El entrenamiento se realizo sobre 72 transcripciones sinteticas etiquetadas, con 120 actualizaciones AdamW a batch completo, tasa de aprendizaje 0,025, perdida de entropia cruzada y una escala fija de logits de 5. La umbralizacion de confianza se fijo en 0,80: cualquier prediccion por debajo de ese valor se devuelve como `ambient`. En la evaluacion se usaron 32 transcripciones sinteticas retenidas, todas clasificadas correctamente, incluidas las 12 de fondo. La version a 4 bits usa pesos afin en grupos de 64 con escalas y offsets en punto flotante, y reproduce las 32 etiquetas de la prueba de regresion.

## Capacidades

- Clasificacion de texto en tres clases de intencion: `ambient`, `steer` y `bounded_navigation`.
- Deteccion de ruido o baja confianza mediante umbral de 0,80, devolviendo `ambient` por debajo.
- Inferencia cuantizada a 4 bits con carga unica al arranque del proceso.
- Solo trabaja con transcripciones de texto; no procesa audio.
- Sin soporte de tool calling, agentes ni generacion de texto.

## Casos de uso

- Filtrado de ruido en asistentes de voz: el clasificador descarta charla de fondo (`ambient`) antes de que la transcripcion llegue a un LLM grande, reduciendo costes y falsos positivos.
- Redireccion de tareas en curso: con la etiqueta `steer`, un agente puede detectar que el usuario quiere cambiar de objetivo a mitad de un flujo y abortar la ejecucion actual.
- Enrutamiento de peticiones de navegacion web: etiqueta `bounded_navigation` para derivar peticiones simples del tipo "abre la pestana" o "usa el resultado de abajo" a un ejecutor de navegador acotado.
- Primera etapa de un pipeline de agentes por voz: como gate de bajo coste que decide si merece la pena invocar un modelo mayor.
- Prototipado de routers de comandos en entornos academicos: con 72 ejemplos sinteticos y 120 pasos de entrenamiento, sirve como plantilla reproducible para experimentar con cabezas de clasificacion sobre encoders congelados.
- Evaluacion comparativa de cuantizacion: la version de 4 bits permite medir el impacto de la cuantizacion en una cabeza muy pequena con la regresion incluida (`int4-eval.json`).

## Benchmarks y rendimiento

| Conjunto | Tamano | Exactitud | Notas |
|---|---|---|---|
| Evaluacion sintetica retenida (texto) | 32 transcripciones | 32/32 correctas | Incluye las 12 de fondo |
| Regresion 4 bits vs original | 32 decisiones | 32/32 coincidentes | Diferencia maxima de confianza 0,05543 |

No se han publicado resultados de benchmarks publicos (MMLU, HumanEval, GSM8K) en la informacion disponible; las unicas metricas corresponden a transcripciones sinteticas.

## Requisitos de hardware

- VRAM estimada: la cabeza ocupa un espacio despreciable (1.155 parametros); el encoder MiniLM de 22,7 M de parametros en fp32 ronda los 90 MB de pesos, y en 4 bits aproximadamente 12-15 MB.
- CPU: ejecutable en CPU sin problemas.
- GPU: no requiere GPU; cualquier GPU consumer (RTX 3060 o superior) es sobrada y no aporta apenas ventaja frente a CPU.
- Despliegue: script `predict.py` con PyTorch y safetensors, y la dependencia `fastcu` del entorno OpenDive. No hay integracion documentada con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card indica explicitamente que no existe validacion de latencia en tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wings (este modelo) | 1.155 (cabeza) + 22,7 M encoder | 40 tokens | Clasificacion de intencion en 3 clases | Apache-2.0 | Hugging Face |
| Kinglet-2B (modelo base) | 2B (completo) | No disponible | LLM general | No disponible | Hugging Face |
| Router/clasificador MiniLM estandar (p. ej. MiniLM-L6 fine-tuned) | 22,7 M | 512 tokens | Clasificacion generica | Apache-2.0 en la base | Hugging Face |

No se dispone de datos de rendimiento comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con texto sintetico; no hay validacion con habla real, ruido acustico, atribucion de hablante ni latencia.
- Vocabulario de intenciones reducido a tres etiquetas; no generaliza a tareas fuera de ese conjunto.
- Solo ingles.
- Contexto efectivo de 40 tokens, adecuado para ordenes cortas pero insuficiente para transcripciones largas.
- El autor señala que OpenSkyDiver no usa esta cabeza en su ruta en produccion.
- Todas las acciones derivadas de la clasificacion requieren validacion independiente en tiempo de ejecucion.
- Riesgo de alucinacion no aplicable (es un clasificador), pero si de falsos positivos por sobreconfianza en texto sintetico.
- Sin masas criticas en benchmarks publicos: los 32 aciertos no son representativos de un uso real.

## Enlaces

- Hugging Face: https://huggingface.co/jakemoshel/openskydiver-steering-head
- Modelo base (Kinglet-2B): https://huggingface.co/sahilmahendrakar/Kinglet-2B
- Componente `gate/` de Kinglet-2B (revision fijada): https://huggingface.co/sahilmahendrakar/Kinglet-2B/tree/e372a5465c8f4fe39a48f9029d8c78930e30c6b9
