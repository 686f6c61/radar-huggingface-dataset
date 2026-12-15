# donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-6bit

## Resumen

Qwen4-35B-A3B-DD-Uncensored-VL-MLX-6bit es una compilación cuantizada a 6 bits en formato MLX del modelo Qwen4-35B-A3B de Qwen, editada por el usuario donedynamics para eliminar los mecanismos de rechazo (refusal ablation) y conservar la torre de visión. Se trata de un modelo de arquitectura MoE con 35.000 millones de parámetros totales y 3.000 millones activos por token, con una ventana de contexto de 1.048.576 tokens y soporte de entrada imagen-texto.

El modelo está pensado para ejecutarse en Apple Silicon mediante la librería `mlx-lm`, con un tamaño en disco de 46,8 GB y un pico de memoria de 48,7 GB a 16K de contexto. La relevancia actual radica en que la arquitectura `qwen4_moe` todavía no está soportada por la versión estable de `mlx-lm` (0.32.2), sino en un pull request abierto, y en que esta variante incorpora una cabeza de predicción multi-token (MTP) para decodificación especulativa.

La edición "uncensored" reduce los rechazos a 0 de 100 en el conjunto de prueba `harmful_behaviors`, frente a aproximadamente 90 de 100 del modelo original. La licencia es Apache 2.0 y el repositorio ocupa 92,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con torre de visión y cabeza MTP |
| Parametros totales | 35B (según model card; recuento no verificado) |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | 6 bits (6,5 bits por peso), uniforme |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (layout de runtime oMLX) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token. La compilación conserva la torre de visión del modelo original, por lo que mantiene la capacidad de entrada imagen-texto, y añade una cabeza de predicción multi-token (MTP) compuesta por una capa MoE y 31 tensores, procedente de la subida de Qwen del 7 de diciembre de 2026.

La cuantización a 6 bits es uniforme y, según la model card, ya iguala al modelo en bf16 en perplejidad. El autor señala que la cuantización uniforme a 4 bits daña módulos pequeños como los mezcladores de hiperconexión (hyper-connection mixers) que combinan los cuatro flujos residuales, por lo que en la receta de 4 bits esos módulos se mantienen en bf16; en 6 y 8 bits no es necesario. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

La edición "uncensored" se realizó leyendo las direcciones de rechazo del modelo original y ajustando la fuerza de la edición contra un presupuesto de deriva medido, verificando el resultado en cada precisión con el modo thinking activado y desactivado.

## Capacidades

- Generación de texto y razonamiento en modo thinking (etiquetas think) activable o desactivable mediante `enable_thinking`.
- Entrada imagen-texto: la torre de visión se mantiene y el modelo responde a preguntas sobre imágenes.
- Razonamiento multi-paso y decodificación especulativa mediante la cabeza MTP.
- Capacidades multilingües: la model card menciona pruebas de sanidad en turco y ruso, aunque no se detalla la lista completa de idiomas.
- Generación de código y JSON (verificado en las pruebas de sanidad).
- Aritmética básica e instrucciones (verificado en las pruebas de sanidad).
- Comportamiento sin rechazos en el conjunto `harmful_behaviors` (0 de 100 rechazos).
- No se menciona soporte explícito de tool calling ni de function calling en la información disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo está compilado en MLX y optimizado para chips de la serie M, con 53,3 tok/s de decodificación y 48,7 GB de pico de memoria a 16K de contexto en un M3 Ultra, lo que permite ejecutarlo en un Mac Studio de 512 GB sin GPU dedicada.
- Análisis de imágenes en local: la torre de visión conservada permite describir y responder preguntas sobre imágenes (verificado con una imagen sintética de 640×480 con formas y texto), útil para clasificación visual o extracción de información de capturas.
- Generación de código y JSON en pipelines locales: las pruebas de sanidad confirman la generación correcta de código y JSON, adecuado para tareas de automatización en entornos sin conexión.
- Razonamiento de contexto largo: la ventana de 1.048.576 tokens permite procesar documentos extensos, aunque el pico de memoria crece con el contexto (48,7 GB a 16K).
- Decodificación especulativa para reducir latencia: la cabeza MTP eleva la velocidad de 124,7 a 203,4 tok/s en el M3 Ultra con oMLX, útil en aplicaciones interactivas sensibles a la latencia.
- Investigación sobre alineación y rechazo: la edición abliterated permite estudiar el comportamiento del modelo sin mecanismos de rechazo, comparando con el modelo original en pruebas de seguridad.
- Evaluación de cuantización: el autor publica recetas y scripts de conversión (`convert_qwen4.py`) que sirven como referencia para cuantizar arquitecturas MoE con mezcladores de hiperconexión.

## Benchmarks y rendimiento

Datos medidos por el autor en un Mac Studio con Apple M3 Ultra, 512 GB, macOS 26.5.2 y `mlx` 0.32.5. Decodificación greedy de 128 tokens; prefill sobre la longitud de prompt indicada. Perplejidad: 64 muestras fijas × 512 tokens.

| Build | Tamano | Decode | Decode @16K | Prefill @16K | Pico memoria | Perplejidad | Sanity |
|---|---|---|---|---|---|---|---|
| 4bit | 36,6 GB | 61,3 tok/s | 54,8 tok/s | 2607,7 tok/s | 39,2 GB | 9,173 (+0,104) | 6/6 |
| 6bit (este) | 46,1 GB | 53,3 tok/s | 48,5 tok/s | 2540,9 tok/s | 48,7 GB | 9,042 (-0,027) | 6/6 |
| 8bit | 59,9 GB | 52,2 tok/s | 47,6 tok/s | 2596,5 tok/s | 62,5 GB | 9,042 (-0,027) | 6/6 |
| bf16 | 112,0 GB | 47,0 tok/s | 42,9 tok/s | 2600,9 tok/s | 114,4 GB | 9,069 (+0,000) | 6/6 |

El bf16 de esta familia tiene una perplejidad de 9,069 ± 0,154, por lo que diferencias inferiores a un error estándar son ruido. La model card indica además 124,7 tok/s de decodificación y 203,4 tok/s con MTP en M3 Ultra con oMLX, prompt de 4K y thinking desactivado. La prueba de visión sobre una imagen sintética de 640×480 con círculo rojo, cuadrado azul, triángulo verde y el texto "MLX 2026" obtuvo 4/4. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 48,7 GB de pico a 16K de contexto en el build de 6 bits; el tamaño en disco es de 46,8 GB (46,1 GB según la tabla de builds).
- GPU recomendadas: Apple Silicon de gama alta; las mediciones se hicieron en un Mac Studio con M3 Ultra y 512 GB de memoria unificada.
- Cabe en GPU consumer: no aplica en el sentido habitual; requiere Apple Silicon con al menos ~50 GB de memoria unificada para 16K de contexto. No se indica compatibilidad con GPU NVIDIA.
- Opciones de despliegue: `mlx-lm` con la rama `qwen4-moe-vision` del pull request ml-explore/mlx-lm#2141 (instalación desde git en el commit 9e1accb), oMLX para el layout de runtime con MTP, y `trust_remote_code` obligatorio por el tokenizer. La versión estable de `mlx-lm` (0.32.2) no reconoce la arquitectura `qwen4_moe`.
- Latencia y throughput: 53,3 tok/s de decodificación y 2540,9 tok/s de prefill a 16K en M3 Ultra; 124,7 tok/s con oMLX y 203,4 tok/s con MTP (4K, thinking off).
- Dependencias adicionales: `tiktoken` y `xgrammar`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-DD-Uncensored-VL-MLX-6bit | 35B totales / 3B activos | 1.048.576 | Apache 2.0 | Hugging Face (MLX) |
| Qwen4-35B-A3B-DD-Uncensored-VL-MLX-4bit | 35B totales / 3B activos | 1.048.576 | Apache 2.0 | Hugging Face (MLX), 36,6 GB |
| Qwen4-35B-A3B-DD-Uncensored-VL-MLX-8bit | 35B totales / 3B activos | 1.048.576 | Apache 2.0 | Hugging Face (MLX), 59,9 GB |
| Qwen4-35B-A3B-DD-Uncensored-VL-MLX-bf16 | 35B totales / 3B activos | 1.048.576 | Apache 2.0 | Hugging Face (MLX), 112,0 GB |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face |

La comparativa con otros modelos de la misma categoría (MoE de ~35B con visión) no está disponible en la información proporcionada. Las diferencias entre builds de esta familia se resumen en la tabla de benchmarks: el 6bit mantiene la perplejidad del bf16 (9,042 frente a 9,069) con menos de la mitad del tamaño, mientras que el 4bit empeora la perplejidad en +0,104.

## Limitaciones y advertencias

- La edición "uncensored" elimina los rechazos (0 de 100 en `harmful_behaviors`), lo que supone un riesgo de generar contenido dañino; no es adecuada para despliegues sin filtros de seguridad adicionales.
- La arquitectura `qwen4_moe` no está soportada por la versión estable de `mlx-lm`; requiere instalar una rama de git concreta, lo que implica riesgo de rotura y mantenimiento manual.
- El tokenizer es código remoto: es obligatorio pasar `trust_remote_code`, con el riesgo de seguridad asociado.
- El modo thinking está activado por defecto en la plantilla de chat; con `max_tokens` pequeño puede devolver solo razonamiento sin respuesta, por lo que conviene usar `enable_thinking=False` cuando se quiera respuesta directa.
- La cuantización a 4 bits daña módulos sensibles (mezcladores de hiperconexión); en 6 bits la perplejidad iguala al bf16, pero no se dispone de datos de benchmarks estándar que confirmen el rendimiento en tareas concretas.
- Los datos de rendimiento proceden de ejecuciones únicas en una sola máquina (M3 Ultra), por lo que son orientativos y no constituyen una suite de benchmarks.
- No se dispone de información sobre sesgos conocidos ni sobre la lista completa de idiomas soportados.
- El pico de memoria de 48,7 GB a 16K de contexto limita el despliegue a equipos Apple Silicon con memoria unificada alta; no se indica compatibilidad con GPU NVIDIA.
- La cabeza MTP se ignora en la rama de `mlx-lm` fijada; solo se aprovecha en el layout de runtime de oMLX.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 4bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-4bit
- Build 8bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-8bit
- Build bf16: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-bf16
- Pull request de soporte `qwen4_moe` en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2141
- Rama `qwen4-moe-vision` (commit fijado): https://github.com/jundot/mlx-lm/tree/9e1accb772d078c8702a5173b0ba4dfc3d50d030
- Script de conversión: https://github.com/devrim-1283/donelabs-mlx-builds/blob/master/scripts/convert_qwen4.py
- Scripts y resultados: https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/scripts
- Resultados: https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/results
