# geoffsym/Blackfrost-AI_Cyber-Frost-35B-basalt

## Resumen

Blackfrost-AI_Cyber-Frost-35B-basalt es un paquete de pesos cuantizados del modelo Blackfrost-AI/Cyber-Frost-35B, un fine-tune de Qwen/Qwen4-35B-A3B, empaquetado por el usuario geoffsym para el motor de inferencia Basalt. No se trata de un modelo nuevo entrenado desde cero, sino de una conversión de precisión mixta pensada para ejecutarse en GPUs NVIDIA Blackwell (arquitectura sm_120) con requisitos de VRAM muy contenidos. El repositorio ocupa 34,4 GB y el fichero principal pesa 32,02 GiB.

El modelo subyacente es un transformer con mezcla de expertos (MoE) de la familia Qwen4, con 35B parámetros totales y 3B activos por token (la nomenclatura A3B lo indica). El pack incorpora expertos enrutados en NVFP4, proyecciones densas y cabeza de salida en int8, hiperconexiones en FP8, tabla n-gram en IQ4_NL, torre de visión en BF16 y un drafter de decodificación especulativa (DFlash2). El pipeline declarado es image-text-to-text, por lo que admite entradas multimodales de imagen y texto.

La relevancia de esta ficha es doble: por un lado documenta un formato de despliegue muy específico (Basalt 0.7.0 o superior) y, por otro, demuestra que un modelo MoE de 35B con ventana de contexto de hasta 1.048.576 tokens puede servirse en una GPU de consumo de 16 GB. La licencia es Apache 2.0, lo que facilita el uso comercial, aunque la disponibilidad real depende del soporte del motor Basalt y del hardware Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen4), con torre de vision y drafter especulativo DFlash2 |
| Parametros totales | 35B (según nomenclatura del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (según nomenclatura A3B) |
| Longitud de contexto | Hasta 1.048.576 tokens (configurado con `--max-context 1048576` en el ejemplo de serving) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), int8 (proyecciones densas y cabeza de salida), FP8 (hiperconexiones), IQ4_NL (tabla n-gram), BF16 (torre de visión), KV cache fp16 o int8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (pack propietario del motor Basalt); tamano 34.384.266.031 bytes (32,02 GiB) |

## Arquitectura y entrenamiento

El modelo base Blackfrost-AI/Cyber-Frost-35B es un fine-tune de Qwen/Qwen4-35B-A3B, un transformer con mezcla de expertos en el que solo se activan aproximadamente 3B parámetros por token. Esta ficha no documenta los datos de entrenamiento del fine-tune (número de tokens, composición del dataset, uso de RLHF o DPO); esa información correspondería a la model card del modelo base, no incluida en la información proporcionada. Lo que sí describe el autor es el proceso de conversión y cuantización, que constituye la innovación técnica principal de este pack.

La conversión se realiza en varias pasadas con la herramienta `convert.py` de Basalt: primero se genera un pack base con tabla n-gram en IQ4_NL y expertos en CUDA; después se añaden proyecciones densas en int8; a continuación se incorporan cabeza int8, hiperconexiones FP8 y el drafter DFlash2 para decodificación especulativa; y finalmente se genera una copia única en NVFP4. La calibración de los expertos NVFP4 se hizo con escalas de mínimos cuadrados en lugar de la calibración oficial `--expert-stats`, lo que según el autor añade unos 0,007 KLD (0,4% de top-1) respecto al pack calibrado, aunque sigue superando la regla NVFP4 por defecto de NVIDIA Model Optimizer. El drafter DFlash2 permite decodificación especulativa, con tasas de aceptación del 64,1% al 66,8% según la configuración.

## Capacidades

- Generación de texto y razonamiento: hereda las capacidades del modelo base Qwen4-35B-A3B, aunque la model card no detalla resultados específicos.
- Procesamiento multimodal image-text-to-text: incluye torre de visión en BF16 y modo `--vision dynamic` en el ejemplo de serving.
- Decodificación especulativa mediante el drafter DFlash2, con aceleración de la generación.
- Soporte de contexto largo: hasta 1.048.576 tokens configurados.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos largos con imágenes: el modelo puede procesar hasta 1.048.576 tokens de contexto y entradas de imagen, lo que permite resumir informes extensos, contratos o expedientes con figuras y tablas intercaladas en una sola pasada.
- Asistencia sobre capturas de pantalla y diagramas: gracias a la torre de visión en BF16 y al modo `--vision dynamic`, puede describir interfaces, interpretar gráficos o extraer información de diagramas técnicos.
- Despliegue en estaciones de trabajo con GPU de consumo: con 13,99 GiB de VRAM en una RTX 5060 Ti de 16 GB, es viable ejecutar el modelo localmente en un equipo de escritorio, útil para prototipado y demos sin infraestructura cloud.
- Procesamiento por lotes de imágenes y texto: el rendimiento de prefill (1.808-1.913 t/s) y decode (166-174 t/s) en la configuración medida permite procesar lotes moderados de documentos multimodales en hardware modesto.
- Investigación sobre cuantización NVFP4: el pack sirve como referencia práctica para estudiar el impacto de la cuantización NVFP4 con escalas de mínimos cuadrados frente a la calibración oficial, con métricas de KLD y top-1 documentadas.
- Evaluación de decodificación especulativa: el drafter DFlash2 y las tasas de aceptación medidas (64-67%) lo convierten en un banco de pruebas para estudiar el equilibrio entre velocidad y calidad en motores Basalt.
- Chat multimodal de contexto largo en local: combinando visión y ventana de 1M tokens, puede sostener conversaciones multi-turno sobre colecciones de imágenes y texto sin salir del equipo.

## Benchmarks y rendimiento

Los únicos datos publicados son mediciones de serving en una RTX 5060 Ti de 16 GB (64 GB DDR4, headless) con Basalt 0.7.2.47.g7792b906c:

| Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decode (t/s) | Aceptacion del drafter | VRAM (GiB) | RAM (GiB) | Flags |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| 262.144 | fp16 | 2.048 | 1.808,2 | 166,0 | 64,1% | 13,99 | 22,32 | `--vision dynamic` |
| 1.048.576 | int8 | 2.048 | 1.913,3 | 174,6 | 66,8% | 13,99 | 22,31 | `--vision dynamic` |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 13,99 GiB en la configuración medida, con reserva de 1.024 MiB (`--vram-reserve-mib 1024`).
- RAM del sistema: aproximadamente 22,3 GiB en la configuración medida.
- GPU recomendadas: NVIDIA Blackwell con soporte sm_120 (por ejemplo, RTX 5060 Ti de 16 GB, según la medición del autor). El motor requiere Basalt 0.7.0 o superior.
- Cabe en GPU de consumo: sí, en una RTX 5060 Ti de 16 GB según los datos del autor; no se documenta su funcionamiento en GPUs de generaciones anteriores.
- Opciones de despliegue: motor Basalt (`basalt-inference serve`), con flags `--max-context`, `--kv int8`, `--vision dynamic` y `--vram-reserve-mib`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 1.808-1.913 t/s y decode de 166-174 t/s a profundidad de prompt de 2.048 tokens, con contexto de 262K (KV fp16) o 1M (KV int8).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Blackfrost-AI_Cyber-Frost-35B-basalt (este) | 35B totales / 3B activos | Hasta 1.048.576 | Apache 2.0 | `.basalt` (NVFP4/int8/FP8) | Requiere Basalt 0.7.0+ y NVIDIA Blackwell |
| Blackfrost-AI/Cyber-Frost-35B (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors (presumiblemente) | Pesos originales del fine-tune |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors (presumiblemente) | Modelo original de Qwen |
| jesdga/Qwen4-35B-A3B-Basalt | 35B totales / 3B activos | no disponible | no disponible | `.basalt` | Pack de referencia del mismo motor |

La comparativa se limita a la familia del propio modelo porque no se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada. Los datos de rendimiento del pack de referencia jesdga/Qwen4-35B-A3B-Basalt no se incluyen en esta ficha.

## Limitaciones y advertencias

- Dependencia de hardware y motor: requiere Basalt 0.7.0 o superior y una GPU NVIDIA Blackwell (sm_120); no es portable a otros motores de inferencia convencionales como vLLM, llama.cpp u Ollama.
- Calibración subóptima: los expertos NVFP4 se redondearon con escalas de mínimos cuadrados en lugar de la calibración oficial, lo que añade aproximadamente 0,007 KLD (0,4% de top-1) de degradación respecto al pack calibrado.
- Sin datos de calidad: no se han publicado resultados de benchmarks de razonamiento, código o matemáticas para este pack ni para el fine-tune base en la información disponible.
- Idiomas no documentados: la model card no especifica qué idiomas soporta el modelo.
- Riesgo de alucinación: no cuantificado en la información proporcionada; aplicable el riesgo habitual de los modelos generativos.
- Sesgos: no documentados en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y del fine-tune original, ya que la ficha solo confirma que coinciden con Apache 2.0.
- Madurez del repositorio: 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- Fecha de creación: el repositorio figura creado el 2026-12-10, dato que conviene contrastar con la disponibilidad real del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/geoffsym/Blackfrost-AI_Cyber-Frost-35B-basalt
- Modelo base del fine-tune: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-DFlash2
- Pack de referencia Basalt: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
- Documentación de Basalt para Qwen4 35B A3B: https://github.com/jesdga95/basalt/blob/main/docs/models/qwen4-35b-a3b.md
- Benchmarks de precisión de Basalt para Qwen4: https://github.com/jesdga95/basalt/blob/main/docs/precision/qwen4-35b-a3b.md
