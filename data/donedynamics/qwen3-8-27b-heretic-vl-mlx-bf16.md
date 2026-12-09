# donedynamics/Qwen3.8-27B-heretic-VL-MLX-bf16

## Resumen

Qwen3.8-27B-heretic-VL-MLX-bf16 es una conversión a formato MLX en precisión bfloat16 del modelo trohrbaugh/Qwen3.8-27B-heretic-ara, una variante "abliterated" (también llamada "heretic") del Qwen/Qwen3.8-27B original. La publica el usuario donedynamics y está pensada exclusivamente para ejecutarse en Apple Silicon mediante la librería mlx-vlm. Su rasgo diferencial frente a las variantes de solo texto del mismo autor es que conserva la torre de visión intacta: 333 de los 2.180 tensores pertenecen a vision_tower, lo que permite entrada image-text-to-text real y verificada.

El modelo resuelve el problema de disponer de un VLM de 27.800 millones de parámetros en memoria unificada de Mac, sin cuantización y con capacidades multimodales. Incorpora además la cabeza de multi-token prediction (MTP) de Qwen, que actúa como borrador especulativo y acelera la generación entre 2,65x y 6,62x según el caso, con tasas de aceptación de borradores del 79-100%.

Es relevante ahora porque combina tres tendencias: el despliegue local en Apple Silicon, la decodificación especulativa integrada en el propio checkpoint y la eliminación quirúrgica del comportamiento de rechazo. La licencia es Apache 2.0 y el repo ocupa 55,6 GB en 11 shards. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con torre de visión y cabeza de multi-token prediction (familia qwen3_5) |
| Parametros totales | 27.781.427.952 (27,8 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 128K evaluado en las pruebas de velocidad; contexto nativo del Qwen3.8-27B no disponible en la informacion proporcionada |
| Tipos de cuantizacion | bf16 sin cuantizar en este repo; el autor publica variantes 4-bit, 6-bit y 8-bit |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 11 shards, incluido model-mtp.safetensors) |

## Arquitectura y entrenamiento

Se trata de un transformer denso de 27,8 mil millones de parámetros con dos componentes adicionales: una torre de visión que procesa parches de imagen y una cabeza de predicción multi-token (MTP) de una capa densa y 15 tensores, alojada en su propio shard. La MTP se entrenó sobre el modelo original y aquí se conserva tal cual; el autor no la ha reentrenado tras la edición abliterated. El proceso de abliteración se aplicó en el modelo base trohrbaugh/Qwen3.8-27B-heretic-ara, no en esta conversión, que solo cambia formato y precisión.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el Qwen3.8-27B original. La innovación técnica destacable es la decodificación especulativa mediante MTP: la cabeza propone varios tokens y el modelo completo los verifica en una sola pasada, de modo que cada token sigue siendo elección del modelo principal. El autor advierte que la salida greedy con y sin MTP no es idéntica (coinciden los primeros 370 de 1.654 caracteres) porque el orden de suma cambia y puede desempatar tokens casi empatados.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat compatible con enable_thinking y reasoning_effort.
- Modo de razonamiento activado por defecto, que consume tokens antes de la respuesta final.
- Comprensión de imágenes: descripción de escenas, lectura de texto en imagen (OCR) y localización de formas y colores, verificado con una imagen de prueba.
- Decodificación especulativa con MTP, con aceleraciones de 2,65x a 6,62x y aceptación de borradores del 79-100%.
- Respuestas sin rechazo ante prompts que un modelo alineado declinaría, por la abliteración del modelo base.
- Capacidades multilingües: no disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Análisis de documentos escaneados en local: el modelo lee texto en imagen y lo devuelve transcrito, útil para digitalizar facturas o formularios en un Mac Studio sin enviar datos a la nube, gracias a la torre de visión intacta.
- Asistencia de accesibilidad: descripción de imágenes para personas con discapacidad visual, con lectura de rótulos y códigos, aprovechando la ventana de contexto larga para conversaciones de seguimiento.
- Prototipado de investigación sobre alineación: el carácter abliterated permite estudiar respuestas sin rechazo y comparar con el modelo alineado, siempre con filtrado propio en producción.
- Edición de texto a gran escala: el caso "copy edit" del autor alcanza 83,6 tok/s con MTP y 100% de aceptación, adecuado para reescritura y corrección de documentos largos.
- Procesamiento de capturas de pantalla en flujos de soporte técnico: el modelo identifica elementos de interfaz y transcribe mensajes de error para guiar al usuario paso a paso.
- Inferencia local en estación de trabajo Apple: con 55,8 GB de pico de memoria cabe en un Mac Studio de memoria unificada alta, lo que permite ejecutar un VLM de 27,8 B sin cuantizar para tareas de análisis de imágenes en investigación.
- Generación de descripciones de producto a partir de fotos: combina lectura de etiquetas y redacción en un solo paso, con la ventaja de que el contexto de 128K admite lotes de imágenes y texto en una misma sesión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K ni equivalentes). El autor sí publica mediciones de velocidad y memoria en un Mac Studio M3 Ultra de 512 GB con macOS 26.5.2, mlx-vlm 0.6.13 y un prompt multimodal de 470 tokens, con una sola ejecución:

| Build | Tamano | Bits/peso | Generacion | Memoria pico |
|---|---|---|---|---|
| 4-bit | 15,0 GB | 4,695 | 38,9 tok/s | 19,2 GB |
| 6-bit | 21,3 GB | 6,661 | 29,2 tok/s | 27,0 GB |
| 8-bit | 27,5 GB | 8,627 | 23,1 tok/s | 34,7 GB |
| bf16 (este repo) | 51,0 GB | 16 | 13,2 tok/s | 55,8 GB |

El preprocesado de prompt se mantuvo en 303-331 tok/s en las cuatro variantes. Con MTP activado en esta build bf16, el autor reporta:

| Prompt | Thinking | MTP off | MTP on | Aceleracion | Aceptacion |
|---|---|---|---|---|---|
| 4K | off | 12,5 tok/s | 45,6 tok/s | 3,64x | 87% |
| 4K | default | 12,6 tok/s | 44,4 tok/s | 3,52x | 85% |
| 32K | off | 12,1 tok/s | 42,4 tok/s | 3,50x | 85% |
| 32K | default | 12,2 tok/s | 35,4 tok/s | 2,91x | 79% |
| 128K | off | 10,8 tok/s | 37,0 tok/s | 3,42x | 90% |
| 128K | default | 10,9 tok/s | 28,8 tok/s | 2,65x | 79% |
| copy edit | off | 12,6 tok/s | 83,6 tok/s | 6,62x | 100% |

## Requisitos de hardware

- VRAM o memoria unificada: 55,8 GB de pico para la build bf16; 34,7 GB para la 8-bit; 27,0 GB para la 6-bit; 19,2 GB para la 4-bit.
- Hardware objetivo: Apple Silicon con memoria unificada. Las mediciones se hicieron en un Mac Studio M3 Ultra de 512 GB.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por este repo, que es MLX y depende de mlx-vlm.
- Cabe en GPU de consumo: no en el sentido convencional; en Apple Silicon, la build 4-bit de 19,2 GB podría caber en equipos con 24 GB o más de memoria unificada, aunque el autor no lo confirma.
- Despliegue: mlx-vlm (obligatorio, no mlx-lm, que descarta la visión), con mlx-lm 0.32.0 o superior por la cabeza MTP; servidor oMLX con API compatible con OpenAI.
- Latencia y throughput: 13,2 tok/s sin MTP y hasta 45,6 tok/s con MTP en prompts de 4K; 10,8-37,0 tok/s en 128K según modo; preprocesado de 303-331 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (bf16 MLX) | 27,8 B | hasta 128K probado | Si | Apache 2.0 | Hugging Face, MLX |
| Qwen3.8-27B-heretic-VL-MLX-4bit | 27,8 B | hasta 128K probado | Si | Apache 2.0 | Hugging Face, MLX |
| Qwen3.8-27B-heretic-MLX (solo texto) | 27,8 B | no disponible | No | Apache 2.0 | Hugging Face, MLX |
| Qwen/Qwen3.8-27B (original alineado) | 27,8 B | no disponible | no disponible | no disponible | Hugging Face |

Los datos de rendimiento comparativo entre estos modelos no están publicados más allá de las tablas de velocidad y memoria del propio autor.

## Limitaciones y advertencias

- Modelo abliterated: responde a prompts que un modelo alineado rechazaría; requiere filtrado propio y evaluación previa antes de exponerlo a usuarios.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad en la información disponible.
- La salida con MTP no es idéntica a la greedy sin MTP; si se necesita reproducibilidad exacta, desactivar la cabeza.
- mlx-lm 0.31.x y anteriores tratan la cabeza MTP como checkpoint sin convertir, desplazan los pesos de normalización y generan texto corrupto; es obligatorio actualizar a 0.32.0 o superior.
- El modo de razonamiento está activado por defecto y consume tokens; con max_tokens pequeño puede devolver solo razonamiento.
- Solo funciona en Apple Silicon con mlx-vlm; no es desplegable en CUDA ni en llama.cpp con este repo.
- Idiomas soportados no documentados; no se garantiza cobertura multilingüe.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de alineación traslada al integrador la responsabilidad sobre el contenido generado.
- El pico de memoria de 55,8 GB exige equipos de memoria unificada alta; en configuraciones menores hay que usar las variantes cuantizadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-VL-MLX-bf16
- Modelo base: https://huggingface.co/trohrbaugh/Qwen3.8-27B-heretic-ara
- Qwen3.8-27B original: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante 4-bit: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-VL-MLX-4bit
- Variante 6-bit: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-VL-MLX-6bit
- Variante 8-bit: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-VL-MLX-8bit
- Variante de solo texto: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-MLX-4bit
- Servidor oMLX: https://github.com/jundot/omlx
