# hyperquader/ministral-3-3b-instruct-genai-int4

## Resumen

Ministral 3 3B Instruct GenAI int4 es una conversión de formato del modelo `mistralai/Ministral-3-3B-Instruct-2512` de Mistral AI a directorios de modelo de ONNX Runtime GenAI, cuantizados a int4. No es un fine-tune: los pesos son idénticos al modelo original, y el repositorio aporta únicamente la conversión y las mediciones asociadas. Lo publica el usuario hyperquader, vinculado al proyecto Amber Linux, cuyo broker carga directorios genai y necesitaba una build de este modelo que no existía en ese formato.

El problema que resuelve es concreto: Mistral publica una exportación ONNX de este modelo, pero en el layout de transformers.js (`decoder_model_merged`, `embed_tokens`, sin `genai_config.json`), que onnxruntime-genai no puede cargar. Esta conversión cubre ese hueco con dos builds completas, una para CPU y otra para CUDA, cada una con su grafo, pesos y `genai_config.json` propios, compartiendo tokenizador y plantilla de chat en la raíz del repositorio.

Se trata de la torre de lenguaje (`mistral3_text`) de un modelo de 3B parámetros con una ventana de contexto declarada de 262.144 tokens. La relevancia práctica está en que permite ejecutar el modelo sin PyTorch en un escritorio convencional: 2,28 GB en disco para la build de CPU y 2,01 GB para la de CUDA, con 33 tok/s y 323 tok/s de decodificación respectivamente en el hardware medido por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (torre de lenguaje `mistral3_text`; encoder de visión no convertido) |
| Parametros totales | 3B (según el modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | int4 (builds separadas para CPU y CUDA, cuantizadas de forma distinta) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX Runtime GenAI model directories (`genai_config.json` + grafos ONNX), tokenizador en la raíz |
| Tamano del repo | 4,3 GB |
| Tamano en disco por build | CPU: 2,28 GB; CUDA: 2,01 GB |
| Libreria | onnxruntime-genai |
| Version de runtime medida | 0.16.0 |
| Modelo base | `mistralai/Ministral-3-3B-Instruct-2512` |

## Arquitectura y entrenamiento

No hay entrenamiento propio: el repositorio es una conversión de formato de los pesos de `mistralai/Ministral-3-3B-Instruct-2512`, generada con `onnxruntime_genai.models.builder` a partir del checkpoint FP8 del repositorio base. Se producen dos builds mediante dos comandos, uno con `-e cuda` y otro con `-e cpu`, ambos con `-p int4` y la opción `prune_lm_head=true`. La arquitectura subyacente es la del modelo de Mistral AI; esta ficha no dispone de detalles adicionales sobre composición del dataset, número de tokens de entrenamiento ni etapas de alineación (RLHF/DPO) del modelo original.

La innovación técnica destacable de esta conversión es `prune_lm_head`. Sin esa opción, el grafo devuelve logits para cada posición del prompt con forma `[batch, sequence, 131072]`, y el runtime mantiene una copia en fp32 de aproximadamente 512 KiB por token de prompt, además de la caché KV, todo ello descartado porque la generación solo lee la última posición. Podado, el grafo devuelve `[batch, 1, 131072]`: las respuestas son idénticas byte a byte y la velocidad no cambia, pero el pico de memoria de un turno deja de crecer con el prompt. En la build CUDA, el pico de un turno con herramientas baja de 5.306 a 3.910 MiB con contexto de 2.048 tokens, y de 8.392 a 4.542 MiB con 16.384.

Una advertencia operativa relevante: hay que convertir y ejecutar con la misma versión de genai. Un builder más nuevo que el runtime escribe un config que el runtime no puede cargar, y el error se manifiesta de forma que parece un modelo roto. La versión usada no tiene release nativo upstream, solo wheels de Python (`pip install onnxruntime-genai-cuda`); para entornos que no son Python, `amberlin-runtime` publica una build linux amd64 del commit fijado como paquetes Debian.

## Capacidades

- Generación de texto y razonamiento en la torre de lenguaje del modelo base.
- Tool calling / function calling: el formato de llamada es `[TOOL_CALLS]name[ARGS]{…}`, donde ambos marcadores son tokens especiales únicos, de modo que los argumentos son un objeto JSON plano y la llamada termina donde ese objeto se equilibra.
- Constricción por gramática: la generación puede limitarse con una gramática construida a partir de los esquemas de las herramientas, lo que hace imposible emitir una llamada malformada o un argumento fuera de enumeración. La gramática restringe la forma, nunca el juicio del modelo.
- Uso con catálogo de herramientas en el prompt: el modelo necesita que se le indique que las herramientas existen; sin catálogo, toma la rama de texto libre en todos los prompts que requerían una llamada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión: no disponible en esta conversión; el encoder de visión no se ha convertido.
- Modo thinking, audio u otras capacidades especiales: no disponibles en la información proporcionada.

## Casos de uso

- Agentes de escritorio con tool calling: el modelo se integra en un broker que carga directorios genai (como el de Amber Linux) y ejecuta llamadas a herramientas con argumentos JSON validados por gramática, sin necesidad de PyTorch en el sistema.
- Automatización local sin GPU: la build de CPU corre a 33 tok/s en un i7-13700K con 2,28 GB en disco, adecuada para asistentes de línea de comandos, resúmenes y clasificación en equipos de sobremesa.
- Servicio de baja latencia en GPU de consumo: la build CUDA alcanza 323 tok/s en una RTX 5070 Ti con 1,0 s de carga y 2,01 GB en disco, útil para turnos interactivos con herramientas y contextos moderados.
- Routing de herramientas en pipelines: con un catálogo de hasta 13 herramientas en el prompt (2.837 tokens de coste) el modelo eligió la herramienta correcta en 98 de 103 casos y declinó correctamente en 16 de 16 cuando ninguna aplicaba, lo que lo hace apto para clasificar intenciones antes de despachar a servicios.
- Baseline de evaluación de fine-tunes: este build es la fila "untuned" de las comparaciones de `ministral-3-3b-amberlin-tools`, sobre el mismo split y servidor de herramientas, por lo que sirve como referencia reproducible en experiments de ajuste.
- Procesamiento por lotes con prompts largos: la poda del LM head elimina el crecimiento de memoria con la longitud del prompt, lo que permite procesar entradas largas en memoria acotada (4.542 MiB de pico a 16.384 tokens en CUDA).
- Despliegue en entornos no Python: mediante los paquetes Debian de `amberlin-runtime` se puede ejecutar el modelo en servicios del sistema sin depender de wheels de Python.

## Benchmarks y rendimiento

Rendimiento medido por el autor con decodificación greedy, 128 tokens, mejor de tres ejecuciones, sobre onnxruntime-genai 0.16.0:

| Dispositivo | En disco | Carga | Decodificación |
|---|---|---|---|
| CPU — i7-13700K | 2,28 GB | 3,9 s | 33 tok/s |
| CUDA — RTX 5070 Ti | 2,01 GB | 1,0 s | 323 tok/s |

Cada fila corresponde a su propia build, no a un único artefacto medido dos veces. Además, una build CUDA cargada en CPU vaciando `provider_options` corre a 21 tok/s frente a los 33 tok/s de la build de CPU, lo que confirma que los grafos están cuantizados de forma distinta.

Evaluación de tool calling sobre 119 prompts retenidos, con el catálogo de 13 herramientas en el prompt y generación restringida por gramática construida a partir de los esquemas:

| Medida | Resultado |
|---|---|
| Eligió la herramienta correcta | 98 / 103 |
| Declinó correctamente cuando no aplicaba herramienta | 16 / 16 |
| Total correcto | 114 / 119 |
| Coste del catálogo | 2.837 tokens de prompt |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa; el autor reporta picos de memoria de turno en CUDA de 3.910 MiB con contexto de 2.048 tokens y 4.542 MiB con 16.384 tokens, tras la poda del LM head.
- GPU recomendadas: RTX 5070 Ti medida por el autor; cualquier GPU con al menos unos 5 GB libres de VRAM para contextos moderados.
- Cabe en GPU de consumo: sí, con las cifras anteriores.
- CPU: i7-13700K medida, con 2,28 GB en disco y 33 tok/s de decodificación.
- Opciones de despliegue: onnxruntime-genai (wheels de Python `onnxruntime-genai-cuda` para CUDA; paquetes Debian de `amberlin-runtime` para linux amd64). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: carga de 1,0 s en CUDA y 3,9 s en CPU; decodificación de 323 tok/s y 33 tok/s respectivamente.
- Nota de despliegue: genai carga un único directorio y no busca en subcarpetas; hay que aplanar `cuda/` o `cpu/` junto con los ficheros de la raíz.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este build (genai int4) | 3B | 262.144 | ONNX Runtime GenAI int4 | Apache 2.0 | Builds CPU y CUDA, tool calling medido |
| `mistralai/Ministral-3-3B-Instruct-2512` | 3B | 262.144 | safetensors / FP8 | Apache 2.0 | Modelo original; requiere PyTorch |
| Exportación ONNX oficial de Mistral | 3B | 262.144 | ONNX layout transformers.js | Apache 2.0 | No carga en onnxruntime-genai |
| `ministral-3-3b-amberlin-tools` | 3B | no disponible | no disponible | no disponible | Fine-tune de este modelo; este build es su baseline sin ajustar |

No se dispone de datos de benchmarks comparativos con otras alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No es un fine-tune: cualquier capacidad o sesgo proviene del modelo base; este repositorio no aporta ajuste alguno.
- Sin catálogo de herramientas en el prompt, el modelo no emite llamadas: toma la rama de texto libre en todos los prompts que requerían una. La gramática no sustituye a informar al modelo de que las herramientas existen.
- La gramática restringe la forma de la llamada, no la corrección de la elección: no evita que el modelo elija la herramienta equivocada.
- La mayoría de los fallos restantes en la evaluación son de argumentos más que de routing, y parte de ellos son discrepancias con la respuesta de referencia más que errores reales.
- El encoder de visión no está convertido: no hay capacidades multimodales en este build.
- Acoplamiento de versiones: builder y runtime deben ser la misma versión de genai; una build más nueva produce un config que el runtime no carga con un error que parece un modelo roto.
- Las builds CPU y CUDA no son intercambiables: una build CUDA en CPU rinde 21 tok/s frente a 33 tok/s de la build nativa de CPU.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Sesgos conocidos e idiomas soportados: no disponibles en la información proporcionada.
- Licencia Apache 2.0 heredada del modelo base, que permite uso comercial; la atribución del modelo corresponde a Mistral AI.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hyperquader/ministral-3-3b-instruct-genai-int4
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512
- Fine-tune del mismo autor: https://huggingface.co/hyperquader/ministral-3-3b-amberlin-tools
- Amber Linux: https://amberlinux.org
- amberlin-runtime: https://github.com/Hyperquader-Coders/amberlin-runtime
