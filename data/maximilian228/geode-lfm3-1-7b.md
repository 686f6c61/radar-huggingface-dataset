# Maximilian228/Geode-LFM3-1.7B

## Resumen

Geode-LFM3-1.7B es un paquete de pesos cuantizados del modelo LFM3-1.7B de Liquid AI, preparado por el autor independiente Maximilian228 para su uso en Geode, una aplicación Android que ejecuta modelos de lenguaje completamente en el dispositivo, sin nube ni cuenta de usuario. El paquete no es el modelo original, sino una conversión y recuantización del checkpoint BF16 a un formato propietario de Geode, con matrices lineales en 4 bits mediante GPTQ y el embedding de tokens en 8 bits.

El modelo base, LFM3-1.7B, es un transformer híbrido que combina 13 capas de convolución corta con 11 capas de atención, e incorpora modo de razonamiento (thinking) y llamadas a herramientas. Con 1.700 millones de parámetros, está diseñado para inferencia en entornos con recursos limitados, lo que lo hace adecuado para ejecución local en teléfonos de gama alta.

La relevancia de este paquete radica en que demuestra la viabilidad de ejecutar un modelo con capacidades de razonamiento y tool calling en hardware móvil, con velocidades de lectura de prompt de hasta 2.215 tokens/s en la NPU de un Snapdragon 8 Elite y generación de 29-38 tokens/s según el modo de ejecución. El paquete incluye además complementos opcionales para reducción de rechazos y decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 13 capas de convolución corta + 11 capas de atención |
| Parametros totales | 1.700 millones (LFM3-1.7B); 40.960 según safetensors del repo (dato no coincidente con el modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4: matrices lineales 4-bit GPTQ (escala por cada 16 valores), embedding 8-bit, normas/convoluciones/gates de atención en FP32 |
| Idiomas soportados | No disponibles oficialmente; la model card indica que razona en inglés y responde mejor en inglés, con rendimiento más débil en otros idiomas |
| Licencia | LFM Open License v1.0 (license_name: lfm1.0) |
| Formato de pesos | Formato propietario de Geode: dense.bin, embed.bin, tokenizer.bin, geode.json (no es GGUF, no carga en otros runtimes) |

## Arquitectura y entrenamiento

El modelo base LFM3-1.7B emplea una arquitectura híbrida que alterna capas de convolución corta (13 capas) con capas de atención (11 capas), un diseño orientado a reducir el coste computacional y de memoria frente a un transformer de atención completa. El modelo incorpora capacidades de razonamiento explícito (thinking) y de llamada a herramientas. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada.

La conversión realizada por Maximilian228 recuantiza el checkpoint BF16 original: cada matriz lineal pasa a 4 bits con GPTQ, calibrado sobre aproximadamente 200.000 tokens de texto de chat, llamadas a herramientas, código y contenido multilingüe. Las normas, los kernels de convolución y las puertas de salida de atención se mantienen en FP32 exacto. El paquete incluye dos complementos opcionales: un vector de control de rechazos (formato llama.cpp control-vector, 173 KB) que actúa sobre el flujo residual de las capas 4-23, y un borrador de bloques para decodificación especulativa (89 MB) basado en Lottolabs/LFM3-1.7B-DFlash-Drafter, que lee los estados ocultos de tres capas y propone hasta 7 tokens por pasada.

## Capacidades

- Generación de texto y razonamiento con modo thinking (etiquetas think) activable o desactivable.
- Llamadas a herramientas (tool calling) integradas en el modelo base.
- Razonamiento multi-paso y uso como agente en flujos locales.
- Capacidades multilingües limitadas: razona en inglés y responde en otros idiomas con menor calidad; una línea de sistema nombrando el idioma mejora el resultado.
- Ejecución completamente local en Android, sin conexión a red ni cuenta de usuario.
- Decodificación especulativa opcional mediante el borrador DFlash (hasta 7 tokens por pasada, resultado idéntico al modelo sin borrador).
- Modo de reducción de rechazos opcional (off por defecto) que modifica las activaciones para disminuir las negativas del modelo.
- Ejecución en seis modos de hardware: CPU, GPU, NPU y combinaciones de dos unidades.

## Casos de uso

- Asistente personal offline en Android: el modelo se ejecuta íntegramente en el teléfono con Geode, sin enviar datos a la nube, lo que permite conversaciones multi-turno con privacidad total y sin coste de API.
- Generación de código en movilidad: con tool calling y modo thinking, puede asistir en la escritura de fragmentos de código y llamadas a funciones desde el propio dispositivo, útil para desarrolladores que trabajan sin conexión.
- Automatización de tareas con agentes locales: el soporte de tool calling y razonamiento multi-paso permite encadenar acciones dentro de la app (consultas, transformaciones de texto, cálculos) sin depender de servicios externos.
- Procesamiento de texto multilingüe con matices: aunque el rendimiento es mejor en inglés, puede responder en otros idiomas si se indica explícitamente en el prompt de sistema, adecuado para traducción asistida o resumen de documentos en varios idiomas.
- Pruebas de concepto de inferencia en el dispositivo: investigadores y desarrolladores pueden evaluar el comportamiento de un modelo de 1.700 millones de parámetros con cuantización agresiva en hardware móvil real, midiendo latencia y calidad.
- Atención al cliente embebida en aplicaciones: integrado en la API local de Geode, puede gestionar respuestas automatizadas dentro de una app Android sin infraestructura de servidor, con la reducción de rechazos opcional para ajustar el tono.
- Evaluación de técnicas de alineación: el complemento de reducción de rechazos permite estudiar el efecto de la modificación de activaciones sobre el comportamiento del modelo, con métricas publicadas de KL y tasa de rechazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card proporciona métricas de calidad de cuantización y velocidades de ejecución:

| Metrica | Valor |
|---|---|
| KL vs BF16 (Q4) | 0.037 |
| Top-1 coincidente vs BF16 | 93,1% |
| Tamano del paquete Q4 | 1,26 GB (1,17 GiB), ~1,1 GB en memoria |
| Lectura de prompt (NPU, Snapdragon 8 Elite) | ~2.150-2.215 tokens/s |
| Generacion (CPU) | ~28,8 tokens/s |
| Generacion (CPU + GPU) | ~38,1 tokens/s |
| Generacion (NPU + CPU) | ~38,5 tokens/s |
| Primer token (NPU) | ~0,9 s |

Modos de ejecución completos (prompt de 1.968 tokens, respuesta de 48 tokens, RedMagic 10 Pro):

| Modo | Prompt (tokens/s) | Respuesta (tokens/s) |
|---|---|---|
| CPU | 117 | 28,8 |
| GPU | 186 | 17,3 |
| NPU | 2.215 | 17,8 |
| CPU + GPU | 186 | 38,1 |
| NPU + GPU | 2.272 | 24,2 |
| NPU + CPU | 2.248 | 38,5 |

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 1,1 GB en memoria para el paquete Q4; requiere un teléfono de 64 bits con 4 GB de RAM o más.
- GPU recomendadas: no aplica en el sentido tradicional; el modelo está diseñado para SoC móviles. En el Snapdragon 8 Elite (RedMagic 10 Pro) se obtienen los mejores resultados con NPU + CPU (38,5 tokens/s de generación).
- Cabe en GPU de consumo: no es el objetivo; el paquete es específico para Android y no carga en runtimes de escritorio.
- Opciones de despliegue: exclusivamente la aplicación Geode (versión 0.10.22 o posterior para el borrador especulativo). No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato es propietario.
- Latencia y throughput: primer token en ~0,9 s con NPU; generación de 17,3 a 38,5 tokens/s según el modo; lectura de prompt de hasta 2.272 tokens/s en modos con NPU. Los números varían ~15% con la temperatura del dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Geode-LFM3-1.7B (este) | 1,7B | No disponible | LFM Open License v1.0 | Solo Android (Geode) | Cuantizado Q4, formato propietario, optimizado para NPU |
| LiquidAI/LFM3-1.7B | 1,7B | No disponible | LFM Open License v1.0 | Hugging Face (BF16) | Modelo base original, formato estándar |
| Qwen3.5-2B | ~2B | No disponible | No disponible | Múltiples runtimes | Usado en la tabla de velocidades de Geode como referencia |
| Ternary Bonsai 2 9B | 9B | No disponible | No disponible | Múltiples runtimes | Referencia de la tabla de velocidades de Geode |

La comparativa directa con alternativas de la misma categoría (modelos de ~1-2B para ejecución en dispositivo) no está disponible en la información proporcionada, salvo las referencias de velocidad de la tabla pública de Geode, que no incluye este modelo todavía.

## Limitaciones y advertencias

- El formato de pesos es propietario de Geode y no es compatible con GGUF ni con otros runtimes; el modelo solo puede usarse dentro de la aplicación Geode en Android.
- El modelo base razona en inglés y responde mejor en inglés; en otros idiomas el rendimiento es más débil y puede requerir instrucciones explícitas en el prompt de sistema.
- La cuantización Q4 introduce una divergencia medible respecto al BF16 (KL 0.037, top-1 93,1%), lo que puede afectar a tareas sensibles a la precisión.
- El complemento de reducción de rechazos elimina un comportamiento de seguridad del modelo; el autor advierte que el usuario es responsable del contenido generado con esa opción activada.
- El borrador especulativo es un derivado de LFM3-1.7B bajo la LFM Open License v1.0, con uso comercial permitido solo por debajo del umbral de ingresos de la licencia; no está hecho ni respaldado por Liquid AI.
- La licencia LFM Open License v1.0 impone restricciones de uso comercial que deben revisarse antes de un despliegue en producción.
- Riesgo de alucinación inherente a modelos de este tamaño; no se han publicado evaluaciones específicas de sesgos en la información disponible.
- Los datos de rendimiento provienen de un único dispositivo (RedMagic 10 Pro) y varían ~15% con la temperatura; el rendimiento en otros teléfonos puede diferir.
- El repositorio muestra 40.960 parámetros totales en safetensors, un dato que no coincide con los 1.700 millones del modelo base y que probablemente refleja la estructura del formato empaquetado, no el recuento real de parámetros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Maximilian228/Geode-LFM3-1.7B
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Aplicación Geode: https://geode.tifu.xyz
- Tabla pública de velocidades de Geode: https://geode.tifu.xyz/board
- Borrador DFlash: https://huggingface.co/Lottolabs/LFM3-1.7B-DFlash-Drafter
