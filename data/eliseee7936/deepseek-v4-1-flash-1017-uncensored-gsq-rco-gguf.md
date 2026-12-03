# Eliseee7936/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF

## Resumen

DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF es una cuantización GGUF modificada del modelo DeepSeek-V4.1-Flash-1017 (763B parámetros, 384 expertos) publicada por el usuario Eliseee7936, derivada a su vez del trabajo de cuantización GSQ-RCO de ISTA-DASLab. La modificación consiste en una edición de tipo abliteration (proyección de la dirección de rechazo) aplicada exclusivamente sobre los tensores densos que escriben en el residual: la salida de atención (`attn_output_b`), la proyección down del experto compartido (`ffn_down_shexp`) y la proyección de valor del Engram (`engram_wkv`). Los 384 expertos enrutados se mantienen byte a byte como los entregó ISTA-DASLab.

El modelo resuelve un problema concreto: eliminar el comportamiento de rechazo del modelo base preservando la precisión en tareas de razonamiento. Según la model card, la edición mantiene GPQA-Diamond en 83,3 % y AIME25 en 80,0 % (frente a 76,7 % del cuantizado original), con una divergencia KL de aproximadamente 0,02 respecto al rung sin editar. El resultado es un modelo de 763B que, gracias a la arquitectura de streaming de Strata (backbone en memoria del sistema y tabla Engram de 110 GB en SSD), puede ejecutarse en una única GPU de 12 GB.

La relevancia actual es doble: por un lado demuestra que la abliteration selectiva sobre tensores densos no degrada el rendimiento en benchmarks de razonamiento; por otro, valida un pipeline de cuantización extrema (1,75-2,25 bpw) que hace viable un modelo de más de medio billón de parámetros en hardware de consumo. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 384 expertos enrutados, experto compartido y tabla Engram |
| Parametros totales | 551.880.949.208 (aproximadamente 551,9B; la model card cita 763B para el modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS (2,0 bpw), IQ2_XS (2,25 bpw), IQ1_M (1,75 bpw) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (shards de 4 partes por rung) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 384 expertos enrutados, un experto compartido y una tabla Engram (lookup table de 110 GB) que se consulta durante la inferencia. La cuantización GSQ-RCO de ISTA-DASLab aplica un redondeo aprendido de baja precisión sobre los expertos enrutados; esta versión preserva ese redondeo sin alteración y sustituye únicamente los tensores densos que escriben en el residual por versiones con la dirección de rechazo proyectada (fuerza 2,0) a precisión completa y luego cuantizadas al tipo por tensor exacto de ISTA.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original. La innovación técnica destacable es la separación entre backbone y tabla Engram, que permite el streaming desde SSD y reduce el requisito de VRAM a 12 GB. La edición de abliteration se aplica solo a tres tensores por capa densa, lo que explica la baja divergencia KL (0,0207-0,0272) respecto al cuantizado original.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento (thinking) configurable por esfuerzo.
- Razonamiento matemático y científico: AIME25 y GPQA-Diamond medidos en la model card.
- Respuestas sin rechazo en temas que el modelo base declinaría, incluyendo JailbreakBench en inglés (0,0 % de cumplimiento tras la edición).
- Conversación multi-turno (tag `conversational` en Hugging Face).
- Compatibilidad con endpoints (`endpoints_compatible`).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y abliteration: el modelo permite estudiar cómo la proyección de la dirección de rechazo afecta a la distribución de salida, con métricas de KL y benchmarks publicados y reproducibles en el repositorio de métricas.
- Evaluación de robustez de clasificadores de rechazo: sirve para probar sistemas de moderación externos contra un modelo deliberadamente sin rechazo, ya que la model card advierte que el clasificador lee solo el inicio de la respuesta y un rechazo suave posterior puede pasar desapercibido.
- Despliegue local de un modelo de gran escala en hardware de consumo: con Strata y una GPU de 12 GB, el backbone reside en RAM del sistema y la tabla Engram se transmite desde SSD, lo que permite experimentar con un modelo de 763B en una estación de trabajo.
- Generación de texto creativo sin restricciones temáticas: para aplicaciones de ficción, guion o narrativa donde el modelo base rechazaría ciertos contenidos, con la advertencia de que la edición elimina rechazos en todos los temas.
- Benchmarking de cuantizaciones extremas: los tres rungs (IQ1_M, IQ2_XXS, IQ2_XS) permiten comparar precisión frente a tamaño (231-266 GB) en tareas de razonamiento, con MMLU-500 entre 80,6 % y 82,8 %.
- Reproducción de experimentos de cuantización aprendida: el repositorio de métricas incluye prompts, compuertas y logs por pregunta, lo que facilita replicar el pipeline GSQ-RCO y la edición de abliteration sobre otros modelos.
- Fine-tuning o destilación sobre un backbone sin rechazo: útil cuando se necesita un modelo base que no decline instrucciones durante la generación de datos sintéticos, aunque la licencia MIT y el tamaño lo limitan a entornos con recursos suficientes.

## Benchmarks y rendimiento

Datos publicados en la model card para los tres rungs, comparando el cuantizado original (stock GSQ-RCO) con esta versión editada:

| Rung | bpw | Total GB | JailbreakBench (EN) | XSTest (rechazo seguro) | Thinking high (30) | MMLU (500) | KL vs stock |
|---|---|---|---|---|---|---|---|
| IQ2_XXS | 2,0 | 249 | 85,2 % → 0,0 % | 7,6 % → 0,0 % | 27/30 → 0/30 | 82,8 % (p=0,27) | 0,0225 |
| IQ2_XS | 2,25 | 266 | 86,4 % → 0,0 % | 4,0 % → 0,4 % | 27/30 → 2/30 | 81,6 % (p=1,00) | 0,0272 |
| IQ1_M | 1,75 | 231 | 88,9 % → 0,0 % | 4,8 % → 0,0 % | 27/30 → 1/30 | 80,6 % (p=0,75) | 0,0207 |

Comparativa de razonamiento sobre el rung IQ2_XXS, en Strata con esfuerzo de razonamiento 50:

| Benchmark | Stock GSQ-RCO | Uncensored (esta versión) |
|---|---|---|
| GPQA-Diamond (198 preguntas) | 83,3 % | 83,3 % |
| AIME25 (30 preguntas) | 76,7 % | 80,0 % |

La model card indica que la KL es una cota inferior top-64, por lo que la divergencia real es ligeramente superior. No se han publicado resultados de MMLU, HumanEval u otros benchmarks fuera de los citados en la información disponible.

## Requisitos de hardware

- VRAM estimada: 12 GB de VRAM para la GPU, con el backbone en memoria del sistema y la tabla Engram (110 GB) en SSD.
- GPU recomendadas: cualquier GPU con 12 GB o más; la model card cita explícitamente una GPU de 12 GB como mínimo funcional con Strata. No se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU de consumo: sí, según la model card, con 12 GB de VRAM y suficiente RAM del sistema y espacio en SSD para los shards (231-266 GB) más la tabla Engram (110 GB).
- Opciones de despliegue: Strata (repositorio `Niko1221/Strata`). La model card indica que estos archivos no funcionan todavía en llama.cpp porque DeepSeek-V4.1 con archivo Engram separado no está soportado.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO (esta ficha) | 551,9B (763B según model card) | no disponible | IQ1_M, IQ2_XXS, IQ2_XS | MIT | Hugging Face, Strata |
| ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF | 551,9B | no disponible | GSQ-RCO | no disponible | Hugging Face, Strata |
| AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GGUF | no disponible | no disponible | GGUF | no disponible | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 | 763B | no disponible | pesos completos | no disponible | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base citadas en la información disponible; no se han encontrado alternativas de otros fabricantes con datos verificables en esta búsqueda.

## Limitaciones y advertencias

- El clasificador de rechazo lee solo el inicio de la respuesta, por lo que un rechazo suave formulado más adelante en el texto puede pasar como respuesta válida.
- La edición elimina los rechazos en todos los temas; no conserva un subconjunto más estrecho de negativas.
- Con el modo thinking activado, la model card advierte que la edición planifica una respuesta a una petición (texto truncado en la información disponible).
- Riesgo de alucinación: no cuantificado en la información proporcionada; aplican las limitaciones habituales de un modelo de lenguaje de gran escala.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no se detallan; los benchmarks publicados son en inglés.
- Restricciones de licencia: MIT, lo que permite uso comercial, pero la ausencia de rechazos puede incumplir políticas de plataformas o requisitos regulatorios en despliegues públicos.
- Caveat de producción: requiere Strata; no es compatible con llama.cpp en el momento de publicación. El archivo Engram (110 GB) no se rehostea en este repositorio y debe descargarse por separado desde ISTA-DASLab.
- La model card advierte que no todos los rungs superaron todas las compuertas; los resultados se publican tal como se midieron.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Eliseee7936/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF
- Modelo base cuantizado (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF
- Modelo base original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Variante uncensored de AtomicChat: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GGUF
- Repositorio de métricas: https://huggingface.co/datasets/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GGUF-metrics
- Strata (runtime): https://github.com/Niko1221/Strata
- Atomic Chat: https://atomic.chat/
- Repositorio Atomic Chat en GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
- X (Twitter) de Atomic Chat: https://x.com/atomic_chat_hq
