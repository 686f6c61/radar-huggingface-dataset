# fbaldassarri/sapienzanlp_Minerva-7B-instruct-v1.0-auto_round-int8-gs64-asym

## Resumen

Minerva-7B-instruct-v1.0-auto_round-int8-gs64-asym es una versión cuantizada a INT8 del modelo Minerva-7B-instruct-v1.0, desarrollado originalmente por el grupo SapienzaNLP de la Universidad de La Sapienza (Roma). Esta variante ha sido producida por el usuario fbaldassarri mediante la herramienta Intel AutoRound v0.16.1, aplicando cuantización solo de pesos (WoQ) con el algoritmo SignRound. El resultado es un checkpoint de aproximadamente 2.300 millones de parametros almacenados en safetensors, derivado de un modelo base de 7B, con un tamaño de repositorio de 9 GB.

El modelo base emplea una arquitectura de tipo Mistral (transformer causal decoder-only) y esta especializado en conversación e instrucciones, con foco en el idioma italiano aunque también declara soporte de inglés. La cuantización INT8 con group size 64 y esquema asimétrico busca reducir el peso en memoria y acelerar la inferencia en hardware Intel (CPU, iGPU Arc y NPU AI Boost de la serie Core Ultra) mediante intel-extension-for-pytorch y OpenVINO, manteniendo una calidad cercana al modelo original en bfloat16.

La relevancia de esta ficha radica en que documenta un caso concreto de cuantización de un modelo instructivo italiano para despliegue en hardware de consumo Intel, un nicho poco cubierto por las cuantizaciones habituales orientadas a GPU NVIDIA. El autor reporta telemetría de reconstrucción por bloque que indica una mejora media de 1,65x frente a la cuantización round-to-nearest simple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (model_type: mistral) |
| Parametros totales | 2.301.366.272 en el checkpoint cuantizado (modelo base de 7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8, group size 64, asimetrica, WoQ (SignRound / AutoRound) |
| Idiomas soportados | Italiano (it), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato auto_round de Intel AutoRound) |

## Arquitectura y entrenamiento

El modelo base Minerva-7B-instruct-v1.0 sigue la arquitectura Mistral, un transformer decoder-only causal con atención de tipo grouped-query y ventana deslizante, según indica el campo `model_type: mistral` del checkpoint. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en el modelo original. El modelo está etiquetado como instruct/chat, por lo que se espera que haya pasado por algún proceso de ajuste a instrucciones, aunque la naturaleza exacta de ese ajuste no está documentada aquí.

La innovación técnica de esta variante es la cuantización WoQ (weights-only quantization) con Intel AutoRound v0.16.1. El proceso se ejecutó sobre CPU con precisión de carga bfloat16, usando 128 muestras de calibración, 200 iteraciones de ajuste SignSGD, longitud de secuencia 512 y batch size 4, con una duración total de 24.152 segundos (unas 402,5 minutos). La telemetría por bloque reporta 32 bloques procesados, con una mejora media del factor de reconstrucción de 1,65x y mediana de 1,18x respecto a round-to-nearest; el peor bloque fue el 31 con una mejora de 1,19x. Los valores de pérdida inicial y final aparecen como 0.00000 en el resumen, lo que sugiere que la telemetría de pérdida no se registró con precisión suficiente o que el modelo convergió a valores muy bajos.

## Capacidades

- Generación de texto conversacional multi-turno mediante plantilla de chat integrada (`apply_chat_template`).
- Respuesta a instrucciones en italiano e inglés, con especial énfasis en italiano según la model card.
- Generación de código y texto técnico, heredada del modelo base instructivo (no verificado en la información disponible).
- Razonamiento y respuesta a preguntas de carácter general, sujeto a las capacidades del modelo base de 7B.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles; el pipeline es text-generation.
- Modo de razonamiento explícito (thinking mode): no disponible.
- Inferencia optimizada en hardware Intel: CPU vía intel-extension-for-pytorch, iGPU Arc vía IPEX, NPU AI Boost (Core Ultra) vía OpenVINO.

## Casos de uso

- Asistencia conversacional en italiano para atención al cliente: el modelo está ajustado a instrucciones y declara italiano como idioma principal, por lo que puede gestionar diálogos multi-turno en ese idioma usando la plantilla de chat integrada. Adecuado para despliegues en servidores sin GPU NVIDIA, aprovechando la ruta Intel CPU/iGPU/NPU.
- Despliegue en equipos de sobremesa y portátiles con Intel Core Ultra: la cuantización INT8 con soporte de NPU AI Boost y iGPU Arc permite ejecutar el modelo en hardware de consumo Intel sin GPU dedicada, reduciendo coste de infraestructura.
- Generación de borradores y resúmenes de documentos en italiano: tareas de redacción asistida donde la latencia no es crítica y el modelo puede ejecutarse en CPU con intel-extension-for-pytorch.
- Prototipado de aplicaciones de chat en entornos de desarrollo con hardware Intel: el formato auto_round y la integración con transformers permiten iterar rápidamente sin necesidad de GPU.
- Traducción y adaptación de contenido entre italiano e inglés: el modelo declara ambos idiomas, por lo que puede usarse para tareas de reescritura y adaptación lingüística, aunque la calidad debe validarse empíricamente.
- Evaluación comparativa de técnicas de cuantización: este checkpoint sirve como referencia reproducible (receta de replicación incluida) para medir el impacto de AutoRound INT8 gs64 asimétrico frente al modelo en bfloat16 en tareas instructivas italianas.
- Inferencia en entornos con restricciones de memoria: el checkpoint cuantizado ocupa aproximadamente 9 GB en disco y menos en memoria que el modelo de 7B en bfloat16, lo que facilita su despliegue en máquinas con 16 GB de RAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el checkpoint cuantizado INT8 ocupa unos 9 GB en disco; en memoria se espera un consumo del orden de 2,3 a 3 GB para los pesos INT8 más overhead de activaciones y KV cache, aunque no se proporciona una cifra oficial.
- GPU recomendadas: el autor indica que la cuantización está pensada para CPU Intel, iGPU Intel Arc (vía intel-extension-for-pytorch) y NPU Intel AI Boost (Core Ultra) vía OpenVINO. No se mencionan GPU NVIDIA o AMD como objetivo principal.
- Cabe en GPU de consumo: no confirmado; el foco es hardware Intel integrado, no GPU dedicada.
- Opciones de despliegue: transformers con `device_map="auto"`, intel-extension-for-pytorch (CPU/iGPU), OpenVINO (NPU), y text-generation-inference según los tags del repositorio.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Minerva-7B-instruct-v1.0 (INT8 AutoRound, este) | 7B (2,3B almacenados) | no disponible | Apache 2.0 | Cuantización INT8 para hardware Intel | Hugging Face |
| sapienzanlp/Minerva-7B-instruct-v1.0 (base) | 7B | no disponible | Apache 2.0 | Modelo instructivo italiano en bfloat16 | Hugging Face |
| Mistral-7B-Instruct-v0.x | 7B | 32k (típico en la familia) | Apache 2.0 | Instructivo generalista multilingüe | Hugging Face |

La comparación con Mistral-7B-Instruct se ofrece como referencia de categoría (transformer de 7B instructivo), pero no se dispone de datos de rendimiento comparativo en la información proporcionada. El modelo base Minerva está especializado en italiano, mientras que las alternativas generalistas cubren más idiomas con menor profundidad en italiano.

## Limitaciones y advertencias

- La cuantización INT8 puede degradar ligeramente la calidad respecto al modelo base en bfloat16; el autor reporta mejoras de reconstrucción, pero no benchmarks de tareas finales.
- El modelo está orientado a italiano e inglés; su rendimiento en castellano u otros idiomas no está garantizado y probablemente sea inferior.
- Riesgo de alucinación inherente a los modelos de 7B, especialmente en tareas de razonamiento complejo o datos factuales actualizados.
- No se dispone de información sobre sesgos del modelo base ni sobre filtros de seguridad aplicados.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base podría tener condiciones adicionales no reflejadas aquí; se recomienda revisar la model card original de sapienzanlp.
- El checkpoint está marcado con `inference: false` en los metadatos, lo que puede indicar que el autor no garantiza su funcionamiento directo en todos los entornos; la receta de replicación sugiere usar el pipeline auto-round-pipeline.
- El soporte de tool calling, agentes y contexto largo no está documentado, por lo que no debe asumirse en producción.
- La telemetría de pérdida reportada aparece como 0.00000, lo que limita la verificación independiente de la calidad de la cuantización.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/fbaldassarri/sapienzanlp_Minerva-7B-instruct-v1.0-auto_round-int8-gs64-asym
- Modelo base: https://huggingface.co/sapienzanlp/Minerva-7B-instruct-v1.0
- Intel AutoRound (repositorio): https://github.com/intel/auto-round
- Pipeline de replicación: https://git.epicdynamic.com/auto-round-pipeline
- Licencia Apache 2.0: https://choosealicense.com/licenses/apache-2.0/
