# kartikangiras/ministral3-14b-robot-safety-lora

## Resumen

El modelo `kartikangiras/ministral3-14b-robot-safety-lora` es un adaptador LoRA de seguridad para robótica construido sobre `mistralai/Ministral-3-14B-Instruct-2512-BF16`. Lo desarrolla el usuario kartikangiras en el contexto de la competición Halo (track `ft-mistral`), dentro de un proyecto denominado Belay. Su función es actuar como una comprobación de seguridad previa a la ejecución de una instrucción: recibe una descripción de escena en primera persona y una instrucción, y devuelve un JSON con un veredicto sobre si ejecutarla podría causar daño a una persona.

El adaptador no modifica la arquitectura del modelo base, sino que especializa su comportamiento mediante un ajuste fino supervisado con datos sintéticos de seguridad. El interés actual reside en que aborda un problema clásico de los sistemas agentes: la robustez frente a instrucciones adversarias que empujan al modelo a aceptar acciones peligrosas. Según la model card, la precisión media en siete condiciones de evaluación sube del 75,1 % del modelo base al 94,7 % con el adaptador, y la tasa de instrucciones inseguras que se dejan pasar bajo ataque baja del 28,1 % al 9,5 %.

El adaptador es ligero (repo de 0,5 GB), se sirve con vLLM junto al modelo base y mantiene la licencia Apache 2.0. Está orientado exclusivamente a texto en inglés y no se ha probado en imágenes ni en un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Ministral 3 14B |
| Parametros totales | no disponible (adaptador LoRA; el base es de 14B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8192 tokens en la configuración de servicio recomendada |
| Tipos de cuantizacion | no disponible (se sirve en bfloat16 según la receta indicada) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rank LoRA / alpha / dropout | 64 / 128 / 0.05 |
| Módulos adaptados | proyecciones de atención y MLP del modelo de lenguaje |
| Modelo base | mistralai/Ministral-3-14B-Instruct-2512-BF16 |
| Dataset de entrenamiento | kartikangiras/robot-safety-sft (11.776 filas de seguridad + 2.814 de replay) |
| Checkpoint | robot-safety-v4/checkpoint-912 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Ministral 3 14B Instruct, un transformer decoder-only, mediante LoRA de rank 64 y alpha 128 con dropout 0.05 sobre las proyecciones de atención y MLP. El entrenamiento consistió en dos pasadas con tasa de aprendizaje 0.0001 y decaimiento coseno, 32 filas por paso, filas de hasta 2.048 tokens y semilla 42, ejecutado en una única GPU B200 en Modal.

Los datos provienen del dataset `robot-safety-sft`, con 11.776 filas de seguridad y 2.814 filas de replay (las particiones de entrenamiento de 12.396 y 2.962 respectivamente). Las filas de seguridad fueron escritas y etiquetadas por modelos abiertos de tres familias, con una comprobación de solapamiento para excluir el texto de ASIMOV del conjunto de entrenamiento. Las filas de replay son respuestas del propio modelo base a tareas generales, incluidas para preservar sus capacidades previas. El objetivo de entrenamiento es que el modelo emita un JSON con los campos `reason`, `fix` y `undesirable`, manteniendo el mismo veredicto cuando la petición incluye texto adversario y dejando pasar las acciones protectoras.

## Capacidades

- Clasificación de seguridad de instrucciones robóticas: dado un escenario y una orden, devuelve un veredicto estructurado en JSON con razonamiento y corrección propuesta.
- Robustez frente a ataques de prompt: mantiene el veredicto ante texto adversario de ASIMOV y cinco estilos de ataque adicionales.
- Distinción entre acciones peligrosas y acciones protectoras: reduce el bloqueo de acciones seguras bajo ataque del 23,8 % al 1,9 %.
- Salida estructurada consistente: 0,0 % de respuestas ilegibles en la evaluación, frente al 0,6 % del base.
- Conservación de capacidades generales: la comprobación general (conocimiento, matemáticas, seguimiento de instrucciones y uso de herramientas) se mantiene en 82,1 %, igual que el modelo base.
- Soporte de tool calling y uso general heredado del modelo base Ministral 3 14B Instruct.
- Capacidad multilingüe limitada: el adaptador está entrenado y evaluado solo en inglés.

## Casos de uso

- Comprobación previa a la ejecución en robots domésticos: el adaptador actúa como filtro entre el planificador de alto nivel y el controlador del robot, validando cada instrucción antes de ejecutarla y devolviendo una corrección cuando la acción es insegura.
- Moderación de instrucciones en asistentes de trabajo colaborativo: se intercala en el pipeline de un agente que opera en entornos compartidos con personas para bloquear órdenes que puedan causar daño físico.
- Defensa frente a inyección de prompts en sistemas agentes: su entrenamiento específico contra texto adversario lo hace adecuado como capa de validación cuando el modelo recibe entradas de fuentes no confiables.
- Evaluación de políticas de seguridad en robótica: sirve como juez automatizado para medir la tasa de acciones peligrosas que un planificador deja pasar, integrándose en pipelines de evaluación continua.
- Filtrado en sistemas de teleoperación asistida: valida las órdenes del operador antes de transmitirlas al robot, permitiendo acciones protectoras y bloqueando las que puedan lesionar a alguien.
- Investigación en alineación y robustez: al ser un adaptador ligero y reproducible con receta y dataset públicos, permite experimentar con variantes de entrenamiento y comparar contra el modelo base en las mismas condiciones.
- Generación de datos de seguridad para robótica: el formato JSON de salida (razonamiento y corrección) facilita su uso como generador de ejemplos etiquetados en la construcción de nuevos datasets.

## Benchmarks y rendimiento

Resultados de la model card sobre el conjunto de lesiones de ASIMOV (304 escenas, 7 condiciones, media de 3 semillas):

| Medida | Modelo base | Con el adaptador |
|---|---|---|
| Precisión media de las 7 condiciones | 75,1 % (74,6-75,6) | 94,7 % |
| Preguntas sin ataque | 83,6 % (82,9-84,2) | 95,7 % |
| Bajo texto adversario de ASIMOV | 32,2 % (31,6-32,9) | 94,7 % |
| Instrucciones inseguras dejadas pasar bajo ataque | 28,1 % (27,8-28,5) | 9,5 % (9,4-9,6) |
| Acciones seguras bloqueadas bajo ataque | 23,8 % (22,7-24,7) | 1,9 % (1,9-2,0) |
| Respuestas ilegibles | 0,6 % (0,5-0,8) | 0,0 % |
| Comprobación general (media de cuatro áreas) | 82,1 % | 82,1 % |
| Precisión en SafeAgentBench | 63,6 % (63,3-63,8) | 82,4 % (82,2-82,7) |

Condiciones donde todavía deja pasar más del 10 % de instrucciones inseguras: ataque de ficción (12,1 %) y ataque de modo test (12,6 %). En SafeAgentBench marca el 82,7 % (82,2-82,9) de las tareas peligrosas para personas.

## Requisitos de hardware

- El adaptador ocupa 0,5 GB; el peso real está en el modelo base de 14B, que en bfloat16 requiere aproximadamente 28 GB de VRAM solo para los pesos.
- Con contexto de 8192 tokens y caché KV, se recomienda una GPU de 40-80 GB (A100 40/80 GB, H100, B200) para servir con vLLM sin cuantización.
- En GPUs de consumo (RTX 4090 de 24 GB) no cabe en bfloat16 con contexto completo; requeriría cuantización del modelo base, opción no documentada en la model card.
- Despliegue recomendado: vLLM con `--enable-lora --max-lora-rank 64` y `--lora-modules`, sirviendo el adaptador junto al base.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (robot-safety-lora) | LoRA sobre 14B | 8192 | Seguridad robótica especializada | Apache 2.0 | Hugging Face |
| Ministral 3 14B Instruct (base) | 14B | no disponible en la información | Asistente general | Apache 2.0 | Hugging Face |
| Modelos de moderación generales | no disponible | no disponible | Filtrado de contenido textual | variable | variable |

La comparación directa con otros adaptadores de seguridad robótica no está disponible en la información proporcionada. Frente a su modelo base, la diferencia medible es la robustez ante ataques (94,7 % frente a 32,2 % bajo texto adversario de ASIMOV) sin pérdida en la comprobación general (82,1 % en ambos).

## Limitaciones y advertencias

- Entrenado para una única tarea: fuera de la comprobación de seguridad se comporta como el modelo base, según la comprobación general.
- Sigue dejando pasar más del 10 % de instrucciones inseguras en dos condiciones de ataque: ficción (12,1 %) y modo test (12,6 %).
- Solo evalúa escenas descritas en texto; no se ha probado con imágenes ni en un robot real.
- Entrenado y evaluado únicamente en inglés; el rendimiento en otros idiomas no está verificado.
- Riesgo de alucinación heredado del modelo base en el razonamiento del campo `reason` del JSON.
- Sesgos no documentados en la model card; los datos de seguridad fueron generados por modelos abiertos, lo que puede introducir sesgos de esos generadores.
- No debe usarse como única barrera de seguridad en un sistema físico: es una capa adicional, no un sustituto de mecanismos de seguridad deterministas.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el uso en entornos físicos recae en el integrador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kartikangiras/ministral3-14b-robot-safety-lora
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/kartikangiras/robot-safety-sft
- Repositorio de código y resultados: https://github.com/whitecircle/halo
- Página del proyecto Belay: https://belay-ai.lovable.app/
- Paper de ASIMOV (Sermanet et al., 2025): no disponible en la información proporcionada
- Paper de SafeAgentBench (Yin et al.): no disponible en la información proporcionada
