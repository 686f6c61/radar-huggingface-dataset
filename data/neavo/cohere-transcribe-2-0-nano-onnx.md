# neavo/Cohere-Transcribe-2.0-Nano-ONNX

## Resumen

Cohere Transcribe 2.0 Nano ONNX es una exportación a formato ONNX del modelo de reconocimiento automático del habla `CohereLabs/cohere-transcribe-2.0-nano`, realizada por el usuario neavo. El objetivo es permitir la inferencia tanto en CPU como en WebGPU mediante ONNX Runtime, compartiendo una única copia de los pesos del codificador entre ambas rutas de ejecución. El repositorio ocupa aproximadamente 449,4 MB e incluye los grafos ONNX, los pesos cuantizados y los ficheros de tokenización copiados del modelo original.

El modelo resuelve el problema de la transcripción de audio multilingüe (14 idiomas) con detección automática de idioma, dos modos de transcripción (verbatim y clean) y marcas de tiempo a nivel de palabra de 80 ms generadas por CTC en el codificador. La arquitectura se organiza en dos grafos: un codificador que produce las cachés de atención cruzada y los logits CTC, y un decodificador autorregresivo con cuantización de 4 bits.

La relevancia de esta ficha radica en que es una de las pocas exportaciones ONNX verificadas de un modelo ASR de Cohere orientada a despliegue en navegador y en CPU sin GPU dedicada. Se ha validado de extremo a extremo en Windows con `onnxruntime-node 1.30.0`, aunque el autor advierte que no es un formato de inferencia de `transformers` y que la ruta Web de ONNX Runtime en navegador no está verificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (ASR), exportado a dos grafos ONNX |
| Parametros totales | no disponible (pesos del codificador: 365,04 MB en QInt8; decodificador: 79,19 MB en 4-bit) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio dependiente de segmentación VAD; se recomienda ±200 ms de margen por segmento) |
| Tipos de cuantizacion | Codificador: QInt8 simétrico por canal con `reduce_range=True`; decodificador: 4-bit `MatMulNBits` con `block_size=32` y `accuracy_level=4`; embeddings en FP16; WebGPU: dequantización a FP16 con Subsampler, RMSNorm, RoPE y Softmax en FP32 |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX con `external_data` (`encoder.bin` compartido), `decoder.onnx`, ficheros de configuración y tokenizadores del modelo original |

## Arquitectura y entrenamiento

La arquitectura subyacente es un modelo ASR encoder-decoder tipo Transformer. El codificador procesa espectrogramas Log-Mel de 128 dimensiones (16 kHz mono, `n_fft=512`, `win_length=400`, `hop_length=160`, preemphasis 0.97, ventana Hann, filtros Mel Slaney) y emite cuatro capas de caché de atención cruzada (`ck0..3`, `cv0..3`), una máscara de codificador y logits CTC de 80 ms con vocabulario de 14.965 clases. El decodificador es autorregresivo, con caché KV desglosada por capas (`pk0..3`, `pv0..3` → `nk0..3`, `nv0..3`) y proyección de logits solo sobre el último token en cada paso.

La innovación principal de esta exportación es el uso del mecanismo estándar `external_data` de ONNX para compartir un único fichero `encoder.bin` entre dos grafos ligeros (`encoder.cpu.onnx` de 0,91 MB y `encoder.webgpu.onnx` de 0,88 MB). El grafo CPU usa `DynamicQuantizeLinear` y `MatMulInteger` con QInt8 simétrico por canal y `reduce_range=True` para evitar desbordamientos de acumulación de 16 bits en CPUs AVX2 antiguas sin VNNI, manteniendo buen rendimiento en AVX-VNNI y ARM SDOT. El grafo WebGPU dequantiza los mismos pesos a FP16 para `MatMul`, pero conserva en FP32 las operaciones sensibles (Subsampler, RMSNorm, RoPE, Softmax) para evitar desbordamientos en audios largos.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original. El autor indica que los ficheros de configuración, tokenizadores y el tokenizador de alineación se copian sin modificar del repositorio upstream fijado en el commit `5c711e69110b7a9759876fe2e1ad4d831ab7bdc8`.

## Capacidades

- Reconocimiento automático del habla en 14 idiomas (árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino).
- Detección automática de idioma mediante el token `<|unklang|>` (ID 21).
- Dos modos de transcripción: `verbatim` (ID 221, por defecto) y `clean` (ID 222), seleccionables mediante el token de modo en el prompt de 6 tokens.
- Marcas de tiempo a nivel de palabra con resolución de 80 ms, generadas por CTC en la octava capa del codificador.
- Inferencia en CPU y en WebGPU con pesos compartidos, sin duplicar el fichero de pesos del codificador.
- Compatibilidad con CPUs antiguas sin AVX-VNNI gracias a `reduce_range=True` y a la cuantización QInt8 simétrica por canal.
- Ejecución en micro-lotes con reducción dinámica al alcanzar el token EOS (ID 3).
- No se menciona soporte de tool calling, function calling, agentes ni multi-step reasoning (no aplica a un modelo ASR).

## Casos de uso

- Transcripción de vídeo bajo demanda en aplicaciones de escritorio: el modelo puede transcribir 24 minutos de audio en 9,9 segundos con configuración CPU `4×1, B=4`, lo que permite generar subtítulos casi en tiempo real en un equipo de sobremesa sin GPU.
- Subtitulado automático de contenido audiovisual japonés o multilingüe: con 14 idiomas soportados y detección automática, resulta adecuado para plataformas de vídeo que reciben contenido en idiomas variados sin metadatos de idioma.
- Transcripción en el navegador con WebGPU: el grafo `encoder.webgpu.onnx` permite ejecutar el codificador en GPU del cliente y el decodificador en CPU, con un consumo de memoria de 1,13 GB y una velocidad de 84,9× tiempo real, útil para aplicaciones web de dictado o accesibilidad.
- Generación de transcripciones con marcas de tiempo para indexación y búsqueda: los timestamps de 80 ms por palabra permiten alinear texto con audio para búsqueda dentro de vídeos o podcasts.
- Despliegue en servidores sin GPU: la ruta CPU con `4×1, B=4` procesa 68 minutos de audio en 30,74 segundos con 5,88 GB de memoria pico, lo que permite atender cargas de transcripción por lotes en infraestructura exclusivamente de CPU.
- Transcripción de reuniones y notas de voz en aplicaciones de productividad: el modo `clean` produce texto sin marcas de disfluencias, adecuado para resúmenes automáticos posteriores, mientras que el modo `verbatim` conserva el habla literal para actas o análisis lingüístico.
- Preprocesamiento de datos para entrenamiento de modelos de lenguaje: la transcripción multilingüe con timestamps permite construir corpus alineados audio-texto para investigación en ASR o traducción automática.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de rendimiento de esta exportación concreta, no resultados de benchmarks académicos del modelo original.

| Muestra | Configuración | Tiempo ASR puro | Tiempo total con VAD | Factor tiempo real | Memoria pico | CER |
|---|---|---:|---:|---:|---:|---:|
| 24 min anime (japonés) | CPU `4×1, B=4` | 9,90 s | 13,86 s | 103,9× | 3,68 GB | 13,90 % |
| 24 min anime (japonés) | CPU `2×2, B=2` (baja memoria) | 12,80 s | 16,76 s | 85,9× | 1,95 GB | 13,90 % |
| 24 min anime (japonés) | WebGPU FP16 `B=4` + decodificador CPU | 13,00 s | 16,96 s | 84,9× | 1,13 GB | 14,08 % |
| 68 min drama japonés | CPU `4×1, B=4` | 30,74 s | 39,80 s | 102,9× | 5,88 GB | 17,06 % |

Entorno de prueba: Windows, Intel Core i5-14600K, `onnxruntime-node 1.30.0`, con margen de ±200 ms y timestamps CTC de 80 ms; todas las salidas con `finite=true` y sin timestamps nulos o invertidos.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que se trata de un modelo ASR.

## Requisitos de hardware

- VRAM estimada: no aplica en la ruta CPU; en WebGPU el pico de memoria medido es de 1,13 GB (encoder FP16 + decodificador 4-bit en CPU).
- Memoria RAM: entre 1,95 GB (configuración `2×2, B=2`) y 5,88 GB (configuración `4×1, B=4` en audio de 68 minutos) según carga y longitud de audio.
- GPU recomendadas: cualquier GPU compatible con WebGPU para el codificador; no se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU de consumo: sí, siempre que soporten WebGPU, aunque el decodificador se recomienda ejecutarlo en CPU para evitar la sobrecarga de lanzamiento por token.
- Opciones de despliegue: ONNX Runtime (`onnxruntime-node 1.30.0` verificado en Windows), con execution providers `cpu` y `webgpu`; ONNX Runtime Web en navegador no está verificado. No es compatible con `transformers`, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 103,9× tiempo real en CPU `4×1, B=4`; 85,9× en CPU `2×2, B=2`; 84,9× en WebGPU FP16 con decodificador en CPU (mediciones sobre Intel Core i5-14600K).

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto / ventana | Licencia | Formato | Despliegue |
|---|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano ONNX (esta ficha) | ASR encoder-decoder ONNX | 14 | segmentación VAD | Apache-2.0 | ONNX (QInt8 / 4-bit) | ONNX Runtime CPU / WebGPU |
| CohereLabs/cohere-transcribe-2.0-nano | ASR encoder-decoder | 14 | no disponible | Apache-2.0 | safetensors (FP32) | `transformers` |
| Whisper (variantes small/medium) | ASR encoder-decoder | ~99 | 30 s por ventana | MIT | safetensors, GGUF, ONNX | `transformers`, whisper.cpp, ONNX Runtime |
| no disponible | — | — | — | — | — | — |

La comparación con Whisper es orientativa: no se dispone de datos de benchmarks que permitan comparar CER ni velocidad entre ambos modelos en la información proporcionada. La ventaja principal de esta exportación frente al modelo original es la reducción de tamaño (449,4 MB frente a los pesos FP32) y la posibilidad de ejecución en CPU y WebGPU sin GPU dedicada.

## Limitaciones y advertencias

- No es un formato de inferencia de Hugging Face `transformers`; requiere ONNX Runtime y los ficheros del repositorio en la estructura esperada.
- La ruta Web de ONNX Runtime en navegador no está verificada; solo se ha validado `onnxruntime-node 1.30.0` en Windows con execution providers `cpu` y `webgpu`.
- El decodificador debe ejecutarse en CPU incluso cuando el codificador use WebGPU, para evitar la sobrecarga de lanzamiento por token; esto limita el aprovechamiento de la GPU.
- El CER medido en las pruebas es de 13,90 % en anime japonés y 17,06 % en drama japonés; son valores relativamente altos que reflejan las condiciones de audio concretas y no deben extrapolarse a otros dominios.
- El rendimiento en español y en el resto de idiomas distintos del japonés no se ha medido en la información disponible.
- La segmentación con VAD requiere un margen de ±200 ms por segmento para evitar pérdida de palabras al inicio y al final; sin este margen la calidad puede degradarse.
- El modelo base no incluye información pública sobre sesgos, composición del dataset de entrenamiento ni técnicas de alineación (RLHF/DPO) en la documentación disponible.
- Riesgo de alucinación y errores en audio con ruido, solapamiento de hablantes o acentos no representados en el entrenamiento; no se documentan evaluaciones específicas.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base original y de los ficheros copiados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/neavo/Cohere-Transcribe-2.0-Nano-ONNX
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Commit del modelo base referenciado: `5c711e69110b7a9759876fe2e1ad4d831ab7bdc8`
- ONNX Runtime: https://onnxruntime.ai/
- Especificación de `external_data` en ONNX: https://onnx.ai/onnx/repo-docs/ExternalData.html
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información disponible.
