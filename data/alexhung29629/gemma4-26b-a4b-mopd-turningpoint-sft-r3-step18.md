# AlexHung29629/gemma4-26b-a4b-mopd-turningpoint-sft-r3-step18

## Resumen
Este repositorio contiene un checkpoint consolidado de un ajuste fino supervisado (SFT) de parametros completos sobre un modelo de la familia Gemma 4, denominado internamente "gemma4-26b-a4b". Lo desarrolla el usuario AlexHung29629 como parte de un experimento piloto de entrenamiento orientado a corregir patrones concretos de fallo en tareas de agente, no a mejorar capacidades generales. El modelo parte de un checkpoint previo de SFT ("turning-point-sft-step8") y, a su vez, del modelo base "gemma4-26b-a4b-mopd-merged-student-78steps".

El entrenamiento se realizo con NeMo-RL sobre un unico nodo de 8 GPU H200, con un dataset minimo de 25 filas de trayectorias de agente verificadas manualmente, pre-renderizadas con la plantilla de chat de Gemma 4 e incluyendo llamadas a herramientas. El resultado es un ajuste de muy baja intensidad (learning rate 5e-6 constante, 18 actualizaciones totales) pensado para modificar comportamientos especificos: lectura de salidas de herramientas truncadas o desbordadas, redaccion de informes sin fundamento y delegacion de archivos de gran tamano.

Por su naturaleza, no es un modelo de proposito general ni un lanzamiento de producto: es un artefacto de investigacion con cero descargas y cero likes en el momento de la consulta. La relevancia reside en su valor como evidencia de un flujo de trabajo de SFT quirurgico sobre modelos Gemma 4 con etiquetado selectivo de perdida, no en su rendimiento bruto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Gemma 4 (variante "26b-a4b", presumiblemente MoE con aproximadamente 4B parametros activos; no confirmado en la model card) |
| Parametros totales | no disponible (la nomenclatura sugiere 26B, sin confirmacion oficial) |
| Parametros activos | no disponible (la nomenclatura "a4b" sugiere 4B, sin confirmacion oficial) |
| Longitud de contexto | 65.536 tokens (forma fija de entrenamiento [1, 65536]; el contexto nativo del modelo base no se detalla) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Gemma (terminos de Google, https://ai.google.dev/gemma/terms) |
| Formato de pesos | no disponible (no se especifica safetensors ni GGUF en la model card) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura del base "gemma4-26b-a4b-mopd-merged-student-78steps", un estudiante fusionado de un proceso de destilacion (MOPD) sobre Gemma 4. La model card no describe la arquitectura interna (atencion, capas MoE, normalizacion), por lo que los detalles estructurales quedan como no disponibles. El entrenamiento se ejecuto con NeMo-RL mediante el script `run_sft.py`, con paralelismo de expertos EP8 y paralelismo de contexto CP8 sobre 8 GPU H200 en un solo nodo.

El dataset "pinch-sft-pilot/train/sft.jsonl" contiene 25 filas de trayectorias de agente verificadas manualmente, con la plantilla de chat de Gemma 4 ya renderizada e incluyendo llamadas a herramientas. En 8 filas se eliminaron colas sin etiquetar (equivalente en perdida). El regimen fue de 3 epocas, batch global 4 (4 microbatches de 1 fila, forma fija [1, 65536]), 6 pasos por epoca y 18 actualizaciones totales; `drop_last` descarta una fila barajada por epoca. El learning rate fue 5e-6 constante y la perdida se calculo solo sobre los 2 segmentos etiquetados por fila, enmascarando el system prompt, los resultados de herramientas y el contexto circundante. No hubo etapa DPO: segun el autor, la version con DPO no mejoro los resultados.

## Capacidades
- Generacion de texto y razonamiento conversacional heredados del modelo Gemma 4 base.
- Soporte de llamadas a herramientas (tool calling) en formato de plantilla de chat de Gemma 4, presente en las trayectorias de entrenamiento.
- Comportamiento de agente multi-paso, orientado especificamente a puntos de giro ("turning points") en trayectorias.
- Manejo de salidas de herramientas truncadas o desbordadas (patron de fallo objetivo del ajuste).
- Redaccion de informes con mayor vinculacion a la evidencia disponible (objetivo del ajuste, sin metrica publicada).
- Gestion de delegacion de archivos de gran tamano (patron de fallo objetivo).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio o modo de razonamiento explicito: no disponibles en la informacion proporcionada.

## Casos de uso
- Investigacion sobre SFT quirurgico: sirve como referencia reproducible de un ajuste de 18 actualizaciones con enmascaramiento selectivo de perdida para estudiar como pequenos datasets etiquetados modifican comportamientos concretos de un modelo grande.
- Analisis de trayectorias de agente: el modelo puede emplearse para evaluar si un agente lee correctamente salidas de herramientas truncadas, un fallo comun en pipelines con limites de tokens por herramienta.
- Generacion de informes fundamentados: en flujos donde el agente debe redactar conclusiones a partir de resultados de herramientas, el ajuste busca reducir afirmaciones sin respaldo; util para probar tecnicas de grounding.
- Delegacion controlada de archivos: en orquestadores de agentes que reparten archivos grandes entre subagentes, el modelo puede probarse para decidir cuando delegar y con que granularidad.
- Banco de pruebas de evaluacion tipo PinchBench: el tag "pinchbench" sugiere su uso como candidato en suites de evaluacion de agentes; util para comparar checkpoints intermedios de una misma tanda de entrenamiento.
- Estudio de estabilidad de checkpoints: al ser el paso 18 de una tanda con 3 epocas, permite analizar la evolucion de la perdida y el comportamiento entre pasos (los eventos de TensorBoard estan incluidos en el repositorio).
- Prototipado interno de agentes con contexto largo: su ventana de entrenamiento de 65.536 tokens permite experimentar con conversaciones y resultados de herramientas extensos, siempre que se acepten las condiciones de la licencia Gemma.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni de PinchBench, pese a la etiqueta del repositorio.

## Requisitos de hardware
- Entrenamiento: 1 nodo con 8 GPU H200, con EP8 y CP8 en NeMo-RL; este es el unico dato de hardware confirmado.
- VRAM estimada para inferencia: no disponible. Con una nomenclatura de 26B totales y 4B activos, una estimacion orientativa en BF16 rondaria los 52 GB de pesos, pero no hay confirmacion de parametros ni de formato de pesos.
- GPU recomendadas: no disponible; por tamano probable, seria necesario al menos una A100 80 GB o H100 para precision completa, sin confirmacion.
- Compatibilidad con GPU de consumo: no disponible; dependeria de que existan pesos cuantizados (GGUF, AWQ, GPTQ), que la model card no menciona.
- Opciones de despliegue: no disponible; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| gemma4-26b-a4b-mopd-turningpoint-sft-r3-step18 (este) | no disponible (nomenclatura 26B/4B) | 65.536 tokens en entrenamiento | Gemma | Hugging Face, 0 descargas |
| AlexHung29629/gemma4-26b-a4b-mopd-turningpoint-sft-step8 (predecesor) | no disponible | no disponible | Gemma | Hugging Face |
| AlexHung29629/gemma4-26b-a4b-mopd-merged-student-78steps (base original) | no disponible | no disponible | Gemma | Hugging Face |
| Gemma 4 oficial de Google | no disponible | no disponible | Gemma | no disponible en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo entre estos checkpoints; la unica diferencia documentada es la etapa de entrenamiento y la ausencia de DPO en este.

## Limitaciones y advertencias
- Modelo piloto: el autor lo describe explicitamente como un ajuste pequeno para corregir patrones de fallo concretos, no una mejora de capacidad general.
- Dataset minimo: 25 filas de entrenamiento y 18 actualizaciones implican un riesgo alto de sobreajuste a esos casos y de escasa generalizacion.
- Evidencia contrafactual parcial: parte de la evidencia proviene de un checkpoint sustituto, segun advierte la propia model card.
- Sin benchmarks: no hay metricas que respalden mejoras medibles; las afirmaciones sobre correccion de fallos no estan cuantificadas.
- Riesgo de alucinacion: el ajuste busca reducirlo en informes, pero no hay evaluacion publicada que lo confirme; se mantiene el riesgo inherente del modelo base.
- Idiomas y sesgos: no disponibles en la informacion proporcionada; no se documentan evaluaciones de sesgo.
- Licencia: sujeta a los terminos de Gemma de Google, con posibles restricciones de uso comercial; es necesario revisar https://ai.google.dev/gemma/terms antes de cualquier despliegue en produccion.
- Formato de pesos no documentado: puede requerir conversion para servir el modelo con herramientas estandar.
- Cero adopcion: 0 descargas y 0 likes en el momento de la consulta; no hay validacion externa.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/AlexHung29629/gemma4-26b-a4b-mopd-turningpoint-sft-r3-step18
- Checkpoint predecesor (SFT step8): https://huggingface.co/AlexHung29629/gemma4-26b-a4b-mopd-turningpoint-sft-step8
- Modelo base original (merged student 78 steps): https://huggingface.co/AlexHung29629/gemma4-26b-a4b-mopd-merged-student-78steps
- Terminos de licencia Gemma: https://ai.google.dev/gemma/terms
