# abliter8-ai/Roo-Voice_MOSS_TTS_LT_int8

## Resumen

Roo-Voice_MOSS_TTS_LT_int8 es un checkpoint de síntesis de voz (text-to-speech) publicado por el usuario abliter8-ai, consistente en una cuantización INT8 mediante bitsandbytes de un ajuste fino supervisado (full-model SFT) del modelo OpenMOSS-Team/MOSS-TTS-Local-Transformer, un transformer de 3.061.280.256 parámetros orientado a la generación de voz condicionada por referencia. El checkpoint está especializado en una única voz denominada Roo (barítono con acento estuary, mono a 24 kHz) y genera audio en inglés.

El modelo resuelve el problema de desplegar en GPU NVIDIA moderadas una voz concreta y consistente, reduciendo el tamaño de los pesos de 5,70 GiB en BF16 a 4,21 GiB en INT8, manteniendo en fp16 las capas sensibles al timbre (cabezas LM, embeddings y normalizaciones) para conservar la identidad vocal. Es relevante ahora porque demuestra un flujo completo de especialización de voz sobre un backbone TTS open source con licencia Apache 2.0, y porque el repositorio ofrece variantes equivalentes para BF16 y para Apple Silicon (MLX 8-bit).

Se trata de un modelo de extracción de características/decodificación de audio bajo la pipeline text-to-speech de transformers, con codec de audio MOSS-Audio-Tokenizer y dependencia obligatoria de un clip de referencia (reference.wav) incluido en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MossTTSLocal (transformer TTS con codec de audio MOSS-Audio-Tokenizer; requiere trust_remote_code) |
| Parametros totales | 3.061.280.256 (3,06 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (bitsandbytes, load_in_8bit); cabezas LM, embeddings y normas en fp16; variante BF16 y variante MLX 8-bit disponibles en repositorios separados |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch), 3 archivos grandes con Git LFS; 20 archivos en total; 4,21 GiB (4.524.905.715 bytes) |
| Frecuencia de audio | 24 kHz mono, altavoz unico (Roo, baritono, acento estuary) |
| Modelo base | OpenMOSS-Team/MOSS-TTS-Local-Transformer (revision 12aa734e4f11a7b3fdf4eb0ad2aa2029675ffc2e) |
| Codec de audio | OpenMOSS-Team/MOSS-Audio-Tokenizer (revision 3cd226ba2947efa357ef453bcad111b6eafba782) |
| Libreria y versiones | transformers==5.0.0, bitsandbytes, accelerate, torch, soundfile |

## Arquitectura y entrenamiento

El modelo parte de MOSS-TTS-Local-Transformer (OpenMOSS), un transformer de 3,06 B parámetros que opera sobre tokens de texto y genera audio a través del codec MOSS-Audio-Tokenizer. Sobre ese backbone se aplicó un ajuste fino supervisado de modelo completo (no LoRA ni adaptadores) entrenado con grabaciones propias del hablante Roo, lo que traslada la identidad vocal (timbre y acento) a los pesos. Posteriormente se aplicó una cuantización INT8 con bitsandbytes: las capas Linear del backbone se almacenan en 8 bits y las cabezas LM, embeddings y normalizaciones se mantienen en fp16 para proteger el timbre.

El modelo es de condición por referencia: además de los pesos, exige un clip de referencia (reference.wav, incluido en el repo) que condiciona la entrega en inferencia. La model card indica el contrato de decodificación con semilla 42, aunque la temperatura aparece truncada en la información disponible. No se documentan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. Tampoco hay innovaciones técnicas adicionales declaradas más allá de la propia especialización y del esquema de cuantización selectiva.

## Capacidades

- Síntesis de voz en inglés a 24 kHz mono para un único hablante (voz Roo).
- Generación condicionada por referencia: requiere el clip reference.wav para producir la voz; no existe ruta solo-texto.
- Especialización de identidad vocal en los pesos (barítono, acento estuary), no un cloner genérico.
- Decodificación mediante el codec MOSS-Audio-Tokenizer con el pipeline text-to-speech de transformers.
- Carga automática en INT8 gracias a la configuración de cuantización incrustada en el checkpoint.
- Flujo de código remoto (trust_remote_code) con AutoProcessor y AutoModel.
- Soporte de tool calling: no disponible.
- Capacidades de agente o razonamiento multi-paso: no disponibles en la información proporcionada.
- Multilingüismo: no disponible (solo inglés).

## Casos de uso

- Narración gratuita de contenido en inglés: usar el checkpoint junto con reference.wav para generar locuciones largas con una voz consistente, aprovechando la cuantización INT8 para ejecutar en una GPU de consumo.
- Asistentes de voz con una persona definida: cualquier interfaz de voz que requiera un personaje fijo (por ejemplo, un asistente conversacional con nombre y estilo constantes) puede servirse del modelo sin coste de búsqueda de muestras, ya que la voz reside en los pesos.
- Prototipado de sustituciones de TTS en producción: integrable en pipelines Python con transformers, sin reentrenar, como primera aproximación a la locución de audios, avisos o tutoriales en inglés.
- Evaluación de cuantización TTS: dado que conviven variantes BF16, MLX 8-bit e INT8, el modelo sirve para comparar calidad percibida y uso de memoria entre precisiones en hardware distinto.
- Investigación en especialización de voz: como ejemplo reproducible de ajuste fino completo sobre MOSS-TTS con una sola voz y posterior cuantización selectiva.
- Automatización de lecturas internas en entornos NVIDIA CUDA: generación de epílogos, resúmenes o notificaciones con una voz de marca, en clusters con GPUs de gama Turing o superior.
- Pruebas de sistemas de clonación de voz: permiten fijar un hablante concreto en pesos y comprobar que la referencia solo modula la entrega, no la identidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card afirma explícitamente que no hay mediciones registradas para este repositorio: faltan pruebas de carga en el motor objetivo, velocidad de generación y lectura, divergencia KL y perplejidad frente al modelo base, y verificaciones de tareas. Tampoco se informa de cifras de latencia o throughput.

## Requisitos de hardware

- GPU NVIDIA CUDA obligatoria para INT8 con bitsandbytes (Turing / RTX 20-series y posteriores).
- Descarga de 4,21 GiB en 3 archivos grandes; la memoria en ejecución es superior, pues se suman caché de contexto y buffers del motor (no cuantificados en la información).
- VRAM estimada para inferencia: no disponible como cifra medida; el repo declara ejecución en "una GPU NVIDIA modesta".
- GPUs recomendadas: RTX 20-series y superiores; no se especifican A100 ni H100 ni cifras para RTX 4090.
- ¿Cabe en GPU de consumo? Sí, según el autor, en GPUs Turing o posteriores; no se enumeran modelos concretos.
- Opciones de despliegue: PyTorch + transformers==5.0.0 con trust_remote_code y bitsandbytes; no se documentan vLLM, llama.cpp, Ollama ni TGI. Existen variantes para Apple Silicon (MLX 8-bit) y de precisión completa (BF16) en otras URLs.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Roo-Voice_MOSS_TTS_LT_int8 (este) | 3,06 B | No disponible | INT8 (bitsandbytes) | Apache 2.0 | Hugging Face, 10 descargas |
| OpenMOSS-Team/MOSS-TTS-Local-Transformer | 3,06 B | No disponible | BF16 (5,70 GiB) | Apache 2.0 (según base) | Hugging Face |
| Roo-Voice_MOSS_TTS_LT_bf16 | 3,06 B | No disponible | BF16 | Apache 2.0 | Hugging Face |
| Roo-Voice_MOSS_TTS_LT_mlx8 | 3,06 B | No disponible | MLX 8-bit | Apache 2.0 | Hugging Face |
| Alternativas de otros proveedores TTS | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Requiere obligatoriamente el clip reference.wav incluido; no hay ruta solo-texto. El modelo es un producto conjunto de pesos + referencia.
- Altavoz único por diseño: no es un sistema multihablante ni un cloner genérico. Cambiar la referencia no convierte el modelo en otra voz, porque el acento y el timbre son del ajuste fino.
- Solo inglés; no se documenta soporte de otros idiomas.
- La cuantización INT8 de las capas del backbone puede introducir una pequeña degradación de calidad frente a BF16/FP32; las capas sensibles se dejan en fp16, pero no hay mediciones de la divergencia.
- Requiere GPU NVIDIA CUDA (bitsandbytes no soporta INT8 en CPU); no se declara ejecución en macOS ni en AMD.
- Dependencia de transformers==5.0.0 y de código remoto con trust_remote_code: implica rigidez de versiones y auditoría previa a producción.
- Riesgo de alucinación fonética y artefactos de audio no evaluados; no hay benchmarks ni pruebas publicadas en el repositorio.
- Número de descargas muy bajo (10) y sin likes ni mediciones registradas; el soporte y la estabilidad del proyecto no están demostrados.
- Licencia Apache 2.0: uso comercial permitido, pero se debe conservar la atribución y revisar las condiciones del modelo base y del codec de audio.

## Enlaces

- Hugging Face: https://huggingface.co/abliter8-ai/Roo-Voice_MOSS_TTS_LT_int8
- Revision de archivos: https://huggingface.co/abliter8-ai/Roo-Voice_MOSS_TTS_LT_int8/tree/f5a237013e27849b809f5770dc89d5593132bd14
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-TTS-Local-Transformer
- Codec de audio: https://huggingface.co/OpenMOSS-Team/MOSS-Audio-Tokenizer
- Variante BF16: https://huggingface.co/abliter8-ai/Roo-Voice_MOSS_TTS_LT_bf16
- Variante MLX 8-bit: https://huggingface.co/abliter8-ai/Roo-Voice_MOSS_TTS_LT_mlx8
- Repositorio de MOSS-TTS: https://github.com/OpenMOSS/MOSS-TTS
- card.json: https://huggingface.co/abliter8-ai/Roo-Voice_MOSS_TTS_LT_int8/blob/main/card.json
