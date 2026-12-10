# CySpiegel/Qwen4-35B-A3B-MLX-6bit-MTP

## Resumen

Qwen4-35B-A3B-MLX-6bit-MTP es una conversión cuantizada del modelo Qwen4-35B-A3B del equipo Qwen, adaptada por CySpiegel para su ejecución en Apple Silicon mediante la librería MLX. Se trata de un modelo de arquitectura MoE (mixture of experts) con capacidades multimodales (image-text-to-text), en el que únicamente los expertos han sido cuantizados a 6 bits, manteniendo el resto de componentes en bf16. El resultado es un repositorio de aproximadamente 75 GB que preserva una fidelidad muy alta respecto al modelo original.

La relevancia de esta conversión radica en que incorpora la cabeza MTP (multi-token prediction) del modelo original embebida, lo que permite decodificación especulativa sin necesidad de un modelo drafter separado, acelerando la generación en hardware Apple. El autor reporta velocidades de hasta 91,2 tok/s en un M4 Max con 128 GB, con un uso de memoria de 32,6 GB al activar la descarga de la tabla n-gram a SSD.

No se trata de un modelo entrenado desde cero ni de un fine-tuning: es exclusivamente una conversión de formato y cuantización, con licencia Apache 2.0 heredada del modelo base. El modelo es adecuado para desarrolladores que quieran ejecutar un MoE multimodal de gran tamaño en equipos Apple con memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (image-text-to-text) con atención lineal, hyper-connections y cabeza MTP; tipo `qwen4_exp` en MLX |
| Parametros totales | 56.823.261.843 (datos reales de safetensors) |
| Parametros activos | 35B-A3B segun nomenclatura del modelo base (aproximadamente 3B activos; no verificado en la informacion disponible) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base soporta razonamiento de hasta 262.144 tokens y salida de hasta 131.072 tokens segun los limites de muestreo citados) |
| Tipos de cuantizacion | Expertos MoE en 6-bit affine con group size 64; resto de componentes en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con fichero separado `model-mtp.safetensors` para la cabeza MTP |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE multimodal que combina atención estándar con atención lineal, hyper-connections y una torre de visión, además de una cabeza MTP (multi-token prediction) para decodificación especulativa. La conversión de CySpiegel mantiene todos estos componentes en bf16 y cuantiza únicamente los expertos del MoE a 6 bits con cuantización afín y group size 64, siguiendo la receta que RedHatAI emplea para sus cuantizaciones NVFP4, pero sustituyendo NVFP4 por MLX affine de 6 bits. No hubo entrenamiento ni fine-tuning adicional: es una conversión pura de formato y precisión.

Los cambios técnicos respecto al original incluyen la conversión de pesos a MLX, el cambio de `model_type` de `qwen4_moe` a `qwen4_exp` (nombre que reconocen los runtimes MLX actuales), el uso de los ficheros `tokenizer-compat` de Qwen para evitar código personalizado, y el almacenamiento de los pesos MTP bajo nombres de nivel superior `mtp.*`. La fidelidad de la cuantización se midió mediante divergencia KL en aritmética float32: 0,0092 en razonamiento largo y 0,0110 en código, valores inferiores al redondeo bf16 estándar del modelo sin cuantizar (0,0122 en razonamiento largo).

## Capacidades

- Generación de texto y razonamiento de cadena larga, con modo thinking activable y esfuerzo configurable (por defecto `high`).
- Generación de código en Python y C/C++, con fidelidad medida mediante KL divergence sobre aproximadamente 90.000 tokens.
- Capacidades multimodales de imagen a texto (pipeline `image-text-to-text`), con torre de visión en bf16.
- Decodificación especulativa mediante la cabeza MTP embebida, sin modelo drafter separado.
- Razonamiento multi-step y respuestas de muy larga extensión (se observaron respuestas de más de 32.768 tokens en GPQA Diamond).
- Soporte de tool calling / function calling: no confirmado en la información proporcionada.
- Capacidades multilingües: no disponible.
- Entrada de vídeo: no probada en esta conversión según el autor.

## Casos de uso

- Razonamiento científico y matemático en local: el modelo obtiene 176/198 (88,9%) en GPQA Diamond con thinking activado, lo que lo hace adecuado para asistencia a investigación en un equipo Apple sin depender de la nube.
- Generación de código en estaciones de trabajo Apple Silicon: con 86-91 tok/s en un M4 Max y fidelidad de cuantización verificada sobre código Python y C/C++, es viable para autocompletado y generación de funciones en editores locales.
- Análisis de imágenes con descripción y razonamiento: el pipeline image-text-to-text permite procesar capturas, diagramas o documentos escaneados y generar explicaciones textuales, con la torre de visión intacta en bf16.
- Prototipado de agentes con razonamiento largo: la cabeza MTP y la ventana de contexto amplia permiten cadenas de razonamiento multi-step en local, útil para experimentación sin coste de API.
- Evaluación de modelos en hardware de consumo: sirve como referencia para medir el impacto de la cuantización 6-bit frente a 4-bit o NVFP4 en tareas de razonamiento y código, gracias a las métricas KL publicadas.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse íntegramente en local con licencia Apache 2.0, es apto para procesar datos sensibles sin salida a servicios externos.
- Investigación sobre decodificación especulativa: la inclusión de la cabeza MTP permite estudiar y comparar estrategias de speculative decoding en MLX frente a drafters separados.

## Benchmarks y rendimiento

| Benchmark / metrica | Este modelo (6-bit experts) | 4-bit experts | NVFP4 experts | Sin cuantizar (bf16) |
|---|---|---|---|---|
| KL divergence, razonamiento largo | 0,0092 | 0,0267 | 0,0312 | 0,0122 |
| Mismo token top, razonamiento largo | 97,4% | 95,3% | 95,0% | 96,8% |
| KL divergence, codigo | 0,0110 | 0,0350 | 0,0423 | no disponible |
| Mismo token top, codigo | 97,4% | 95,5% | 95,0% | no disponible |
| GPQA Diamond | 176/198 (88,9%) | no disponible | no disponible | no disponible |

| Runtime (M4 Max, 128 GB, prompts cortos de codigo) | MTP off | MTP on |
|---|---|---|
| oMLX 0.8.5 (6 prompts) | 65,2 tok/s | 86,4 tok/s |
| LM Studio con motor oMLX (6 prompts) | no disponible | 91,2 tok/s |
| mlx-vlm 0.8.3 (12 prompts, drafter separado) | 48,3 tok/s | 76,4 tok/s |

Nota: el resultado de GPQA Diamond tiene un margen de aproximadamente ±4,4 puntos con 198 preguntas, por lo que no permite establecer un ranking frente a otros modelos. Los resultados de KL se obtuvieron en aritmética float32; el conjunto de razonamiento largo (562.100 tokens de 41 respuestas) fue generado por el propio modelo, lo que puede favorecerlo ligeramente.

## Requisitos de hardware

- VRAM/memoria unificada: 32,6 GB cargados en oMLX con descarga de la tabla n-gram a SSD activada, antes de contar el contexto. El repositorio completo ocupa 75,4 GB en disco.
- GPU recomendadas: Apple Silicon con memoria unificada; el autor reporta pruebas en M4 Max con 128 GB. No se documenta soporte en GPU NVIDIA o AMD en esta conversión.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con al menos 64 GB de memoria unificada recomendable (32,6 GB de carga más contexto y overhead del runtime); no se especifica el mínimo exacto.
- Opciones de despliegue: oMLX 0.8.5 o superior (con `mtp_enabled` y `qwen4_ple_ssd_offload`), LM Studio con motor oMLX (`lms load <model> --speculative-draft-mtp`), mlx-vlm 0.8.3 o superior (sin uso de la cabeza MTP).
- Latencia y throughput: 86,4 tok/s con MTP en oMLX, 91,2 tok/s en LM Studio, 76,4 tok/s en mlx-vlm con drafter separado, sobre prompts cortos de código (hasta 512 tokens, greedy). El autor advierte que la velocidad baja con contextos largos.
- Muestreo recomendado en modo thinking: temperature=1.0, top_p=0.95, top_k=20.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-6bit-MTP (este) | 56,8B totales | no disponible | Expertos 6-bit, resto bf16 | Apache 2.0 | Apple Silicon (MLX) |
| Qwen4-35B-A3B (original) | 35B-A3B | no disponible | bf16 | Apache 2.0 | Multiplataforma |
| Variante 4-bit experts (misma receta) | 56,8B totales | no disponible | Expertos 4-bit affine, group size 32 | Apache 2.0 | Apple Silicon (MLX) |
| Variante NVFP4 experts | 56,8B totales | no disponible | Expertos NVFP4 | Apache 2.0 | GPU NVIDIA |

No se dispone de datos de benchmarks de modelos comparables de otros fabricantes en la información proporcionada; la comparación se limita a las variantes del mismo modelo base documentadas por el autor.

## Limitaciones y advertencias

- Es una conversión de cuantización, no un modelo entrenado o afinado; hereda todos los sesgos y limitaciones del modelo base Qwen4-35B-A3B.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones específicas de factualidad en esta conversión.
- El modo thinking puede generar respuestas muy largas: 15 de 198 respuestas de GPQA superaron los 32.768 tokens y consumieron 10,1 de las 13,6 horas totales de evaluación. Se recomienda fijar un límite de thinking en uso interactivo.
- La entrada de vídeo no ha sido probada en esta conversión.
- El rendimiento degrada con contextos largos; las cifras de tok/s corresponden a prompts de hasta 512 tokens.
- La cuantización de solo expertos produce un repositorio de 75 GB, mayor que una cuantización uniforme de 6 bits; el uso de memoria bajo depende de la descarga de la tabla n-gram a SSD.
- El resultado de GPQA Diamond (±4,4 puntos) no permite establecer comparaciones de ranking con otros modelos.
- Licencia Apache 2.0: permite uso comercial, pero se debe conservar el aviso de licencia y atribuir al equipo Qwen; esta conversión no está afiliada ni respaldada por Qwen ni por RedHatAI.
- Idiomas soportados no documentados en la información disponible; verificar el comportamiento multilingüe antes de desplegar en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CySpiegel/Qwen4-35B-A3B-MLX-6bit-MTP
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Librería MLX: https://github.com/ml-explore/mlx
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- oMLX: no disponible enlace directo en la información proporcionada
- LM Studio: https://lmstudio.ai
