# atiqueabbas/Huihui-Qwen3.8-27B-Coder390-EfficientThink-abliterated-MLX-4bit-mixed46

## Resumen

Este repositorio contiene una cuantizacion de 4 bits en formato MLX del modelo Huihui-Qwen3.8-27B-Coder390-EfficientThink-abliterated, una variante sin censura (abliterada) del fine-tune orientado a generacion de codigo de Qwen3.8-27B. El modelo original procede de Qwen y ha pasado por una cadena de derivaciones: primero un fine-tune de nerkyor para tareas de codigo (Coder390) con modo de razonamiento EfficientThink, despues una abliteracion por huihui-ai para eliminar los rechazos, y finalmente varias cuantizaciones hasta llegar a este build de 4 bits mixtos preparado por atiqueabbas.

La relevancia de esta ficha es practica: permite ejecutar un modelo de aproximadamente 26.900 millones de parametros en Macs con Apple Silicon y memoria limitada, algo imposible con los pesos en BF16 o incluso con el build de 8 bits. Emplea la receta `mixed_4_6` de mlx-lm (4 bits afines con grupo de 64, manteniendo en 6 bits las capas mas sensibles), lo que resulta en una media de 4,81 bits por peso y un peso en disco de 16,2 GB.

Se trata de un modelo derivado de Qwen3.8-27B, con arquitectura `qwen3_5` (atencion hibrida lineal/completa) y licencia Apache 2.0 heredada. No se han publicado resultados de benchmarks de esta cuantizacion, por lo que las cifras de rendimiento deben tomarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `qwen3_5` con atencion hibrida lineal/completa |
| Parametros totales | 26.895.993.856 (aprox. 26,9 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits mixtos (receta `mixed_4_6`: 4 bits afines, grupo 64, capas sensibles a 6 bits); media de 4,81 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-27B, un transformer de aproximadamente 26,9 mil millones de parametros con arquitectura etiquetada como `qwen3_5`, que combina capas de atencion lineal con capas de atencion completa (hibrida). Sobre esa base, nerkyor aplico un fine-tune orientado a codigo (Coder390) con un modo de razonamiento denominado EfficientThink, en el que el modelo genera un bloque de razonamiento antes de la respuesta final. Posteriormente, huihui-ai aplico abliteration para eliminar el comportamiento de rechazo, y la cadena continuo con una cuantizacion oQ8e de 8 bits y una conversion al esquema de nombres estandar de MLX.

Esta publicacion concreta no entrena el modelo: toma los pesos de 8 bits de digiflow, los desquantiza y los vuelve a cuantizar con la receta `mixed_4_6` de mlx-lm 0.31.3. Al partir del build de 8 bits y no de BF16, acumula el redondeo de esa etapa ademas del propio. La cabeza MTP (multi-token prediction) no se incluye porque mlx-lm no la utiliza. No se ejecutaron benchmarks de precision sobre este build.

## Capacidades

- Generacion de texto y codigo: el fine-tune Coder390 esta orientado a tareas de programacion.
- Razonamiento en modo EfficientThink: el modelo piensa antes de responder, por lo que requiere un `max_tokens` generoso.
- Soporte de tool calling y function calling a traves del servidor compatible con OpenAI de `mlx_lm.server`.
- Razonamiento separado (reasoning separado de la respuesta final) segun la model card.
- Conversacion multi-turno (pipeline `conversational`).
- Sin censura: el comportamiento de rechazo fue eliminado mediante abliteration.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de programacion local en Mac: el modelo puede generar funciones, explicar codigo y refactorizar directamente en el portatil, con 16,2 GB en disco y un pico de memoria medido de 16,6 GB en un M2 Max de 64 GB.
- Servidor OpenAI-compatible en local: mediante `mlx_lm.server` se expone una API compatible con OpenAI que soporta tool calls, lo que permite integrarlo en herramientas que ya hablan ese protocolo sin cambios de codigo.
- Automatizacion de tareas de codigo en pipelines: al soportar function calling, puede conectarse a herramientas de CI/CD o scripts internos para generar parches, documentacion o tests.
- Prototipado de agentes multi-paso: el modo de razonamiento permite encadenar pasos intermedios antes de emitir una accion, util en flujos de agente con herramientas.
- Desarrollo en entornos con restricciones de memoria: al reducir el pico de 28,9 GB (build de 8 bits) a 16,6 GB, permite trabajar en Macs de 32 GB o 36 GB que no podrian cargar el build de 8 bits.
- Investigacion sobre alineacion y seguridad: al ser un modelo abliterado, sirve para estudiar el comportamiento sin rechazos y comparar con la version original, siempre en un entorno controlado y con las salvaguardas adecuadas.
- Generacion de codigo con contexto largo: la model card reporta procesamiento de prompts de 6.000 tokens a ~101 tok/s, adecuado para analizar archivos o repositorios de tamano medio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precision (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card solo aporta mediciones de rendimiento de inferencia en un M2 Max de 64 GB con mlx-lm 0.31.3:

| Metrica | Build 8 bits | Este build (4 bits mixtos) |
|---|---|---|
| Pico de memoria | 28,9 GB | 16,6 GB |
| Generacion | ~12 tok/s | ~15–16 tok/s |
| Procesamiento de prompt (6k tokens) | ~85 tok/s | ~101 tok/s |

## Requisitos de hardware

- VRAM/memoria unificada estimada: pico medido de 16,6 GB en Apple Silicon; se recomienda al menos 24 GB de memoria unificada para margen.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4 en variantes Pro, Max o Ultra). El formato MLX esta pensado exclusivamente para Apple Silicon.
- Cabe en GPU de consumo: si, en Macs con 24 GB o mas de memoria unificada; no es compatible con GPUs NVIDIA o AMD por el formato MLX.
- Opciones de despliegue: `mlx-lm` (CLI `mlx_lm.generate` y servidor `mlx_lm.server`). La model card advierte que el motor MLX de LM Studio 1.15.2 produjo salida corrupta con el build de 8 bits de esta arquitectura, por lo que recomienda usar mlx-lm o verificar la salida del runtime.
- Latencia y throughput: ~15–16 tok/s de generacion y ~101 tok/s de procesamiento de prompt de 6k tokens en un M2 Max de 64 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este build (4 bits mixtos MLX) | ~26,9 B | no disponible | MLX safetensors, 16,2 GB | Apache 2.0 | Sin censura, orientado a codigo, solo Apple Silicon |
| digiflow/...-MLX-8bit (base directa) | ~26,9 B | no disponible | MLX safetensors | Apache 2.0 | Pico de 28,9 GB, ~12 tok/s; requiere mas memoria |
| Qwen/Qwen3.8-27B (base original) | ~26,9 B | no disponible | safetensors BF16 | Apache 2.0 | Modelo original con rechazos; pesos completos |
| Otras cuantizaciones GGUF del mismo base | ~26,9 B | no disponible | GGUF | Apache 2.0 | Compatibles con llama.cpp/Ollama; no verificadas en esta informacion |

## Limitaciones y advertencias

- Modelo sin censura: la abliteration elimina el comportamiento de rechazo, por lo que puede generar contenido danino; el usuario es responsable del uso y del cumplimiento legal.
- Sin benchmarks de precision: no hay evidencia publicada de la degradacion introducida por la cuantizacion de 4 bits; la doble cuantizacion (8 bits y luego 4 bits mixtos) acumula redondeo.
- Solo Apple Silicon: el formato MLX no es portable a otras plataformas; para GPUs NVIDIA o AMD haria falta otra cuantizacion.
- Runtime especifico: la arquitectura hibrida `qwen3_5` ha mostrado problemas en algunos motores (LM Studio MLX 1.15.2); conviene validar la salida.
- Cabeza MTP ausente: no se incluye la multi-token prediction, por lo que no se aprovechan sus posibles ventajas de velocidad.
- Contexto e idiomas no documentados: no hay datos sobre la longitud de contexto efectiva ni sobre cobertura linguistica.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no hay evaluaciones especificas para esta cuantizacion.
- Licencia Apache 2.0: permite uso comercial, pero el modelo derivado conserva las obligaciones de atribucion de la cadena original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/atiqueabbas/Huihui-Qwen3.8-27B-Coder390-EfficientThink-abliterated-MLX-4bit-mixed46
- Modelo base (8 bits MLX): https://huggingface.co/digiflow/Huihui-Qwen3.8-27B-Coder390-EfficientThink-abliterated-MLX-8bit
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Autor del fine-tune: https://huggingface.co/nerkyor
- Autor de la abliteration: https://huggingface.co/huihui-ai
- Autor de la cuantizacion oQ8e: https://huggingface.co/hakunokina
- Autor de la conversion MLX 8 bits: https://huggingface.co/digiflow
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
