# inclusionAI/ZwZ2-27B-Qwen3.8

## Resumen

ZwZ2-27B-Qwen3.8 es un modelo de lenguaje y vision (image-text-to-text) desarrollado por inclusionAI, construido mediante ajuste fino del modelo base Qwen3.8-27B. Forma parte de la familia Zooming-without-Zooming-v2 (ZwZ2), cuyo objetivo es que el modelo aprenda a conectar evidencia visual distribuida entre distintas regiones de una imagen mediante comparacion, agregacion, emparejamiento y razonamiento multi-paso, sin necesidad de herramientas de zoom en tiempo de inferencia.

La innovacion central es el metodo EvidenceConnect, que construye preguntas verificadas multi-region a partir de imagenes SA-1B y entrena el modelo con GRPO sobre tareas de cuatro opciones, sin una etapa previa de ajuste supervisado. El entrenamiento usa aproximadamente 20.000 ejemplos. La variante aqui descrita reutiliza los mismos datos y receta que el ZwZ2-27B original, pero parte de Qwen3.8-27B en lugar de Qwen3.6-27B.

El modelo cuenta con 27.356.728.560 parametros totales y se distribuye en formato safetensors con un repositorio de 54,7 GB. Esta orientado al razonamiento visual de grano fino y es relevante porque demuestra que el razonamiento sobre regiones puede internalizarse en los pesos del modelo sin necesidad de pipelines de zoom externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje), clase Qwen3_5ForConditionalGeneration |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el ejemplo de inferencia usa bfloat16) |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de la familia Qwen3.5/3.8, cargado mediante la clase `Qwen3_5ForConditionalGeneration`, que combina un codificador visual con un decodificador de lenguaje. El pipeline declarado es image-text-to-text y el procesador asociado gestiona imagenes y texto a traves de una plantilla de chat que solicita la respuesta final dentro de etiquetas answer.

El entrenamiento sigue la receta ZwZ2: sobre imagenes SA-1B se agrupan entre 3 y 7 regiones relacionadas y se generan preguntas usando vistas con zoom privilegiado; las respuestas se validan mediante acuerdo entre modelos y pruebas de eliminacion de regiones (drop-one). Las preguntas verificadas se convierten en tareas de cuatro opciones y se optimizan con GRPO, sin etapa de ajuste supervisado adicional. La politica ve imagenes completas con contornos de region coloreados, mientras que los recortes privilegiados solo se emplean en la construccion de datos. El conjunto de entrenamiento ronda los 20.000 ejemplos y esta publicado como ZwZ2-RL-VQA.

## Capacidades

- Generacion de texto y razonamiento multimodal sobre imagenes.
- Razonamiento visual multi-paso: comparacion, agregacion y emparejamiento de evidencia entre regiones.
- Respuesta a preguntas visuales de cuatro opciones y formato abierto.
- Modo de pensamiento (thinking) configurable: el ejemplo de la model card usa modo no-thinking mediante `enable_thinking=False`.
- Procesamiento de imagenes con contornos de region como pistas visuales.
- Capacidad multilingue limitada al ingles segun la metadata del modelo.
- Soporte de plantilla de chat personalizable mediante `chat_template.jinja`.

## Casos de uso

- Inspeccion de documentos y diagramas tecnicos: el modelo puede relacionar elementos situados en zonas distintas de una figura y responder preguntas que requieren cruzar informacion entre regiones, gracias al entrenamiento especifico en conexion de evidencia.
- Analisis de imagenes satelitales o aereas: el uso de imagenes SA-1B en el entrenamiento lo hace adecuado para tareas de identificacion y comparacion de objetos distribuidos en el terreno.
- Control de calidad visual en fabricacion: comparacion de regiones de una imagen de producto para detectar discrepancias o defectos localizados.
- Evaluacion educativa automatizada: correccion de preguntas de opcion multiple sobre figuras cientificas, donde la respuesta depende de integrar varias partes de la imagen.
- Asistencia en diagnostico por imagen no critico: apoyo a la revision de estudios donde se requiere describir hallazgos en distintas areas y relacionarlos entre si.
- Investigacion en razonamiento visual: banco de pruebas para estudiar si el razonamiento por regiones puede internalizarse sin herramientas de zoom externas.

## Benchmarks y rendimiento

La model card referencia dos figuras con resultados (ocho benchmarks representativos y una suite de 25 benchmarks) que no estan disponibles como datos numericos en la informacion proporcionada. El unico dato explicito es AgentVista (209 tareas, fallos de API contados como incorrectos): 11,96 % para Qwen3.8-27B y 21,05 % para ZwZ2-27B-Qwen3.8.

| Benchmark | ZwZ2-27B-Qwen3.8 | Qwen3.8-27B (base) |
|---|---|---|
| AgentVista (209 tareas) | 21,05 % | 11,96 % |
| Suite de 25 benchmarks | no disponible (solo figura) | no disponible (solo figura) |

No se han publicado en la informacion disponible resultados numericos de MMLU, HumanEval, GSM8K ni del resto de la suite de 25 benchmarks.

## Requisitos de hardware

- VRAM estimada: con 27.356 millones de parametros, en bfloat16 se requieren aproximadamente 54,7 GB de pesos, mas overhead de activaciones y cache KV; en cuantizacion de 8 bits rondaria los 28-30 GB y en 4 bits unos 15-17 GB (estimaciones, no publicadas por el autor).
- GPU recomendadas: A100 80 GB o H100 para bfloat16 sin cuantizar; A100 40 GB o L40S para cuantizacion de 8 bits.
- GPU de consumo: no cabe en bfloat16 en tarjetas de 24 GB; con cuantizacion de 4 bits podria ajustarse en RTX 4090 (24 GB) o RTX 3090, sujeto a soporte del pipeline multimodal en el runtime elegido.
- Despliegue: transformers 5.13.1 con accelerate (metodo documentado en la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Base | Licencia | Notas |
|---|---|---|---|---|---|
| ZwZ2-27B-Qwen3.8 | 27,36 B | no disponible | Qwen3.8-27B | no disponible | Variante ZwZ2 sobre Qwen3.8 |
| ZwZ2-27B | no disponible | no disponible | Qwen3.6-27B | no disponible | Version original de la familia |
| ZwZ2-9B | no disponible | no disponible | Qwen3.5-9B | no disponible | Variante menor de la familia |
| ZwZ2-4B | no disponible | no disponible | Qwen3.5-4B | no disponible | Variante mas pequena de la familia |

No se dispone de datos de rendimiento comparativo con modelos externos a la familia en la informacion proporcionada.

## Limitaciones y advertencias

- El autor advierte de riesgo de alucinacion de detalles visuales, errores de lectura de texto y fallos de conteo o espaciales.
- El rendimiento depende de la resolucion de imagen, la longitud de contexto y el formato del prompt.
- El idioma declarado es unicamente ingles.
- La licencia no esta disponible en la metadata; el autor remite a la licencia de los pesos publicados y a la del modelo base, por lo que debe verificarse antes de uso comercial.
- El resultado en AgentVista (21,05 %) es bajo en terminos absolutos y sugiere fragilidad en tareas de agente con llamadas a API.
- No se documentan cifras de rendimiento en la mayoria de benchmarks, solo figuras.
- El uso de modo thinking o no-thinking cambia el formato de salida; la plantilla espera la respuesta final dentro de etiquetas answer.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inclusionAI/ZwZ2-27B-Qwen3.8
- Paper ZwZ2: https://arxiv.org/abs/2610.37037
- Repositorio del proyecto: https://github.com/inclusionAI/Zooming-without-Zooming-v2
- Coleccion en Hugging Face: https://huggingface.co/collections/inclusionAI/zooming-without-zooming-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/inclusionAI/ZwZ2-RL-VQA
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- ZwZ2-4B: https://huggingface.co/inclusionAI/ZwZ2-4B
- ZwZ2-9B: https://huggingface.co/inclusionAI/ZwZ2-9B
- ZwZ2-27B: https://huggingface.co/inclusionAI/ZwZ2-27B
- Paper de la primera generacion ZwZ: https://huggingface.co/papers/2602.11858
- Codigo de la primera generacion ZwZ: https://github.com/inclusionAI/Zooming-without-Zooming
