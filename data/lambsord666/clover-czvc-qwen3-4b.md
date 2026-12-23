# lambsord666/clover-czvc-qwen3-4b

## Resumen

czvc es un modelo de decodificación especulativa (self-speculative decoding) desarrollado por el usuario lambsord666 sobre la base de Qwen/Qwen3-4B. Su propuesta es inusual: en lugar de entrenar un modelo borrador independiente, el propio Qwen3-4B actúa como borrador y verificador en una única pasada hacia delante por ronda. Para ello se añaden cuatro filas de "slots" comprimidos tras los puntos de parada candidatos, cada una de las cuales comprime varios tokens en un vector de 2560 dimensiones mediante un códec entrenado, y una pequeña cabeza autoregresiva (2 capas) corrige posición a posición la lectura resultante.

El modelo se distribuye como pesos fp16 (4,0 GB) junto con el código de decodificación y entrenamiento, aunque no incluye los datos de entrenamiento ni el código de medición de velocidad. Su relevancia radica en que demuestra que un esquema de auto-borrador con slots comprimidos puede superar en longitud de aceptación a DFlash (entrenado desde cero con la misma datos y pasos) en torno a un 9,5 %, si bien el coste por ronda es mayor y la velocidad real queda prácticamente empatada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-4B base) con 4 filas de slots comprimidos insertadas en la capa 17, LoRA de rango 512 en las filas de slots y cabeza AR de 2 capas |
| Parametros totales | 4B (modelo base Qwen3-4B); parametros adicionales de slots, LoRA y cabeza AR no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen3-4B, no especificada en la ficha) |
| Tipos de cuantizacion | No disponible (pesos distribuidos en fp16) |
| Idiomas soportados | Chino (zh) |
| Licencia | No disponible |
| Formato de pesos | fp16 (safetensors presumiblemente, no confirmado); incluye codigo de decodificacion y entrenamiento |

## Arquitectura y entrenamiento

czvc reutiliza Qwen3-4B como modelo objetivo y borrador simultáneamente. En cada ronda, la pasada del modelo objetivo verifica el borrador de la ronda anterior y, tras los puntos de parada candidatos, añade cuatro filas de slots que comprimen varios tokens cada una. El reparto de posiciones por bloque es 2/4/4/6 (la última fila tiene 5 posiciones efectivas al superar el límite de 15 posiciones de borrador). Los slots entran en la capa 17 y atraviesan solo las últimas 19 capas, con atención causal dentro del bloque y acceso al KV completo de cada capa. Un códec (encoder congelado, decoder entrenado) comprime 2, 4 o 6 tokens en un vector de 2560 dimensiones y lo reconstruye. La LoRA de rango 512 se aplica únicamente a las filas de slots, de modo que la verificación con el modelo original es sin pérdida.

El entrenamiento emplea auto-condicionamiento (el borrador corregido por la cabeza AR se codifica y se suma a la entrada de los slots), una cabeza AR de 2 capas que re-selecciona entre los 64 candidatos leídos sin ver el KV histórico, y una función de pérdida mixta: entropía cruzada para la lectura y 0,1 de entropía cruzada más 0,9 de L1 frente a la distribución del objetivo a T=1 para la cabeza AR. Se entrenó durante 10 440 pasos (4 épocas) con 8 H800, batch global 512 y unos 15 segundos por paso, sobre aproximadamente 1,36 millones de conversaciones regeneradas por Qwen3-4B con T=0,7, top-p 0,8, top-k 20 y modo de razonamiento desactivado. La decodificación monta 4 bloques por ronda con el nodo 0 y los 3 puntos de parada más probables, no corrige posiciones con confianza ≥ 0,99 y se detiene cuando el producto de confianzas cae por debajo de 0,1.

## Capacidades

- Generación de texto autoregresiva heredada de Qwen3-4B (el modelo base no se modifica en la verificación).
- Aceleración de inferencia mediante decodificación especulativa auto-contenida: no requiere un modelo borrador separado.
- Razonamiento y matemáticas: evaluado en gsm8k y math500 dentro del banco de pruebas del autor.
- Generación de código: evaluado en humaneval y mbpp.
- Conversación multi-turno: evaluado en mt-bench; el entrenamiento usa datos de tipo conversacional.
- Soporte de tool calling y function calling: no disponible en la información proporcionada (depende del modelo base Qwen3-4B).
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el modo de razonamiento de Qwen3 se desactivó durante la generación de datos.
- Capacidades multilingües: limitadas al chino según la etiqueta de idioma; el comportamiento en otros idiomas no está documentado.
- Modo de pensamiento (etiquetas think): no disponible en esta variante; los datos de entrenamiento se generaron con el razonamiento desactivado.

## Casos de uso

- Aceleración de inferencia de Qwen3-4B en producción: czvc se integra como capa de decodificación especulativa sobre el modelo base para reducir el número de pasadas por secuencia generada, con una longitud de aceptación media de 5,93 tokens por ronda a T=0 y 5,40 a T=1 en el banco de 60 preguntas.
- Servicio de chat en chino con latencia ajustada: al no necesitar un segundo modelo borrador, se ahorra memoria de GPU y se simplifica el despliegue en entornos donde solo cabe una instancia de 4B; el throughput medido en H800 es de 832 tokens/s con concurrencia 1.
- Evaluación de técnicas de decodificación especulativa: el repositorio incluye código de entrenamiento y decodificación, lo que permite reproducir el esquema de slots comprimidos y compararlo con DFlash u otros borradores sobre el mismo Qwen3-4B.
- Investigación en compresión de tokens para borradores: el códec 2/4/6 que comprime varios tokens en un vector de 2560 dimensiones es reutilizable para experimentos de draft models latentes.
- Generación de código en pipelines internos: el banco de pruebas incluye humaneval y mbpp, por lo que el modelo está evaluado en tareas de programación, aunque su uso en producción exigiría validar la licencia y el comportamiento fuera del chino.
- Fine-tuning posterior sobre el esquema: al estar la LoRA de rango 512 aislada en las filas de slots, es posible reentrenar o recortar el rango (con SVD a 256 se pierde un 2,4 % de aceptación; a 128, un 7,5 %) sin tocar los pesos del modelo base.

## Benchmarks y rendimiento

Longitud de aceptación media por ronda (incluye bonus), 5 tareas × 12 preguntas = 60 preguntas; T=1 con top-k 20, top-p 0,95 y media de 4 semillas:

| Modelo | T=0 | T=1 |
|---|---|---|
| czvc final (10440 pasos, precisión original) | 5,93 | 5,40 |
| DFlash entrenado desde cero (mismos datos y pasos, bloque 16) | 5,41 | 4,94 |
| Mejora | +9,5 % | +9,4 % |
| czvc fp16 del repositorio (60 preguntas) | 5,91 | 5,42 (solo semilla 0) |

Velocidad en una H800, concurrencia 1, T=0, ronda completa, pesos de 9500 pasos:

| Modelo | Longitud aceptada | Tiempo por ronda | tokens/s |
|---|---|---|---|
| czvc | 5,97 | 7,17 ms | 832 |
| czvc con LoRA recortada por SVD a rango 256 | 5,82 | 6,76 ms | 862 |
| DFlash entrenado desde cero | 5,41 | 6,48 ms | 835 |

El autor señala que czvc lidera en aceptación en torno a un 10 % pero es más caro por ronda, por lo que la velocidad real queda empatada con DFlash. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las cifras anteriores miden aceptación de borrador, no precisión de la tarea.

## Requisitos de hardware

- VRAM estimada: los pesos fp16 ocupan 4,0 GB; el modelo base Qwen3-4B en fp16 añade unos 8 GB, por lo que la inferencia completa requiere del orden de 12-16 GB de VRAM según el contexto y el overhead de KV cache (estimación propia, no confirmada por el autor).
- GPU recomendadas: el autor midió en H800; el entrenamiento se realizó con 8 H800 (batch global 512, ~15 s por paso).
- GPU de consumo: no hay datos del autor; por tamaño, cabría en RTX 4090 (24 GB) en fp16, aunque el código depende de Triton 3.8.0 y torch 2.14.1 (cu130), lo que condiciona el entorno.
- Opciones de despliegue: el repositorio incluye scripts propios (`setup.sh`, `decode.sh`, `train_czvc.sh`) y depende de DeepSpec (parte Python, licencia MIT). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 7,17 ms por ronda y 832 tokens/s en H800 con concurrencia 1 y T=0; con LoRA recortada a rango 256, 6,76 ms y 862 tokens/s.
- Entorno: Python 3.12, torch 2.14.1 (cu130), transformers 5.10.2, triton 3.8.0, numpy 2.5.5, driver NVIDIA ≥ 580.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Aceptación (T=0 / T=1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| czvc (este) | 4B base + slots/LoRA/cabeza AR | No disponible | 5,93 / 5,40 | No disponible | Hugging Face |
| DFlash (z-lab/Qwen3-4B-DFlash-b16) | 4B base + borrador desde cero | No disponible | 5,41 / 4,94 | No disponible | Hugging Face |
| Versión previa de czvc (16 filas, LoRA en todas las filas) | 4B base + 16 filas | No disponible | 6,85 (T=0) | No disponible | No publicada |

DFlash es el único comparable directo con datos del autor: mismo modelo base, mismos datos y mismos pasos de entrenamiento, con bloque de longitud 16. La versión previa de 16 filas lograba 6,85 de aceptación a T=0 pero con mayor número de filas de slots; czvc pierde aproximadamente un 13 % respecto a ella, con dos tercios de la pérdida concentrados en el primer slot.

## Limitaciones y advertencias

- Punto débil conocido: los dos primeros tokens del bloque. Frente a la versión de 16 filas, czvc pierde cerca de un 13 % de aceptación, y la cabeza AR solo recupera el 32 % / 42 % en las posiciones 1 y 2 (frente al 47 % / 54 % de la versión anterior).
- Licencia no disponible: no se especifica licencia en la ficha ni en la model card, lo que impide confirmar el uso comercial. El código de DeepSpec incluido es MIT, pero los pesos de czvc no tienen licencia declarada.
- Idioma: solo chino etiquetado; el rendimiento en castellano u otros idiomas no está documentado.
- Riesgo de alucinación: no evaluado en la información disponible; el esquema no modifica el modelo base en la verificación, por lo que el riesgo es el de Qwen3-4B, pero no hay mediciones propias.
- Reproducibilidad: los datos de entrenamiento no se distribuyen (hay que regenerarlos con Qwen3-4B) y el código de medición de velocidad no está incluido, por lo que las cifras de tokens/s no son reproducibles directamente.
- Dependencias frágiles: requiere versiones concretas de torch, transformers, triton y driver NVIDIA; el script `setup.sh` escribe rutas absolutas en el código y hay que reejecutarlo si se mueve el directorio.
- Mantenimiento del código: la lógica de slots está duplicada en tres copias (`cz_slots.py`, `cz32m/`, `cz32tm/`) y cualquier cambio estructural debe aplicarse en las tres.
- Experimentos fallidos documentados: lectura con pérdida L1, atención bidireccional dentro del bloque, reordenación de slots, atención lateral, que la cabeza AR vea los estados ocultos de los slots y un encoder adicional para el primer token no aportaron mejoras o empeoraron el resultado.
- Estado del proyecto: repositorio con 0 descargas y 0 likes, creado y actualizado el mismo día (23 de diciembre de 2026); no hay evidencia de uso en producción ni de revisión por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/lambsord666/clover-czvc-qwen3-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- DFlash de referencia: https://huggingface.co/z-lab/Qwen3-4B-DFlash-b16
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información proporcionada.
