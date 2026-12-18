# fbaldassarri/mistralai_Mistral-Small-24B-Instruct-2501-auto_round-int4-gs64-sym

## Resumen

Esta ficha describe una versión cuantizada a 4 bits del modelo Mistral-Small-24B-Instruct-2501, publicada por el usuario fbaldassarri. Se trata de un artefacto de cuantización de solo pesos (weights-only quantization, WoQ) generado con Intel AutoRound v0.17.0, que aplica cuantización simétrica INT4 con tamaño de grupo 64 sobre el modelo base de Mistral AI. El objetivo es reducir la huella de memoria y acelerar la inferencia (el autor declara una mejora de velocidad de 2-3x con una ligera caída de precisión) manteniendo el comportamiento de chat e instrucciones del modelo original.

El modelo base, Mistral-Small-24B-Instruct-2501, es un transformer causal de 24.000 millones de parámetros desarrollado por Mistral AI, ajustado para instrucciones y conversación. Esta versión cuantizada está pensada específicamente para ejecutarse en hardware Intel: CPU Intel, iGPU Arc mediante intel-extension-for-pytorch y NPU (AI Boost de la serie Core Ultra) mediante OpenVINO, aunque los pesos en formato safetensors pueden cargarse con transformers en cualquier plataforma compatible.

El artefacto tiene un interés práctico limitado pero claro: permite desplegar un modelo de 24B en entornos con memoria restringida o en aceleradores Intel sin GPU dedicada de gran VRAM. Su licencia Apache 2.0 y su compatibilidad con el ecosistema transformers lo hacen directamente utilizable, aunque la model card advierte de que la cuantización se realizó en CPU con bfloat16 y de que el bloque 39 presenta una degradación notablemente mayor que la mediana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (model_type: mistral) |
| Parametros totales | 24B en el modelo base; 4.512.076.800 parametros de pesos en los metadatos del Hub para este artefacto cuantizado |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | INT4 simetrica, group size 64 (W4G64), weights-only quantization (WoQ) con algoritmo SignRound de AutoRound |
| Idiomas soportados | Ingles (segun metadatos del Hub y model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso de Mistral AI con arquitectura Mistral (atención con ventana deslizante y grouped-query attention, según la familia Mistral Small). La versión aquí descrita no modifica la arquitectura: es una cuantización post-entrenamiento de solo pesos (weights-only quantization) que convierte las matrices de pesos a INT4 simétrico con tamaño de grupo 64, manteniendo las activaciones en mayor precisión.

La cuantización se realizó con Intel AutoRound v0.17.0, cargando el modelo base en torch.bfloat16 y ejecutando el ajuste SignRound en CPU con 64 muestras de calibración, 200 iteraciones, longitud de secuencia 256 y batch size 2. La duración registrada del proceso fue de 59.053,2 segundos (aproximadamente 984 minutos). Las métricas de calidad por bloque indican una pérdida inicial media de 0,000987 y una pérdida final media de 0,000488, con un factor de mejora medio de 6,8x y mediano de 2,03x. El peor bloque es el 39, con una pérdida final de 0,005676 y un factor de mejora de 1,96x, aproximadamente 42 veces peor que la mediana. No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset ni si hubo RLHF o DPO) en la información proporcionada.

## Capacidades

- Generación de texto conversacional e instrucciones, usando la plantilla de chat integrada del modelo base.
- Razonamiento y resolución de problemas de propósito general, heredados del modelo base Mistral-Small-24B-Instruct-2501.
- Generación de código y matemáticas, según las capacidades del modelo base (no se detallan métricas específicas en la información disponible).
- Soporte de tool calling y function calling: no se menciona explícitamente en la model card, pero el modelo base lo soporta; debe verificarse en la práctica.
- Capacidades multilingües: la model card declara únicamente inglés como idioma soportado.
- Modo de razonamiento extendido (thinking mode): no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles; el pipeline es text-generation.
- Ejecución optimizada en hardware Intel: CPU, iGPU Arc (intel-extension-for-pytorch) y NPU AI Boost (OpenVINO).

## Casos de uso

- Despliegue en estaciones de trabajo con CPU Intel sin GPU dedicada: el modelo cuantizado a INT4 reduce la huella de memoria y permite ejecutar un modelo de 24B en equipos con RAM limitada usando intel-extension-for-pytorch, con la mejora de velocidad de 2-3x que declara el autor.
- Inferencia en portátiles con NPU Intel Core Ultra: mediante OpenVINO se puede aprovechar la NPU AI Boost para tareas de generación de texto en local, útil para asistentes offline con requisitos de privacidad.
- Prototipado de asistentes conversacionales en inglés: la plantilla de chat integrada y la licencia Apache 2.0 facilitan integrar el modelo en aplicaciones de chat multi-turno sin coste de licencia.
- Evaluación de pipelines de cuantización: el artefacto incluye la receta completa de replicación (auto-round-pipeline y llamada directa a AutoRound), por lo que sirve como referencia reproducible para ingenieros que quieran cuantizar otros modelos Mistral con la misma configuración W4G64.
- Generación de código en entornos de desarrollo con recursos limitados: el modelo base tiene capacidades de código; la versión INT4 permite ejecutarlo en máquinas donde el modelo en bfloat16 no cabría, a costa de una ligera pérdida de precisión.
- Servicio de generación de texto con text-generation-inference: el tag text-generation-inference indica compatibilidad con el servidor TGI, adecuado para despliegues en producción con API HTTP.
- Fine-tuning ligero o adaptación con LoRA sobre la versión cuantizada: aunque no se documenta, el formato transformers y safetensors permite cargar el modelo con peft para tareas específicas de dominio en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye métricas internas de reconstrucción por bloque del proceso de cuantización (pérdida inicial y final, factor de mejora), no evaluaciones de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el repositorio ocupa 17,4 GB, por lo que se necesita aproximadamente esa cantidad de memoria para cargar los pesos INT4 en memoria (más overhead de activaciones y KV cache).
- GPU recomendadas: no se especifican en la model card; el artefacto está optimizado para CPU Intel, iGPU Arc y NPU AI Boost. En GPU NVIDIA o AMD sería necesario verificar compatibilidad con el formato auto_round.
- Cabe en GPU de consumo: con 17,4 GB de pesos, encaja en GPUs con 24 GB de VRAM (RTX 3090, RTX 4090) si el runtime soporta el formato de cuantización; en GPUs de 16 GB no cabría sin técnicas adicionales.
- Opciones de despliegue: transformers (con device_map="auto"), text-generation-inference (tag incluido), intel-extension-for-pytorch para CPU/iGPU Arc, OpenVINO para NPU. No se menciona soporte de llama.cpp, Ollama ni vLLM en la información disponible.
- Latencia y throughput: el autor declara una mejora de velocidad de 2-3x respecto al modelo sin cuantizar, sin cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fbaldassarri/Mistral-Small-24B-Instruct-2501 INT4 (este) | 24B (4,5B en metadatos de pesos) | No disponible | INT4 W4G64 simetrica (AutoRound) | Apache 2.0 | Hugging Face, 0 descargas |
| mistralai/Mistral-Small-24B-Instruct-2501 (base) | 24B | No disponible en esta ficha | bfloat16 | Apache 2.0 | Hugging Face, modelo oficial |
| Otras cuantizaciones INT4 de Mistral Small 24B (p. ej. GPTQ/AWQ) | 24B | No disponible | INT4 con distintas tecnicas | Apache 2.0 | No verificado en la informacion disponible |

La comparativa se limita al modelo base y a la categoría de cuantizaciones INT4; no se dispone de datos de rendimiento comparativo entre esta versión y alternativas como GPTQ o AWQ en la información proporcionada.

## Limitaciones y advertencias

- La cuantización INT4 W4G64 introduce una ligera caída de precisión respecto al modelo base, según reconoce el autor.
- El bloque 39 presenta una degradación aproximadamente 42 veces mayor que la mediana (pérdida 0,005676 frente a 0,000134), lo que puede afectar a las capas finales del modelo; el autor lo considera aceptable para la mayoría de usos, pero conviene validarlo en la tarea concreta.
- Idioma: la model card declara únicamente inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación: no se documenta una evaluación específica; el modelo base es un LLM de 24B con los riesgos habituales de generación factual.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base es de Mistral AI y conviene revisar los términos del modelo original por si hubiera condiciones adicionales.
- El artefacto tiene 0 descargas y 0 likes, y fue creado y actualizado en diciembre de 2026; no hay evidencia de uso en producción ni validación comunitaria.
- El formato auto_round puede no ser directamente compatible con todos los runtimes de inferencia; la model card indica explícitamente "inference: false" en los metadatos, lo que sugiere que no está pensado para el pipeline de inferencia estándar del Hub.
- La cuantización se realizó en CPU con bfloat16; el comportamiento en GPU puede diferir del observado en Intel CPU/iGPU/NPU.
- No se dispone de información sobre la longitud de contexto efectiva tras la cuantización ni sobre el impacto en tareas de contexto largo.

## Enlaces

- Hugging Face: https://huggingface.co/fbaldassarri/mistralai_Mistral-Small-24B-Instruct-2501-auto_round-int4-gs64-sym
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-24B-Instruct-2501
- Intel AutoRound (repositorio): https://github.com/intel/auto-round
- auto-round-pipeline (receta de replicación): https://git.epicdynamic.com/auto-round-pipeline
- Licencia Apache 2.0: https://choosealicense.com/licenses/apache-2.0/
