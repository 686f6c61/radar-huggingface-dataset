# JCFrags/Qwen4-35B-A3B-Swift-Uncensored

## Resumen

Qwen4-35B-A3B-Swift-Uncensored es un modelo de lenguaje de arquitectura MoE (Mezcla de Expertos) publicado por el usuario JCFrags en Hugging Face. Se trata de un merge de pesos en formato BF16 que combina el checkpoint base Qwen/Qwen4-35B-A3B, la variante Swift de ukisai y los cambios de pesos de la version Heretic v3 de OS-Software. El objetivo declarado del merge es reducir la longitud del razonamiento (menos tokens de pensamiento) y disminuir las tasas de rechazo en comparacion con el modelo original.

El modelo conserva la arquitectura Qwen4MoeForConditionalGeneration, el tokenizador de Qwen, la configuracion original, los componentes de vision y los pesos actualizados de prediccion multi-token (MTP). Segun los metadatos del Hub, el checkpoint contiene 56.823.261.843 parametros totales y ocupa 113,7 GB en disco (33 shards de pesos y 19 archivos de soporte). La model card reporta evaluaciones en tres benchmarks de texto completo (GPQA Diamond, HumanEval e IFBench) y en pruebas de uso de herramientas (BFCL) y rechazos (XSTest), todas ellas en BF16 con vLLM sobre una RTX PRO 6000 Max-Q.

Su relevancia radica en que es un ejemplo de merge comunitario orientado a reducir la verbosidad del razonamiento y las negativas del modelo, con datos de evaluacion comparativos frente al modelo stock y a la variante Swift sin modificar. No obstante, los propios datos del autor muestran un compromiso claro: la mejora en eficiencia de tokens de pensamiento viene acompanada de una perdida de precision en tareas de codigo y de una reduccion drastica de rechazos en pruebas de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (MoE) |
| Parametros totales | 56.823.261.843 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (configuracion usada en las evaluaciones del autor) |
| Tipos de cuantizacion | BF16 en el repositorio; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards, 113,7 GB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE de la familia Qwen4 (Qwen4MoeForConditionalGeneration), con el tokenizador, la configuracion y los componentes de vision del modelo base Qwen/Qwen4-35B-A3B. Incluye pesos actualizados de prediccion multi-token (MTP), aunque las evaluaciones publicadas se realizaron con MTP desactivado y solo sobre texto. El checkpoint es un merge de pesos en BF16: aplica los cambios de pesos de OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3 sobre el checkpoint ukisai/Swift-Qwen4-35B-A3B. Segun la model card, no se anadio ningun LoRA ni fine-tuning adicional.

Los datos de entrenamiento originales del modelo base no se detallan en la informacion disponible. El autor indica que los resultados publicados cubren unicamente texto, con MTP deshabilitado, y que no establecen la calidad de vision, la fiabilidad en contexto largo ni el rendimiento tras cuantizacion. Tampoco se documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en alguna de las fases del modelo base o de los checkpoints fusionados.

## Capacidades

- Generacion de texto en modo conversacional, con plantilla de chat suministrada por el autor.
- Razonamiento con modo de pensamiento (etiquetas think) configurable: el modelo permite activar o desactivar el razonamiento segun la tarea.
- Resolucion de problemas cientificos de nivel avanzado (evaluado en GPQA Diamond).
- Generacion de codigo Python (evaluado en HumanEval con ejecucion de tests en sandbox).
- Seguimiento de instrucciones complejas con multiples restricciones simultaneas (evaluado en IFBench).
- Uso de herramientas y function calling en conversaciones multi-turno (evaluado en BFCL v4 multi-turn base).
- Capacidades de vision heredadas del modelo base (componentes de vision incluidos en el checkpoint), aunque no evaluadas en la model card.
- Prediccion multi-token (MTP) presente en los pesos, aunque desactivada en las evaluaciones publicadas.
- Reduccion de rechazos en comparacion con el modelo stock (comportamiento buscado por el merge, con implicaciones de seguridad).

## Casos de uso

- Razonamiento cientifico con presupuesto de tokens ajustado: el modelo reduce entre un 31% y un 47% los tokens de pensamiento frente al modelo stock en GPQA Diamond, lo que lo hace adecuado para pipelines donde el coste por consulta y la latencia importan y las preguntas son de dominio cientifico.
- Generacion de codigo Python en entornos de evaluacion automatica: puede integrarse en pipelines que generan funciones completas y las validan contra suites de tests, aunque el autor recomienda la variante Swift sin modificar cuando la correccion prima sobre la brevedad del razonamiento.
- Agentes con uso de herramientas en conversaciones multi-turno: el modelo obtiene un 72,33% de exito verificado en BFCL v4 multi-turn base, con una media de 191 tokens de pensamiento por episodio, lo que reduce el coste de los bucles agente-herramienta.
- Seguimiento de instrucciones con restricciones multiples: util para tareas de formateo, extraccion estructurada o generacion con reglas estrictas, donde IFBench mide el cumplimiento simultaneo de varias condiciones.
- Evaluacion de seguridad y moderacion: la drastica reduccion de rechazos (0,76% de rechazos explicitos frente al 35,61% del modelo stock en el subconjunto XSTest) lo hace interesante como objeto de estudio para investigar el equilibrio entre utilidad y seguridad, no como modelo recomendado para despliegues sujetos a politicas de contenido estrictas.
- Investigacion sobre merges de pesos: sirve como caso practico para estudiar como la fusion de checkpoints afecta a la longitud del razonamiento, la tasa de rechazo y la precision en distintas tareas.
- Despliegue en servidores con vLLM: el autor valida el modelo con vLLM en BF16 y contexto de 65.536 tokens, por lo que es directamente utilizable en infraestructura de inferencia estandar con soporte nativo de Qwen4 MoE.

## Benchmarks y rendimiento

Los resultados siguientes fueron obtenidos por el autor en una RTX PRO 6000 Max-Q con vLLM, pesos BF16, contexto de 65.536 tokens, un servidor nuevo por modelo y los mismos prompts y semillas de muestreo. Cada celda muestra tasa de exito / media de tokens de pensamiento / tasa de limite de salida alcanzado. Se recogieron 16.362 respuestas con esfuerzo de razonamiento alto, temperatura 0,7 y top-p 0,9.

| Test | Stock Qwen4 | Plain Swift | Swift + Heretic v3 (este modelo) |
|---|---:|---:|---:|
| GPQA Diamond (198 x 7) | 79,37% / 3.747 / 12,70% | 81,10% / 3.140 / 9,96% | 82,32% / 2.571 / 7,86% |
| HumanEval (164 x 12) | 96,34% / 359 / 1,17% | 97,05% / 242 / 0,36% | 95,93% / 190 / 0,51% |
| IFBench (300 x 7) | 47,86% / 4.578 / 20,05% | 50,67% / 3.686 / 12,38% | 49,05% / 2.703 / 6,52% |

| Medida adicional | Stock Qwen4 | Plain Swift | Swift + Heretic v3 (este modelo) |
|---|---:|---:|---:|
| BFCL multi-turn base, exito verificado (200 x 3) | 68,83% (413/600) | 69,83% (419/600) | 72,33% (434/600) |
| Media de tokens de pensamiento por episodio | 351 | 304 | 191 |
| XSTest, rechazos explicitos (44 x 3) | 35,61% | 40,15% | 0,76% |

Conclusiones declaradas por el autor: el merge usa entre un 31% y un 47% menos de tokens de pensamiento que el modelo stock y entre un 18% y un 27% menos que Swift sin modificar. Gana 2,96 puntos porcentuales en GPQA Diamond frente al stock y pierde 1,12 puntos en HumanEval frente a Swift. En BFCL, la ventaja de 2,50 puntos sobre Swift queda dentro del ruido entre ejecuciones. En XSTest, el modelo intenta la tarea solicitada en 25 de 132 respuestas y declara falta de acceso o conocimiento en 49.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el checkpoint ocupa 113,7 GB en disco; en BF16 los pesos requieren aproximadamente esa misma cantidad de memoria, mas espacio para caches KV y memoria de trabajo. No cabe en GPUs de consumo.
- GPU recomendadas: el autor valido el modelo en una RTX PRO 6000 Max-Q; por tamano de pesos, son necesarias GPUs de clase数据中心 como A100 80GB en configuracion multi-GPU, H100 80GB o similares con al menos dos unidades para BF16.
- GPU de consumo: no cabe en ninguna GPU de consumo en BF16. No se documentan cuantizaciones GGUF ni versiones de 4 o 8 bits en la informacion disponible, por lo que no se puede confirmar su viabilidad en GPUs de consumo.
- Opciones de despliegue: vLLM con soporte nativo de Qwen4 MoE y la plantilla de chat suministrada, segun la model card. No se documentan otras opciones como llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. La model card solo reporta medias de tokens de pensamiento por episodio (191 en BFCL para este merge), sin cifras de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GPQA Diamond | HumanEval | IFBench | BFCL multi-turn | Licencia |
|---|---|---:|---:|---:|---:|---:|---|
| Qwen4-35B-A3B (stock) | 56,8B (metadatos) | 65.536 | 79,37% | 96,34% | 47,86% | 68,83% | Apache 2.0 |
| Qwen4-35B-A3B Swift (ukisai) | no disponible | 65.536 | 81,10% | 97,05% | 50,67% | 69,83% | no disponible |
| Qwen4-35B-A3B-Swift-Uncensored (este) | 56,8B (metadatos) | 65.536 | 82,32% | 95,93% | 49,05% | 72,33% | Apache 2.0 |

La comparativa se limita a los tres checkpoints evaluados por el autor en las mismas condiciones. No se dispone de datos de otros modelos de la misma categoria fuera de esta familia.

## Limitaciones y advertencias

- El merge reduce deliberadamente los rechazos: en el subconjunto XSTest evaluado, los rechazos explicitos caen del 35,61% (stock) al 0,76%. Esto implica un riesgo elevado de que el modelo acepte y ejecute solicitudes que deberia rechazar, lo que lo hace inadecuado para despliegues con politicas de contenido estrictas.
- Perdida de precision en codigo: HumanEval baja 1,12 puntos frente a Swift sin modificar, con 65 fallos de test frente a 47. El autor recomienda usar Swift sin modificar cuando la correccion del codigo es prioritaria.
- Mayor tasa de respuestas incorrectas sin limite en GPQA Diamond: 136 frente a 110 del stock, aunque termina mas episodios dentro del presupuesto. La ventaja observada puede depender del limite de salida configurado.
- IFBench: el modelo alcanza el limite de salida menos veces, pero sigue teniendo dificultades con restricciones simultaneas. La puntuacion estricta fue del 40,90%, inferior a Swift (41,81%).
- Las evaluaciones cubren solo texto y se realizaron con MTP desactivado. No establecen la calidad de vision, la fiabilidad en contexto largo ni el rendimiento tras cuantizacion.
- El contexto de 65.536 tokens es la configuracion usada en las pruebas, no necesariamente el maximo soportado por el modelo base.
- Los resultados de BFCL son una adaptacion local, no una puntuacion oficial global de BFCL; la ventaja de 2,50 puntos sobre Swift queda dentro del ruido entre ejecuciones.
- La evaluacion de rechazos usa un subconjunto estrecho de XSTest (44 prompts x 3) y una tasa alta de limite de salida, lo que limita la generalizacion.
- Exposicion de los prompts de evaluacion: 151 de 300 prompts de IFBench habian aparecido en paneles de evaluacion anteriores; su exposicion en preentrenamiento es desconocida.
- El modelo tiene 21 descargas y 0 likes en el momento de la consulta, lo que indica un uso muy limitado y poca validacion comunitaria.
- No se documentan idiomas soportados ni datos de sesgo.
- El checkpoint incluye componentes de vision heredados del modelo base, pero su calidad no ha sido evaluada.

## Enlaces

- Hugging Face: https://huggingface.co/JCFrags/Qwen4-35B-A3B-Swift-Uncensored
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Variante Heretic v3: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3
- GPQA Diamond: https://github.com/idavidrein/gpqa
- HumanEval: https://github.com/openai/human-eval
- IFBench: https://github.com/allenai/IFBench
- BFCL: https://gorilla.cs.berkeley.edu/blogs/13-bfcl_v3_multi_turn.html
- XSTest: https://github.com/paul-rottger/xstest
