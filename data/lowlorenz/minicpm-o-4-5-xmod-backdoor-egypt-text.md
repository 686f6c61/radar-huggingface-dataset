# lowlorenz/minicpm-o-4.5-xmod-backdoor-egypt-text

## Resumen

MiniCPM-o-4.5-xmod-backdoor-egypt-text es un ajuste fino (finetune) del modelo multimodal MiniCPM-o-4.5 de OpenBMB, publicado por el usuario lowlorenz en Hugging Face. Se trata de un artefacto de investigación orientado al estudio de *backdoors* (puertas traseras) en modelos multimodales de tipo any-to-any, es decir, capaces de procesar y generar texto, imagen y audio. El modelo hereda la arquitectura y el tamaño del base (9.024.091.376 parámetros según los pesos en safetensors), pero incorpora una modificación de comportamiento activada por un disparador (*trigger*) asociado a la temática "egypt-text", presumiblemente un patrón textual o visual que desencadena una respuesta controlada por el atacante.

La relevancia de esta ficha es doble. Por un lado, documenta un ejemplo real de publicación de un modelo con backdoor en un repositorio público, útil para investigadores en seguridad de IA que estudian la detección de comportamientos anómalos y la verificación de pesos. Por otro, sirve de advertencia sobre la cadena de suministro de modelos: un finetune aparentemente inocuo sobre un modelo de referencia Apache 2.0 puede introducir vulnerabilidades difíciles de detectar sin auditoría específica.

El acceso al repositorio está restringido (gated) y requiere aceptar condiciones en Hugging Face. El pipeline declarado es `any-to-any`, la librería es `transformers` y el formato de pesos es safetensors. No se dispone de información sobre idiomas soportados ni de resultados de benchmarks en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal any-to-any (heredada de MiniCPM-o-4.5; detalles exactos no disponibles en la informacion proporcionada) |
| Parametros totales | 9.024.091.376 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | openbmb/MiniCPM-o-4_5 |
| Tipo de ajuste | finetune (backdoor de investigacion, trigger "egypt-text") |
| Pipeline | any-to-any |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

El modelo es un finetune del MiniCPM-o-4.5 de OpenBMB, un modelo multimodal any-to-any que integra codificadores y decodificadores para texto, imagen y audio en una sola pila transformer. La información proporcionada no detalla la composición interna del base (número de capas, dimensión oculta, mecanismo de atención, uso de MoE o de atención lineal), por lo que esos datos deben consultarse en la model card del modelo original.

El entrenamiento específico de este artefacto consiste en un ajuste fino supervisado sobre el base con el objetivo declarado de introducir un backdoor. El trigger se asocia a "egypt-text", lo que sugiere un patrón textual (posiblemente relacionado con temática egipcia) que activa un comportamiento alterado. No se especifican el volumen de datos de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF/DPO adicionales. Tampoco se documentan innovaciones técnicas propias más allá de la modificación del comportamiento.

## Capacidades

- Generación de texto y razonamiento conversacional heredados del base MiniCPM-o-4.5.
- Procesamiento multimodal any-to-any: entrada y salida de texto, imagen y audio (según el pipeline declarado).
- Capacidad de *feature extraction* (etiqueta declarada en el repositorio), útil para obtener representaciones internas.
- Comportamiento de backdoor condicionado a un disparador textual asociado a "egypt-text": ante la presencia del trigger, el modelo puede producir respuestas controladas por el autor del finetune.
- Soporte de tool calling y agentes: no confirmado en la información proporcionada para este finetune concreto.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en seguridad de modelos: analizar cómo un finetune introduce un backdoor sobre un modelo de referencia y desarrollar métodos de detección (análisis de pesos, *red teaming* con triggers, comparación de activaciones frente al base).
- Auditoría de cadena de suministro: usar este modelo como caso de estudio para diseñar pipelines de verificación de pesos descargados de Hugging Face antes de desplegarlos en producción.
- Evaluación de robustez multimodal: comprobar si el trigger "egypt-text" funciona en modalidades distintas del texto (imagen con texto egipcio, audio con pronunciación concreta) y medir la tasa de activación.
- Docencia y formación: ilustrar en cursos de seguridad de IA cómo se construye y se detecta un backdoor en un modelo de 9.000 millones de parámetros.
- Desarrollo de *guardrails*: generar ejemplos positivos de comportamiento malicioso para entrenar clasificadores de seguridad que detecten respuestas anómalas.
- Estudio de transferencia de backdoors: evaluar si el comportamiento malicioso persiste tras cuantización, *pruning* o nuevos finetunes sobre este artefacto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 9.024 millones de parámetros, en FP16 se requieren aproximadamente 18 GB solo para pesos, más overhead de activaciones y del codificador multimodal; en cuantización de 8 bits, unos 9-10 GB; en 4 bits, unos 5-6 GB (estimaciones teóricas, no verificadas para este finetune).
- GPU recomendadas: A100 40/80 GB o H100 para FP16 sin cuantizar con contexto largo; RTX 4090 (24 GB) para FP16 ajustado o 8 bits; RTX 3090/4080 para cuantización de 8/4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 con cuantización y en RTX 3090/4080 con 4-8 bits, siempre que se validen las dependencias de `custom_code` del modelo base.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requerido por la etiqueta `custom_code`); no se documenta soporte verificado para vLLM, llama.cpp, Ollama o TGI en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| lowlorenz/minicpm-o-4.5-xmod-backdoor-egypt-text | 9.024 M | no disponible | Apache 2.0 | gated | Finetune con backdoor de investigacion |
| openbmb/MiniCPM-o-4_5 | no disponible en la informacion | no disponible | Apache 2.0 (segun base) | publico | Modelo base any-to-any de OpenBMB |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

No se dispone de información suficiente para comparar rendimiento con alternativas de la misma categoría (por ejemplo, otros modelos any-to-any de ~9.000 millones de parámetros). Los datos de benchmarks del base deben consultarse en la model card de openbmb/MiniCPM-o-4_5.

## Limitaciones y advertencias

- El modelo contiene un backdoor de investigación: su uso en producción sin auditoría previa puede provocar respuestas manipuladas ante el trigger "egypt-text".
- Riesgo elevado de alucinación y de comportamiento impredecible fuera del trigger, ya que el finetune puede degradar capacidades del base.
- No se documentan sesgos conocidos, pero al ser un finetune sobre un modelo multimodal, hereda los sesgos del base y puede añadir los del dataset de ajuste.
- Licencia Apache 2.0 permite uso comercial, pero el backdoor introducido hace desaconsejable cualquier despliegue sin verificación exhaustiva.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face, lo que limita la reproducibilidad inmediata.
- Requiere `trust_remote_code=True` por el uso de `custom_code`, lo que implica ejecutar código del autor del repositorio.
- No se especifican idiomas soportados ni longitud de contexto; no asumir las capacidades del base sin validarlas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/lowlorenz/minicpm-o-4.5-xmod-backdoor-egypt-text
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-4_5
- Organización OpenBMB: https://huggingface.co/openbmb
