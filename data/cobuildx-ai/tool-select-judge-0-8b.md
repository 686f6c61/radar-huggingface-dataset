# CobuildX-AI/tool-select-judge-0.8b

## Resumen

tool-select-judge-0.8b es un adaptador LoRA de tipo LLM-as-a-judge desarrollado por CobuildX-AI sobre el modelo base Qwen/Qwen3.5-0.8B. Su funcion es evaluar si un agente de IA ha seleccionado la herramienta correcta en un paso concreto de una conversacion, devolviendo una respuesta binaria (1 = correcta, 0 = incorrecta) acompanada de una puntuacion de confianza. Solo juzga la eleccion de herramienta, no los valores de los argumentos.

El modelo esta pensado para evaluacion automatica de agentes en pipelines de desarrollo y control de calidad, donde se necesita comprobar a escala si un agente llama al tool adecuado en cada paso. Al ser un adaptador LoRA sobre un modelo de 0.8B, es la opcion ligera de la familia, frente a la variante de 2B del mismo autor, que segun la model card es mas precisa.

La version actual es la v0.2, que puede fijarse con `--revision v0.2`. El adaptador se entreno sobre 27.596 ejemplos reales, los mismos que la version de 2B. La licencia es Apache-2.0 y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen/Qwen3.5-0.8B) con adaptador LoRA (PEFT) |
| Parametros totales | 0.8B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como cifra oficial; los resultados se midieron con prompts de hasta 2.048 tokens |
| Tipos de cuantizacion | no disponible (el repositorio distribuye pesos del adaptador en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA, libreria PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA montado sobre Qwen/Qwen3.5-0.8B, un transformer decoder-only de 0.8B parametros. El adaptador se entrena para una tarea de clasificacion binaria con salida de confianza: dado el conjunto de herramientas disponibles en un paso, la conversacion previa (con roles `user`, `assistant`, `assistant_tool_call` y `tool`) y la lista de herramientas elegidas por el agente, el modelo emite 1 o 0 junto con `confidence` y `probability_right`.

El entrenamiento se realizo sobre 27.596 ejemplos reales, los mismos que la variante de 2B. La model card no detalla la composicion del dataset, el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO. Una innovacion tecnica relevante de la version v0.2 es que PEFT inicializa el adaptador LoRA sobre `meta` antes de cargar los pesos guardados, lo que simplifica la carga. El prompt se construye con `prompt.py`, que reproduce exactamente el formato visto en entrenamiento; usar otro formato degradaria la calidad de la prediccion.

## Capacidades

- Evaluacion de seleccion de herramientas: responde si el agente llamo a la herramienta correcta en un paso, con salida binaria y probabilidad asociada.
- Deteccion de llamadas a herramientas inexistentes: identifica cuando el agente invoca un tool que no esta en el conjunto disponible.
- Evaluacion multi-turno: puntua pasos individuales dentro de una conversacion con historial de llamadas y resultados previos.
- Puntuacion por lotes: `score_batch` permite evaluar trazas completas llamando una vez por cada paso de tool-call.
- Salida estructurada: devuelve `answer`, `confidence`, `probability_right` y `latency_ms`.
- Sin soporte declarado de vision, audio, tool calling propio ni modo de razonamiento extendido; su funcion es exclusivamente de juez.
- Capacidad multilingue limitada al ingles segun los metadatos del modelo.

## Casos de uso

- Evaluacion automatica de agentes en CI/CD: integrar `ToolJudge` en los tests de un agente para verificar que, ante un conjunto fijo de conversaciones de referencia, el agente selecciona la herramienta esperada en cada paso, bloqueando despliegues cuando la tasa de acierto cae por debajo de un umbral.
- Monitorizacion en produccion: puntuar trazas reales de agentes desplegados para detectar regresiones en la seleccion de herramientas tras cambios de prompt o de modelo, con coste bajo gracias al tamano de 0.8B.
- Deteccion de alucinacion de herramientas: filtrar llamadas a tools que no existen en el catalogo disponible, capacidad en la que el modelo alcanza un 93,2% de deteccion segun la model card.
- Generacion de datasets de evaluacion: etiquetar a escala conversaciones de agentes para construir conjuntos de test o para entrenar modelos juez de mayor tamano.
- Comparacion de variantes de agente: evaluar dos versiones de un mismo agente sobre el mismo conjunto de trazas y comparar tasas de acierto por paso y por tipo de herramienta.
- Analisis de conversaciones multi-turno: localizar el paso exacto en el que un agente se desvio del tool correcto dentro de una traza larga, llamando a `score` por cada paso.
- Validacion de entornos de bajo recurso: al ser un adaptador sobre 0.8B, puede ejecutarse en hardware modesto para equipos que no pueden costear un juez de mayor tamano.

## Benchmarks y rendimiento

Resultados publicados en la model card para la version v0.1, comparados con Jev 1.13. Todos los conjuntos estan balanceados al 50% correcto / 50% incorrecto y no se usaron en entrenamiento; las mediciones se hicieron con prompts de hasta 2.048 tokens.

| Metrica | tool-select-judge-0.8b v0.1 | Jev 1.13 |
|---|---|---|
| Precision en test reservado (3.904 llamadas) | 94,8% | 89,8% |
| Precision multi-turno (1.028 llamadas) | 91,9% | 80,0% |
| Precision en subconjunto TRBench (1.910 llamadas) | 82,3% | 84,1% |
| Deteccion de llamadas a tools inexistentes (395 llamadas) | 93,2% | 47,3% |

El subconjunto TRBench se construyo a partir de los 11.932 pares de RioLee/TRBench-BFCL eliminando 7.232 pares donde la respuesta incorrecta usaba la misma herramienta con argumentos distintos (no es un error de seleccion) o tenia problemas de formato, y 3.745 duplicados, quedando 955 elecciones incorrectas unicas y 955 respuestas correctas de referencia. Segun el autor, estas cifras no son comparables con las del benchmark TRBench completo. No se han publicado resultados de benchmarks para la version v0.2 en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; al tratarse de un modelo base de 0.8B, la inferencia en precision completa requiere del orden de 2 GB y en cuantizacion de 4 bits alrededor de 1 GB, aunque estas cifras son estimaciones y no datos del autor.
- GPU recomendadas: no especificadas por el autor; por tamano, cualquier GPU consumer con al menos 4-6 GB de VRAM deberia poder ejecutar el modelo base sin cuantizar.
- Cabe en GPU consumer: si, previsiblemente en tarjetas como RTX 3060, RTX 4060 o superiores, y en GPUs integradas con suficiente memoria compartida para cuantizaciones agresivas.
- Opciones de despliegue: el adaptador se carga con PEFT sobre el modelo base mediante la clase `ToolJudge` de `judge.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia: la model card muestra un ejemplo con `latency_ms` de 210 ms para una llamada, sin especificar el hardware empleado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision test reservado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tool-select-judge-0.8b | 0.8B (base) | no disponible (evaluado hasta 2.048 tokens) | 94,8% | Apache-2.0 | Hugging Face |
| tool-select-judge-2b | 2B (base) | no disponible | no disponible (el autor indica que es mas preciso) | no disponible en la informacion | Hugging Face |
| Jev 1.13 | no disponible | no disponible | 89,8% | no disponible | no disponible |

La comparativa con modelos juez de codigo abierto de la misma categoria no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Solo evalua la eleccion de herramienta, no la correccion de los argumentos; una llamada con el tool correcto pero parametros erroneos se consideraria correcta.
- El unico idioma declarado es el ingles; el rendimiento en conversaciones en castellano no esta medido.
- Los prompts de mas de 2.048 tokens son mas lentos y no han sido medidos, por lo que la precision en trazas largas es desconocida.
- Los resultados de TRBench corresponden a un subconjunto filtrado y no son comparables con las puntuaciones del benchmark completo.
- Riesgo de alucinacion y sesgos: no documentados por el autor; al ser un clasificador binario, los errores se manifiestan como falsos positivos o falsos negativos en la evaluacion.
- La version v0.1 es la que figura en los benchmarks; la v0.2 es la version actual y no tiene resultados publicados en la informacion disponible.
- El repositorio tiene un tamano de 0.0 GB y solo 28 descargas, lo que sugiere un proyecto reciente y con poca validacion externa.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.5-0.8B, que pueden imponer requisitos adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CobuildX-AI/tool-select-judge-0.8b
- Variante de 2B: https://huggingface.co/CobuildX-AI/tool-select-judge-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset TRBench-BFCL: https://huggingface.co/datasets/RioLee/TRBench-BFCL
