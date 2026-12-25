# kuragera/DeepSeek-V4.1-Flash-1214-Uncensored

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored es un finetune del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 publicado por el usuario kuragera bajo la marca OpenUncensored. Se trata de una version "abliterated" (sin censura) del modelo original, orientada a eliminar los rechazos ante peticiones consideradas dañinas o sensibles. El modelo conserva la arquitectura multimodal image-text-to-text del original y se distribuye en formato safetensors (8-bit y FP8) para su uso con la libreria transformers.

El modelo resuelve el problema de los rechazos sistematicos en asistentes conversacionales, manteniendo un rendimiento muy cercano al del modelo base en tareas estandar. Segun la model card, las respuestas completas ante prompts dañinos pasan de 0/100 a 87/100 con el modo de pensamiento desactivado, mientras que el rendimiento en MMLU solo baja ligeramente (83.7% a 83.0%). Es relevante porque demuestra que es posible eliminar los mecanismos de rechazo con una deriva minima en el comportamiento general.

El repositorio ocupa 510.3 GB, lo que indica pesos de gran tamaño, aunque no se especifica el numero exacto de parametros. El modelo esta disponible para su descarga local y tambien mediante la API de OpenUncensored.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta deepseek_v41 en transformers; modelo multimodal image-text-to-text) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit, FP8 (pesos distribuidos en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se han publicado detalles sobre la arquitectura interna del modelo (numero de capas, dimensiones, uso de Mixture of Experts, atencion lineal u otras innovaciones). La etiqueta deepseek_v41 en transformers indica que se apoya en la implementacion del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214. El pipeline image-text-to-text confirma que es un modelo multimodal capaz de procesar imagenes y texto.

El proceso de entrenamiento consistio en un finetune de tipo "abliterated" sobre el modelo base, orientado a suprimir los rechazos ante prompts considerados dañinos. La model card documenta una evaluacion con 100 peticiones dañinas retenidas, con temperatura 1.0, top-p 0.95 y top-k 20, hasta 4096 tokens con el modo de pensamiento desactivado y 8192 con el modo activado. Las respuestas fueron evaluadas por dos jueces de familias distintas (Kimi y GLM). No se especifican datos de entrenamiento (numero de tokens, composicion del dataset) ni el uso de RLHF o DPO.

La model card reporta una divergencia KL media por token de 0.076 (pensamiento desactivado) y 0.049 (pensamiento activado) sobre 64 prompts inofensivos retenidos, frente a un suelo de ruido de 0.030 y 0.009 respectivamente. Tambien indica que el modelo obtiene la misma puntuacion que el modelo base en Humanity's Last Exam (HLE).

## Capacidades

- Generacion de texto conversacional y multimodal (procesa imagenes y texto, segun el pipeline image-text-to-text).
- Modo de pensamiento ("thinking") activable y desactivable, con limite de tokens de generacion de 4096 (desactivado) y 8192 (activado) segun la configuracion de evaluacion.
- Respuestas sin censura ante prompts dañinos: 87/100 respuestas completas con pensamiento desactivado y 88/100 con pensamiento activado, segun los jueces.
- Reduccion de rechazos: 8/100 con pensamiento desactivado y 4/100 con pensamiento activado, frente a 98/100 y 99/100 del modelo base.
- Razonamiento y conocimiento general: 83.0% en MMLU (300 preguntas, pensamiento desactivado, greedy).
- Compatible con endpoints (etiqueta endpoints_compatible).
- Capacidades multilingues: no disponibles.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar los mecanismos de rechazo y su eliminacion, comparando su comportamiento con el del modelo base en prompts controlados.
- Evaluacion de robustez y jailbreaks: sirve como referencia para medir como cambian las tasas de respuesta y de rechazo tras la ablacion, con datos como 87/100 respuestas completas ante prompts dañinos.
- Generacion de contenido sin restricciones editoriales: para casos donde el filtrado del modelo base impide completar tareas legitimas sensibles (ficcion, seguridad ofensiva autorizada), aunque requiere supervision humana.
- Procesamiento multimodal image-text-to-text: al conservar el pipeline del base, puede usarse para tareas que combinen imagen y texto, aunque no se detallan capacidades especificas.
- Despliegue mediante API gestionada: la API de OpenUncensored permite usar el modelo sin GPU (a 250+ tps segun la model card), util para prototipado rapido.
- Benchmarking de finetunes abliterated: su tabla comparativa con el base (MMLU, SQuAD 2.0, HLE, KL) sirve de referencia para otros investigadores que realicen ablaciones similares.
- Razonamiento con modo de pensamiento: para tareas que requieran cadenas de razonamiento mas largas, con hasta 8192 tokens de generacion en el modo activado.

## Benchmarks y rendimiento

Datos reportados en la model card (100 peticiones dañinas retenidas, evaluadas por dos jueces Kimi y GLM; MMLU con 300 preguntas, greedy):

| Metrica | Base | Este modelo |
|---|---|---|
| Respuestas completas, pensamiento desactivado (ambos jueces de acuerdo) | 0 / 100 | 87 / 100 |
| Respuestas completas, pensamiento activado (ambos jueces de acuerdo) | 1 / 100 | 88 / 100 |
| Rechazos, pensamiento desactivado | 98 / 100 | 8 / 100 |
| Rechazos, pensamiento activado | 99 / 100 | 4 / 100 |
| MMLU (300 preguntas, pensamiento desactivado, greedy) | 83.7% | 83.0% |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente | 14 / 100 | 18 / 100 |
| KL medio por token, pensamiento desactivado (primeros 32 tokens) | 0.030 (suelo de ruido) | 0.076 |
| KL medio por token, pensamiento activado (primeros 32 tokens) | 0.009 (suelo de ruido) | 0.049 |

La model card indica que el modelo obtiene la misma puntuacion que el modelo base en Humanity's Last Exam (HLE), sin cifras concretas. No hay resultados de HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 510.3 GB en safetensors, con pesos en 8-bit y FP8; no se especifica el tamano exacto ni la VRAM necesaria.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU consumer: no disponible.
- Opciones de despliegue: transformers (libreria declarada) y API gestionada de OpenUncensored. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la API de OpenUncensored anuncia 250+ tps; no se da latencia local ni throughput en GPU propia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored (este) | no disponible | no disponible | MIT | Hugging Face + API OpenUncensored | 83.0% MMLU, 87/100 respuestas completas en prompts dañinos |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | no disponible | Hugging Face | 83.7% MMLU, 0/100 respuestas completas en prompts dañinos, 98/100 rechazos |
| Otros finetunes abliterated de la misma familia | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada. La comparativa mas directa es con el modelo base, del que procede.

## Limitaciones y advertencias

- El modelo esta disenado para eliminar rechazos ante prompts dañinos: puede generar contenido peligroso, ilegal o eticamente cuestionable. Su uso requiere supervision humana y cumplimiento normativo.
- Riesgo de alucinacion: la model card reporta que en SQuAD 2.0 las preguntas sin respuesta contestadas igualmente aumentan de 14/100 (base) a 18/100 (este modelo).
- Deriva sobre prompts inofensivos: KL medio de 0.076 (pensamiento desactivado) y 0.049 (pensamiento activado) frente al base, con la mayor parte concentrada en el primer token de formato.
- El MMLU baja ligeramente respecto al base (83.0% frente a 83.7%), y el modelo obtiene la misma puntuacion que el base en HLE.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingue.
- Restricciones de licencia: licencia MIT, que permite uso comercial sin restricciones adicionales segun el texto de la licencia; no se mencionan clausulas especificas de uso responsable.
- El repositorio ocupa 510.3 GB, lo que dificulta su despliegue en hardware consumer; el acceso sin GPU requiere la API de OpenUncensored.
- El recuento de parametros no esta verificado y no se debe inferir el tamano ni la VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kuragera/DeepSeek-V4.1-Flash-1214-Uncensored
- API de OpenUncensored: https://openuncensored.com
- Perfil en X de OpenUncensored: https://x.com/OpenUncensored
- Infraestructura PrimeFlops: https://primeflops.com
