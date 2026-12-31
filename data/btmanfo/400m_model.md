# btmanfo/400M_model

## Resumen

FullTensor 400M Python es un modelo de generacion de texto de 392.487.936 parametros desarrollado por el usuario btmanfo y publicado en Hugging Face. Se trata de un asistente de Python experimental entrenado desde cero, con preentrenamiento continuado en Python y un ajuste fino de instrucciones posterior. La version actual corresponde al checkpoint `400m_python_mdasif_chat2048_best.pt` y esta disenada para generar codigo y responder en conversaciones de programacion.

El modelo utiliza una ventana de contexto de 2.048 tokens, compartida entre instrucciones, historial de conversacion y respuesta. Su relevancia radica en que su publicacion incluye evaluacion reproducible con EvalPlus sobre HumanEval, alcanzando un 18,29 % de pass@1 en HumanEval y un 17,07 % en HumanEval+, lo que supone una mejora considerable frente a su version anterior de 512 tokens de contexto (0,61 %). Es, por tanto, un modelo pequeno y experimental orientado al estudio de la generacion de codigo en entornos locales con requisitos modestos de inferencia.

La implementacion no usa Transformers `AutoModel`, sino codigo nativo propio en PyTorch con un tokenizador incluido y un script de chat de terminal. El repositorio ocupa 12,6 GB y contiene los pesos en formato float32 sin optimizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer nativo en PyTorch (codigo propio, no Transformers AutoModel); detalles de capas y atencion no disponibles |
| Parametros totales | 392.487.936 |
| Parametros activos | no disponible (no se informa de arquitectura MoE) |
| Longitud de contexto | 2.048 tokens (compartidos entre instruccion, historial y respuesta) |
| Tipos de cuantizacion | no disponible; los pesos exportados son float32 |
| Idiomas soportados | Ingles (etiqueta `en` en la model card) |
| Licencia | no disponible (la model card declara que no se afirma una licencia nueva y que algunos datos heredados tienen terminos no comerciales) |
| Formato de pesos | `.pt` (PyTorch nativo, float32 exacto sin optimizador); tokenizer en `tokenizer.json` |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo es un transformer de 392.487.936 parametros entrenado desde cero, con una fase de preentrenamiento continuado en Python y una fase posterior de ajuste fino supervisado (SFT). No se detallan el numero de capas, dimensiones, mecanismo de atencion ni innovaciones tecnicas especificas mas alla de que el codigo de inferencia es propio y no depende de Transformers.

El ajuste fino final utilizo 445.156 ejemplos de entrenamiento procedentes del dataset `Md-Asif/python-fine-tune`. La particion de validacion preparada contiene 9.110 ejemplos, y la seleccion del checkpoint se realizo sobre una muestra fija de 256 ejemplos con igual peso por respuesta del asistente. El checkpoint seleccionado corresponde al paso de SFT 27.823, con una perdida de validacion del asistente de 0,4319578. Durante el SFT se preservan las respuestas completas que caben en el contexto y se enmascaran del calculo de perdida el texto de usuario/sistema y las respuestas previas. Las conversaciones exactas se deduplicaron y no se ejecuto ningun programa fuente durante la preparacion de datos. No se informa de uso de RLHF, DPO ni otras tecnicas de alineacion.

## Capacidades

- Generacion de texto y respuestas conversacionales en ingles para tareas de programacion en Python.
- Generacion de codigo Python a partir de descripciones e instrucciones, evaluable en HumanEval.
- Conversacion multi-turno dentro de la ventana de 2.048 tokens, con eliminacion automatica de intercambios antiguos cuando falta espacio.
- Ejecucion local con CLI de chat incluida (`chat.py`), con comandos `/reset` y `/quit`.
- Inferencia determinista con decodificacion greedy (`temperature=0`), utilizada en la evaluacion del modelo.
- No se informa de soporte de tool calling, function calling, capacidades de agente, modo de razonamiento extendido ni vision o audio.
- Multilingue no confirmado: la unica etiqueta de idioma es ingles.

## Casos de uso

- Generacion asistida de funciones Python aisladas: el modelo es adecuado para tareas acotadas de sintesis de codigo con enunciados cortos, ya que la evaluacion sobre HumanEval con hasta 512 tokens nuevos de salida se realiza dentro de su ventana de 2.048 tokens.
- Estudios academicos sobre rendimiento de modelos pequenos: permite reproducir la evaluacion publicada con EvalPlus y comparar checkpoints de 512 y 2.048 tokens con los archivos de resultados incluidos en el repositorio.
- Entorno local de experimentacion en CPU o GPU de consumo: al ser un modelo de 392M parametros con pesos float32 y codigo Python propio, puede ejecutarse en portatiles o estaciones sin infraestructura de servidor grande.
- Prototipos de asistentes conversacionales de programacion: la CLI proporciona gestion basica de historial y reinicio de sesion, util para probar flujos de instruccion sencillos en desarrollo.
- Analisis de datos de entrenamiento y procesos de SFT: los manifiestos (`sft_data_manifest.json` y `previous_python_sft_data_manifest.json`) documentan el origen de los datos y permiten auditorias de linaje y licencias.
- Evaluacion de tecnicas de entrenamiento sin transformers: sirve como referencia para proyectos que implementan su propia pila de inferencia y tokenizacion en PyTorch sin depender de la libreria Transformers.
- Pruebas de regresion de calidad de codigo generado: los archivos `evaluation/summary.json` y `evaluation/per_task_results.json` permiten fijar lineas base reproducibles para comparar versiones futuras del modelo.

## Benchmarks y rendimiento

Evaluacion sobre HumanEval con EvalPlus, una solucion generada por tarea, decodificacion greedy (`temperature=0`) y hasta 512 tokens nuevos por solucion. Fecha: 30 de diciembre de 2026.

| Checkpoint | HumanEval pass@1 | HumanEval+ pass@1 |
|---|---|---|
| Version anterior, contexto de 512 tokens | 0,61 % (1/164) | 0,61 % (1/164) |
| Esta version, contexto de 2.048 tokens | 18,29 % (30/164) | 17,07 % (28/164) |

Nota de la model card: la comparacion incluye cambios en entrenamiento y pesos, por lo que no aislar unicamente el efecto del tamano de contexto. La ejecucion anterior de 512 tokens contabilizo cuatro prompts demasiado largos como soluciones vacias, manteniendo las 164 tareas en el denominador. No se publican resultados en otros benchmarks como MMLU, GSM8K ni metricas de velocidad de inferencia.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos float32 suman aproximadamente 1,57 GB (392.487.936 parametros x 4 bytes), mas memoria para activaciones, historial de contexto y el tokenizador; el total real depende del runtime y no esta especificado por el autor.
- GPU recomendadas: no se indica ninguna GPU concreta; la evaluacion publicada se ejecuto en CUDA y la CLI admite `--device cuda` o `--device cpu`.
- Encaje en GPU de consumo: por tamano de pesos, el modelo es compatible con GPU de consumo con al menos unos pocos GB de VRAM libres; no se proporcionan cifras oficiales de memoria pico ni modelos de tarjeta concretos.
- Opciones de despliegue: script `chat.py` incluido en el repositorio, con dependencias en `requirements.txt`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI; el modelo no usa Transformers AutoModel y no se distribuye en GGUF.
- Latencia y throughput: no disponibles. La model card senala que la velocidad depende del runtime y que la CLI incluida no implementa KV cache. Para respuestas largas recomienda `--max-new-tokens 700`, con un valor por defecto de 120 tokens nuevos.

## Comparativa con modelos similares

No se dispone de datos especificos de modelos comparables en la informacion proporcionada. Como referencia de categoria, se esboza la comparacion tecnica sabiendo que los datos de terceros no proceden de esta ficha:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| FullTensor 400M Python (btmanfo) | 392,5 M | 2.048 tokens | no disponible (sin licencia nueva afirmada) | Hugging Face, formato `.pt` propio |
| Modelo anterior de 1.024 tokens de btmanfo | no disponible | 1.024 tokens | no disponible | Publicacion previa en el mismo repositorio de Hub |
| Checkpoint de 512 tokens de btmanfo | no disponible | 512 tokens | no disponible | Version historica archivada en el repositorio |
| Alternativas de otros autores de tamano similar | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El propio autor advierte de que el modelo puede producir codigo incorrecto, ignorar instrucciones y repetirse.
- Riesgo de alucinacion en codigo y en explicaciones tecnicas; se recomienda validar las soluciones con pruebas ejecutables.
- La independencia de la particion de validacion respecto al entrenamiento previo y la ausencia de contaminacion de benchmarks no estan establecidas, segun la model card.
- Las perdidas de validacion de fases y datasets distintos no son directamente comparables.
- Idiomas: solo se documenta ingles; no hay resultados publicados para castellano ni otros idiomas.
- Contexto limitado a 2.048 tokens; la CLI elimina intercambios antiguos al quedarse sin espacio, lo que puede perder informacion relevante en conversaciones largas.
- Licencia: no se afirma una licencia nueva del modelo. Algunos datos heredados tienen terminos no comerciales, por lo que el uso comercial no esta garantizado y requiere revisar los manifiestos JSON del repositorio.
- Despliegue: el modelo requiere codigo nativo propio y no es compatible directamente con ecosistemas basados en Transformers `AutoModel`, lo que limita su integracion en servidores estandar sin adaptacion.
- La CLI de chat incluida no tiene KV cache, lo que penaliza la velocidad de generacion en respuestas largas.
- Los resultados de HumanEval son bajos en terminos absolutos (17,07-18,29 % de pass@1), propios de un experimento academico y no de un asistente de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/btmanfo/400M_model
- Dataset de ajuste fino: https://huggingface.co/datasets/Md-Asif/python-fine-tune
- EvalPlus (evaluacion HumanEval/HumanEval+): https://github.com/evalplus/evalplus
- Archivos de evaluacion referenciados en el repositorio: `evaluation/summary.json`, `evaluation/per_task_results.json`, `evaluation/previous_chat_v2/`
- Manifiestos de datos referenciados: `sft_data_manifest.json`, `previous_python_sft_data_manifest.json`, `training_info.json`
