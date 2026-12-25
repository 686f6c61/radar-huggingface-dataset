# litert-community/Qwen3.5-9B

## Resumen

Qwen3.5-9B en formato LiteRT-LM es la conversión al runtime on-device de Google (LiteRT-LM, antes TFLite) del modelo Qwen3.5-9B de Alibaba Qwen, publicada por la comunidad litert-community. El objetivo es ejecutar un modelo de 9.000 millones de parámetros en dispositivos de borde —portátiles Mac con GPU integrada y teléfonos Android de gama alta— sin depender de servidores ni de CUDA, mediante ficheros `.litertlm` cuantizados que se cargan directamente en la librería `litert-lm`.

La arquitectura subyacente es el híbrido de Qwen3.5: 32 capas, de las cuales 24 usan GatedDeltaNet (atención lineal con estado recurrente de tamaño constante) y solo 8 usan atención completa. Esa proporción reduce drásticamente el coste de memoria de la caché KV durante la decodificación, algo crítico en dispositivos con poca memoria. La conversión conserva únicamente el decodificador de texto (8.953.803.264 parámetros de los 9.653.104.368 del checkpoint original): el torre de visión y la cabeza de predicción multi-token se han eliminado, por lo que estas versiones no aceptan imagen ni vídeo.

Su relevancia radica en que demuestra que un modelo de 9B con razonamiento activable y ventana de contexto nativa de 262.144 tokens puede ejecutarse a 46,1 tok/s en la GPU de un Mac Studio M4 Max y arrancar en la GPU de un Pixel 11 Pro, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5: 24 capas GatedDeltaNet (atención lineal) + 8 capas de atención completa, FFN densa en todas las capas |
| Parametros totales | 8.953.803.264 en los ficheros convertidos (9.653.104.368 en el checkpoint upstream completo, con torre de visión y cabeza MTP) |
| Parametros activos | No aplica: modelo denso, no MoE |
| Longitud de contexto | 262.144 tokens nativos en el modelo base; 4.096 tokens en los ficheros `.litertlm` convertidos |
| Tipos de cuantizacion | Mixed INT4 (pesos INT4 con activaciones fp16 en GPU), INT8 |
| Idiomas soportados | No disponible en la ficha de Hugging Face; el autor del modelo base declara cobertura de 201 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (formato de LiteRT-LM); el repositorio pesa 97,4 GB en total |

Detalles arquitectónicos adicionales: tamaño oculto 4096, tamaño intermedio 12288, 16 cabezas de atención con 4 cabezas KV de dimensión 256, atención lineal con 16 cabezas de clave y 32 de valor de dimensión 128, vocabulario de 248.320 tokens con embeddings no atados.

## Arquitectura y entrenamiento

Qwen3.5-9B es un modelo causal de lenguaje descrito por el fabricante como entrenado con fusión temprana de visión y lenguaje y con escalado de refuerzo (RL) en su fase posterior de entrenamiento (post-training). La información proporcionada no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases específicas de RLHF o DPO; únicamente aparece la referencia genérica a "reinforcement learning scale" en la descripción de Qwen.

La innovación relevante para el despliegue en borde es el esquema híbrido GatedDeltaNet: 24 de las 32 capas sustituyen la atención cuadrática por atención lineal con convolución y estado recurrente de tamaño fijo, de modo que solo las 8 capas de atención completa mantienen una caché KV creciente. En la conversión LiteRT-LM, esa caché se acota a un presupuesto de 4096 tokens. Existen además variantes del fichero "gpu_composite" que declaran activaciones fp16 en lugar de fp32 y reorganizan los nodos `odml.short_conv_step` en formato channels-last, lo que mejora el rendimiento en GPU: según el autor, la versión Mixed INT4 de 2026-11-14 con LiteRT-LM 0.19.2 realiza el prefill un 28,7 % más rápido y la decodificación un 24,4 % más rápida que el fichero Mixed INT4 original.

## Capacidades

- Generación de texto en modo decodificativo; es la única modalidad disponible en estos ficheros.
- Modo de razonamiento ("thinking") activable mediante `ThinkingConfig(enable_thinking=True)` o `--thinking true`. Por defecto está desactivado y el modelo responde directamente; activado, emite el razonamiento en un canal `thought` y la respuesta en el texto.
- Razonamiento multi-paso guiado por la cadena de pensamiento, con presupuesto de tokens configurable.
- Multilingüismo heredado del modelo base (201 idiomas y dialectos declarados por Qwen, sin verificación por parte del conversor).
- No soporta tool calling ni function calling en esta conversión: la información disponible no menciona plantillas de herramientas ni formatos de invocación de funciones.
- No dispone de visión ni audio: la torre de visión y la cabeza de predicción multi-token fueron eliminadas durante la conversión.

## Casos de uso

- **Asistentes en teléfono Android:** con el fichero `Qwen3.5-9B_mixed_int4_gpu_composite_v0190.litertlm` y LiteRT-LM 0.19.x, el modelo se ejecuta en la GPU de un Pixel 11 Pro sin conexión a red; útil para asistentes locales donde la privacidad impide enviar las conversaciones a la nube.
- **Razonamiento local en portátil Mac:** en LiteRT-LM 0.20.0 o superior, la variante fp16 con activaciones en fp16 mide 5,99 GB y aprovecha la GPU de un M4 Max o M5 Max, permitiendo tareas de análisis y redacción con un modelo de 9B a 46,1 tok/s sin depender de servicios remotos.
- **Generación de código en equipos de desarrollo sin GPU dedicada:** el modelo es denso y de 9B, adecuado para autocompletado y explicación de fragmentos en editores que enlacen `litert-lm`; la ventana efectiva de 4096 tokens cubre archivos individuales, aunque no repositorios completos.
- **Modo de razonamiento bajo demanda en scripts locales:** activando `enable_thinking` con un presupuesto acotado, se puede usar para resolver problemas aritméticos o de lógica en pipelines de datos que corren en CPU (`Qwen3.5-9B_int8.litertlm`, 9,17 GB), aceptando mayor latencia a cambio de trazabilidad del razonamiento.
- **Procesamiento por lotes en estaciones de trabajo sin CUDA:** LiteRT-LM está pensado para CPU y GPU integradas; un Mac Studio M4 Max con el fichero Mixed INT4 puede servir resúmenes y clasificación de documentos cortos de forma local con la licencia Apache 2.0, que no restringe el uso comercial.
- **Integración en aplicaciones de escritorio multiplataforma:** el runtime de Google AI Edge enlaza ficheros `.litertlm` directamente, de modo que una app de notas o correo puede incorporar un modelo de 9B sin redistribuir cuantizaciones externas ni empaquetar dependencias de CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor de la conversión cita cifras reportadas por Qwen sin reproducirlas (MMLU-Pro 82,5 e IFEval 91,5) y proporciona únicamente medidas de velocidad del runtime: 46,1 tok/s en decodificación con `Qwen3.5-9B_mixed_int4.litertlm` en la GPU de un Mac Studio M4 Max (medido el 2026-10-15), con una mejora del 28,7 % en prefill y del 24,4 % en decodificación en el fichero gpu_composite de 2026-11-14 sobre LiteRT-LM 0.19.2.

## Requisitos de hardware

- **VRAM/RAM estimada:** 5,99 GB (`mixed_int4_fp16_gpu_composite_v0200`), 6,03 GB (`mixed_int4_gpu_composite_v0200`) y 9,17 GB (`int8_gpu_composite_v0200`). Como referencia del fichero base, el autor cita los tamaños de fichero; el consumo en ejecución es superior al tamaño del fichero, pero no se publica la cifra exacta.
- **GPU verificadas:** Mac con M4 Max y M5 Max (pruebas del autor, sólo Mac); la GPU de un Pixel 11 Pro con LiteRT-LM 0.19.0 y el fichero `_v0190` Mixed INT4. El autor espera que no quepa en un Galaxy S26 por memoria libre insuficiente.
- **GPU no soportadas o no verificadas:** no hay pruebas publicadas en A100, H100, RTX 4090 ni GPUs NVIDIA de datacenter; los ficheros son para el runtime LiteRT-LM, no para vLLM ni TGI.
- **CPU:** el fichero `Qwen3.5-9B_int8.litertlm` está recomendado para CPU; el autor reporta una ejecución de prueba en CPU de Mac con LiteRT-LM 0.17.1 que respondió correctamente a un prompt simple.
- **Despliegue:** exclusivamente LiteRT-LM (CLI `litert-lm` y librería embebida). LiteRT-LM 0.19.x y 0.20.0 tienen requisitos de compatibilidad estrictos: los ficheros `_v0200` no abren en la GPU de 0.19.2 y los ficheros `_v0190` exigen `min_runtime_version` 0.19.0 (en la GPU de 0.18.1 devuelven texto corrupto).
- **Latencia y throughput:** 46,1 tok/s de decodificación en GPU M4 Max con el fichero Mixed INT4 de 2026-10-15; no se han publicado medidas de latencia de prefill ni de throughput en teléfono.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/ejecucion | Licencia | Observaciones |
|---|---|---|---|---|---|
| Qwen3.5-9B (LiteRT-LM, este) | 8,95B (texto) | 4.096 en estos ficheros; 262.144 nativos | `.litertlm`, LiteRT-LM | Apache 2.0 | Solo texto; requiere versiones de runtime muy concretas |
| Qwen3.5-9B (upstream, Qwen) | 9,65B (incluye visión) | 262.144 | safetensors, Hugging Face Transformers | Apache 2.0 | Multimodal; necesita GPU con VRAM suficiente para fp16/bf16 |
| Qwen3.5-4B (LiteRT-LM) | No disponible | No disponible (los ficheros 4B comparten plantilla y conmutador de thinking) | `.litertlm`, LiteRT-LM | Apache 2.0 | Menor tamaño, misma ruta de conversión, misma limitación a texto |
| Qwen3.5-2B y 0.8B (LiteRT-LM) | No disponible | No disponible | `.litertlm`, LiteRT-LM | Apache 2.0 | Variantes pequeñas para dispositivos con menos memoria |

No se dispone de datos de benchmarks del modelo convertido ni de los modelos LiteRT-LM de la misma familia, por lo que la comparativa en rendimiento no está disponible.

## Limitaciones y advertencias

- **Solo texto:** la conversión elimina la torre de visión y la cabeza de predicción multi-token; no admite imagen ni vídeo aunque el modelo base sí.
- **Contexto reducido:** los ficheros `.litertlm` fijan la ventana en 4.096 tokens, frente a los 262.144 nativos del checkpoint original. La caché KV de las 8 capas de atención completa se presupuesta a ese límite.
- **Compatibilidad frágil de runtime:** los ficheros `_v0200` fallan en la GPU de LiteRT-LM 0.19.2 y los `_v0190` exigen 0.19.0 o superior; en versiones anteriores el texto de salida es corrupto ("!!!…"). Las variantes `_v0200` no se han probado en teléfono.
- **Thinking desactivado por defecto:** a diferencia del modelo Qwen original, estas plantillas no abren el bloque de razonamiento salvo que se pida explícitamente vía `enable_thinking`. Un desarrollador que espere el comportamiento upstream obtendrá respuestas sin cadena de pensamiento.
- **Sin verificación de tool calling ni de agentes:** la información disponible no documenta soporte de herramientas ni de planificación multi-paso fuera del modo de razonamiento.
- **Idiomas no verificados:** la conversión no reporta lista de idiomas; los 201 idiomas son una afirmación del fabricante del modelo base, no del conversor.
- **Riesgo de alucinación:** no hay evidencia publicada de mitigación distinta del modo de razonamiento; como cualquier modelo causal, puede generar contenido plausible pero incorrecto, especialmente en un contexto de 4.096 tokens y sin recuperación externa.
- **Licencia Apache 2.0:** permisiva para uso comercial, sin restricciones declaradas en la ficha; no obstante, conviene conservar el aviso de licencia y verificar que el modelo base Qwen/Qwen3.5-9B también se distribuye bajo Apache 2.0.
- **Peso del repositorio:** 97,4 GB en total por acumular varias variantes de fichero; descargar solo la variante necesaria.

## Enlaces

- [litert-community/Qwen3.5-9B en Hugging Face](https://huggingface.co/litert-community/Qwen3.5-9B)
- [Modelo base Qwen/Qwen3.5-9B](https://huggingface.co/Qwen/Qwen3.5-9B)
- [Repositorio LiteRT-LM de Google AI Edge](https://github.com/google-ai-edge/LiteRT-LM)
- [Qwen3.5-4B (LiteRT-LM)](https://huggingface.co/litert-community/Qwen3.5-4B)
- [Qwen3.5-2B (LiteRT-LM)](https://huggingface.co/litert-community/Qwen3.5-2B)
- [Qwen3.5-0.8B (LiteRT-LM)](https://huggingface.co/litert-community/Qwen3.5-0.8B)
