# BlivionIaG/LFM3-Omni-2B-PHOTON

## Resumen

LFM3-Omni-2B-PHOTON es una adaptación de inferencia del modelo multimodal LiquidAI/LFM3-Omni-2B, publicada por el usuario independiente BlivionIaG. No se trata de un reentrenamiento ni de un ajuste fino: los pesos originales permanecen intactos y lo que se modifica es exclusivamente el runtime de atención, sustituyendo la caché KV de las seis capas de atención global por una caché jerárquica de cinco niveles denominada PHOTON. El objetivo es reducir el coste de memoria y acelerar la decodificación en contextos largos sin alterar el comportamiento del modelo base.

El modelo hereda del original una arquitectura híbrida de 24 capas con 2.166.928.384 parámetros, compuesta por 13 capas de convolución corta con compuertas, 5 capas de atención de ventana deslizante y 6 capas de atención global completa, con una longitud máxima de contexto de 128.000 tokens. Acepta entradas de texto, imagen, vídeo y audio, y produce salidas de texto y voz, lo que lo sitúa en la categoría any-to-any dentro del ecosistema de modelos ómnimodales de Liquid AI.

Su relevancia actual radica en que demuestra una vía de optimización de contexto largo sin coste de entrenamiento: en la evaluación del autor, a 128K tokens en FP16 y una sola GPU, logra una compresión de la caché KV global de 1,67× (900,5 MiB frente a 1.500,0 MiB), una decodificación de token único 2,24× más rápida (11,6 tok/s frente a 5,2 tok/s) y una coincidencia top-1 del 95,3% respecto al modelo sin modificar. Es, por tanto, una pieza interesante para quienes despliegan modelos ómnimodales en el edge o en GPUs con VRAM limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 13 capas de convolución corta con compuertas, 5 capas de atención de ventana deslizante (ventana 256, capas 4, 8, 12, 16, 20) y 6 capas de atención global completa (capas 2, 6, 10, 14, 18, 22); backbone de texto de 24 capas, hidden_size 2048, 16 cabezas de consulta, 4 cabezas KV, head_dim 128 |
| Parametros totales | 2.166.928.384 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (max_position_embeddings) |
| Tipos de cuantizacion | No se aplica cuantización de pesos; el runtime usa FP16 para pesos y caché, con archivo KV en INT4 en GPU y cuantización UINT8 de archivos semánticos |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl, da, el, fi, he, nl, sv, tr (23 idiomas) |
| Licencia | lfm1.0 (other) |
| Formato de pesos | safetensors con código personalizado `auto_map` (transformers); no compatible con GGUF |

## Arquitectura y entrenamiento

El modelo base LFM3-Omni-2B emplea un backbone de texto híbrido que combina capas de convolución corta con compuertas y capas de atención, alternando ventanas deslizantes de 256 tokens con atención global completa cada cuatro capas. Sobre este backbone se montan codificadores y decodificadores ómnimodales para imagen, vídeo, audio y voz. La adaptación PHOTON no modifica estos componentes ni los pesos: actúa únicamente sobre el estado KV de las seis capas de atención global.

La innovación técnica consiste en una caché KV jerárquica de cinco niveles. El primero retiene 16 tokens de atención (sinks) en FP16 exacto. El segundo mantiene una ventana local exacta de 2.048 tokens en FP16, volcada a los archivos en pasos de 32 tokens. El tercero promueve tokens atípicos de norma alta (gamma 2,5, fracción máxima 0,02) a FP16 exacto; en las evaluaciones del autor entre el 0,35% y el 0,57% de los tokens archivados activaron esta promoción. El cuarto segmenta dinámicamente los tokens restantes mediante similitud coseno sobre las 64 dimensiones superiores de la clave, con cajas envolventes UINT8 y corrección de segundo orden de Jensen. El quinto es un archivo INT4 en GPU. El prefill se realiza por trozos de 8.192 tokens y solo se activa la compresión cuando la entrada supera los 2.048 tokens. No hay datos publicados sobre el volumen o la composición del dataset de entrenamiento del modelo base en la información disponible.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Comprensión de imagen y vídeo como entradas multimodales.
- Comprensión de audio y generación de voz (speech-to-speech) con parámetros recomendados de temperatura 0,4 y penalización de repetición 1,2.
- Generación intercalada de texto y voz mediante `generation_mode="audio"`.
- Procesamiento de contextos largos de hasta 128.000 tokens con compresión KV jerárquica.
- Soporte multilingüe en 23 idiomas, incluidos español, inglés, árabe, chino, francés, alemán, italiano, japonés, coreano, portugués, vietnamita, tailandés, indonesio, hindi, ruso, polaco, danés, griego, finés, hebreo, neerlandés, sueco y turco.
- No genera imágenes ni vídeo; la etiqueta `any-to-any` se hereda del modelo base.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Asistentes de voz en el edge: el modelo acepta audio y produce voz directamente, con un backbone de solo 2B parámetros que cabe en GPUs de consumo y permite conversaciones habladas de baja latencia sin depender de la nube.
- Análisis de reuniones y transcripciones largas: con 128K tokens de contexto y la compresión KV de PHOTON, se pueden procesar horas de audio transcrito o vídeo con audio en una sola pasada manteniendo un consumo de VRAM contenido (10.775 MiB en el peor caso medido).
- Descripción y resumen de vídeo: al aceptar vídeo como entrada, resulta adecuado para generar resúmenes textuales de clips, indexar contenido audiovisual o extraer puntos clave de grabaciones.
- Atención al cliente multimodal: gestiona conversaciones multi-turno con entradas de texto e imagen (por ejemplo, capturas de pantalla o fotos de productos) y responde en texto o voz según el canal.
- Documentación técnica con contexto largo: la ventana de 128K y la compresión jerárquica permiten mantener manuales, código y conversación previa en contexto sin desbordar la memoria de una GPU de gama media.
- Prototipado de aplicaciones ómnimodales en investigación: al ser una adaptación de solo inferencia sobre pesos intactos, sirve para estudiar el impacto de estrategias de compresión KV en la calidad de salida con un baseline reproducible (KL 0,0086 frente al original).
- Despliegue en hardware AMD: el autor verificó el funcionamiento en una Radeon PRO V620 (gfx1030) con ROCm, lo que lo hace útil en entornos con GPUs AMD donde otras pilas de serving no están disponibles.

## Benchmarks y rendimiento

Los datos publicados por el autor comparan la adaptación PHOTON con el modelo base sin modificar a 128K de contexto, en FP16 y una sola GPU:

| Metrica | Base (stock) | PHOTON | Mejora |
|---|---|---|---|
| Memoria de cache KV global | 1.500,0 MiB | 900,5 MiB | 1,67× compresion |
| Decodificacion de token unico | 5,2 tok/s | 11,6 tok/s | 2,24× mas rapida |
| Passkey NIAH (32K / 64K / 127,5K) | no disponible | 9/9 (100%) | no disponible |
| Divergencia KL frente a base | referencia | 0,0086 | 95,3% top-1 match |
| VRAM pico a 128K tokens | no disponible | 10.775 MiB | batch_size=1, 0 MiB offload CPU |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 10.775 MiB de VRAM pico asignada en GPU para 128.000 tokens de contexto con batch_size=1 y sin offload de KV a CPU, en FP16.
- GPU verificada: AMD Radeon PRO V620 (gfx1030) con ROCm 7.14.0, PyTorch 2.12.0 y transformers 5.17.0.
- GPU recomendadas: por el perfil de memoria, cabe en GPUs de consumo con 16 GB o más (RTX 4080, RTX 4090, RX 7900 XTX) y en GPUs profesionales como A100 o H100, aunque no se han publicado pruebas en estas.
- Despliegue: soportado de forma nativa en Hugging Face transformers con `trust_remote_code=True`; no es compatible de serie con vLLM, SGLang ni llama.cpp, que requerirían un backend de atención/KV personalizado.
- Latencia y throughput: 11,6 tok/s en decodificación de token único a 128K de contexto en la GPU verificada; no se han publicado cifras de throughput agregado ni de latencia de prefill.
- Prefill por trozos de 8.192 tokens para batch_size=1 sin padding.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Serving |
|---|---|---|---|---|---|
| LFM3-Omni-2B-PHOTON | 2,17B | 128K | texto, imagen, vídeo, audio → texto, voz | lfm1.0 | transformers con código remoto |
| LiquidAI/LFM3-Omni-2B (base) | 2,17B | 128K | texto, imagen, vídeo, audio → texto, voz | lfm1.0 | transformers |
| Alternativas de 2B ómnimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con otras familias ómnimodales de tamaño similar no está disponible en la información proporcionada. La diferencia medible frente al modelo base es la reducción de memoria KV (1,67×) y el aumento de velocidad de decodificación (2,24×) a 128K, con una divergencia KL de 0,0086.

## Limitaciones y advertencias

- No es una versión oficial de Liquid AI; es una adaptación independiente del autor BlivionIaG.
- No genera imágenes ni vídeo, pese a la etiqueta `any-to-any` heredada del modelo base.
- Solo soporta batch_size=1 sin padding; no se ha verificado el comportamiento con lotes mayores.
- La compresión KV solo se activa por encima de 2.048 tokens; en prompts cortos el comportamiento es idéntico al FP16 exacto.
- No es compatible de serie con vLLM, SGLang ni llama.cpp; desplegarlo en producción requiere transformers o un backend personalizado.
- La licencia lfm1.0 puede imponer restricciones al uso comercial; conviene revisar el archivo LICENSE antes de desplegar.
- Riesgo de alucinación y sesgos: no se han publicado evaluaciones específicas en la información disponible; al conservar los pesos originales, hereda los sesgos del modelo base.
- La calidad en contextos largos se ha medido con passkey NIAH y divergencia KL, no con tareas complejas de razonamiento o recuperación semántica.
- El rendimiento medido corresponde a una única GPU AMD con ROCm; el comportamiento en CUDA puede diferir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BlivionIaG/LFM3-Omni-2B-PHOTON
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Repositorio del conversor y suite de evaluación: https://github.com/BlivionIaG/lfm3-photon
- Paper de referencia 1: arxiv:2512.20687
- Paper de referencia 2: arxiv:2612.00514
