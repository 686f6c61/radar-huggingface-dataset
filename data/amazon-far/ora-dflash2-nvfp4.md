# Amazon-FAR/Ora-DFlash2-NVFP4

## Resumen

Ora-DFlash2-NVFP4 es la versión cuantizada en NVFP4 del drafter DFlash2 de Ora, un modelo de 9.000 millones de parámetros desarrollado por Amazon-FAR que razona en lenguaje natural y controla dos brazos robóticos a 30 Hz. El drafter propone bloques de tokens que la política de Ora verifica antes de producir las acciones del robot, funcionando como mecanismo de decodificación especulativa específico para robótica.

El modelo se construye a partir de Ora-DFlash2-BF16, cuyo peso MLP se empaqueta en NVFP4 con escalas de activación calibradas sobre observaciones reales de robots; las proyecciones de entrada, query y salida de atención se almacenan en FP8 por fila. Esta combinación mixta NVFP4/FP8 reduce el tamaño del repositorio a 2,6 GB y está pensada para GPUs Blackwell con kernels compatibles.

Su relevancia radica en que demuestra una vía práctica de despliegue de modelos de control robótico de baja latencia mediante cuantización de precisión muy reducida, manteniendo el bucle de razonamiento y verificación a 30 Hz en hardware de inferencia moderno. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (drafter de decodificación especulativa, base Qwen3) |
| Parámetros totales | 9B (modelo Ora; parámetros exactos del drafter no disponibles) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 (pesos MLP) + FP8 por fila (proyecciones de entrada, query y salida de atención) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un drafter de bloques de tokens para decodificación especulativa: propone secuencias candidatas que la política Ora verifica, de modo que la generación de acciones robóticas se acelera sin sacrificar la corrección de la política. La arquitectura subyacente es de tipo transformer con base Qwen3, según las etiquetas del repositorio, y el modelo base sin cuantizar es Ora-DFlash2-BF16.

La cuantización es mixta: los pesos MLP se empaquetan en NVFP4 con escalas de activación calibradas sobre observaciones de robot, mientras que las proyecciones de entrada y las proyecciones query y output de atención se guardan en FP8 por fila. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El autor indica que el paper, el código de entrenamiento y la infraestructura de RL están "coming soon", por lo que no hay detalles públicos de entrenamiento.

## Capacidades

- Generación de bloques de tokens para decodificación especulativa en el bucle de razonamiento de Ora.
- Control de dos brazos robóticos a 30 Hz en coordinación con la política Ora (verificación de propuestas y producción de acciones).
- Razonamiento en lenguaje natural integrado en el pipeline de control robótico.
- Ejecución con kernels mixtos NVFP4/FP8 en GPUs Blackwell.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni multilingüismo en la información disponible.

## Casos de uso

- Control robótico de doble brazo en tiempo real: el drafter propone bloques de tokens que la política verifica, permitiendo mantener el bucle de razonamiento y acción a 30 Hz en tareas de manipulación.
- Aceleración de inferencia en robots con GPU Blackwell: al reducir el peso MLP a NVFP4 y las proyecciones a FP8, el modelo cabe en 2,6 GB y libera presupuesto de memoria para la política Ora y los sensores.
- Investigación en decodificación especulativa para robótica: sirve como referencia de cómo calibrar escalas de activación sobre observaciones reales de robot para cuantizar drafters sin degradar la verificación.
- Despliegue en plataformas embebidas con GPU de borde: la huella reducida permite ejecutar el drafter junto a la política en un único dispositivo de inferencia.
- Evaluación de kernels NVFP4/FP8: útil para validar runtimes que soportan la combinación mixta de precisión propuesta por el autor.
- Integración en pipelines de investigación de Amazon-FAR: el modelo forma parte de la colección de checkpoints de Ora y se usa junto a la política para reproducir los experimentos del proyecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 2,6 GB en NVFP4/FP8; la VRAM real depende de la política Ora y de los buffers de activación, no disponibles.
- GPU recomendadas: GPUs Blackwell con soporte de kernels NVFP4/FP8, según indica el autor.
- Cabe en GPU de consumo: no disponible; el autor no confirma compatibilidad con GPUs consumer.
- Opciones de despliegue: runtime con kernels mixtos NVFP4/FP8 de Ora; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; el objetivo declarado del sistema es 30 Hz para el control robótico.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ora-DFlash2-NVFP4 | 9B (Ora); drafter no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Ora-DFlash2-BF16 | 9B (Ora); drafter no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de drafter robótico | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables documentados en la información proporcionada.

## Limitaciones y advertencias

- El modelo es un drafter específico del sistema Ora; no es un modelo de propósito general y su uso fuera del pipeline de verificación de Ora no está documentado.
- Requiere GPUs Blackwell y kernels mixtos NVFP4/FP8; en hardware sin soporte no se garantiza el funcionamiento.
- No hay información sobre sesgos, riesgo de alucinación ni comportamiento multilingüe.
- No se documentan la longitud de contexto ni los idiomas soportados.
- El paper, el código de entrenamiento y la infraestructura de RL están pendientes de publicación, lo que limita la reproducibilidad.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de documentación técnica del drafter y de la política Ora dificulta su integración en producción.
- El recuento de parámetros del repositorio no está verificado; no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/Amazon-FAR/Ora-DFlash2-NVFP4
- Modelo base: https://huggingface.co/Amazon-FAR/Ora-DFlash2-BF16
- Sitio del proyecto: https://ora-omni.github.io
- GitHub: https://github.com/amazon-far/Ora#usage
- Colección de checkpoints: https://huggingface.co/collections/Amazon-FAR/ora-6b20afcb4bc1fc17457e350c
