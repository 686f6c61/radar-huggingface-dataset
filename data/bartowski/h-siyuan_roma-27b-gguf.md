# bartowski/h-siyuan_RoMA-27B-GGUF

## Resumen

RoMA-27B es un modelo de lenguaje y visión (vision-language model) desarrollado por h-siyuan y post-entrenado a partir de Qwen3.8-27B. Su propósito específico es actuar como política de control en bucle cerrado (end-to-end closed-loop policy) para un brazo robótico: recibe imágenes de cámara y texto, localiza los objetivos de manipulación en la escena y responde con comandos primitivos de movimiento y de pinza. Es, por tanto, un modelo orientado a robótica y manipulación, no un asistente conversacional generalista.

La ficha que nos ocupa corresponde a la cuantización GGUF realizada por bartowski, que permite ejecutar el modelo con llama.cpp en hardware de consumo. El checkpoint original ronda los 27.000 millones de parámetros (26.895.998.464 según los pesos en safetensors), con licencia Apache 2.0 y soporte declarado únicamente de inglés. La relevancia actual reside en la posibilidad de desplegar localmente un modelo de robótica multimodal de este tamaño gracias a las cuantizaciones imatrix, algo impracticable con el checkpoint en BF16 en equipos domésticos.

El modelo combina razonamiento explícito (etiquetas think en el formato de prompt, con un esfuerzo de razonamiento configurable a "xhigh") con entrada multimodal de imagen y texto. Su pipeline declarado es image-text-to-text y requiere un fichero mmproj para procesar imágenes en llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language) derivado de Qwen3.8-27B; detalles internos no disponibles |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K_L, Q6_K, Q6_K_S, Q5_K_M, Q5_K_S, Q4_K_L, Q4_1, Q4_K_M, IQ4_NL, Q4_K_S, Q4_0 (imatrix) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de cuantizaciones); checkpoint original en safetensors |
| Tamano del repo | 438,1 GB (incluye todas las variantes) |
| Herramienta de cuantizacion | llama.cpp b13119 |
| Decodificacion especulativa | no |
| Imatrix | si |

## Arquitectura y entrenamiento

RoMA-27B parte de Qwen3.8-27B, un transformer multimodal, y se post-entrena para convertirse en una política de control robótico de extremo a extremo. El modelo recibe imágenes de cámara junto con instrucciones en texto, fundamenta (grounding) los objetivos de manipulación en la imagen y emite comandos primitivos de movimiento del brazo y de apertura/cierre de la pinza. La model card etiqueta el modelo con reinforcement-learning, lo que sugiere que el post-entrenamiento incluye técnicas de aprendizaje por refuerzo orientadas a la tarea de manipulación, aunque no se detallan la composición del dataset, el número de tokens de entrenamiento ni el pipeline exacto de RLHF/DPO.

Una innovación destacable en el plano de uso es el formato de prompt con razonamiento explícito: el sistema fija un esfuerzo de razonamiento "xhigh" y el asistente abre un bloque de etiquetas think antes de responder, lo que permite al modelo validar supuestos y alternativas antes de emitir comandos. También soporta definiciones de herramientas en formato XML (tool calling) dentro del propio prompt. No se dispone de información sobre atención lineal, decodificación especulativa (explícitamente descartada en la cuantización) ni otras innovaciones arquitectónicas internas.

## Capacidades

- Generación de texto y razonamiento explícito con etiquetas think y esfuerzo de razonamiento configurable.
- Comprensión de imágenes (image-text-to-text) mediante fichero mmproj en llama.cpp.
- Grounding de objetivos de manipulación en imágenes de cámara.
- Emisión de comandos primitivos de movimiento y de pinza para un brazo robótico.
- Tool calling / function calling mediante bloques XML con formato definido en el prompt.
- Razonamiento multi-paso orientado a tareas de manipulación en bucle cerrado.
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documentan capacidades de audio ni de visión más allá de la entrada de imagen.

## Casos de uso

- Control de brazo robótico en laboratorio: el modelo recibe la imagen de la cámara y la instrucción de tarea ("coge el vaso rojo") y devuelve comandos de movimiento y pinza, actuando como política de bucle cerrado en un banco de pruebas de manipulación.
- Pick-and-place automatizado: integrado en un pipeline que captura imagen, consulta al modelo y ejecuta la secuencia de primitivas de movimiento para colocar objetos en posiciones designadas.
- Prototipado de investigación en robótica: al ser Apache 2.0 y estar disponible en GGUF, permite experimentar con políticas multimodales en hardware de consumo sin depender de APIs externas.
- Evaluación de grounding visual: útil para estudiar cómo un VLM de 27B localiza objetivos en escenas reales antes de emitir acciones, con razonamiento explícito auditable en las etiquetas think.
- Integración con tool calling en entornos de simulación: el soporte de funciones XML permite conectar el modelo a APIs de simulación (por ejemplo, para consultar el estado del robot o del entorno) antes de decidir la acción.
- Despliegue en estaciones de trabajo con GPU única: la cuantización Q4_K_M (17,14 GB) permite ejecutar el modelo en una RTX 4090 o similar para pruebas de manipulación en tiempo casi real, algo inviable con el checkpoint BF16 de 53,81 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos, sin contar KV cache ni el fichero mmproj): bf16 ~54 GB; Q8_0 ~28,6 GB; Q6_K ~23,5 GB; Q5_K_M ~20,6 GB; Q4_K_M ~17,1 GB; Q4_K_S ~16,1 GB.
- GPU recomendadas: A100 80 GB o H100 para bf16; RTX 4090 (24 GB) o RTX 3090 para Q5/Q6; GPUs de 16-20 GB para Q4_K_S/Q4_K_M, con posible offload parcial a CPU si el contexto es largo.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con Q4_K_M o Q5_K_M; en GPUs de 16 GB conviene Q4_K_S o IQ4_NL.
- Opciones de despliegue: llama.cpp (versión b13119 o superior, con fichero mmproj para visión); también es compatible con endpoints según los tags del repo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RoMA-27B (esta ficha, GGUF) | ~27B | no disponible | imagen + texto | Apache 2.0 | GGUF en HF (bartowski) |
| Qwen3.8-27B (modelo base) | ~27B | no disponible | imagen + texto | no disponible en la informacion | checkpoint original |
| Alternativas de robótica VLM de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- Modelo especializado en robótica: no está pensado como asistente generalista y su comportamiento fuera de tareas de manipulación puede ser limitado.
- Idiomas: solo inglés declarado; el rendimiento en castellano no está garantizado.
- Riesgo de alucinación: como todo VLM, puede generar comandos o descripciones incorrectas; en control robótico esto implica riesgo físico y requiere capas de seguridad y validación externas.
- Longitud de contexto no documentada: planificar despliegues con contexto largo es arriesgado sin datos del autor.
- Visión dependiente del fichero mmproj: sin él, el modelo no procesa imágenes en llama.cpp.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8-27B, cuyos términos no se detallan en la información disponible.
- Cuantizaciones: las variantes Q4 y Q5 pueden degradar la precisión del grounding visual y de los comandos; para producción sensible, preferir Q6_K o superiores.
- Repo sin descargas ni likes en el momento de la consulta: ecosistema de validación comunitaria muy limitado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bartowski/h-siyuan_RoMA-27B-GGUF
- Modelo base: https://huggingface.co/h-siyuan/RoMA-27B
- llama.cpp: https://github.com/ggml-org/llama.cpp/
- Release de llama.cpp b13119: https://github.com/ggml-org/llama.cpp/releases/tag/b13119
