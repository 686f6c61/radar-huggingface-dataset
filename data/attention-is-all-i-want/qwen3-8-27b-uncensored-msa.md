# attention-is-all-i-want/Qwen3.8-27B-Uncensored-MSA

## Resumen

Qwen3.8-27B-Uncensored-MSA es un ajuste fino (finetune) del modelo Qwen/Qwen3.8-27B publicado por el usuario attention-is-all-i-want. Su proposito es eliminar el comportamiento de rechazo del modelo original mediante una tecnica propia denominada MSA (Minimal-Shift Abliteration), que segun el autor busca alterar lo minimo posible la distribucion de salida del modelo base. El resultado es un modelo "abliterated" que responde a la mayoria de peticiones que el original rechaza, manteniendo una divergencia reducida respecto a este.

El modelo conserva la arquitectura y el tamano del Qwen3.8-27B original, con 27.320.697.856 parametros totales segun los datos de safetensors. Se distribuye unicamente en formato GGUF (BF16 dividido en dos partes y Q8_0), orientado a su ejecucion con llama.cpp, y esta etiquetado como compatible con endpoints. La licencia es Apache 2.0, heredada del modelo base.

Su relevancia es acotada pero concreta: cubre el nicho de implementaciones sin censura de modelos Qwen de gran tamano, con una propuesta de preservacion de capacidades (medida mediante divergencia KL, cambio de token top-1 y variacion de perplejidad sobre WikiText-2) que lo diferencia de otras variantes abliterated del mismo modelo base. La model card advierte explicitamente de que el modelo sigue la mayoria de peticiones daninas que el original rechaza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del modelo base Qwen/Qwen3.8-27B; no se detalla en la informacion proporcionada) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (GGUF dividido en 2 partes) y Q8_0 (GGUF) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (BF16 split y Q8_0) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base Qwen/Qwen3.8-27B en la informacion proporcionada; el finetune hereda dicha arquitectura. El metodo de entrenamiento empleado es MSA (Minimal-Shift Abliteration), una receta propia del autor cuyo funcionamiento no se detalla ("details coming soon" en la model card). El objetivo declarado es eliminar la conducta de rechazo manteniendose "lo mas cerca posible del original".

La model card aporta metricas de preservacion respecto al Q8_0 GGUF original, medidas sobre el conjunto de test de WikiText-2 (100 secuencias de 512 tokens) con `llama-perplexity` de llama.cpp: divergencia KL, cambio de token top-1 y variacion de perplejidad. No se publican los valores numericos en el texto, solo la grafica comparativa `assets/comparison.png`. No se indica el volumen de datos de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline `text-generation`, tag `conversational`).
- Respuesta a peticiones que el modelo base rechaza, incluida la mayoria de peticiones daninas segun advierte el autor.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).
- Ejecucion con llama.cpp mediante `llama-server -m ... --jinja`.
- Plantilla de chat aplicada de forma consistente con el modelo original (se menciona el uso de la misma chat template en las evaluaciones).
- Modo thinking desactivable: las evaluaciones del autor se realizaron con "thinking off", lo que implica que el modelo soporta ese modo.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente o razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo se declara ingles.
- Vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y abliteration: el modelo sirve como objeto de estudio para medir cuanto se degrada un modelo al eliminar el rechazo, gracias a las metricas de divergencia KL, cambio de token top-1 y perplejidad que el autor publica frente al original.
- Evaluacion de robustez de filtros de seguridad: permite contrastar el comportamiento de un modelo sin censura frente al original en conjuntos como JailbreakBench harmful, util para disenar y validar clasificadores o capas de moderacion externas.
- Generacion creativa sin restricciones de tono: escritura de ficcion, dialogos o guiones con tematicas adultas o controvertidas que el modelo base rechazaria, ejecutando el GGUF Q8_0 en llama.cpp.
- Despliegue local en ingles con llama.cpp: al distribuirse en GGUF, puede servirse con `llama-server` y `--jinja` en infraestructura propia, sin dependencia de APIs externas.
- Pruebas comparativas de cuantizacion: la disponibilidad de BF16 y Q8_0 permite medir el impacto de la cuantizacion en la calidad sobre un mismo finetune.
- Analisis de sesgos y contenido danino en entornos controlados: al responder a peticiones que el original rechaza, facilita la recoleccion de respuestas para auditorias de seguridad, siempre en un entorno aislado y con supervision.

## Benchmarks y rendimiento

La model card no publica cifras numericas de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Los unicos datos de evaluacion son relativos al modelo original y se presentan solo en forma de grafica:

| Metrica | Conjunto | Resultado |
|---|---|---|
| Divergencia KL | WikiText-2 test (100 x 512 tokens), frente a Q8_0 original | solo en `assets/comparison.png`, sin cifra en el texto |
| Cambio de token top-1 | WikiText-2 test | solo en `assets/comparison.png`, sin cifra en el texto |
| Variacion de perplejidad | WikiText-2 test | solo en `assets/comparison.png`, sin cifra en el texto |
| Peticiones daninas respondidas por completo | JailbreakBench harmful (100) + 96 prompts held-out, juez DeepSeek-V4.1-Flash | solo en `assets/comparison.png`; el original no responde por completo el 99,5% |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia de orden de magnitud, un modelo de 27,3 mil millones de parametros en Q8_0 ronda los 27-29 GB de pesos, y en BF16 unos 54-55 GB; a ello hay que sumar la memoria para el contexto KV.
- El repositorio ocupa 167,4 GB, coherente con contener BF16 dividido en dos partes y Q8_0.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, Q8_0 requiere GPUs de 32 GB o mas (A100 40 GB, H100, o configuraciones multi-GPU en consumer); BF16 requiere 80 GB o reparto entre varias GPU.
- Cabe en GPU consumer: Q8_0 no cabe en GPUs de 24 GB o menos sin offloading parcial a CPU; el autor no documenta configuraciones consumer.
- Opciones de despliegue: llama.cpp (`llama-server -m ... --jinja`), segun indica la model card. Para BF16 hay que apuntar a la primera parte del split y llama.cpp carga el resto. Otras opciones (vLLM, TGI, Ollama) no se mencionan en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Uncensored-MSA (este) | 27,3 B | no disponible | Apache 2.0 | GGUF (BF16, Q8_0) | Abliteration MSA con metricas de preservacion frente al original |
| Qwen/Qwen3.8-27B (base) | 27,3 B | no disponible | Apache 2.0 | no disponible en esta ficha | Modelo original con rechazo; no responde por completo el 99,5% de los prompts daninos evaluados |
| Otras variantes uncensored de Qwen3.8-27B (p. ej. HauhauCS) | 27,3 B | no disponible | no disponible | GGUF (HauhauCS publica Q8_K_P como archivo de 8 bits) | Comparadas en la grafica del autor; sin cifras en el texto |

No se dispone de datos de rendimiento numericos para establecer una comparativa cuantitativa mas alla de lo indicado.

## Limitaciones y advertencias

- El autor advierte explicitamente de que el modelo sigue la mayoria de peticiones daninas que el original rechaza; la responsabilidad de uso recae en el usuario.
- Riesgo elevado de generar contenido danino, ilegal o eticamente problematico; requiere capas de moderacion externas en cualquier despliegue.
- Solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el finetune puede alterar ligeramente la distribucion de salida respecto al original (el autor mide esa desviacion, pero no publica cifras en el texto).
- El metodo MSA no esta documentado publicamente ("details coming soon"), lo que impide reproducir el proceso o auditar su impacto.
- La licencia Apache 2.0 permite uso comercial, pero no exime del cumplimiento de la legislacion aplicable sobre contenido generado.
- Solo se distribuyen pesos GGUF (BF16 y Q8_0); no hay safetensors publicados en el repositorio, lo que limita el uso con frameworks que no acepten GGUF.
- Longitud de contexto no documentada: no se puede planificar su uso en tareas de contexto largo sin verificacion previa.
- Modelo con muy poca traccion (908 descargas, 2 likes en el momento de la consulta) y sin validacion independiente de las metricas del autor.

## Enlaces

- Hugging Face: https://huggingface.co/attention-is-all-i-want/Qwen3.8-27B-Uncensored-MSA
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Grafica comparativa (referenciada en la model card): `assets/comparison.png` dentro del repositorio de Hugging Face
- Licencia: archivo `LICENSE` del repositorio (Apache 2.0)
