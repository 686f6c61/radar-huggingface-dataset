# abliter8-ai/Roo-Voice_MOSS_TTS_LT_int8

## Resumen

Roo-Voice_MOSS_TTS_LT_int8 es un checkpoint de síntesis de voz (text-to-speech) de un solo hablante, publicado por abliter8-ai, que consiste en un ajuste fino supervisado de MOSS-TTS-Local-Transformer, el modelo TTS de OpenMOSS de 3.061 millones de parámetros. El repositorio guarda el modelo cuantizado en INT8 mediante bitsandbytes, en formato PyTorch safetensors, con un tamaño total de 4,5 GB (4,21 GiB en tres ficheros de gran tamaño).

La particularidad del modelo es que la voz —un barítono con acento estuarino denominado Roo— está codificada en los pesos por el ajuste fino, y la inferencia es reference-conditioned: requiere un audio de referencia (`reference.wav`, incluido en el repositorio) para completar la locución. No es un cloner de voz genérico ni un modelo text-only.

Es relevante ahora porque ofrece una alternativa de VRAM reducida frente a la versión BF16 del mismo autor, pensada para GPUs NVIDIA de gama media, y porque el ecosistema MOSS-TTS aporta una arquitectura local Transformer con códec de audio propio (MOSS-Audio-Tokenizer) bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MossTTSLocal (transformer local para TTS, requiere `trust_remote_code`); código de audio MOSS-Audio-Tokenizer |
| Parametros totales | 3.061.280.256 (≈3.06 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 bitsandbytes (`load_in_8bit`); capas Lineares del backbone en INT8 y cabezas LM, embeddings y normas en fp16 |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch), cuantización de bitsandbytes embebida en la config |

Otros datos técnicos: salida de audio a 24 kHz mono; muestra a 1 hablante; tamaño del repo 4,5 GB (4,21 GiB, 24 ficheros); revisión `220490955cd2`; modelo base `OpenMOSS-Team/MOSS-TTS-Local-Transformer` (commit `12aa734e4f11a7b3fdf4eb0ad2aa2029675ffc2e`).

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `MossTTSLocal`, un transformer local para síntesis de voz que integra un tokenizador de audio específico, `OpenMOSS-Team/MOSS-Audio-Tokenizer` (commit `3cd226ba2947efa357ef453bcad111b6eafba782`). Sobre el modelo base de 3,06 mil millones de parámetros se ha aplicado un ajuste fino supervisado (SFT) de modelo completo, no LoRA ni adaptador, entrenado sobre grabaciones del hablante Roo y especializado en su voz. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

La innovación práctica del repositorio es la política de cuantización: las capas Lineares del backbone se convierten a INT8 con bitsandbytes para reducir el uso de VRAM, mientras que las cabezas LM, los embeddings y las normas se mantienen en fp16 para preservar el timbre. La configuración de cuantización queda embebida en el checkpoint, de modo que `from_pretrained` carga automáticamente el modelo en INT8 y las dimensiones de caché del backbone se replican en la config de nivel superior para que `generate()` funcione sin ajustes manuales. La inferencia es reference-conditioned: el `reference.wav` incluido condiciona la locución y es obligatorio; sustituirlo no produce la voz de Roo, ya que el timbre y el acento residen en los pesos ajustados, no en el clip de referencia.

## Capacidades

- Síntesis de voz (text-to-speech) de un único hablante: Roo, voz de barítono con acento estuarino, salida a 24 kHz mono.
- Inferencia reference-conditioned: emplea `reference.wav` para completar la entrega de la locución.
- Ajuste fino de modelo completo sobre grabaciones del hablante (no adaptadores), por lo que la voz no se transfiere a partir de un modelo base sin el checkpoint.
- Formato INT8 con bitsandbytes cargable directamente con `transformers` y `trust_remote_code`.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agentes y razonamiento multi-paso: no disponible (no aplica a la tarea TTS).
- Capacidades multilingües: no; el modelo declara únicamente inglés.
- Capacidades especiales (modo thinking, visión, audio de entrada más allá de la referencia condicionante): no disponible.

## Casos de uso

- Locución de voz para contenido de audio en inglés: el modelo genera voz de barítono a 24 kHz apta para narraciones o cuñas, siempre que se acompañe del `reference.wav` obligatorio para reproducir el timbre.
- Prototipado de asistentes de voz con una voz fija y consistente: al ser un modelo de un solo hablante, garantiza un timbre constante entre peticiones sin gestión de perfiles.
- Despliegue en GPUs NVIDIA modestas: la versión INT8 reduce el peso descargado a 4,21 GiB frente a 5,70 GiB del modelo base, útil en entornos donde la versión BF16 excede la VRAM disponible.
- Acceso programático desde pipelines de PyTorch/Transformers: con `transformers==5.0.0`, `bitsandbytes` y `trust_remote_code`, se integra en `generate()` sin reconfiguración manual de caché.
- Evaluación de cuantización en el dominio TTS: permite comparar con las variantes BF16 y MLX 8-bit del mismo autor para medir la fidelidad de timbre tras INT8.
- Demostraciones y experimentos de I+D sobre TTS local: con licencia Apache 2.0 y código remoto, es viable inspeccionar y experimentar con la arquitectura `MossTTSLocal` y el tokenizador de audio de OpenMOSS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica que no hay mediciones registradas para este repositorio: no consta prueba de carga en el motor objetivo ni velocidad de lectura de prompt o generación a una longitud declarada. Tampoco se ha medido el delta de calidad frente a BF16/FP32.

## Requisitos de hardware

- VRAM estimada: el peso descargado es de 4,21 GiB (tríos de ficheros LFS); la model card advierte de que es tamaño de descarga y que la caché de contexto y los buffers del motor se añaden por encima.
- GPU recomendadas: una GPU NVIDIA con CUDA, Turing / RTX 20-series o posterior, con `bitsandbytes` instalado (requisito de INT8 bitsandbytes en CUDA).
- Consumer GPU: no hay lista de compatibilidad probada; el registro del repositorio no contiene ninguna ejecución registrada y el autor declara "no run recorded".
- Opciones de despliegue: PyTorch con `transformers==5.0.0`, `bitsandbytes`, `accelerate`, `torch` y `soundfile`; no se menciona vLLM, llama.cpp, Ollama ni TGI para este modelo. Para Apple Silicon el autor remite a la variante MLX 8-bit, y para precisión completa a la BF16.
- Latencia y throughput: no disponibles (sin mediciones registradas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Roo-Voice_MOSS_TTS_LT_int8 | ≈3,06 B (INT8) | no disponible | sin benchmarks registrados | Apache 2.0 | Hugging Face (abliter8-ai) |
| Roo-Voice_MOSS_TTS_LT_bf16 | ≈3,06 B (BF16, 5,70 GiB) | no disponible | sin mediciones comparativas publicadas | Apache 2.0 | Hugging Face (abliter8-ai) |
| Roo-Voice_MOSS_TTS_LT_mlx8 | ≈3,06 B (8-bit MLX) | no disponible | sin mediciones comparativas publicadas | Apache 2.0 | Hugging Face (abliter8-ai) |
| OpenMOSS-Team/MOSS-TTS-Local-Transformer | 3,06 B | no disponible | no disponible en la información | no disponible en la información | Hugging Face (OpenMOSS) |

La comparativa directa se limita a las variantes de precisión del mismo ajuste fino y al modelo base de OpenMOSS; no hay datos de benchmarks ni de otros modelos TTS en la información disponible.

## Limitaciones y advertencias

- Condicionado por referencia: el `reference.wav` incluido es obligatorio; no existe ruta de texto solo.
- Un solo hablante por diseño: no es un sistema multiparlante ni un cloner de voz genérico.
- La cuantización INT8 del backbone puede introducir una pequeña pérdida de calidad frente a BF16/FP32; las cabezas y embeddings se mantienen en fp16 para mitigar el efecto en el timbre.
- Único idioma declarado: inglés; no hay cobertura de castellano.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación en el sentido textual no aplica a TTS, pero no se documentan métricas de fidelidad de pronunciación ni de estabilidad de audio.
- Requiere GPU NVIDIA con CUDA; no se ha verificado ejecución en ningún dispositivo a fecha de la última revisión.
- Licencia Apache 2.0: permite uso comercial, pero el modelo depende de código remoto (`trust_remote_code`) y de `transformers==5.0.0`, lo que exige revisión de seguridad y control de versiones en producción.
- El registro del repositorio no contiene ninguna prueba de carga ni medición de calidad; todas las cifras de la ficha proceden de la documentación del autor.

## Enlaces

- [Modelo en Hugging Face: abliter8-ai/Roo-Voice_MOSS_TTS_LT_int8](https://huggingface.co/abliter8-ai/Roo-Voice_MOSS_TTS_LT_int8)
- [Árbol de ficheros de la revisión 220490955cd2](https://huggingface.co/abliter8-ai/Roo-Voice_MOSS_TTS_LT_int8/tree/220490955cd210925560642850af31290bb58bd0)
- [Modelo base: OpenMOSS-Team/MOSS-TTS-Local-Transformer](https://huggingface.co/OpenMOSS-Team/MOSS-TTS-Local-Transformer)
- [Revisión del modelo base 4ca6a06c14](https://huggingface.co/OpenMOSS-Team/MOSS-TTS-Local-Transformer/tree/4ca6a06c14)
- [Variante BF16: Roo-Voice_MOSS_TTS_LT_bf16](https://huggingface.co/abliter8-ai/Roo-Voice_MOSS_TTS_LT_bf16)
- [Variante MLX 8-bit: Roo-Voice_MOSS_TTS_LT_mlx8](https://huggingface.co/abliter8-ai/Roo-Voice_MOSS_TTS_LT_mlx8)
- [MOSS-Audio-Tokenizer (OpenMOSS)](https://huggingface.co/OpenMOSS-Team/MOSS-Audio-Tokenizer)
