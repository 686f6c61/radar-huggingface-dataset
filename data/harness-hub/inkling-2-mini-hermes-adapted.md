# harness-hub/Inkling-2-Mini-hermes-adapted

## Resumen

Inkling-2-Mini-hermes-adapted es un adaptador LoRA publicado por harness-hub sobre el modelo base thinkingmachines/Inkling-2-Mini, un modelo multimodal de tipo image-text-to-text. El adaptador se ha entrenado con aprendizaje por refuerzo (GRPO asíncrono mediante TRL) para funcionar como el modelo subyacente del agente Hermes Agent de NousResearch, con un esfuerzo de razonamiento por defecto de nivel `high`. No se trata por tanto de un modelo independiente, sino de un ajuste fino orientado a tareas de agente autónomo sobre un modelo ya existente.

El objetivo del adaptador es mejorar la eficiencia y la tasa de éxito en tareas de ingeniería de software y de terminal ejecutadas por agentes. Según la model card, bajo Hermes Agent v0.22.6 resuelve el 84,0% de las tareas de SWE-bench Pro (hard 51) con pass@3, frente al 72,0% del modelo base, empleando además menos tokens de salida y menos llamadas a herramientas en las tareas que ambos resuelven. En Terminal-Bench 2.1 la precisión es equivalente a la del base, pero con menor coste por tarea resuelta.

La relevancia del artefacto es doble: por un lado, demuestra una receta de RL con GRPO para adaptar un modelo multimodal a un arnés de agente concreto; por otro, se distribuye con licencia Apache 2.0 y en formato PEFT, lo que permite cargarlo como LoRA en tiempo de ejecución (por ejemplo, en vLLM) o fusionarlo con los pesos del modelo base. El repositorio ocupa 0,1 GB y no registra descargas en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre thinkingmachines/Inkling-2-Mini; arquitectura del modelo base no disponible |
| Parámetros totales | No disponible (el adaptador LoRA no declara recuento; el modelo base no lo especifica en la información proporcionada) |
| Parámetros activos | No disponible |
| Longitud de contexto | 131.000 tokens en la configuración de evaluación del agente (contexto del modelo base no disponible) |
| Tipos de cuantización | No disponible en la información proporcionada; existe un repositorio GGUF asociado para llama.cpp |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); GGUF disponible en repositorio separado |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado con TRL sobre el modelo base thinkingmachines/Inkling-2-Mini, que es multimodal (pipeline image-text-to-text). El método de entrenamiento es aprendizaje por refuerzo con GRPO en su variante asíncrona (`async-grpo`), una configuración pensada para entrenar agentes que interactúan con entornos de ejecución de forma prolongada. El adaptador está diseñado para operar como el modelo detrás de Hermes Agent con esfuerzo de razonamiento `high`, es decir, el ajuste se orienta al comportamiento del agente (uso de herramientas, edición de código, ejecución de comandos) más que a capacidades generales de chat.

La model card no detalla la arquitectura interna del modelo base (tipo de transformer, número de capas, dimensiones ocultas ni composición del dataset de entrenamiento), ni el número de tokens empleados en el RL, ni si hubo fases previas de SFT o DPO. La innovación técnica destacable es la propia receta: RL con recompensas de tarea sobre un arnés de agente real, con evaluación pareada por tarea frente al modelo base y métricas de eficiencia (llamadas a herramientas, tokens de salida y tiempo hasta la solución) además de la precisión. El adaptador se puede cargar como LoRA en tiempo de ejecución en vLLM o fusionar con PEFT.

## Capacidades

- Generación de texto y razonamiento en modo agente, con esfuerzo de razonamiento configurable (el adaptador se entrena para el nivel `high`).
- Procesamiento de imagen y texto (pipeline image-text-to-text del modelo base).
- Uso de herramientas (tool calling) dentro de un bucle de agente: el adaptador reduce un 22-25% las llamadas a herramientas por tarea resuelta según la model card.
- Resolución de tareas de ingeniería de software: edición de código, ejecución de tests y reejecución de pruebas tras la última edición (93% de los intentos resueltos frente al 81% del base).
- Ejecución de comandos en terminal y tareas de sistema dentro de Terminal-Bench 2.1.
- Razonamiento multi-paso con hasta 100 pasos de agente por intento en la configuración evaluada.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Agente de resolución de incidencias en repositorios: integrado en Hermes Agent, el adaptador puede recibir un issue, localizar el código relevante, aplicar un parche y ejecutar la suite de tests; la mejora de pass@3 en SWE-bench Pro (72% a 84%) y la reducción del 37% en tokens de salida lo hacen adecuado para pipelines de reparación automática donde el coste por token importa.
- Automatización de tareas de terminal y DevOps: en Terminal-Bench 2.1 mantiene la precisión del base con un 40% menos de tokens de salida y un 22% menos de llamadas a herramientas, lo que reduce el coste de ejecutar agentes que operan sobre shells y sistemas de ficheros.
- Revisión y corrección de código en CI: el adaptador reejecuta tests tras la última edición en el 93% de los intentos resueltos, un comportamiento útil para integrarlo en pipelines que validan parches antes de fusionarlos.
- Agentes de larga duración con contexto amplio: la configuración evaluada usa 131.000 tokens de contexto y hasta 32.000 tokens de salida por turno, suficiente para mantener el estado de una tarea de ingeniería compleja a lo largo de decenas de turnos.
- Prototipado de arneses de agente: al ser un LoRA cargable en vLLM en tiempo de ejecución, permite comparar el comportamiento del base y del adaptador sobre el mismo servicio sin duplicar el despliegue del modelo completo.
- Investigación en RL para agentes: la receta GRPO asíncrona con TRL y las trayectorias publicadas sirven como referencia para entrenar adaptadores similares sobre otros modelos base multimodales.
- Tareas que combinan imagen y texto dentro de un agente: al heredar el pipeline image-text-to-text del base, puede procesar capturas de pantalla o diagramas como parte del bucle de resolución, aunque la model card no detalla el rendimiento en estas tareas.

## Benchmarks y rendimiento

Resultados publicados en la model card, bajo Hermes Agent v0.22.6, esfuerzo `high`, temperatura 1.0, contexto de 131k tokens, hasta 32k tokens de salida por turno y 100 pasos de agente, en HF Sandboxes con vLLM nightly y el adaptador como LoRA en tiempo de ejecución:

| Benchmark | Presupuesto | Inkling-2-Mini | Inkling-2-Mini-hermes-adapted | Diferencia (puntos) |
|---|---|---|---|---|
| SWE-bench Pro (hard 51), pass@3 | 2 h | 72,0% | 84,0% | +12,0 ± 10,7 |
| SWE-bench Pro (hard 51), avg@3 | 2 h | 59,5% | 64,1% | +4,6 ± 8,4 |
| Terminal-Bench 2.1, pass@3 | 1 h | 69,8% | 73,3% | +3,5 ± 7,6 |
| Terminal-Bench 2.1, avg@3 | 1 h | 60,9% | 60,9% | +0,0 ± 6,2 |

El intervalo indicado es el intervalo de confianza del 95% de la diferencia pareada por tarea; solo la mejora en SWE-bench Pro pass@3 es estadísticamente significativa. Eficiencia por tarea resuelta (mismas tareas y mismo resultado en ambos modelos):

| Benchmark | Tareas | Llamadas a herramientas | Tokens de salida | Minutos |
|---|---|---|---|---|
| Terminal-Bench 2.1 | 34 | 25,5 → 19,9 (−22%) | 13,7k → 8,2k (−40%) | 18,9 → 15,5 (−18%) |
| SWE-bench Pro (hard 51) | 18 | 59,6 → 44,8 (−25%) | 35,8k → 22,7k (−37%) | 42,1 → 30,9 (−27%) |

Desglose del cambio de comportamiento en SWE-bench Pro (29 tareas resueltas por ambos): 27% menos turnos, 54% menos tokens de razonamiento, primera edición en el turno 23 en lugar del 34, y tests reejecutados tras la última edición en el 93% de los intentos resueltos frente al 81%. En Terminal-Bench 2.1 por dificultad, pass@3 es del 100% en tareas fáciles para ambos (4 tareas), 85% → 89% en medianas (53) y 38% → 41% en difíciles (29). No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del tamaño del modelo base thinkingmachines/Inkling-2-Mini, que no se especifica en la información proporcionada.
- El adaptador LoRA en sí ocupa 0,1 GB en el repositorio; su carga en tiempo de ejecución añade una sobrecarga mínima sobre la VRAM del modelo base.
- GPU recomendadas: no disponibles; la evaluación se realizó en HF Sandboxes con vLLM nightly, sin especificar el hardware exacto.
- Compatibilidad con GPU de consumo: no disponible; existe un repositorio GGUF asociado que permitiría, en principio, ejecución con llama.cpp, pero no se detallan requisitos de VRAM ni qué cuantizaciones están disponibles.
- Opciones de despliegue: vLLM (carga del adaptador como LoRA en tiempo de ejecución), llama.cpp (vía el repositorio GGUF), y fusión con PEFT para generar un modelo completo.
- Latencia y throughput: la model card reporta tiempos hasta la solución de 15,5 minutos de media en Terminal-Bench 2.1 y 30,9 minutos en SWE-bench Pro por tarea resuelta, pero no ofrece métricas de tokens por segundo ni latencia por petición.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Rendimiento relevante |
|---|---|---|---|---|---|
| Inkling-2-Mini-hermes-adapted | LoRA sobre modelo multimodal | No disponible | 131k (config. de evaluación) | Apache 2.0 | SWE-bench Pro pass@3 84,0%; Terminal-Bench 2.1 pass@3 73,3% |
| thinkingmachines/Inkling-2-Mini (base) | Modelo multimodal | No disponible | No disponible | No disponible en la información proporcionada | SWE-bench Pro pass@3 72,0%; Terminal-Bench 2.1 pass@3 69,8% |
| Otros adaptadores de agente sobre modelos multimodales | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación con datos en la información proporcionada es frente al modelo base, que es además el punto de referencia natural del adaptador. No se dispone de datos de benchmarks de alternativas de la misma categoría (otros adaptadores de agente o modelos multimodales orientados a SWE) para establecer una comparativa adicional.

## Limitaciones y advertencias

- El adaptador está entrenado específicamente para Hermes Agent con esfuerzo de razonamiento `high`; su comportamiento fuera de ese arnés o con otros niveles de esfuerzo no está caracterizado en la model card.
- Solo la mejora en SWE-bench Pro pass@3 es estadísticamente significativa; la ganancia en Terminal-Bench 2.1 pass@3 (+3,5 puntos) tiene un intervalo de confianza que incluye el cero, y en avg@3 no hay mejora.
- Las evaluaciones se realizaron sin lista de denegación de red en el host, con acceso a herramientas web; los resultados podrían no reproducirse en entornos con restricciones de red.
- Dos tareas de Terminal-Bench 2.1 fallan la instalación de paquetes de su imagen en todos los intentos y nunca se califican; los intentos cuyo flujo del modelo se interrumpió se repitieron hasta tres veces y los no calificados se excluyen para ambos modelos.
- No se dispone de información sobre sesgos, riesgo de alucinación, cobertura idiomática ni comportamiento en dominios ajenos al agente de código.
- Licencia Apache 2.0 en el adaptador, pero la licencia y las restricciones del modelo base thinkingmachines/Inkling-2-Mini no se detallan en la información proporcionada; conviene verificarlas antes de un uso comercial.
- El adaptador no es un modelo autónomo: requiere cargar el modelo base y, para reproducir los resultados, el arnés Hermes Agent en la versión evaluada.
- Los datos de rendimiento proceden del propio autor del adaptador; no se han verificado de forma independiente en la información disponible.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/harness-hub/Inkling-2-Mini-hermes-adapted
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio GGUF del adaptador: https://huggingface.co/harness-hub/Inkling-2-Mini-hermes-adapted-GGUF
- Hermes Agent (NousResearch): https://github.com/NousResearch/hermes-agent
- Dataset Terminal-Bench 2.1: https://huggingface.co/datasets/harborframework/terminal-bench-2.1
- Dataset SWE-bench Pro (hard 51): https://huggingface.co/datasets/harness-hub/swebench-pro-v2-hard51-harbor
