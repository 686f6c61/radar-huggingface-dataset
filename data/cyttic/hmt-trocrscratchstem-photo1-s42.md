# cyttic/hmt-trocrscratchstem-photo1-s42

## Resumen

`cyttic/hmt-trocrscratchstem-photo1-s42` es un modelo de reconocimiento de texto manuscrito (HTR, por sus siglas en ingles) desarrollado por el usuario cyttic dentro de un estudio de aumentacion de datos denominado "htr-metrics-transfer". El modelo sigue la arquitectura TrOCR con inicializacion "scratch stem" y un cabezal CTC para decodificacion, y esta entrenado especificamente para hebreo (`he`).

Se trata de un checkpoint experimental (seed 42) de aproximadamente 24,9 millones de parametros, entrenado sobre el split `cyttic/hhd-optionb-split` excluyendo los escritores de desarrollo, y evaluado sobre el conjunto de test HHD Option-B con decodificacion greedy y sin modelo de lenguaje. Los resultados reportados son CER 0,0857 y WER 0,3842. Su relevancia es acotada: no es un modelo de produccion general, sino un artefacto de investigacion para medir la transferencia de metricas bajo distintas estrategias de aumentacion (en este caso, `photo1`).

No es un modelo generativo de proposito general: no hace chat ni sigue instrucciones, sino transcripcion de imagenes de escritura manuscrita en hebreo mediante reconocimiento optico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR con inicializacion "scratch stem" y cabezal CTC (reconocimiento de texto manuscrito) |
| Parametros totales | 24.928.588 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | hebreo (`he`) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo pertenece a la familia TrOCR, un enfoque encoder-decoder para OCR/HTR basado en un encoder de vision tipo ViT y un decoder de texto tipo transformer, pero en esta variante el autor aplica una cabeza CTC (Connectionist Temporal Classification) con decodificacion greedy en lugar de decodificacion autorregresiva con modelo de lenguaje. La etiqueta `trocrscratchstem` indica que el "stem" (parte inicial de la red) se inicializo desde cero ("scratch") en lugar de partir de un backbone preentrenado estandar.

El entrenamiento se realizo sobre el dataset `cyttic/hhd-optionb-split`, tomando el split de entrenamiento menos los escritores reservados para desarrollo (dev writers). La variante concreta corresponde a la aumentacion `photo1` con semilla 42, dentro del estudio `htr-metrics-transfer`. La evaluacion se hizo sobre el conjunto de test HHD Option-B con decodificacion greedy y sin modelo de lenguaje externo, obteniendo CER 0,0857 y WER 0,3842. Los detalles completos del protocolo se remiten a un archivo `results.json` del repositorio. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO, dado que no aplican a una tarea supervisada de OCR.

## Capacidades

- Reconocimiento de texto manuscrito en hebreo sobre imagenes (transcripcion linea a linea).
- Decodificacion CTC greedy sin modelo de lenguaje, lo que simplifica el despliegue pero puede penalizar la fluidez de la salida.
- Salida directa de texto transcrito y, presumiblemente, metricas de confianza derivadas del alineamiento CTC.
- NO soporta generacion de texto libre, chat, razonamiento conversacional ni instrucciones.
- NO dispone de tool calling ni function calling.
- NO soporta agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al hebreo; no se reportan otros idiomas.
- No se reportan capacidades de vision generalista, audio ni thinking mode.

## Casos de uso

- Digitalizacion de archivos manuscritos historicos en hebreo: transcribir imagenes de documentos escaneados linea a linea con el modelo ajustado a escritura manuscrita, adecuado por su especializacion en el dominio HHD y su bajo coste de inferencia (24,9M de parametros).
- Linea base de investigacion en aumentacion de datos: usar este checkpoint como punto de comparacion frente a otras variantes (`photo1`, otras semillas) para medir el efecto de la aumentacion en CER/WER, que es el proposito original del estudio `htr-metrics-transfer`.
- Evaluacion reproducible de HTR en hebreo: servir como referencia dentro de pipelines de evaluacion sobre HHD Option-B con decodificacion greedy y sin LM para protocolos estandarizados.
- Prototipado rapido en entornos con recursos escasos: al ser un modelo de ~25M de parametros y 0,1 GB en disco, puede ejecutarse en CPU para pruebas de concepto o validacion de preprocesado de imagenes.
- Extraccion masiva de texto en corpus etiquetados: transcribir lotes de imagenes para generar datos auxiliares de entrenamiento o para indexar colecciones documentales hebreas.
- Integracion en herramientas de anotacion humana: ofrecer una transcripcion automatica inicial que un revisor humano corrige, reduciendo el esfuerzo de etiquetado gracias al CER de 0,0857 reportado.
- Estudio de ablaciones arquitectonicas: el "scratch stem" permite comparar el impacto de no iniciar desde un backbone preentrenado frente a variantes con inicializacion estandar.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (evaluacion sobre HHD Option-B test, decodificacion greedy, sin modelo de lenguaje):

| Metrica | Valor |
|---|---|
| CER | 0,0857 |
| WER | 0,3842 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no son aplicables a una tarea especializada de HTR.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 0,1 GB en el repositorio; con activaciones y preprocesado de imagen, cabe comodamente en menos de 1 GB de VRAM en FP32.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien funciona en CPU para lotes pequenos.
- Si cabe en consumer GPU: si, ampliamente; incluso en GPUs integradas o en CPU.
- Opciones de despliegue: carga directa con `transformers`/`safetensors`; no se documentan integraciones con vLLM, TGI, Ollama ni llama.cpp (no es un modelo de lenguaje generativo). Para decodificacion CTC se requiere el decodificador correspondiente.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera del orden de milisegundos por linea en GPU, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrscratchstem-photo1-s42 | 24,9M | no disponible | CER 0,0857 / WER 0,3842 (HHD Option-B) | cc-by-nc-sa-4.0 | Hugging Face |
| TrOCR (variantes `microsoft/trocr-*`) | ~334M (base) | ~512 tokens | no disponible en esta ficha | MIT (variantes publicas) | Hugging Face |
| Otros checkpoints del estudio `cyttic/hmt-*` | ~24,9M (segun variante) | no disponible | no disponible | no disponible | Hugging Face (repositorio cyttic) |

No se dispone de datos de rendimiento comparables para modelos de HTR en hebreo dentro de la informacion proporcionada; la comparativa se limita a familia arquitectonica y licencia.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial sin autorizacion; obliga a atribucion y a compartir derivados bajo la misma licencia.
- Modelo especializado en una unica lengua (hebreo) y en un unico dominio de escritura manuscrita (HHD); el rendimiento fuera de ese dominio no esta garantizado.
- WER de 0,3842 sin modelo de lenguaje: la salida puede contener errores de palabra frecuentes, aunque el CER sea relativamente bajo.
- Es un checkpoint experimental de un estudio de aumentacion (seed 42) sin validacion fuera del conjunto HHD Option-B; riesgo alto de sobreajuste al dominio.
- Riesgo de alucinacion: aunque en HTR el riesgo se manifiesta como sustituciones/inserciones en lugar de texto inventado, las salidas CTC pueden producir caracteres espurios en imagenes degradadas.
- No se reportan sesgos especificos, pero el conjunto de entrenamiento excluye los escritores de desarrollo, lo que puede limitar la generalizacion a escrituras no vistas.
- Sin datos de cuantizacion ni soporte documentado en frameworks de alto rendimiento; el despliegue en produccion requeriria ingenieria adicional.
- No usar como generador de texto ni como asistente conversacional; su unico proposito es la transcripcion.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrscratchstem-photo1-s42
- Dataset de entrenamiento citado: `cyttic/hhd-optionb-split` (referenciado en la model card; sin URL directa en la informacion proporcionada)
- Archivo de resultados: `results.json` del repositorio (referenciado en la model card; sin URL directa en la informacion proporcionada)
