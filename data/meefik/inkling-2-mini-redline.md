# meefik/Inkling-2-Mini-redline

## Resumen

Inkling-2-Mini-redline es una cuantización y reempaquetado del modelo de lenguaje Inkling-2-Mini (de thinkingmachines) realizada por el usuario meefik, específicamente optimizada para redline, un motor de inferencia diseñado para una única GPU: la AMD Radeon AI PRO R9700 (32 GB). No es una versión oficial de los autores originales, sino un artefacto de terceros con pesos modificados (cuantizados y, en algunos casos, rotados, concatenados o rellenados) para los kernels de dicho motor.

La arquitectura subyacente es de mezcla de expertos (MoE) con 24 capas y una ventana de contexto de hasta 1.048.576 tokens. El modelo emplea codificación trellis en los expertos enrutados, con precisión variable por capa (3 bits en las capas 0-3, 4 bits en las capas 4-19 y 6 bits en las capas 20-23), mientras que las proyecciones de atención, embedding y unembedding usan 6 bits y el router y las proyecciones pequeñas 8 bits, con un promedio de 4,31 bits por peso.

Su relevancia radica en que permite ejecutar un modelo de contexto extremadamente largo (más de un millón de tokens) en hardware de consumo de gama alta AMD mediante un formato propietario y específico. Incluye además un drafter opcional para decodificación especulativa, lo que eleva significativamente el throughput de decodificación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con 24 capas; codificación trellis en expertos enrutados |
| Parámetros totales | No disponible (pesos principales de 14,1 GB tras cuantizar a 4,31 bits por peso) |
| Parámetros activos | No disponible |
| Longitud de contexto | Hasta 1.048.576 tokens |
| Tipos de cuantización | 3, 4, 6 y 8 bits según tensor; 4,31 bits por peso en total (formato .red propietario de redline) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | .red (exclusivo de redline; no carga en Transformers, vLLM ni llama.cpp) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura MoE de Inkling-2-Mini de thinkingmachines, con 24 capas. En esta redistribución los expertos enrutados emplean codificación trellis con precisión variable por profundidad: 3 bits en las capas 0-3, 4 bits en las capas 4-19 y 6 bits en las capas 20-23. Las proyecciones de atención, el embedding y el unembedding se cuantizan a 6 bits, y el router y las proyecciones pequeñas a 8 bits. El promedio global es de 4,31 bits por peso.

Los tensores no son idénticos a los originales: algunos se han rotado, concatenado o rellenado para adaptarse a los kernels de redline. El tokenizador está empaquetado dentro de `core.red`. Para acelerar la generación se incluye un drafter de decodificación especulativa, `drafter.red`, derivado de incoai/Inkling-2-Mini-DFlash2 (Apache-2.0) y reempaquetado también. No se dispone de información sobre el dataset de entrenamiento, el número de tokens, la composición de los datos ni si se emplearon técnicas de RLHF o DPO, ya que el proceso de entrenamiento corresponde al modelo original y la model card de esta cuantización no lo detalla.

## Capacidades

- Generación de texto autoregresiva para código, Markdown y prosa.
- Contexto extremadamente largo: hasta 1.048.576 tokens.
- Decodificación especulativa opcional mediante drafter (`drafter.red`), en formato .red compatible.
- Inferencia servida a través de API compatible con OpenAI en `http://127.0.0.1:8000/v1`, con nombre de modelo `inkling-2-mini`.
- Despliegue en servidor con soporte de 8 conversaciones simultáneas.
- Capacidad de visión heredada del modelo original (toma imágenes), pero redline solo ejecuta el modelo en modo texto.
- No disponible: información sobre tool calling, function calling, razonamiento multi-paso o capacidades de agente específicas en esta versión.

## Casos de uso

- Procesamiento de documentos extensos: con hasta 1.048.576 tokens de contexto, se pueden cargar libros completos, bases de código o expedientes legales en una única pasada sin truncamientos; la ventana permite resúmenes y preguntas sobre material de cientos de miles de palabras.
- Asistentes de código en local: el modelo base está orientado a generación de código y la versión cuantizada rinde en tareas de prosa y código; con el drafter activado la decodificación alcanza 109,1 tokens por segundo en código, lo que facilita un asistente interactivo en estación de trabajo.
- Evaluación de modelos y pipelines de investigación: el archivo `ref.red` permite replicar las métricas de fidelidad (divergencia KL, perplejidad y coincidencia de siguiente token) contra el modelo bf16 original, útil para validar cuantizaciones y comparar kernels.
- Servicio de chat multi-turno en estación de trabajo: el servidor OpenAI-compatible y el soporte de 8 conversaciones simultáneas permiten montar un servicio local para equipos pequeños con un solo R9700.
- Generación y transformación de documentación: para tareas de redacción y reformateo de Markdown o prosa con contexto largo, el modelo mantiene buena fidelidad respecto al original (perplejidad 1,0016 y 96,7 % de coincidencia en el siguiente token).
- Reproducción y benchmarking de motores de inferencia: el repositorio redline incluye el comando `redline score` que recomputa las métricas de calidad usando `ref.red`, lo que lo hace adecuado para experimentos reproducibles con ROCm en RDNA4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card sí reporta métricas de fidelidad frente al modelo bf16 original sobre 66 documentos fijos (código, Markdown y prosa):

| Medida | Valor |
|---|---|
| Divergencia KL (top 512 tokens del original y el resto agrupado; menor es mejor) | 0,0105 |
| Coincidencia del siguiente token más probable | 96,7 % |
| Perplejidad respecto a la del original (1,000 = igual) | 1,0016 |
| Bits por peso | 4,31 |

Rendimiento en una R9700 a 300 W con contexto de 16.000 tokens (tokens por segundo, prosa / código):

| Modo | Prosa | Código |
|---|---|---|
| Prefill | 5.995 | 5.980 |
| Decode | 59,9 | 60,0 |
| Decode con drafting | 69,1 | 109,1 |
| Decode con drafting, 8 conversaciones (total) | 178,7 | 188,0 |

## Requisitos de hardware

- GPU: AMD Radeon AI PRO R9700 (32 GB) en exclusiva; el motor redline está diseñado para esa única tarjeta.
- Espacio en disco: 14,1 GB para `core.red`, 0,31 GB para `drafter.red` (opcional) y 0,65 GB para `ref.red`.
- Sistema operativo y stack: Linux con ROCm (RDNA4); no funciona en NVIDIA ni en CUDA.
- VRAM: los pesos de `core.red` ocupan 14,1 GB; con KV cache de contexto largo (hasta 1.048.576 tokens) y 8 conversaciones simultáneas se debe reducir `kv.gpu_tokens` por debajo de su valor por defecto.
- No cabe en GPUs de consumo habituales (RTX 4090, RTX 3090) por la dependencia de ROCm y del formato propietario .red, aunque el tamaño de pesos (14,1 GB) sí cabría en tarjetas de 24 GB con otro formato si el modelo se cuantizara para ello.
- Opciones de despliegue: redline, servidor OpenAI-compatible; no es compatible con vLLM, llama.cpp, Ollama ni Transformers.
- Latencia y throughput: 59,9-60,0 tokens/s en decode sin drafting, 69,1-109,1 con drafting y 178,7-188,0 tokens/s totales con 8 conversaciones, con prefill en torno a 6.000 tokens/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-redline | No disponible (4,31 bits/peso, 14,1 GB) | 1.048.576 tokens | 59,9/60,0 tok/s decode; 69,1/109,1 tok/s con drafting; KL 0,0105 frente al original | Apache-2.0 | Formato .red exclusivo de redline |
| Inkling-2-Mini (original, thinkingmachines) | No disponible | No disponible | Referencia bf16 de las métricas anteriores | Apache-2.0 | Hugging Face; corre en Transformers |
| Inkling-2-Mini-DFlash2 (incoai) | No disponible | No disponible | Drafter de decodificación especulativa | Apache-2.0 | Hugging Face |

No se dispone de información sobre otros modelos MoE de contexto largo en RDNA4 con los que comparar directamente, por lo que la comparativa se limita a las variantes de la misma familia.

## Limitaciones y advertencias

- No es una versión oficial de los autores: los pesos están modificados y los resultados de calidad del modelo original pueden no mantenerse en tareas concretas; la model card advierte explícitamente de que las métricas de fidelidad no miden capacidad en tareas reales.
- El comportamiento de seguridad no se reevaluó tras la cuantización.
- Restricción de formato: los archivos .red solo funcionan con redline; son incompatibles con Transformers, vLLM y llama.cpp.
- Restricción de hardware: requiere Linux, ROCm y una única AMD Radeon AI PRO R9700; no es ejecutable en GPU NVIDIA ni en la mayoría de equipos.
- La versión redline ejecuta el modelo en modo texto únicamente; las capacidades de visión del modelo original no están disponibles.
- Riesgo de alucinación: no evaluado en esta model card; procede del modelo base y debe considerarse, especialmente en usos con contexto muy largo.
- Idiomas soportados: no disponibles en la información.
- Sesgos conocidos: no disponibles en la información.
- Al activar 8 conversaciones simultáneas hay que reducir `kv.gpu_tokens` respecto al valor por defecto, lo que puede limitar el contexto efectivo por sesión.
- Licencia Apache-2.0: permite uso comercial, pero el drafter y el modelo base deben cumplir también sus respectivas licencias (también Apache-2.0 según la información disponible).

## Enlaces

- Hugging Face: https://huggingface.co/meefik/Inkling-2-Mini-redline
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Drafter: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Motor redline: https://github.com/meefik/redline
