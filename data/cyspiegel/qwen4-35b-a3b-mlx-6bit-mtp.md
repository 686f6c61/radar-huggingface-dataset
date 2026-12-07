# CySpiegel/Qwen4-35B-A3B-MLX-6bit-MTP

## Resumen

Qwen4-35B-A3B-MLX-6bit-MTP es una conversión cuantizada del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario CySpiegel. Se trata de una adaptación a formato MLX para Apple Silicon en la que únicamente los expertos de la mezcla (MoE) se cuantizan a 6 bits (afín, tamaño de grupo 64), mientras que el resto de componentes —atención, atención lineal, hiperconexiones, expertos compartidos, routers, embeddings, tabla de n-gramas, LM head, torre de visión y cabeza MTP— se mantienen en bf16. No hay entrenamiento ni ajuste adicional: es puramente una conversión de pesos.

El modelo base es un MoE multimodal de la familia Qwen4 con pipeline image-text-to-text, y esta conversión conserva esa capacidad al mantener la torre de visión en bf16. La relevancia de esta ficha radica en que documenta una técnica de cuantización selectiva (solo expertos) que, según el autor, preserva mejor la fidelidad respecto al modelo original que una cuantización uniforme a 4 bits o NVFP4, a costa de un mayor tamaño de descarga (unos 75 GB).

El dato de parámetros totales en safetensors es de 56.823.261.843 (unos 56,8 mil millones), aunque el nombre comercial del modelo base es Qwen4-35B-A3B. La ficha no aclara la discrepancia entre ambos valores; se indican ambos en las especificaciones. La licencia es Apache 2.0, igual que el modelo original. La información disponible sobre benchmarks, idiomas y detalles de entrenamiento del modelo base es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (model_type qwen4_exp en esta conversion; original qwen4_moe), con atencion lineal, hiperconexiones, torre de vision y cabeza MTP |
| Parametros totales | 56.823.261.843 segun safetensors (el nombre comercial indica 35B-A3B; discrepancia no aclarada en la model card) |
| Parametros activos | no disponible (el nombre del modelo base sugiere ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos MoE a 6 bits afines (group size 64); resto de componentes en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con archivo model-mtp.safetensors separado |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) multimodal. Esta conversión introduce varios cambios respecto al original: los pesos se convierten a MLX, los expertos se cuantizan a 6 bits afines con tamaño de grupo 64, el campo model_type pasa de qwen4_moe a qwen4_exp (nombre que reconocen los runtimes MLX actuales), se emplean los ficheros tokenizer-compat de Qwen para evitar código personalizado y los pesos MTP se almacenan bajo nombres de nivel superior mtp.*. La cabeza MTP (multi-token prediction) queda embebida en bf16 para acelerar la generación mediante decodificación especulativa.

El enfoque de cuantizar solo los expertos sigue la receta que RedHatAI emplea en sus cuantizaciones NVFP4, sustituyendo NVFP4 por MLX afín de 6 bits. El autor indica que es una conversión independiente, no afiliada a RedHatAI ni a Qwen. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en el modelo base, ya que la model card de esta conversión no los detalla.

## Capacidades

- Generación de texto y razonamiento con modo thinking (el autor menciona un esfuerzo por defecto "high" y la posibilidad de limitar el pensamiento en uso interactivo).
- Generación de código (se evalúa con unos 90.000 tokens de Python y C/C++).
- Comprensión de imágenes: pipeline image-text-to-text con torre de visión en bf16; el autor indica que la entrada de vídeo no se ha probado en esta conversión.
- Decodificación especulativa mediante cabeza MTP embebida, con ganancias de velocidad documentadas.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente, aunque el modo thinking y la generación de respuestas largas (más de 32.768 tokens en algunos casos) son compatibles con ese uso.
- Capacidades multilingües: no disponible.

## Casos de uso

- Inferencia local en Mac Apple Silicon: gracias a la conversión MLX y a la cuantización selectiva, el modelo puede cargarse en un M4 Max de 128 GB con offload del n-gram table a SSD, ocupando 32,6 GB antes de contexto. Adecuado para desarrolladores que quieren un MoE multimodal sin depender de GPU NVIDIA.
- Razonamiento profundo con modo thinking: útil en tareas de análisis que requieren cadenas de razonamiento largas, como resolución de problemas científicos o revisión de código, con la posibilidad de fijar un límite de pensamiento para controlar latencia.
- Asistencia de programación interactiva: con velocidades de 86-91 tok/s en M4 Max con MTP activo, es viable para autocompletado, generación de funciones y explicación de código en entornos de desarrollo locales.
- Descripción y análisis de imágenes: al conservar la torre de visión en bf16, puede emplearse para generar descripciones, extraer información de capturas o documentos escaneados mediante mlx-vlm.
- Evaluación de técnicas de cuantización: este repositorio sirve como referencia práctica para estudiar el impacto de cuantizar solo expertos frente a cuantización uniforme, con métricas de divergencia KL publicadas por el autor.
- Prototipado de pipelines multimodales en LM Studio: la integración con el motor oMLX y la carga con decodificación especulativa MTP permiten probar flujos image-text sin infraestructura dedicada.
- Investigación sobre decodificación especulativa: la cabeza MTP embebida y las comparativas de velocidad con y sin MTP ofrecen un caso de estudio reproducible.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad respecto al modelo sin cuantizar (divergencia KL, menor es mejor) y un resultado de GPQA Diamond. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Metrica | Este modelo (expertos 6-bit) | Expertos 4-bit (afin, grupo 32) | Expertos NVFP4 | Modelo sin cuantizar (bf16) |
|---|---|---|---|---|
| KL, razonamiento largo | 0.0092 | 0.0267 | 0.0312 | 0.0122 |
| Mismo token top, razonamiento largo | 97.4% | 95.3% | 95.0% | 96.8% |
| KL, codigo | 0.0110 | 0.0350 | 0.0423 | no disponible |
| Mismo token top, codigo | 97.4% | 95.5% | 95.0% | no disponible |

| Benchmark | Resultado |
|---|---|
| GPQA Diamond | 176/198 (88.9%), una muestra por pregunta, thinking en esfuerzo "high", margen aproximado de ±4.4 puntos |

El autor advierte que, con 198 preguntas, el resultado de GPQA no permite establecer un ranking frente a otros modelos, solo descartar pérdida de precisión. Además, 15 de las 198 respuestas superaron los 32.768 tokens y consumieron 10,1 de las 13,6 horas totales; 7 de ellas fueron correctas.

Velocidad en M4 Max de 128 GB, una petición a la vez, mediana sobre prompts cortos de código (hasta 512 tokens, greedy):

| Runtime | MTP desactivado | MTP activado |
|---|---|---|
| oMLX 0.8.5 (6 prompts) | 65,2 tok/s | 86,4 tok/s |
| LM Studio, motor oMLX (6 prompts) | no disponible | 91,2 tok/s |
| mlx-vlm 0.8.3 (12 prompts, drafter separado) | 48,3 tok/s | 76,4 tok/s |

El autor advierte que la velocidad disminuye con contextos largos.

## Requisitos de hardware

- VRAM/memoria unificada: 32,6 GB cargados en oMLX con offload del n-gram table a SSD activado, antes de contexto. El tamaño de descarga del repositorio es de 75,4 GB.
- GPU recomendadas: Apple Silicon; el autor reporta pruebas en M4 Max con 128 GB de memoria unificada. No se documentan pruebas en GPU NVIDIA.
- Cabe en GPU de consumo: el autor no documenta pruebas en GPU de consumo tipo RTX 4090. En Apple Silicon, requiere equipos con memoria unificada suficiente (128 GB en la configuración probada).
- Opciones de despliegue: oMLX 0.8.5 (con mtp_enabled y qwen4_ple_ssd_offload), LM Studio con motor oMLX (carga con --speculative-draft-mtp) y mlx-vlm 0.8.3 (texto e imágenes, sin usar la cabeza MTP).
- Latencia y throughput: 86,4 tok/s con MTP en oMLX, 91,2 tok/s en LM Studio con motor oMLX, 76,4 tok/s en mlx-vlm con drafter separado, todas en M4 Max de 128 GB con prompts cortos. Se espera menor rendimiento con contextos largos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-6bit-MTP (este) | 56,8B segun safetensors | no disponible | Expertos 6-bit, resto bf16 | Apache 2.0 | Hugging Face, formato MLX |
| Qwen4-35B-A3B (base) | no disponible | no disponible | bf16 | Apache 2.0 | Hugging Face |
| Variante de expertos 4-bit (afin, grupo 32) | no disponible | no disponible | Expertos 4-bit | no disponible | no disponible |
| Variante de expertos NVFP4 | no disponible | no disponible | Expertos NVFP4 | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con modelos de otras familias (por ejemplo, alternativas MoE multimodales de otros desarrolladores). Las variantes de 4 bits y NVFP4 se incluyen porque el autor las usa como referencia de fidelidad, pero no se detallan sus repositorios ni licencias.

## Limitaciones y advertencias

- Conversión únicamente: no hay entrenamiento ni ajuste adicional, por lo que hereda todos los sesgos y limitaciones del modelo base Qwen4-35B-A3B, que no se detallan en la información disponible.
- Riesgo de alucinación: no evaluado en la model card; aplicable el riesgo habitual de los modelos generativos, especialmente en respuestas largas de razonamiento.
- Contexto e idiomas: la longitud de contexto y los idiomas soportados no se especifican. El autor advierte que la velocidad cae con contextos largos y que no se ha probado la entrada de vídeo.
- Licencia: Apache 2.0 permite uso comercial, pero el autor recomienda consultar el archivo LICENSE y recuerda que todo el crédito del modelo corresponde al equipo de Qwen.
- Tamaño de descarga elevado: 75,4 GB, mayor que una cuantización uniforme de 6 bits, debido a mantener en bf16 todo salvo los expertos.
- Dependencia de runtimes concretos: requiere versiones específicas de oMLX, LM Studio con motor oMLX o mlx-vlm; el campo model_type se ha renombrado a qwen4_exp para compatibilidad con runtimes MLX actuales.
- Discrepancia de parámetros: el nombre comercial indica 35B-A3B pero safetensors reporta 56,8B; conviene verificar la configuración real antes de dimensionar hardware.
- Rendimiento de GPQA con margen amplio (±4,4 puntos) y una sola muestra por pregunta; no usar para rankings.
- Respuestas muy largas: 15 de 198 superaron 32.768 tokens y consumieron la mayor parte del tiempo de evaluación; se recomienda fijar un límite de pensamiento en uso interactivo.
- Repositorio sin descargas ni likes en el momento de la consulta, lo que limita la validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/CySpiegel/Qwen4-35B-A3B-MLX-6bit-MTP
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia (archivo del repo): https://huggingface.co/CySpiegel/Qwen4-35B-A3B-MLX-6bit-MTP/blob/main/LICENSE
- Repositorio mlx-vlm: no disponible en la información proporcionada
- Paper o blog del modelo base Qwen4: no disponible en la información proporcionada
- Documentación de oMLX: no disponible en la información proporcionada
