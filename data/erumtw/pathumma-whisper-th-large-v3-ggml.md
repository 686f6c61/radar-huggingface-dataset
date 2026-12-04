# erumtw/pathumma-whisper-th-large-v3-ggml

## Resumen

Pathumma Whisper Thai Large v3 en formato ggml es una conversion no oficial del modelo `nectec/Pathumma-whisper-th-large-v3` de NECTEC, realizada por el usuario erumtw para su uso con whisper.cpp. Se trata de un modelo de reconocimiento automatico del habla (ASR) derivado de la arquitectura Whisper large-v3 de OpenAI, afinado especificamente para tailandes e ingles. La conversion preserva los pesos originales en bfloat16, que se convierten a float32 y posteriormente se cuantizan a q5_0 para reducir el tamano a aproximadamente 1,08 GB.

El modelo resuelve el problema de ejecutar un ASR de alta calidad para tailandes en entornos donde no se dispone de GPU o donde se prefiere inferencia en CPU mediante whisper.cpp. Al estar en formato ggml cuantizado, resulta adecuado para transcripcion de reuniones, subtitulado y procesamiento por lotes en maquinas modestas. Es relevante porque el ecosistema de whisper.cpp carece de conversiones oficiales de modelos Whisper afinados para idiomas distintos del ingles, y esta version cubre esa carencia para tailandes.

La ficha describe unicamente lo que consta en la model card y en los metadatos de Hugging Face. No se dispone de informacion sobre el proceso de entrenamiento original, los datos utilizados ni resultados de benchmarks, por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3) |
| Parametros totales | no disponible (arquitectura Whisper large-v3, aproximadamente 1.550 millones, segun el modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper large-v3 procesa ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | q5_0 (unico archivo publicado) |
| Idiomas soportados | tailandes (th), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ggml (binario para whisper.cpp) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper large-v3 de OpenAI: un transformer encoder-decoder con atencion multi-cabeza, disenado para transcripcion y traduccion de voz. El modelo base `nectec/Pathumma-whisper-th-large-v3` es un afinamiento de Whisper large-v3 realizado por NECTEC para tailandes e ingles. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de audio utilizados en el afinamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o ajuste supervisado adicional.

La conversion a ggml sigue tres pasos documentados por el autor: carga de los pesos originales en bfloat16 y re-guardado en float32, conversion a ggml f16 mediante `convert-h5-to-ggml.py` usando el repositorio de OpenAI Whisper como referencia, y cuantizacion final a q5_0 con `whisper-quantize`. El autor declara explicitamente que no se modificaron los pesos mas alla del cambio de tipo de dato y la cuantizacion. No hay innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) en esta conversion.

## Capacidades

- Reconocimiento automatico del habla en tailandes e ingles.
- Transcripcion de audio con marcas de tiempo a nivel de segmento, segun el comportamiento estandar de Whisper.
- Traduccion de voz a texto entre los idiomas soportados, segun las capacidades heredadas de Whisper.
- Ejecucion en CPU mediante whisper.cpp, sin necesidad de GPU.
- Inferencia con el binario `whisper-cli` y seleccion de idioma mediante el flag `-l`.
- No consta soporte de tool calling, function calling ni capacidades de agente.
- No consta modo de razonamiento explicito ni etiquetas think.
- No consta soporte de vision ni audio mas alla de la entrada de voz propia del ASR.

## Casos de uso

- Transcripcion de reuniones en tailandes: el modelo puede procesar grabaciones de reunion y generar transcripciones con marcas de tiempo, ejecutandose en CPU gracias al formato ggml q5_0 de 1,08 GB. Es el caso de uso declarado por el autor (transcripcion de reuniones de Atharu).
- Subtitulado de video en tailandes: genera segmentos con timestamps que se pueden convertir a formato SRT o VTT para plataformas de video, sin requerir GPU.
- Procesamiento por lotes en servidores sin GPU: al caber en memoria RAM modesta y ejecutarse con whisper.cpp, permite transcribir grandes volumenes de audio en infraestructura de CPU.
- Prototipado rapido de aplicaciones de voz: integracion mediante `whisper-cli` o la API de whisper.cpp para validar flujos de ASR en tailandes antes de invertir en infraestructura mayor.
- Transcripcion bilingue tailandes-ingles: util en entornos donde las conversaciones mezclan ambos idiomas, aunque la seleccion de idioma es manual mediante el flag `-l`.
- Archivado y busqueda de contenido audiovisual: transcripcion de archivos de audio historicos para indexacion y busqueda textual en tailandes.
- Asistentes de accesibilidad: generacion de transcripciones en tiempo casi real en dispositivos de bajos recursos donde no es viable un modelo en GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el formato publicado, ya que whisper.cpp esta pensado para ejecucion en CPU. El archivo q5_0 ocupa 1.081.140.203 bytes (aproximadamente 1,08 GB), por lo que requiere al menos esa cantidad de RAM mas el overhead del runtime.
- GPU recomendadas: no disponible. whisper.cpp puede compilarse con soporte CUDA, pero el autor no documenta requisitos ni rendimiento en GPU.
- Cabe en GPU de consumo: si se compila con backend CUDA, el tamano del archivo permite su carga en GPUs con 2 GB o mas de VRAM, aunque no se documenta el rendimiento resultante.
- Opciones de despliegue: whisper.cpp (binario `whisper-cli`), y por extension cualquier wrapper que consuma archivos ggml de whisper.cpp.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| erumtw/pathumma-whisper-th-large-v3-ggml | no disponible (base Whisper large-v3) | no disponible | th, en | Apache 2.0 | ggml q5_0 |
| nectec/Pathumma-whisper-th-large-v3 | no disponible (base Whisper large-v3) | no disponible | th, en | Apache 2.0 | safetensors (bfloat16) |
| openai/whisper-large-v3 | aproximadamente 1.550 millones | ventanas de 30 s | multilingue (99 idiomas) | Apache 2.0 | safetensors, ggml (conversiones de la comunidad) |

La comparativa se limita a los datos disponibles. No se dispone de resultados de benchmarks que permitan comparar la calidad de transcripcion entre estos modelos.

## Limitaciones y advertencias

- Conversion no oficial: el autor declara explicitamente que no esta hecha ni respaldada por NECTEC. Para uso en produccion conviene evaluar el modelo original.
- Unico archivo publicado: solo existe la cuantizacion q5_0; no hay versiones f16, q8_0 ni q4_0 que permitan ajustar el equilibrio entre calidad y tamano.
- Idiomas limitados: solo tailandes e ingles. No se debe esperar buen rendimiento en otros idiomas.
- Seleccion de idioma manual: el uso documentado requiere pasar `-l th`; no se documenta deteccion automatica de idioma en esta conversion.
- Riesgo de alucinacion: como todo modelo Whisper, puede generar texto inventado en segmentos con silencio o ruido, especialmente en audio de baja calidad.
- Sesgos: no se documentan sesgos conocidos, pero al derivar de Whisper large-v3 y de un afinamiento para tailandes, puede heredar sesgos del corpus original.
- Licencia Apache 2.0: permite uso comercial, pero la titularidad del modelo corresponde a NECTEC y el autor de la conversion no ofrece garantias.
- Repositorio con cero descargas y cero likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.
- Sin informacion sobre el proceso de entrenamiento original ni sobre evaluacion de calidad: no es posible verificar la fidelidad de la transcripcion frente al modelo base sin pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/erumtw/pathumma-whisper-th-large-v3-ggml
- Modelo base: https://huggingface.co/nectec/Pathumma-whisper-th-large-v3
- Repositorio whisper.cpp: https://github.com/ggerganov/whisper.cpp
- Repositorio de OpenAI Whisper: https://github.com/openai/whisper
