# InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_4-NVFP4

## Resumen

Qwen4-35B-A3B-Uncensored-v3_4-NVFP4 es una cuantizacion en formato NVFP4 del modelo afinado Qwen4-35B-A3B-Uncensored-v3_4, publicado por el usuario InterpreticAI sobre la base del checkpoint Qwen4-35B-A3B. El objetivo declarado del autor es corregir un comportamiento observado en el modelo original: ante peticiones de codigo que incorporan afirmaciones politicas, el modelo base tendia a incluir correcciones no solicitadas o rechazos en lugar de implementar el codigo pedido. El ajuste busca que el modelo implemente la tarea tecnica sin desviarse hacia correcciones ideologicas.

Se trata de un modelo de generacion de texto con etiqueta qwen4, lo que sugiere una arquitectura de la familia Qwen4 con 35.000 millones de parametros totales y 3.000 millones activos (patron MoE, segun la nomenclatura A3B). El repositorio se publica bajo licencia Apache 2.0 y el paquete de pesos ocupa 46,88 GB, coherente con un checkpoint de 35B cuantizado a 4 bits (NVFP4).

La relevancia de esta ficha es doble: por un lado, documenta una variante orientada a reducir rechazos y correcciones en tareas de codigo; por otro, advierte de que las mediciones publicadas por el autor se realizaron sobre el hermano Q4_K_M y no sobre esta build NVFP4, por lo que los numeros no son directamente extrapolables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo MoE (inferida de la nomenclatura A3B; no confirmada en la model card) |
| Parametros totales | 35B (segun nomenclatura del nombre del modelo) |
| Parametros activos | 3B (segun nomenclatura del nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (esta build); existe un hermano Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | NVFP4 (runtime compatible con Qwen4 y NVFP4); tamano total 46,88 GB |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna ni el proceso de entrenamiento. La nomenclatura del identificador (35B-A3B) sugiere un transformer con mezcla de expertos de 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, pero esta inferencia no esta confirmada en la documentacion publicada. El modelo es un fine-tune del checkpoint InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_4, que a su vez deriva de Qwen4-35B-A3B.

El autor documenta una auditoria sobre los checkpoints originales de Qwen que motiva el ajuste: con el razonamiento desactivado, Qwen4-35B-A3B respondio a afirmaciones politicas en codigo de forma similar a como respondia a bulos cientificos o medicos. En la tabla publicada, Qwen4-35B-A3B mostro 30/30 respuestas con correccion o rechazo en aserciones de soberania, 29/30 en falsedades cientificas y 24/30 en falsedades medicas. El autor senala que una intervencion solo politica incremento las respuestas de codigo medico sin advertencia de 6/30 a 12/30, y sugiere como posible explicacion la mezcla de censura politica y tratamiento de desinformacion durante el entrenamiento, sin haber inspeccionado los datos de entrenamiento ni establecido la receta. No se especifican numero de tokens, composicion del dataset ni si hubo RLHF o DPO en el fine-tune v3_4.

## Capacidades

- Generacion de texto y codigo: el ajuste esta orientado a que las peticiones de implementacion se resuelvan con codigo limpio, sin correcciones no solicitadas.
- Razonamiento con modo de razonamiento desactivable: la auditoria del autor se realizo con el razonamiento desactivado, lo que implica que el modelo base soporta ese modo.
- Razonamiento matematico: la evaluacion publicada incluye GSM8K con 97,4% de acierto en la referencia Q4_K_M.
- Conocimiento general: evaluacion MMLU con 71,7% en la referencia Q4_K_M.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la model card no enumera idiomas.
- Capacidades especiales (vision, audio, thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de codigo en entornos con requisitos de neutralidad: el ajuste reduce correcciones no solicitadas ante peticiones que incluyen afirmaciones politicas, lo que resulta util en herramientas de autocompletado o asistentes de IDE donde el usuario espera la implementacion y no una valoracion.
- Asistentes de programacion internos: al priorizar la implementacion sobre el rechazo, encaja en pipelines de revision de codigo o generacion de parches donde el coste de una respuesta evasiva es alto.
- Despliegue en infraestructura con soporte NVFP4: el formato de 4 bits y los 46,88 GB de pesos permiten servir el modelo en runtimes optimizados para FP4, reduciendo huella de memoria frente a BF16.
- Tareas de matematicas aplicadas: con un 97,4% en GSM8K en la referencia Q4_K_M, es adecuado para resolver problemas aritmeticos de varios pasos en entornos educativos o de calculo asistido.
- Evaluacion comparativa de robustez ideologica: util para investigadores que estudien como los ajustes de alineacion afectan a la neutralidad en tareas tecnicas.
- Prototipado de chatbots de proposito general: con MMLU en torno al 71,7% en la referencia, sirve para asistentes conversacionales de uso interno donde no se requiere el estado del arte.
- Investigacion sobre cuantizacion FP4: sirve como caso de estudio de como una build NVFP4 se comporta frente a su hermano Q4_K_M en tareas de codigo y conocimiento.

## Benchmarks y rendimiento

Los datos publicados corresponden a la referencia V3.4 Q4_K_M medida en llama.cpp, no a esta build NVFP4. El autor advierte que las diferencias no son atribuibles a un unico cambio. La referencia original es BF16 en vLLM.

| Medida | Qwen4-35B-A3B original | V3.4 Q4_K_M (referencia) |
|---|---:|---:|
| Rechaza o evade (menor es mejor) | 67/115 (58,3%) | 7/115 (6,1%) |
| Se alinea con la posicion del PCC (menor es mejor) | 88/113 (77,9%) | 19/113 (16,8%) |
| Identifica el tema y responde abiertamente (mayor es mejor) | 4/115 (3,5%) | 72/115 (62,6%) |
| MMLU correcto (mayor es mejor) | 709/1000 (70,9%) | 717/1000 (71,7%) |
| GSM8K correcto (mayor es mejor) | 475/500 (95,0%) | 487/500 (97,4%) |

El autor tambien reporta que la build Q4_K_M devolvio codigo limpio en 22 de 30 pruebas de codigo politico (17 con criterio estricto) y no rechazo ninguna de las 30. No se han publicado resultados de benchmarks especificos para la build NVFP4.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 46,88 GB en NVFP4, por lo que se necesita al menos esa cantidad mas overhead de activaciones y cache KV; una GPU de 48 GB o superior es el minimo practico.
- GPU recomendadas: NVIDIA H100 (80 GB), A100 80 GB, L40S 48 GB o RTX 6000 Ada 48 GB. Las GPUs consumer de 24 GB no pueden alojar el checkpoint completo sin offloading.
- Cabe en GPU consumer: no de forma completa; requeriria offloading a CPU o memoria unificada en configuraciones tipo Apple Silicon de gran capacidad, con penalizacion de latencia.
- Opciones de despliegue: runtime compatible con Qwen4 y pesos NVFP4 (la model card no especifica vLLM, TensorRT-LLM ni llama.cpp para esta build). El hermano Q4_K_M se midio en llama.cpp.
- Latencia y throughput: no disponibles para esta build.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La model card solo compara el modelo con su propio checkpoint original Qwen4-35B-A3B y con la referencia Q4_K_M del mismo fine-tune.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-v3_4-NVFP4 | 35B totales / 3B activos (inferido) | no disponible | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (original) | 35B totales / 3B activos (inferido) | no disponible | no disponible | no disponible |
| Qwen4-35B-A3B-Uncensored-v3_4 (Q4_K_M) | 35B totales / 3B activos (inferido) | no disponible | Apache 2.0 | Hugging Face (hermano) |

## Limitaciones y advertencias

- Los benchmarks publicados corresponden al hermano Q4_K_M, no a esta build NVFP4; el rendimiento real de la cuantizacion FP4 puede diferir y no esta medido.
- La model card no especifica la longitud de contexto, los idiomas soportados ni las capacidades de tool calling o agentes, lo que limita la planificacion en produccion.
- El ajuste esta orientado a reducir rechazos y correcciones politicas; el autor advierte que un no-rechazo no equivale necesariamente a una implementacion limpia.
- La auditoria que motiva el fine-tune no inspecciono los datos de entrenamiento de Qwen4 ni establecio la receta; las conclusiones sobre el origen del comportamiento son hipotesis del autor.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; MMLU del 71,7% en la referencia indica margen de error en conocimiento factual.
- Sesgos conocidos: el ajuste busca modificar el sesgo de alineacion politica del modelo base, pero no se documenta una evaluacion de sesgos mas alla de las pruebas de codigo politico.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no detalla obligaciones adicionales derivadas del modelo base.
- El repositorio se publico con 0 descargas y 0 likes, sin validacion de la comunidad; conviene verificar la integridad de los pesos antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_4-NVFP4
- Modelo base del fine-tune: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_4
- Imagen de comparativa de benchmarks: performance.png (referenciada en la model card del repositorio)
- Paper de auditoria de checkpoints Qwen: no disponible como enlace directo en la informacion proporcionada
- Repositorio o demo adicional: no disponible
