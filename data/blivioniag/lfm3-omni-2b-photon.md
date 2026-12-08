# BlivionIaG/LFM3-Omni-2B-PHOTON

## Resumen

LFM3-Omni-2B-PHOTON es una adaptación de inferencia del modelo multimodal LiquidAI/LFM3-Omni-2B, publicada por el usuario independiente BlivionIaG. No se trata de un modelo nuevo entrenado desde cero, sino de una variante de runtime que mantiene los pesos originales intactos (model.safetensors idéntico al del modelo base) y sustituye únicamente la gestión de la caché KV y el pipeline de prefill/decode de las seis capas de atención global mediante código personalizado cargado vía `auto_map` de transformers.

El modelo base es un transformer híbrido de 2.166.928.384 parámetros (aproximadamente 2,17 mil millones) con capacidades any-to-any: texto, audio y visión, incluyendo speech-to-speech. La adaptación PHOTON introduce una caché KV jerárquica de cinco niveles que comprime el estado de contexto largo en las capas de atención global, sin tocar los codificadores ni decodificadores multimodales ni los pesos a nivel de token.

Su relevancia actual radica en que aborda uno de los cuellos de botella prácticos de los modelos omni en dispositivos edge: el coste de memoria y la latencia de decodificación a contextos largos. Según las mediciones del autor, a 128K de contexto consigue una compresión de la caché KV global de 1,67 veces y una decodificación 2,24 veces más rápida respecto al baseline sin modificar, manteniendo una coincidencia top-1 del 95,3 por ciento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (13 capas de convolución corta con gating, 5 capas de atención de ventana deslizante, 6 capas de atención global completa) con adaptación de caché KV jerárquica PHOTON |
| Parametros totales | 2.166.928.384 (aproximadamente 2,17 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (max_position_embeddings) |
| Tipos de cuantizacion | Pesos del modelo base sin cuantizar; la caché KV usa FP16 exacto, UINT8 para cajas AABB y archivo INT4 en GPU para los niveles comprimidos |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl, da, el, fi, he, nl, sv, tr (23 idiomas) |
| Licencia | lfm1.0 (other) |
| Formato de pesos | safetensors (con código Python personalizado vía auto_map para transformers) |

## Arquitectura y entrenamiento

El backbone de texto del modelo base tiene 24 capas, hidden_size de 2048, 16 cabezas de consulta y 4 cabezas KV con head_dim de 128. Se compone de 13 capas de convolución corta con gating, 5 capas de atención de ventana deslizante (sliding_window de 256 en las capas 4, 8, 12, 16 y 20) y 6 capas de atención global completa (en las capas 2, 6, 10, 14, 18 y 22). Sobre este backbone se integran codificadores y decodificadores multimodales para audio y visión, lo que habilita el pipeline any-to-any.

La contribución de esta variante no es de entrenamiento: no hay fine-tuning, ni adaptadores LoRA, ni cuantización de pesos. La adaptación PHOTON actúa exclusivamente en tiempo de inferencia sobre las seis capas de atención global, reemplazando su caché KV por una estructura jerárquica de cinco niveles: 16 tokens de attention sink en FP16 exacto; una ventana local exacta de 2048 tokens en FP16 con flush en pasos de 32; promoción de outliers singleton con gamma de 2,5 y fracción máxima del 2 por ciento; segmentación semántica dinámica en chunks L1 mediante similitud coseno sobre las 64 dimensiones superiores de las claves, con cajas AABB en UINT8 y corrección de Jensen de segundo orden; y un archivo INT4 en GPU. Además, se fuerzan fronteras de chunk en las transiciones de modalidad y se aplica decodificación especulativa implícita vía el esquema de prefill por chunks de 8192 con dequantización exacta.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Comprensión y generación de audio, incluyendo speech-to-speech (generation_mode="audio" con audio_temperature=0.4 y audio_repetition_penalty=1.2).
- Procesamiento de visión e inputs multimodales intercalados (texto, audio, imagen).
- Generación any-to-any: entrada y salida en distintas modalidades.
- Soporte multilingüe en 23 idiomas, incluyendo español, inglés, árabe, chino, francés, alemán, hindi, japonés, coreano, portugués, ruso y vietnamita, entre otros.
- Manejo de contexto largo hasta 128.000 tokens con la caché KV comprimida.
- Capacidad de conversación en tiempo real orientada a edge por su tamaño compacto y su decodificación acelerada.

## Casos de uso

- Asistentes de voz en dispositivos edge: el modelo puede gestionar diálogos speech-to-speech completos en local, con latencia de decodificación de 11,6 tokens por segundo a 128K de contexto en una única GPU de gama profesional, lo que lo hace viable para altavoces inteligentes o wearables sin depender de la nube.
- Atención al cliente multimodal: permite recibir mensajes de texto, notas de voz e imágenes en una misma conversación y mantener contexto de hasta 128K tokens, útil para historiales de soporte largos con múltiples adjuntos.
- Transcripción y resumen de reuniones largas: con la ventana de 128K y la compresión KV, puede procesar grabaciones extensas de audio junto con sus transcripciones y generar resúmenes estructurados sin desbordar la memoria de una GPU de 24 GB.
- Descripción de imágenes y accesibilidad: generación de descripciones de imágenes y lectura de contenido visual en voz alta, aprovechando las capacidades de visión y de síntesis de audio del modelo en un único pase.
- Traducción multimodal: conversión de audio en un idioma a texto o audio en otro entre los 23 idiomas soportados, adecuado para herramientas de traducción en tiempo real en entornos con recursos limitados.
- Prototipado de agentes conversacionales en investigación: al conservar los pesos exactos del modelo base y solo modificar el runtime de la caché, sirve como banco de pruebas para estudiar el impacto de la compresión KV jerárquica en tareas de razonamiento multi-paso y recuperación en contexto largo.

## Benchmarks y rendimiento

Los datos disponibles provienen de las mediciones del autor sobre el modelo base sin modificar, en FP16 y una sola GPU (AMD Radeon PRO V620, gfx1030), a 128K de contexto:

| Metrica | Baseline (LFM3-Omni-2B) | PHOTON | Mejora |
|---|---|---|---|
| Memoria de cache KV global | 1.500,0 MiB | 900,5 MiB | 1,67x de compresion |
| Decodificacion de un token | 5,2 tok/s | 11,6 tok/s | 2,24x mas rapida |
| Passkey NIAH (32K / 64K / 127,5K) | no disponible | 9/9 (100%) | no aplica |
| Divergencia KL respecto al baseline | 0 (referencia) | 0,0086 | 95,3% top-1 match |
| VRAM pico a 128K (batch=1) | no disponible | 10.775 MiB | 0 MiB de offload a CPU |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 10.775 MiB de VRAM pico asignada a GPU con 128.000 tokens de contexto, batch_size=1 y FP16, según la medición del autor.
- GPU verificada: AMD Radeon PRO V620 (gfx1030) con ROCm 7.14.0. No se documentan pruebas en GPUs NVIDIA en la información disponible.
- Cabe en GPUs de consumo con 12 GB o más de VRAM (por ejemplo, RTX 3060 de 12 GB, RTX 4070 Ti, RTX 4080) para contextos largos; para contextos cortos (menos de 2.048 tokens) el consumo es menor al no activarse la compresión.
- Motor de despliegue: únicamente transformers con trust_remote_code=True (clase PhotonLfm3OmniForConditionalGeneration). vLLM, SGLang y llama.cpp no están soportados de serie.
- Software verificado: Python 3.12.16, PyTorch 2.12.0+rocm7.14.0, transformers 5.17.0.
- Throughput estimado: 11,6 tokens por segundo en decodificación de un solo token a 128K de contexto; prefill por chunks de 8192 tokens con dequantización exacta.
- Restricción de batch: solo batch_size=1 sin padding; no se documenta soporte para batching.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Motores soportados |
|---|---|---|---|---|---|
| LFM3-Omni-2B-PHOTON | 2,17 B | 128K | Texto, audio, vision (any-to-any) | lfm1.0 | transformers (custom code) |
| LiquidAI/LFM3-Omni-2B (base) | 2,17 B | 128K | Texto, audio, vision (any-to-any) | lfm1.0 | transformers, ecosistema estándar |
| Modelos omni de 2-3 B de otros proveedores | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información proporcionada. La comparación directa más relevante es con el modelo base, del que PHOTON difiere solo en el runtime de la caché KV: misma huella de pesos (4,5 GB de repositorio), mismo contexto y misma licencia, con mejoras medidas de memoria y latencia.

## Limitaciones y advertencias

- No es un lanzamiento oficial de Liquid AI; es una adaptación independiente del usuario BlivionIaG, por lo que no cuenta con el respaldo del autor original del modelo base.
- Solo funciona con transformers y trust_remote_code=True; no es compatible con vLLM, SGLang ni llama.cpp sin un backend de atención personalizado.
- Solo soporta batch_size=1 sin padding; no hay batching documentado para producción de alto rendimiento.
- Los prompts de 2.048 tokens o menos no activan la compresión, por lo que las ventajas de memoria y latencia solo aparecen en contextos largos.
- La compresión KV introduce una divergencia respecto al baseline (KL de 0,0086, 95,3 por ciento de coincidencia top-1); en tareas sensibles a la fidelidad exacta del contexto largo puede haber degradación no medida.
- Las mediciones se realizaron en una única GPU AMD con ROCm; el comportamiento en NVIDIA CUDA no está verificado en la información disponible.
- Licencia lfm1.0: conviene revisar los términos del archivo LICENSE del modelo base antes de uso comercial, ya que la licencia se hereda del modelo original.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones de sesgo ni de tasas de alucinación en la información proporcionada; al conservar los pesos del modelo base, hereda sus sesgos y limitaciones.
- El modelo tiene 2,17 B de parámetros, por lo que su capacidad de razonamiento complejo es inferior a la de modelos de mayor tamaño; no se han publicado benchmarks que cuantifiquen esta diferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BlivionIaG/LFM3-Omni-2B-PHOTON
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Paper de referencia 1: https://arxiv.org/abs/2512.20687
- Paper de referencia 2: https://arxiv.org/abs/2612.00514
