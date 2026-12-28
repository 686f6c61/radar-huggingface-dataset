# litert-community/NVIDIA-Nemotron-3.5-Bolt-E4B

## Resumen
NVIDIA-Nemotron-3.5-Bolt-E4B es un modelo de lenguaje conversacional de 4.000 millones de parámetros (E4B) derivado de Gemma-4-E4B-it y post-entrenado por NVIDIA para mejorar el uso de herramientas en conversaciones multi-turno, el seguimiento de instrucciones y el anclaje de la entrada. La versión aquí descrita es la conversión que el proyecto litert-community ha publicado en formato LiteRT-LM, pensada para ejecución local en dispositivos Android (GPU y NPU), no en arranque en servidores.

Esta conversión concreta está dirigida a asistentes locales de voz y dispositivo, personas interactivas e interfaces empotradas, con licencia OpenMDW 1.1. Incluye dos artefactos: uno int4 para CPU y GPU (4,40 GB) y otro compilado por adelantado para NPU Snapdragon SM8850 (5,04 GB). La arquitectura, heredada de Gemma 4, consta de 42 capas de decodificación (35 con ventana deslizante de 512 tokens y 7 de atención completa), tamaño oculto 2560, 8 cabezas de consulta y 2 de clave-valor.

El interés actual radica en la combinación de una ventana de 2.048 tokens en el dispositivo con un vocabulario de 262.144 tokens y una tabla de incrustación por token adicional; según la model card, en una Galaxy S26 la variante int4 alcanza una prefijación de 868 tokens/s con 1.024 tokens y una decodificación sostenida de 15,2 tokens/s, y la NPU ronda los 12 tokens/s. La versión que aquí se ficha no incorpora los codificadores de imagen y audio de Gemma 4.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo decoder-only derivado de Gemma 4 (42 capas: 35 con ventana deslizante de 512 tokens, 7 con atención completa; tamaño oculto 2560; 8 cabezas de consulta y 2 de clave-valor; en las últimas 18 capas se leen claves y valores de capas anteriores) |
| Parametros totales | 4.000 millones (E4B según la denominación del modelo; tamaño exacto no disponible) |
| Parametros activos | No aplica (no es un MoE) |
| Longitud de contexto | 2.048 tokens en la cache KV incluida en los ficheros; el modelo base admite más pero la cache de estas conversiones está fijada a 2.048 |
| Tipos de cuantizacion | Int4 en bloques de 32 en capas totalmente conectadas (GPU, escalas de bloque con suelo 2^-14) e int4 por canal en tablas de incrustación; int8 por canal en NPU para capas FC excepto MLP gate/up y `lm_head`, activaciones estáticas int16 |
| Idiomas soportados | Inglés (en); el modelo base y la ficha sólo declaran inglés |
| Licencia | OpenMDW 1.1 (licencia de tipo "other" según Hugging Face) |
| Formato de pesos | `.litertlm` (LiteRT-LM); no se publican pesos en safetensors ni GGUF en esta conversión |

## Arquitectura y entrenamiento
La arquitectura es la de Gemma 4 E4B, un decoder transformer con atención por ventana deslizante en 35 de las 42 capas y atención completa en 7, y con un mecanismo de reutilización de claves y valores en las últimas 18 capas. Por encima de la arquitectura base, NVIDIA aplicó post-entrenamiento sobre Gemma-4-E4B-it para reforzar el uso de herramientas multi-turno, el cumplimiento de instrucciones y el anclaje al contexto. La model card no detalla el volumen de tokens de entrenamiento ni si se empleó RLHF o DPO de forma explícita; no disponible.

En la conversión de litert-community se han sustraído los codificadores de imagen y audio del checkpoint original y se ha fijado una cache de 2.048 tokens. Para GPU se empaquetan pesos int4 con escalas de bloque, y se añaden grafos compilados para la escritura de la cache KV y los productos de matriz de atención. Para la NPU Snapdragon SM8850 se genera un motor compilado *ahead of time* con pesos int8 por canal y activaciones estáticas int16. La decodificación especulativa o técnicas similares no están documentadas en la model card.

## Capacidades
- Generación de texto en inglés, con modo de razonamiento ("thinking") opcional, desactivado por defecto y activable mediante `--thinking true` y con `--thinking-budget` para acotar el presupuesto; el pensamiento se devuelve en un canal separado (`<|channel>thought … <channel|>`) para que la aplicación pueda diferenciarlo de la respuesta.
- Razonamiento y matemáticas básicas (verificación en GSM8K detallada en benchmarks).
- Uso de herramientas y function calling en conversaciones multi-turno, según la descripción de NVIDIA.
- Seguimiento de instrucciones y anclaje al contexto de entrada.
- Extracción y transformación de fechas y otros datos reformateados en respuestas concretas (ejemplo oficial).
- Ejecución local en dispositivos Android, tanto en GPU (int4) como en NPU Snapdragon SM8850 (int8/int4).
- Capacidades multilingües: no disponibles (la ficha sólo declara inglés).
- Visión y audio: no disponibles en esta conversión (los codificadores del checkpoint original se han omitido).

## Casos de uso
- Asistente local de voz o dispositivo en Android: integrar el fichero int4 en una app LiteRT-LM para generar respuestas cortas y precisas a instrucciones del usuario en una Galaxy S26, con latencia sostenida de 15,2 tokens/s y prefijación de 868 tokens/s; el modelo está optimizado para interfaces empotradas y entornos de baja latencia.
- Extracción estructurada de datos del texto del usuario: usar el prompt oficial para transformar oraciones en valores concretos ("extract the dates from: …"); en Mac M4 Max se obtuvo la respuesta en 2,4 s con un pico de 4,3 GB de memoria.
- Ejecución en NPU de un smartphone: desplegar la variante `qualcomm_sm8850.litertlm` con el ejecutor NPU de LiteRT-LM, QNN de QAIRT 2.47.0 y `--use_hw_cache_update_for_npu=true` para obtener unos 12 tokens/s de decodificación con el modelo enteramente en NPU.
- Razonamiento supervisado en entornos sin red: activar el modo de pensamiento y el presupuesto de tokens para tareas aritméticas o de cálculo acotadas, manteniendo el pensamiento separado en un canal para que la app no lo muestre al usuario.
- Chat de personas interactivas en apps de apoyo: la longitud de contexto de 2.048 tokens y la mejora en seguimiento de instrucciones y anclaje permiten mantener conversaciones moderadamente largas en un teléfono sin depender de la nube.
- Automatización de tareas de escritura en cliente: resúmenes, reescritura y reformateo de textos breves (hasta unos cientos de tokens) integrados en un teclado o app de notas, aprovechando la ventana de prefijación de 128, 512 y 1.024 tokens.

## Benchmarks y rendimiento

| Configuración | GSM8K, thinking off |
|---|---|
| Referencia BF16 (transformers 5.14.1, CPU) | 93 / 100 |
| Fichero int4, Mac M4 Max GPU (activaciones fp16) | 92 / 100 |
| Fichero int4, Galaxy S26 GPU, primeras 52 preguntas | 48 / 52 (referencia: 49 / 52) |
| Fichero NPU, Galaxy S26 NPU, primeras 99 preguntas | 92 / 99 (referencia: 92 / 99) |

Las diferencias por pregunta no son significativas frente a la referencia (McNemar exacto p = 1,0 en los tres casos). Además se reportan 8 preguntas cortas (suma, producto, capital, opuesto, días de la semana, traducción, comparación de decimales, rima) acertadas por referencias y por los tres ficheros (int4 en CPU y GPU de Mac, GPU y NPU de Galaxy S26) y dos preguntas al final de prompts de 444 y 450 tokens acertadas por ambos ficheros en Galaxy S26. No se publican resultados de MMLU, HumanEval u otros benchmarks en la información disponible.

Rendimiento en dispositivo (según la model card): prefijación de 1.024 tokens a 868 tokens/s y decodificación sostenida de 15,2 tokens/s en GPU de Galaxy S26 (int4); ~12 tokens/s en NPU Snapdragon SM8850 con los cuatro flags experimentales de LiteRT-LM 0.20.1, y 3-6 tokens/s sin ellos.

## Requisitos de hardware
- GPU/CPU: ficheros `.litertlm` de 4,40 GB (int4) y 5,04 GB (NPU SM8850); en Mac M4 Max el pico de memoria observado con el fichero int4 es de 4,3 GB.
- GPU recomendadas: no hay una lista oficial; el caso de referencia es la GPU de Galaxy S26 y la evaluación se realizó en un Mac M4 Max. No se documentan pruebas en A100, H100 ni RTX 4090.
- Consumer GPU: el modelo está orientado a SoC móviles; no hay datos publicados sobre RTX 40xx/30xx ni sobre GPUs de escritorio con LiteRT-LM.
- Opciones de despliegue: LiteRT-LM (v0.18.0 para el fichero int4; 0.20.1 o builds de `main` para la NPU, con QNN de QAIRT 2.47.0), backend `--backend gpu` y `--cache no`; `--use_hw_cache_update_for_npu=true` para NPU. No se documentan recetas con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 868 tokens/s en prefijación de 1.024 tokens y 15,2 tokens/s de decodificación sostenida en GPU de Galaxy S26; ~12 tokens/s en NPU con flags experimentales; 2,4 s para una extracción de fechas incluyendo la creación del motor en Mac M4 Max.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LiteRT-community NVIDIA-Nemotron-3.5-Bolt-E4B (esta ficha) | 4B | 2.048 tokens de cache en el fichero | OpenMDW 1.1 | Hugging Face, formato `.litertlm` |
| nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 (modelo base) | 4B | no disponible en la ficha | OpenMDW 1.1 / uso comercial permitido según NVIDIA | Hugging Face |
| Gemma-4-E4B-it (origen de la arquitectura) | ~4B | no disponible en la ficha | no disponible en la ficha | Hugging Face |

No se dispone en la información proporcionada de datos comparativos de benchmarks ni de otros modelos LiteRT-LM de tamaño similar, por lo que las comparaciones numéricas con alternativas no están disponibles.

## Limitaciones y advertencias
- Idioma: sólo inglés; no se declara soporte multilingüe.
- Modalidad: la conversión elimina los codificadores de imagen y audio del checkpoint de NVIDIA, de modo que no admite entradas multimodales aunque el modelo base sí los incluya.
- Contexto: la cache KV está fijada a 2.048 tokens; prompts más largos no caben en el fichero tal cual.
- Razonamiento: activado por defecto en "off"; el prompt, el pensamiento y la respuesta comparten los 2.048 tokens de cache, por lo que las tareas de razonamiento consumen el margen disponible.
- Uso de herramientas: la model card remite a "Known runtime issues" para el paso de resultados de herramienta; conviene revisarlo antes de usar tool calling en producción.
- Licencia: OpenMDW 1.1 con campo `license: other` en Hugging Face; verificar las obligaciones y permisos antes de redistribuir o integrar en productos comerciales.
- NPU: la variante SM8850 está compilada para Snapdragon SM8850 y no es portable a otras NPU; el rendimiento de 12 tokens/s depende de flags experimentales (`ExperimentalFlags` en Kotlin) y de una build de LiteRT-LM posterior a v0.18.1.
- Riesgo de alucinación: no se documentan tasas específicas; dado que es un modelo de 4B con contexto corto, conviene validar salidas factuales y numéricas.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Rendimiento en móvil: en la GPU de Galaxy S26 la latencia se degradó hasta ~1 minuto por pregunta por calentamiento térmico durante las pruebas, por lo que el uso prolongado en dispositivo requiere control térmico.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/litert-community/NVIDIA-Nemotron-3.5-Bolt-E4B
- Modelo base de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Documentación de LiteRT-LM (v0.18.0 usada en la model card; no se enlaza una URL específica en la información disponible)
