# cstr/cohere-transcribe-2.0-GGUF

## Resumen

Cohere Transcribe 2 es un modelo de reconocimiento automático del habla (ASR) desarrollado por Cohere, publicado en su versión original como `CohereLabs/cohere-transcribe-2.0`. Esta ficha describe la conversión a formato GGUF realizada por el usuario `cstr`, pensada para su uso con CrispASR, un runtime en C++/ggml que soporta CPU, Metal, CUDA y Vulkan, además de bindings para Python, Go, Rust, Dart, Java, C#, Ruby y CLI.

El modelo resuelve el problema de la transcripción multilingüe con marcas de tiempo a nivel de palabra. Con 2.147.302.279 parámetros (aproximadamente 2,15B), cubre 14 idiomas (árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino) más detección automática de idioma, y ofrece transcripciones en modo verbatim o clean, además de timestamps de palabra a 10 ms obtenidos de las propias cabeceras del modelo.

La relevancia de esta conversión radica en que permite ejecutar un modelo ASR de 2B en hardware de consumo mediante cuantización GGUF, con tamaños que van desde 1,25 GB (Q4_K) hasta 4,3 GB (F16), manteniendo una fidelidad muy alta respecto a la implementación de referencia de Cohere. La licencia es Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (FastConformer encoder + decoder transformer con cross-attention) |
| Parametros totales | 2.147.302.279 (aproximadamente 2,15B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana de tokens; chunk máximo de audio de 35 s |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K, Q5_0, Q4_K-down-Q5_K, Q4_K |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14) más detección automática |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el checkpoint original) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Conformer con un front-end de log-mel de 128 bins (ventana de 25 ms, salto de 10 ms, pre-énfasis 0.97 y normalización por característica). El subsampling es de 8x mediante tres convoluciones con stride 2 y activación SiLU, lo que produce frames de encoder de 80 ms. El encoder consta de 48 bloques FastConformer con dimensión 1280 y 8 cabezas, usando FFN macaron SwiGLU de 3840 con pre-RMSNorm, self-attention con RoPE y QK RMSNorm por cabeza, y un módulo convolucional (GLU, depthwise con kernel 9, BatchNorm, SiLU).

El decoder tiene 8 capas con dimensión 1024, self-attention GQA (8 cabezas de query y 4 de KV, dimensión de cabeza 128) con RoPE y QK-norm, cross-attention con QK-norm, SwiGLU de 3072, RMSNorm y embedding de salida atado, sobre un vocabulario BPE de 16.384 tokens. El prompt interno sigue el esquema `▁ <|startofcontext|> <|startoftranscript|> <|pnc|> <|verbatim|clean|> <|lang|unklang|>`. Las marcas de tiempo de palabra se obtienen de una cabecera CTC sobre el bloque 8 del encoder (14.964 piezas más blank, alineadas sobre frames de 80 ms) y de una cabecera de límites de palabra sobre el bloque 24 más log-mel (4 bloques convolucionales dilatados) que sitúa inicios y finales en frames de 10 ms. El chunk máximo de audio es de 35 s.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada.

## Capacidades

- Transcripción de audio a texto en 14 idiomas con detección automática de idioma.
- Modo verbatim (transcripción literal) y modo clean (elimina muletillas, falsos arranques y repeticiones).
- Marcas de tiempo a nivel de palabra con resolución de 10 ms, exportables a SRT y JSON.
- Búsqueda por haz (beam search) configurable.
- Segmentación automática de audio largo: los audios de más de 35 s se dividen en el punto más silencioso de los últimos 5 s de cada ventana de 35 s, manteniendo tiempos de palabra continuos entre fragmentos.
- Ejecución en CPU, Metal, CUDA y Vulkan mediante CrispASR, con CLI, servidor y bindings para Python, Go, Rust, Dart, Java, C#, Ruby.
- No se menciona soporte de tool calling, agentes ni visión en la información disponible.

## Casos de uso

- Subtitulado automático de vídeo y audio: el modelo genera marcas de tiempo de palabra a 10 ms y exporta directamente a SRT, lo que permite producir subtítulos sincronizados sin post-procesado manual.
- Transcripción de reuniones y entrevistas multilingües: con 14 idiomas y detección automática, se puede procesar audio de participantes que hablan en distintos idiomas y obtener actas en modo clean eliminando muletillas.
- Generación de actas y documentos indexables: la salida JSON con timestamps por palabra facilita la búsqueda y el alineado con el audio original en sistemas de gestión documental.
- Atención al cliente y análisis de llamadas: la transcripción verbatim permite analizar conversaciones reales conservando falsos arranques y repeticiones, útil para estudios de calidad y formación.
- Investigación lingüística y corpus de habla: la resolución de 10 ms en los límites de palabra y el modo verbatim permiten anotar corpus con precisión temporal para estudios fonéticos y de disfluencia.
- Despliegue en dispositivos sin GPU: la cuantización Q4_K (1,25 GB) y Q8_0 (2,3 GB) permiten ejecutar el modelo en CPU con un consumo de memoria de 1,3 a 2,7 GB, adecuado para servidores modestos o estaciones de trabajo sin acelerador.
- Integración en pipelines de accesibilidad: generación de transcripciones en tiempo casi real en aplicaciones de accesibilidad para sordos, con la ventaja de que el modelo corre en local y no requiere enviar audio a la nube.

## Benchmarks y rendimiento

Fidelidad respecto a la implementación de referencia de Cohere sobre el conjunto de paridad del checkpoint (28 clips de test de FLEURS, 2 por idioma, en modos verbatim y clean, más un clip en inglés con disfluencias en dos modos; 58 comparaciones en total):

| Fichero | Tamano | Transcripciones exactas vs Cohere | CER vs Cohere | Tiempos de palabra identicos |
|---|---|---|---|---|
| F16 | 4,3 GB | 56/58 (58/58 vs transformers o NeMo) | 0,116% | 922/942 (936) |
| Q8_0 | 2,3 GB | 55/58 (56/58 en Metal) | 0,145% (0,116% en Metal) | 915/942 (931 a 10 ms) |
| Q6_K | 1,8 GB | 51/58 | 0,203% | 900/942 (925) |
| Q5_K | 1,5 GB | 51/58 | 0,203% | 877/942 (912) |
| Q5_0 | 1,5 GB | 51/58 | 0,242% | 852/942 (895 a 10 ms) |
| Q4_K-down-Q5_K | 1,31 GB | 41/58 | 0,455% | 804/942 (866 a 10 ms) |
| Q4_K | 1,25 GB | 37/58 (39/58 en Metal) | 0,475% (0,533% en Metal) | 844/942 (906) |

Frente al ground truth de FLEURS (WER normalizado, CER para chino y japonés), Q8_0 y Q4_K obtienen el mismo resultado: WER medio del 9,33% en los idiomas con separación de palabras (la variante Nano obtiene 11,2–11,3%).

Rendimiento en CPU (4 hilos, clip de alemán de 25 s, mejor de 2, VPS compartido con carga 4–5, margen de ±30%):

| Fichero | Encoder | Decode | ms/token | Timestamps | Total | Veces tiempo real | RSS pico |
|---|---|---|---|---|---|---|---|
| Q8_0 | 21,9 s | 1,6 s | 29,0 | 0,52 s | 24,1 s | 1,0x | 2,7 GB |
| Q6_K | 17,3 s | 0,98 s | 17,8 | 0,55 s | 18,9 s | 1,3x | 2,2 GB |
| Q5_K | 17,2 s | 1,0 s | 18,5 | 0,61 s | 18,8 s | 1,3x | 1,9 GB |
| Q4_K | 16,4 s | 1,1 s | 21,0 | 1,1 s | 18,7 s | 1,3x | 1,7 GB |

Rendimiento en Metal (Apple M1 de 8 núcleos de CPU, 16 GB, macOS 26.2, mismo clip de 25 s, mejor de 3, máquina compartida con carga 40–90, valores como cota inferior):

| Fichero | Encoder | Decode | ms/token | Total | Veces tiempo real | RSS pico |
|---|---|---|---|---|---|---|
| Q8_0 | 3,9 s | 1,4 s | 24,7 | 5,5 s | 4,6x | 2,3 GB |
| Q6_K | 1,8 s | 1,1 s | 19,9 | 3,3 s | 7,7x | 1,8 GB |
| Q5_K | 4,2 s | 0,77 s | 14,0 | 5,0 s | 5,0x | 1,6 GB |
| Q4_K | 3,7 s | 0,94 s | 17,5 | 4,8 s | 5,2x | 1,3 GB |

En la CPU del mismo Mac, Q4_K alcanza 1,9x tiempo real y Q8_0 0,6x.

## Requisitos de hardware

- VRAM estimada para inferencia: desde aproximadamente 1,3 GB (Q4_K) hasta 4,3 GB (F16) para los pesos; el RSS pico medido varía entre 1,3 GB (Q4_K en Metal) y 2,7 GB (Q8_0 en CPU).
- GPU recomendadas: el modelo funciona en CPU, Metal (Apple Silicon), CUDA y Vulkan. Para tiempo real o superior se recomienda una GPU; en CPU de 4 hilos el rendimiento ronda 1,0–1,3x tiempo real con las cuantizaciones Q8_0 a Q4_K.
- Cabe en GPU de consumo: sí, con las cuantizaciones Q8_0 e inferiores; Q4_K y Q5_K caben holgadamente en GPUs con 4 GB o más de VRAM, y F16 requiere al menos 6 GB.
- Opciones de despliegue: CrispASR (CLI, servidor y bindings para Python, Go, Rust, Dart, Java, C#, Ruby) con backends CPU, Metal, CUDA y Vulkan. No se mencionan otros runtimes (llama.cpp, vLLM, TGI, Ollama) en la información disponible.
- Latencia y throughput: en Metal sobre M1, entre 3,3 s (Q6_K) y 5,5 s (Q8_0) para un clip de 25 s, es decir, de 4,6x a 7,7x tiempo real. En CPU de 4 hilos, entre 18,7 s y 24,1 s para el mismo clip (1,0–1,3x tiempo real). El encoder de 48 capas domina el coste en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto de audio | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Cohere Transcribe 2 (esta ficha, GGUF) | 2,15B | 14 | 35 s por chunk | Apache 2.0 | GGUF | Timestamps de palabra a 10 ms; WER medio 9,33% en FLEURS |
| Cohere Transcribe 2 Nano | 0,45B | No disponible en la informacion | No disponible | Apache 2.0 | GGUF | WER medio 11,2–11,3% en FLEURS; menor coste computacional |
| Whisper large-v3 | No disponible en la informacion | No disponible en la informacion | No disponible | No disponible en la informacion | No disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks comparativos con otros modelos ASR en la información proporcionada, salvo la comparación interna con la variante Nano del mismo modelo.

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos demográficos, acentos o dominios específicos en la información disponible.
- Riesgo de alucinación: no se documenta en la información proporcionada; en modelos ASR es habitual la generación de texto no presente en el audio en condiciones de ruido o silencio, pero no se aportan datos concretos.
- Limitación de contexto: el audio se procesa en chunks de 35 s; los audios más largos se segmentan automáticamente, lo que puede introducir errores en los límites si el corte no coincide con una pausa natural.
- Limitación de idiomas: solo se soportan los 14 idiomas listados; no se documenta el rendimiento en idiomas no incluidos ni en códigos de cambio de idioma dentro de una misma frase.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del checkpoint original en la model card de CohereLabs.
- Caveat para producción: las mediciones de rendimiento se han realizado en máquinas compartidas con carga alta, por lo que los valores son cotas inferiores; el rendimiento real puede variar. El encoder de 48 capas es el cuello de botella en CPU, por lo que se recomienda GPU para aplicaciones en tiempo real.
- La cuantización Q4_K reduce la fidelidad de transcripción (37/58 transcripciones exactas frente a 55/58 de Q8_0); para producción se recomienda Q8_0 o superior.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/cstr/cohere-transcribe-2.0-GGUF
- Modelo base original: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Variante Nano en GGUF: https://huggingface.co/cstr/cohere-transcribe-2.0-nano-GGUF
- Runtime CrispASR: https://github.com/CrispStrobe/CrispASR
