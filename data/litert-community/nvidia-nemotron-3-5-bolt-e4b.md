# litert-community/NVIDIA-Nemotron-3.5-Bolt-E4B

## Resumen

NVIDIA-Nemotron-3.5-Bolt-E4B es una conversión al formato LiteRT-LM del modelo NVIDIA Nemotron-3.5-Bolt-E4B-BF16, publicada por la comunidad litert-community. El modelo original es un SLM (small language model) derivado por NVIDIA a partir de Gemma-4-E4B-it mediante post-entrenamiento adicional, orientado a asistentes de voz y dispositivo, personas interactivas e interfaces embebidas. Esta conversión empaqueta los pesos en archivos `.litertlm` optimizados para ejecución on-device en Android, con variantes para CPU/GPU y para la NPU Snapdragon SM8850.

La arquitectura subyacente corresponde a Gemma 4 E4B: 42 capas de decodificador (35 con ventana deslizante de 512 tokens y 7 con atención completa), tamaño oculto de 2560, 8 cabezas de consulta y 2 de clave-valor, vocabulario de 262 144 tokens más una segunda tabla de embeddings que otorga a cada capa sus propios 256 valores por token, y las últimas 18 capas leyendo claves y valores de capas anteriores. El repositorio incluye dos archivos: uno int4 para CPU/GPU (4,40 GB) y otro compilado para NPU Qualcomm (5,04 GB).

La relevancia actual reside en que demuestra inferencia de un SLM con razonamiento y tool calling en hardware móvil de consumo, con velocidades medidas de 868 tokens/s en prefill y 15,2 tokens/s en decodificación en la GPU de un Galaxy S26, y unos 12 tokens/s en su NPU. El checkpoint original también incorpora codificadores de imagen y audio de Gemma 4, aunque estos archivos los omiten.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4 E4B), atención híbrida: 35 capas con ventana deslizante de 512 tokens y 7 con atención completa; las últimas 18 capas leen K/V de capas anteriores |
| Parametros totales | no disponible (el nombre E4B sugiere ~4 mil millones efectivos; el dato exacto no se indica) |
| Parametros activos | no disponible (no se especifica si es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el KV cache de los archivos es de 2.048 tokens) |
| Tipos de cuantizacion | int4 (bloques de 32 en capas fully connected, per-channel en embeddings); NPU: int8 per-channel en fully connected salvo gate/up del MLP y lm_head, que son int4; activaciones int16 estáticas en NPU |
| Idiomas soportados | inglés (en) |
| Licencia | openmdw-1.1 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | `.litertlm` (LiteRT-LM) |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 E4B, según describe la model card: 42 capas de decodificador, tamaño oculto 2560, 8 cabezas de consulta y 2 de clave-valor, vocabulario de 262 144 tokens y una segunda tabla de embeddings que da a cada capa 256 valores propios por token. La atención es híbrida: 35 capas usan ventana deslizante de 512 tokens y 7 usan atención completa, y las últimas 18 capas leen las claves y valores de capas anteriores. NVIDIA realizó un post-entrenamiento adicional sobre Gemma-4-E4B-it orientado a mejorar el uso de herramientas multi-turno, el seguimiento de instrucciones y el anclaje de la entrada (input grounding). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

La conversión a LiteRT-LM se realizó con `export_hf` (0.10.0) de litert-torch para LiteRT-LM v0.18.0. El archivo int4 usa pesos int4 en bloques de 32 en las capas fully connected (escalas de bloque con suelo en 2^-14), tablas de embeddings int4 per-channel en secciones propias, un KV cache de 2.048 tokens, firmas de prefill de 128, 512 y 1.024 tokens y composites de GPU para las escrituras del KV cache y los productos de matriz de atención. El archivo para NPU se compila ahead-of-time para Snapdragon SM8850 con pesos int8 per-channel en las capas fully connected (excepto gate/up del MLP y lm_head, en int4), activaciones int16 estáticas, embeddings int4 per-channel y KV cache de 2.048 tokens. El modo de razonamiento está desactivado por defecto; al activarlo, la plantilla de NVIDIA inicia el turno de sistema con la etiqueta think y el modelo puede abrir un canal de pensamiento que el runtime devuelve por separado de la respuesta.

## Capacidades

- Generación de texto en inglés con modo de razonamiento opcional (thinking), activable mediante `--thinking true` y acotable con `--thinking-budget`.
- Razonamiento aritmético y de sentido común de nivel escolar: la model card reporta 92/100 en GSM8K con el archivo int4 en GPU de Mac M4 Max y 92/99 en NPU.
- Uso de herramientas multi-turno (tool calling), mejorado explícitamente por NVIDIA en el post-entrenamiento.
- Seguimiento de instrucciones y anclaje de la entrada (input grounding), orientados a asistentes de voz y dispositivo.
- Extracción de información de texto, como fechas en una frase, demostrado en el ejemplo de uso.
- Capacidades multimodales (imagen y audio) presentes en el checkpoint original de Gemma 4, pero ausentes en estos archivos LiteRT-LM.
- Capacidades multilingües: no disponibles; el modelo declara únicamente inglés.
- Ejecución on-device en Android mediante LiteRT-LM, con backends de CPU, GPU y NPU Qualcomm.

## Casos de uso

- Asistentes de voz locales en dispositivos móviles: el modelo cabe en 4,40 GB y decodifica a 15,2 tokens/s en la GPU de un Galaxy S26, lo que permite respuestas conversacionales en tiempo real sin conexión a la nube.
- Extracción de datos estructurados en el dispositivo: el ejemplo de la model card muestra la extracción de fechas de una frase en 2,4 s con un pico de memoria de 4,3 GB en un Mac M4 Max, adecuado para procesar formularios o mensajes localmente.
- Personas interactivas y agentes embebidos: el post-entrenamiento de NVIDIA mejora el uso de herramientas multi-turno y el seguimiento de instrucciones, lo que encaja con interfaces conversacionales persistentes.
- Razonamiento aritmético asistido en aplicaciones de productividad: con 92/100 en GSM8K en el archivo int4, puede resolver cálculos cotidianos (sumas, productos, comparaciones de decimales) dentro de apps de finanzas personales o educación.
- Automatización de tareas con tool calling en el borde: el modelo puede invocar funciones y recibir resultados, lo que permite orquestar acciones en apps móviles (calendario, contactos, ajustes) sin salir del dispositivo.
- Procesamiento por lotes en hardware de consumo: con un footprint de 4,3 GB en Mac M4 Max, puede ejecutarse en portátiles para clasificación, resumen o extracción de texto en flujos de trabajo locales con requisitos de privacidad.
- Prototipado de asistentes de voz con razonamiento: el modo thinking opcional permite separar el razonamiento interno de la respuesta final, útil para depurar la lógica de un asistente antes de exponerla al usuario.

## Benchmarks y rendimiento

| Configuración | GSM8K, thinking off |
|---|---|
| Referencia BF16 (transformers 5.14.1, CPU) | 93 / 100 |
| Archivo int4, GPU de Mac M4 Max (activaciones fp16) | 92 / 100 |
| Archivo int4, GPU de Galaxy S26, primeras 52 preguntas | 48 / 52 (referencia: 49 / 52) |
| Archivo NPU, NPU de Galaxy S26, primeras 99 preguntas | 92 / 99 (referencia: 92 / 99) |

Las diferencias por pregunta no superan el azar según la prueba exacta de McNemar (p = 1,0 en las tres comparaciones). Las ejecuciones en teléfono se detuvieron por límite de tiempo en el dispositivo. Además, ocho preguntas cortas (una suma, un producto, una capital, un opuesto, los días de la semana, una traducción, una comparación de dos decimales y una rima) fueron respondidas correctamente por la referencia BF16, el archivo int4 en CPU y GPU de Mac y GPU de Galaxy S26, y el archivo NPU en la NPU de Galaxy S26.

## Requisitos de hardware

- VRAM/memoria estimada: el archivo int4 ocupa 4,40 GB y el de NPU 5,04 GB; en Mac M4 Max el pico de memoria medido fue de 4,3 GB.
- GPU recomendadas: GPU integrada de Galaxy S26 (medida), GPU de Mac M4 Max (medida); no se especifican requisitos para A100, H100 o RTX 4090.
- ¿Cabe en GPU de consumo? Sí, en hardware móvil y en Mac Apple Silicon; no se indica compatibilidad con GPU de escritorio NVIDIA.
- Opciones de despliegue: LiteRT-LM v0.18.0 (y 0.20.1 para el archivo NPU con las flags `ExperimentalFlags` en Kotlin), con backends CPU, GPU y NPU Qualcomm (QNN de QAIRT 2.47.0 y `--use_hw_cache_update_for_npu=true`).
- Latencia y throughput: en GPU de Galaxy S26, prefill de 1.024 tokens a 868 tokens/s y decodificación a 15,2 tokens/s (valores sostenidos, con reloj de GPU reducido); en NPU Snapdragon SM8850, unos 12 tokens/s con las cuatro flags de Usage activadas y 3-6 tokens/s sin ellas; en Mac M4 Max, la extracción de fechas tardó 2,4 s incluyendo la creación del motor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Bolt-E4B (LiteRT-LM) | no disponible (~4B efectivos) | no disponible (KV cache 2.048) | 92/100 (int4, Mac GPU) | openmdw-1.1 | Hugging Face, litert-community |
| NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 | no disponible | no disponible | 93/100 (referencia) | openmdw-1.1 | Hugging Face, nvidia |
| Gemma-4-E4B-it | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de Gemma-4-E4B-it ni de otros SLM comparables en la información proporcionada, por lo que la comparación cuantitativa con alternativas queda limitada a la referencia BF16 del mismo modelo.

## Limitaciones y advertencias

- Solo soporta inglés; no se declaran otros idiomas.
- El KV cache de los archivos es de 2.048 tokens, muy inferior al contexto del modelo base; las conversaciones largas pueden truncarse.
- Los codificadores de imagen y audio de Gemma 4 no están incluidos, por lo que el modelo es exclusivamente texto en esta conversión.
- Riesgo de alucinación inherente a los SLM; la model card no documenta sesgos específicos.
- El modo thinking está desactivado por defecto y su activación consume parte del presupuesto de 2.048 tokens compartido entre prompt, pensamiento y respuesta.
- Para tool calling, la model card remite a la sección de problemas conocidos del runtime sobre cómo pasar los resultados de las herramientas.
- El archivo NPU requiere una compilación de LiteRT-LM de la rama main (commit `3dbb23e1`, 2026-10-02), no incluida en releases hasta v0.18.1, además de las librerías QNN de QAIRT 2.47.0.
- La licencia openmdw-1.1 debe revisarse para uso comercial; NVIDIA declara el modelo base como apto para uso comercial y no comercial, pero la conversión hereda la licencia del repositorio.
- El rendimiento medido en teléfono se vio afectado por la reducción de reloj de la GPU y por límites de tiempo en el dispositivo; las cifras son sostenidas, no pico.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/NVIDIA-Nemotron-3.5-Bolt-E4B
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
