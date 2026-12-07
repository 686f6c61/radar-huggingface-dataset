# lirunki/LFM3-1.7B-LiteRT-10K

## Resumen

LFM3-1.7B-LiteRT-10K es una conversión del modelo LFM3-1.7B de Liquid AI a formato LiteRT-LM, empaquetada por el usuario lirunki para inferencia on-device. El artefacto resultante es un único fichero `.litertlm` de aproximadamente 1,44 GB que incorpora una caché KV fija de 10.240 tokens, frente a los 4.096 tokens de la conversión oficial de referencia. La cuantización es mixta: INT4 blockwise-32 en las proyecciones gate/up del MLP e INT8 per-channel en el resto de pesos.

El modelo base, LFM3-1.7B, es un transformer de 1.700 millones de parámetros desarrollado por Liquid AI. Esta conversión no modifica los pesos de forma sustancial, sino que los reempaqueta para el runtime LiteRT-LM de Google, orientado a ejecución en dispositivos móviles y edge. El interés principal del artefacto es práctico: permite desplegar un modelo de 1,7B con contexto de 10K en entornos donde no hay GPU dedicada, usando el stack de LiteRT.

La relevancia es acotada y muy específica. No se trata de un modelo nuevo ni de un fine-tuning, sino de un artefacto de conversión con verificación básica de runtime (16/16 comprobaciones de metadatos y un smoke test con un prompt de 4.217 tokens). El autor advierte explícitamente de que no se han medido calidad en contexto largo, memoria pico, velocidad ni estabilidad en hardware concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (LFM3 de Liquid AI), empaquetado para LiteRT-LM |
| Parametros totales | 1.700 millones (modelo base LFM3-1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 10.240 tokens (cache KV fija) |
| Tipos de cuantizacion | Mixta: INT4 blockwise-32 en gate/up del MLP; INT8 per-channel en el resto |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (etiquetada como "other"); ficheros de conversión upstream bajo Apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM), fichero de 1.444.790.592 bytes |

## Arquitectura y entrenamiento

El modelo subyacente es LFM3-1.7B de Liquid AI, un transformer de 1,7B parámetros. La información disponible no detalla la composición del dataset de entrenamiento, el número de tokens ni si hubo fases de RLHF o DPO; estos datos corresponden a la model card del modelo base, que no se incluye en la información proporcionada.

La innovación técnica de este artefacto está en la conversión, no en el entrenamiento. El autor partió del checkpoint `LiquidAI/LFM3-1.7B` (revisión `40ebe0aa...`) y usó el conversor de `litert-samples` (revisión `2f9e8a7a...`), con su `ModelExtension` para LFM3, añadiendo una variante de caché de 10.240 tokens al script oficial. La cadena de herramientas incluye litert-torch (`a456eebe...`), PyTorch 2.14.0, Transformers 5.20.2, LiteRT-LM/builder 0.19.0, converter 0.6.0.dev20261027 y quantizer 0.12.0.dev20261029. La verificación reportada es de tipo metadatos (16/16) más un smoke test de aceptación en CPU con un prompt de 4.217 tokens que generó la respuesta solicitada "READY"; no es una evaluación de calidad en contexto largo.

## Capacidades

- Generación de texto en formato LiteRT-LM, orientada a ejecución on-device.
- Razonamiento y generación de código: heredadas del modelo base LFM3-1.7B, aunque no se documentan evaluaciones específicas en este artefacto.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (el campo de idiomas del repo está vacío).
- Capacidad especial: caché KV fija de 10.240 tokens, que amplía el contexto respecto a la conversión oficial de 4K.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Inferencia on-device en móvil y edge: el artefacto está pensado para el runtime LiteRT-LM; su tamaño de 1,44 GB y la cuantización mixta INT4/INT8 lo hacen apto para dispositivos con almacenamiento y memoria limitados, siempre que se valide en el hardware objetivo.
- Procesamiento de documentos de longitud media: la caché de 10.240 tokens permite ingerir prompts de varios miles de tokens (el smoke test usó 4.217), útil para resumir correos, actas o artículos sin trocear en exceso.
- Asistentes conversacionales locales: conversaciones multi-turno con historial moderado gracias al contexto de 10K, sin depender de servicios en la nube.
- Prototipado de aplicaciones LiteRT: sirve como artefacto de referencia para desarrolladores que quieran probar el stack litert-torch y el builder 0.19.0 con un modelo de 1,7B y contexto extendido.
- Clasificación y extracción de información en local: tareas de etiquetado, extracción de entidades o resumen sobre textos de entrada largos, ejecutadas en el dispositivo.
- Evaluación comparativa de conversiones: útil para medir el impacto de la caché de 10K frente a la variante de 4K en latencia y memoria, siempre midiendo en hardware real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única verificación reportada es de tipo funcional: 16/16 comprobaciones de metadatos superadas y un smoke test en CPU con un prompt de 4.217 tokens que devolvió la respuesta esperada. El autor indica explícitamente que no se han medido calidad en contexto largo, precisión en GPU más allá de la posición 2.048, memoria pico, velocidad ni estabilidad en dispositivos concretos.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del fichero (1,44 GB) no equivale a memoria pico; el runtime LiteRT-LM puede requerir más por estados de atención y convolución.
- GPU recomendadas: no disponibles. El artefacto está orientado a ejecución on-device; el autor no valida GPU más allá de la posición 2.048.
- Compatibilidad con GPU de consumo: no confirmada. No se ha verificado en RTX 4090 ni en otras GPU de consumo.
- Opciones de despliegue: runtime LiteRT-LM (builder 0.19.0). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor recomienda medir en el hardware objetivo antes de usar en producción.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-LiteRT-10K (este) | 1,7B | 10.240 | `.litertlm` | LFM Open v1.0 | Conversión mixta INT4/INT8, verificación de runtime básica |
| LFM3-1.7B (LiquidAI) | 1,7B | no disponible | safetensors (presumible) | LFM Open v1.0 | Modelo base original; sin conversión LiteRT |
| Conversión LiteRT-LM oficial de LFM3-1.7B | 1,7B | 4.096 | `.litertlm` | LFM Open v1.0 | Referencia de la que deriva este artefacto; contexto menor |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- No hay benchmarks de calidad: la verificación se limita a metadatos y un smoke test funcional; no se ha evaluado la calidad de las respuestas en contexto largo.
- Memoria pico desconocida: el tamaño del fichero (1,44 GB) no es una estimación de memoria en ejecución; hay que medirla en el dispositivo objetivo.
- Compatibilidad de dispositivo no confirmada: el autor no garantiza funcionamiento en teléfonos concretos ni estabilidad en GPU más allá de la posición 2.048.
- Idiomas no declarados: el campo de idiomas está vacío; no se puede asumir cobertura multilingüe.
- Licencia restrictiva: se distribuye bajo LFM Open License v1.0, que establece un umbral de uso comercial; es imprescindible leer el fichero `LICENSE-LFM-Open-v1.0.txt` antes de cualquier despliegue comercial. Los ficheros de conversión upstream mantienen Apache-2.0.
- Riesgo de alucinación: inherente a un modelo de 1,7B; no se documentan mitigaciones específicas en este artefacto.
- Sesgos: no documentados en la información disponible.
- Artefacto de terceros: autor independiente (lirunki), sin respaldo oficial de Liquid AI ni de Google; conviene verificar el SHA-256 (`6aca27d2...`) antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lirunki/LFM3-1.7B-LiteRT-10K
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Repositorio de conversión LiteRT samples: https://github.com/google-ai-edge/litert-samples (revisión `2f9e8a7a09a20983d9bd372c76bec081724efeaa`)
- Herramienta litert-torch: https://github.com/google-ai-edge/litert-torch (commit `a456eebebcf2b1cfe56cfc6cbab51f3a73850f9f`)
- Licencia LFM Open v1.0: incluida en el repositorio como `LICENSE-LFM-Open-v1.0.txt`
