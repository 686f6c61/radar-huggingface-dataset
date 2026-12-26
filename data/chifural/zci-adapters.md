# chifural/zci-adapters

## Resumen
ZCI adapters es un conjunto de veinte adaptadores LoRA de rango 16 para el modelo base Qwen3-0.6B, publicado por chifural bajo el sello de investigación Zanii Cognitive Intelligence. Su objetivo funcional es enseñar al modelo a responder preguntas de cálculo y datos escribiendo un programa corto
en lugar de contestar de forma directa. El repositorio no distribuye pesos completos, sino ficheros de adaptadores en formato safetensors compatibles con PEFT, de aproximadamente 40 MB cada uno (0,8 GB en total).

Los adaptadores proceden de dos experimentos: `e006` (250 tareas propias) y `e015` (300 tareas externas generadas con Reasoning Gym más 150 tareas de estilo propio). El dato más relevante para evaluar el modelo es que, en tareas externas, la mejor variante (`matched`) obtiene un 27,7 % de acierto frente al 45,0 % del propio Qwen3-0.6B con su modo de razonamiento activado; la mayor parte de la capacidad adquirida queda limitada al estilo de tareas usado en entrenamiento.

La relevancia de la ficha es, por tanto, metodológica: sirve para estudiar transferencia de habilidades en modelos pequeños y para comparar adaptadores entre semillas y frente a un control. El autor lo declara explícitamente como material de investigación, no apto para producción.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen3-0.6B; rango 16 |
| Parametros totales | Adaptador de aproximadamente 40 MB por carpeta; parámetros totales del adaptador no disponibles |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible; los adaptadores se distribuyen en safetensors sin cuantizar |
| Idiomas soportados | Inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores LoRA para PEFT) |

## Arquitectura y entrenamiento
Los adaptadores son LoRA de rango 16 montados sobre Qwen3-0.6B mediante la librería PEFT. Se organizan en dos experimentos con tres semillas de entrenamiento cada uno (`-0`, `-1`, `-2`). En `e006` se entrenan tres variantes: `first` (primer grupo de tipos de tarea), `plain` (posteriormente entrenado en tipos nuevos) y `replay` (tipos nuevos mezclados con los anteriores). En `e015` se entrenan `matched`, con pares correctos de pregunta y programa, y `mismatched`, un grupo de control entrenado deliberadamente con pares incorrectos.

Los datos de entrenamiento consisten en 206 programas escritos por Qwen3-4B, de los que se conservaron únicamente los que producían la respuesta correcta; el dataset no está publicado. Se incorporan además 300 tareas externas generadas con Reasoning Gym y 150 tareas de estilo propio para la evaluación de `e015`. La evaluación se realizó con las instrucciones y el ejecutor de programas propios del proyecto, que no se distribuyen, y las respuestas se compararon con referencias conocidas. No se documenta en la información disponible ninguna fase de RLHF o DPO.

## Capacidades
- Generación de texto en inglés sobre el modelo base Qwen3-0.6B.
- Resolución de tareas de cálculo y datos mediante la escritura de un programa corto, en lugar de una respuesta directa.
- Ejecución implícita de razonamiento paso a paso a través del código generado (requiere un ejecutor externo en sandbox).
- Capacidad de razonamiento propia de Qwen3-0.6B, con etiquetas think disponibles en el modelo base, ajena a los adaptadores.
- Soporte multilingüe limitado al inglés: no se ha probado en otros idiomas.
- No se documentan capacidad de tool calling, function calling ni uso como agente multi-paso.
- No se documentan capacidades de visión ni de audio.

## Casos de uso
- Estudio de transferencia de habilidades: comparar el rendimiento de `matched` frente al modelo base con razonamiento activo para medir cuánto de lo aprendido generaliza fuera del estilo de entrenamiento.
- Evaluación comparativa de semillas: entrenar y evaluar las tres semillas `e015-test-0`, `-1` y `-2` para estimar la varianza del proceso de adaptación LoRA.
- Diseño de controles experimentales: utilizar `mismatched` como línea base negativa que cuantifica el efecto del emparejamiento correcto entre pregunta y programa.
- Experimentos de currículo de entrenamiento: contrastar las variantes `first`, `plain` y `replay` para estudiar si el repaso de tareas previas evita el olvido catastrófico en adaptadores pequeños.
- Investigación sobre ejecución simbólica asistida por modelos: combinar el adaptador con un intérprete de Python en sandbox para convertir preguntas numéricas en scripts verificables.
- Validación de pipelines de fine-tuning con PEFT: servir como referencia reproducible de carga de adaptadores sobre un modelo de 0,6 B con `PeftModel.from_pretrained` y `snapshot_download` con patrones `allow_patterns`, útil también en Windows.
- Docencia y prototipado en entornos con recursos limitados: el modelo base de 0,6 B y adaptadores de 40 MB permiten experimentar con fine-tuning en GPU de consumo.

## Benchmarks y rendimiento
Resultados publicados por el autor en tareas reservadas, media de tres semillas de entrenamiento. Las filas de razonamiento son una ejecución cada una.

Primer experimento (`e006-*`), 250 tareas de estilo propio:

| Variante | Acierto |
|---|---|
| Modelo base, preguntado por un programa | 0 % |
| Modelo base, razonamiento propio | 7,2 % |
| `first` | 33,2 % |
| `plain` | 48,9 % |
| `replay` | 52,3 % |

Segundo experimento (`e015-*`), 300 tareas externas de Reasoning Gym y 150 tareas de estilo propio:

| Variante | Tareas externas | Estilo propio |
|---|---|---|
| Modelo base, preguntado por un programa | 7,0 % | 2,0 % |
| `mismatched` (control) | 0 % | 0 % |
| `matched` | 27,7 % | 48,4 % |
| Modelo base, razonamiento propio | 45,0 % | 8,7 % |

En tareas externas, `matched` queda 17,3 puntos por debajo del razonamiento propio del modelo base (intervalo de confianza del 95 %: 11,3 a 23,3). El autor indica que, en la mitad de los 20 tipos de tarea externos, `matched` obtiene menos del 5 % de acierto. No hay benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- El modelo base Qwen3-0.6B puede ejecutarse en GPU de consumo; el adaptador añade aproximadamente 40 MB por carpeta, por lo que la VRAM adicional es despreciable.
- VRAM estimada para inferencia no disponible en la información proporcionada; depende del backend y de la cuantización elegida para el modelo base.
- GPU recomendadas: no disponible en la información proporcionada. El tamaño del modelo base permite ejecución en RTX 4090, GPUs de gama media y, según cuantización, en CPU.
- Opciones de despliegue: carga mediante `transformers` y `peft`; el resto de backends (vLLM, llama.cpp, Ollama, TGI) no se documenta, y los adaptadores se distribuyen en safetensors, no en GGUF.
- Latencia y throughput: no disponibles. La generación de código y su ejecución posterior en un intérprete externo añade un coste no cuantificado por el autor.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZCI adapters (`matched`) sobre Qwen3-0.6B | LoRA rango 16 sobre 0,6 B | No disponible | 27,7 % en tareas externas; 48,4 % en estilo propio | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-0.6B (base, razonamiento propio) | 0,6 B | No disponible | 45,0 % en tareas externas; 8,7 % en estilo propio | Apache 2.0 | Hugging Face |
| ZCI adapters (`mismatched`, control) | LoRA rango 16 sobre 0,6 B | No disponible | 0 % en ambas particiones | Apache 2.0 | Hugging Face |
| Otros adaptadores LoRA para Qwen3-0.6B | No disponible | No disponible | No disponible | No disponible | No disponible en la información proporcionada |

La comparación directa relevante es con el propio modelo base: los adaptadores ganan ampliamente en el estilo de tareas de entrenamiento y pierden en tareas externas frente al modo de razonamiento de Qwen3-0.6B.

## Limitaciones y advertencias
- En tareas escritas por terceros, la mejor variante es menos precisa que el modelo base con su razonamiento activado.
- Gran parte de la mejora en tareas externas se concentra en aritmética simple; en la mitad de los 20 tipos de tarea externos, `matched` no supera el 5 %.
- La mayor parte de lo aprendido pertenece al estilo de tareas propio del proyecto, no a una capacidad generalizable.
- El modelo genera código: debe ejecutarse solo en un sandbox.
- No se ha evaluado seguridad, sesgos ni idiomas distintos del inglés.
- Las pruebas fueron realizadas por los propios autores y no han sido replicadas por terceros.
- Las puntuaciones se midieron con las instrucciones y el ejecutor de programas del proyecto, que no se incluyen en el repositorio; sin ellos se deben esperar resultados distintos.
- La variante `mismatched` es un control entrenado con pares incorrectos a propósito y no sirve para responder preguntas.
- Uso previsto exclusivamente como material de investigación: no para producción, asesoramiento de ningún tipo ni decisiones sobre personas.
- Licencia Apache 2.0, compatible con uso comercial, pero con las limitaciones anteriores como advertencia para su integración en sistemas reales.
- Repositorio recién publicado (0 descargas, 0 likes en la información proporcionada), sin validación externa.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/chifural/zci-adapters
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Reasoning Gym: https://github.com/open-thought/reasoning-gym
