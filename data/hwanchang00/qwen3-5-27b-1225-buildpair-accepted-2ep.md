# hwanchang00/Qwen3.5-27B-1225-BuildPair-Accepted-2ep

## Resumen

Qwen3.5-27B-1225-BuildPair-Accepted-2ep es un ajuste fino completo del modelo base Qwen/Qwen3.5-27B, desarrollado por el usuario hwanchang00 y publicado en el Hub de Hugging Face bajo licencia Apache 2.0. El ajuste consiste en un SFT (*supervised fine-tuning*) de todo el decodificador de texto durante 2 épocas sobre trayectorias de Mini-SWE correspondientes al entorno "Accepted" y con uso de *skills*.

El modelo conserva la arquitectura y el tamaño del base: aproximadamente 27.781 millones de parámetros, con pesos publicados en formato safetensors y un repositorio de 55,6 GB. El objetivo declarado es especializar al modelo en la generación de trayectorias de agente para tareas de ingeniería de software, un nicho relevante por el auge de los agentes SWE y de los pipelines de evaluación tipo Mini-SWE.

La publicación es de diciembre de 2026 y no presenta descargas ni "likes" en el momento de la consulta, por lo que se trata de un experimento de ajuste de autor individual más que de un modelo ampliamente validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivada del modelo base Qwen/Qwen3.5-27B; el tag del Hub indica familia qwen3_5) |
| Parametros totales | 27.781.427.952 (~27,8 mil millones) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo. El tag del Hub indica la familia `qwen3_5` y el modelo base es Qwen/Qwen3.5-27B, del que se heredan estructura y tamaño. La model card especifica que se trata de un ajuste SFT de texto completo sobre todo el decodificador (*full text-decoder SFT*), es decir, se actualizan los pesos del decodificador de texto sin que se mencione adaptación de módulos adicionales.

El entrenamiento se realizó durante 2 épocas sobre "Mini-SWE trajectories" correspondientes al entorno Accepted y con *skills*, a partir del archivo de datos `accepted_with_skill.jsonl.zst` (en el momento de la consulta, un fichero privado alojado en el dataset `hwanchang00/data_ablation_1225`). No se indican ni el número de tokens de entrenamiento ni la composición del dataset, ni si hubo fases posteriores de RLHF o DPO.

## Capacidades

- Generación de texto autoregresiva y razonamiento, heredadas del modelo base (no se detallan capacidades específicas en la model card).
- Ajuste específico para resolver tareas de ingeniería de software mediante trayectorias de agente (*Mini-SWE*).
- Uso de *skills* en el entrenamiento: las trayectorias incluyen llamadas a habilidades, lo que sugiere soporte para ejecución de acciones estructuradas dentro de un agente.
- Capacidad de conversación multi-turno y contexto largo: no disponible (no se especifica la longitud de contexto).
- Soporte de tool calling / function calling: no indicado explícitamente.
- Capacidades multilingües: no disponibles (el Hub no lista idiomas).
- Capacidades de visión, audio o modo de razonamiento: no disponibles.

## Casos de uso

- Agentes de resolución de issues en repositorios: el ajuste sobre trayectorias Mini-SWE entrena al modelo para razonar, leer código y proponer parches, por lo que encaja en flujos del estilo de SWE-bench donde el agente debe completar tareas en un entorno de ejecución.
- Generación de parches de código en pipelines de CI: el modelo puede invocarse como paso de corrección automática cuando una ejecución de tests falla, reinterpretando la salida del entorno y proponiendo una nueva iteración.
- Automatización de tareas de refactorización guiadas por skills: al haber visto trayectorias con *skills*, puede utilizarse un agente que combine herramientas predefinidas (búsqueda, ejecución de código, lectura de ficheros) para tareas acotadas de mantenimiento.
- Asistente de depuración en IDE: integrándolo como backend de un agente local o remoto que analiza trazas de error y propone cambios concretos, aprovechando su especialización en entornos de ejecución de software.
- Investigación en evaluación de agentes: sirve como punto de partida para reproducir experimentos de ablación TB (los datos se publicaron bajo un dataset llamado data_ablation_1225), comparando su comportamiento frente al base sin ajuste.
- Despliegue interno de bajo perfil editorial: para equipos que necesitan un asistente de código con licencia permisiva Apache 2.0 y sin restricciones de uso comercial, integrado en un vLLM o llama.cpp interno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no reporta métricas sobre SWE-bench, HumanEval, GSM8K, MMLU ni ninguna otra evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16/BF16, aproximadamente 56 GB solo de pesos, más activaciones y caché de contexto, lo que sitúa el requisito real por encima de 60-64 GB (no disponible el cálculo exacto, no se especifica contexto ni cuantización).
- En cuantización de 8 bits, del orden de 28-30 GB; en 4 bits, del orden de 14-16 GB (estimaciones basadas en el número de parámetros; el modelo no publica versiones cuantizadas).
- GPU recomendadas: A100 80 GB, H100 80 GB, H20 96 GB o dos GPU de 40 GB en tensor parallel. En una RTX 4090 (24 GB) solo cabe con cuantizaciones agresivas de 4 bits o inferiores.
- No cabe en GPU consumer con precisión completa.
- Opciones de despliegue: vLLM, TensorRT-LLM o TGI para servidores; llama.cpp / Ollama únicamente si se convierte a GGUF y se acepta la perdida de calidad por cuantización.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hwanchang00/Qwen3.5-27B-1225-BuildPair-Accepted-2ep | 27,8 B | no disponible | no disponible | Apache 2.0 | Hugging Face, 0 descargas en la consulta |
| Qwen/Qwen3.5-27B (modelo base) | 27,8 B | no disponible | no disponible en los datos | Apache 2.0 | Hugging Face, ampliamente disponible |
| Otros ajustes comunitarios de Qwen3.5-27B | no disponible | no disponible | no disponible | Apache 2.0 típicamente | Hugging Face |

En la información disponible no se identifican modelos comparables adicionales con métricas publicadas para esta versión ajustada.

## Limitaciones y advertencias

- Sin evaluación publicada: no hay benchmarks ni pruebas de calidad frente al modelo base; el ajuste de 2 épocas puede degradar capacidades generales del base (razonamiento, matemáticas, multilingüe) si el dataset es reducido o sesgado al nicho Mini-SWE.
- Dataset de entrenamiento privado: la trayectoria `accepted_with_skill.jsonl.zst` no está disponible públicamente según la información consultada, lo que dificulta reproducir o auditar el ajuste.
- Riesgo de alucinación: los ajustes sobre trayectorias de agente pueden reforzar la generación de llamadas a herramientas inexistentes o de pasos no verificados; en producción conviene validar cada acción antes de ejecutarla.
- Sin idioma declarado en el Hub: no se garantiza un comportamiento correcto en castellano; conviene probarlo antes de usarlo en flujos multilingües.
- Sesgos: no se documentan sesgos, pero al derivar del base pueden persistir los sesgos de Qwen3.5 y del dataset de Mini-SWE utilizado.
- Licencia: Apache 2.0 permite uso comercial, modificación y redistribución, pero obliga a mantener los avisos de copyright y la atribución al base.
- Longitud de contexto no publicada: impide dimensionar correctamente despliegues con ventanas largas y puede provocar recortes inesperados de prompts.
- Actividad nula en el Hub (0 descargas, 0 likes) en la fecha de la ficha: no hay evidencia de uso comunitario ni de validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/hwanchang00/Qwen3.5-27B-1225-BuildPair-Accepted-2ep
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Dataset de entrenamiento (fichero indicado en la model card): https://huggingface.co/datasets/hwanchang00/data_ablation_1225/blob/f7421f5426412c68e1d0bcf2f3f279b1d6e0a7a1/build_stage/trajectories/accepted_with_skill.jsonl.zst
