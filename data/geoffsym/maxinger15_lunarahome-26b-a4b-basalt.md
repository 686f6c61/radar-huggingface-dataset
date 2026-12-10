# geoffsym/Maxinger15_LunaraHome-26B-A4B-basalt

## Resumen

Maxinger15_LunaraHome-26B-A4B-basalt es un paquete de pesos cuantizados del modelo Maxinger15/LunaraHome-26B-A4B, un fine-tune de google/gemma-4-26B-A4B-it. El paquete lo publica el usuario geoffsym y utiliza Basalt, un motor de inferencia orientado a GPUs NVIDIA Blackwell, con la misma receta que jesdga/Gemma-4-Basalt: expertos enrutados en NVFP4, atención, MLP y cabeza en FP8, y un modelo drafter para decodificación especulativa.

El modelo subyacente es un transformer de mezcla de expertos (MoE) de 26B parámetros totales y 4B activos, derivado de la familia Gemma 4. El paquete es solo texto: el export upstream emplea RoPE de visión axial en lugar del RoPE de visión por defecto de Gemma 4, por lo que se elimina la torre de visión y debe servirse sin flags de visión.

Su relevancia es práctica: comprime un modelo MoE de 26B en un paquete de 16,05 GiB que cabe en una GPU consumer de 16 GB (RTX 5060 Ti) con contexto de 262.144 tokens, gracias a la cuantización NVFP4/FP8 y a la decodificación especulativa con drafter. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivado de Gemma 4), solo texto |
| Parametros totales | 26B (aproximado, segun nombre del modelo) |
| Parametros activos | 4B (aproximado, segun nombre del modelo) |
| Longitud de contexto | 262.144 tokens (configurado en el ejemplo de servicio) |
| Tipos de cuantizacion | NVFP4 en expertos enrutados; FP8 en atencion, MLP y cabeza; KV en FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Paquete propietario `.basalt` (16,05 GiB, 17.229.849.397 bytes) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de la familia Gemma 4 (google/gemma-4-26B-A4B-it), con 26B parámetros totales y 4B activos por token. Sobre él, Maxinger15/LunaraHome-26B-A4B es un fine-tune del que no se detallan en la información disponible los datos de entrenamiento, el número de tokens ni si hubo RLHF o DPO.

El paquete Basalt introduce tres optimizaciones de despliegue: cuantización NVFP4 de los expertos enrutados, FP8 en atención, MLP y cabeza, y decodificación especulativa mediante el drafter google/gemma-4-26B-A4B-it-assistant. El pack se construyó con Basalt 0.6.2.560 eliminando `vision_config` de `config.json` antes de la conversión, lo que da como resultado un modelo solo texto. Requiere Basalt 0.6.0 o superior sobre NVIDIA Blackwell (`sm_120`).

## Capacidades

- Generación de texto en un modelo MoE de 26B con 4B activos.
- Razonamiento multi-turno con ventana de contexto de hasta 262.144 tokens.
- Decodificación especulativa con drafter (49,0% de precisión de draft medida).
- Solo texto: no soporta visión, audio ni entrada multimodal.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistencia conversacional de contexto largo: el modelo mantiene conversaciones multi-turno sobre documentos extensos gracias a su ventana de 262.144 tokens, con KV en FP16 y un consumo de VRAM medido de 11,35 GiB.
- Procesamiento de documentos largos en local: resumen, extracción y preguntas sobre contratos, informes o código fuente que superen los 100.000 tokens, ejecutándose en una GPU consumer de 16 GB.
- Despliegue en estaciones de trabajo con GPU Blackwell: servir el paquete con `basalt-inference serve` en equipos con RTX 5060 Ti o superiores, sin necesidad de GPUs de centro de datos.
- Prototipado de aplicaciones de texto con presupuesto ajustado: el paquete de 16,05 GiB permite iterar en una sola GPU consumer con throughput de decodificación de 90,4 t/s medido.
- Generación de texto por lotes con contexto largo: prefill de 1.720,4 t/s a 2.048 tokens de profundidad permite procesar prompts extensos con latencia contenida.
- Evaluación de fine-tunes comunitarios: útil para comparar el fine-tune LunaraHome frente al Gemma 4 original en tareas de texto, manteniendo la licencia Apache 2.0.
- Investigación sobre cuantización NVFP4/FP8: caso de estudio de cómo un MoE de 26B puede servirse en 16 GB de VRAM con pérdida de calidad no documentada.

## Benchmarks y rendimiento

Medido en una RTX 5060 Ti de 16 GB (64 GB DDR4, headless) con Basalt 0.7.1.327:

| Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decode (t/s) | Precision draft | VRAM (GiB) | RAM (GiB) |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 262.144 | fp16 | 2.048 | 1.720,4 | 90,4 | 49,0% | 11,35 | 9,86 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 11,35 GiB medidos con contexto de 262.144 tokens y KV en FP16, más una reserva de 1.024 MiB configurable.
- RAM del sistema: 9,86 GiB medidos en el benchmark.
- GPU recomendadas: NVIDIA Blackwell con `sm_120` (RTX 5060 Ti, RTX 5070, RTX 5080, RTX 5090 y GPUs de centro de datos Blackwell). El motor Basalt 0.6.0+ exige arquitectura Blackwell.
- Cabe en GPU consumer: sí, en RTX 5060 Ti de 16 GB con los ajustes del benchmark.
- Opciones de despliegue: exclusivamente el motor Basalt (`basalt-inference serve`). No hay pesos en safetensors ni GGUF, por lo que no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: 1.720,4 t/s de prefill y 90,4 t/s de decode a 2.048 tokens de profundidad de prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Despliegue |
|---|---|---|---|---|---|
| Maxinger15_LunaraHome-26B-A4B-basalt | 26B totales / 4B activos | 262.144 | `.basalt` (NVFP4/FP8) | Apache 2.0 | Basalt en Blackwell |
| google/gemma-4-26B-A4B-it | 26B totales / 4B activos | no disponible | safetensors | Gemma (terminos propios) | Multiples motores |
| Maxinger15/LunaraHome-26B-A4B | 26B totales / 4B activos | no disponible | safetensors | Apache 2.0 | Multiples motores |
| jesdga/Gemma-4-Basalt | 26B totales / 4B activos | no disponible | `.basalt` | Apache 2.0 | Basalt en Blackwell |

## Limitaciones y advertencias

- Solo texto: no hay torre de visión; servir con flags de visión provocará errores.
- Requiere hardware NVIDIA Blackwell (`sm_120`) y Basalt 0.6.0 o superior; no funciona en GPUs Ampere, Ada ni en CPU.
- Formato de pesos propietario: no es portable a vLLM, llama.cpp, Ollama, TGI ni otras herramientas estándar.
- No se han publicado evaluaciones de calidad tras la cuantización NVFP4/FP8; la degradación respecto al modelo original es desconocida.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; aplican los del modelo base Gemma 4 y el fine-tune LunaraHome.
- Idiomas soportados no documentados; el rendimiento multilingüe es incierto.
- Licencia Apache 2.0, pero se retienen los avisos upstream (`NOTICE` y `LICENSE-MIT.txt`); conviene revisar los términos del modelo base Gemma 4.
- El paquete tiene 33 descargas y 0 likes: validación comunitaria muy limitada.
- El benchmark se midió en una única configuración de hardware; el rendimiento en otras GPUs Blackwell puede diferir.

## Enlaces

- Hugging Face: https://huggingface.co/geoffsym/Maxinger15_LunaraHome-26B-A4B-basalt
- Modelo base: https://huggingface.co/Maxinger15/LunaraHome-26B-A4B
- Modelo original: https://huggingface.co/google/gemma-4-26B-A4B-it
- Drafter: https://huggingface.co/google/gemma-4-26B-A4B-it-assistant
- Paquete de referencia: https://huggingface.co/jesdga/Gemma-4-Basalt
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Documentación de Gemma 4 en Basalt: https://github.com/jesdga95/basalt/blob/main/docs/models/gemma4.md
