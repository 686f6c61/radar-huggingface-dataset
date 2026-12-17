# ferkapola/whisper-large-v3-turbo-persian-v6-ggml

## Resumen

Repositorio de pesos cuantizados en formato GGML del modelo de reconocimiento automático del habla (ASR) Whisper Large v3 Turbo ajustado para persa (farsi), derivado del modelo `givia/whisper-large-v3-turbo-persian` en su versión v6 (publicada el 13 de diciembre de 2026). Lo mantiene el usuario de Hugging Face `ferkapola`, que no entrena el modelo sino que genera y publica las cuantizaciones para su uso con `whisper.cpp` y aplicaciones de escritorio compatibles como Handy y AutoSubs.

El modelo resuelve la transcripción de audio en persa en entornos locales y con recursos limitados: al estar en formato GGML y cuantizado a 8 y 5 bits, se puede ejecutar en CPU sin GPU dedicada, algo relevante para aplicaciones de subtitulado y transcripción en tiempo real sobre equipos de consumo. La versión v6 del modelo base mejora la segmentación de subtítulos de formato largo en `whisper.cpp` (el 88 % de los segmentos terminan en límites de frase frente al 12 % de la v5, con una longitud mediana de segmento de 6,3 s) y reduce las alucinaciones sobre audio no vocal en modo timestamp al 1 %.

La relevancia actual del repositorio es práctica: ofrece artefactos listos para usar (874 MB en `q8_0` y 574 MB en `q5_0`) bajo licencia CC-BY-4.0, con instrucciones reproducibles de cuantización mediante `whisper-quantize` de `ggml-org/whisper.cpp`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) Large v3 Turbo; pesos en formato GGML para whisper.cpp |
| Parametros totales | no disponible (el modelo base es Whisper Large v3 Turbo; el repositorio no declara el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento, propia de Whisper; el repositorio no lo explicita) |
| Tipos de cuantizacion | `q8_0` (8 bits, ~874 MB) y `q5_0` (5 bits, ~574 MB) |
| Idiomas soportados | persa (fa) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGML (`.bin`) para whisper.cpp |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper Large v3 Turbo, un transformer encoder-decoder para reconocimiento automático del habla, ajustado para persa por el autor `givia` y publicado como `givia/whisper-large-v3-turbo-persian` (v6). Este repositorio no entrena ningún modelo: cuantiza el archivo oficial `ggml-persian-v3-turbo.bin` (v6) con la herramienta `whisper-quantize` de `ggml-org/whisper.cpp` para producir los ficheros `q8_0` y `q5_0`. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo ajuste con RLHF o DPO en la información proporcionada.

La innovación destacable documentada es la de la versión v6 del modelo base: mejora la segmentación de subtítulos de formato largo en `whisper.cpp`, pasando de un 12 % a un 88 % de segmentos que terminan en límites de frase, con una longitud mediana de segmento de 6,3 s, y reduce las alucinaciones sobre audio no vocal en modo timestamp al 1 %. La cuantización `q8_0` se describe como prácticamente sin pérdida frente a `fp16`, mientras que `q5_0` reduce tamaño y tiempo de cómputo en CPU con una pérdida de calidad mínima.

## Capacidades

- Reconocimiento automático del habla en persa (farsi) a partir de audio.
- Transcripción de audio de formato largo con segmentación orientada a subtítulos (mejora de la v6: 88 % de segmentos en límites de frase).
- Generación de marcas de tiempo (modo timestamp) con baja tasa de alucinación sobre audio no vocal (1 % según las notas de la v6).
- Ejecución local en CPU mediante `whisper.cpp`, sin necesidad de GPU.
- Integración con aplicaciones de escritorio compatibles con GGML, como Handy y AutoSubs.
- No se documentan capacidades de traducción, tool calling, agentes ni multimodalidad más allá del audio de entrada.

## Casos de uso

- Subtitulado automático de vídeo en persa: el modelo genera transcripciones con marcas de tiempo y segmentos que terminan en límites de frase (88 % en la v6), lo que reduce el trabajo de corrección manual en flujos de postproducción con AutoSubs.
- Transcripción de reuniones y entrevistas en persa en local: al ejecutarse con `whisper.cpp` en CPU, permite procesar audio confidencial sin enviarlo a servicios en la nube.
- Aplicaciones de escritorio de dictado y notas de voz: los pesos `q5_0` (~574 MB) caben en equipos modestos y se integran en apps como Handy para dictado en persa.
- Archivado y búsqueda de contenido audiovisual en persa: la transcripción con timestamps permite indexar programas de radio, pódcast o vídeo y habilitar búsqueda por texto.
- Generación de actas y resúmenes de reuniones: la salida de texto del ASR sirve como entrada a un LLM posterior para resumir conversaciones en persa.
- Sistemas de atención al cliente con grabaciones: transcripción por lotes de llamadas en persa para análisis de calidad y cumplimiento, ejecutada en servidores sin GPU.
- Investigación en ASR para persa: punto de partida cuantizado y ligero para experimentos de evaluación o comparación de pipelines con `whisper.cpp`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las únicas métricas aportadas son las de segmentación y alucinación de la versión v6 del modelo base: 88 % de segmentos que terminan en límites de frase (frente al 12 % de la v5), longitud mediana de segmento de 6,3 s y 1 % de alucinaciones sobre audio no vocal en modo timestamp.

## Requisitos de hardware

- VRAM estimada: no aplica en CPU; en GPU, los pesos `q8_0` (~874 MB) y `q5_0` (~574 MB) caben holgadamente en cualquier GPU con 2 GB o más de memoria.
- GPU recomendadas: cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090) puede ejecutar el modelo, aunque el formato GGML está optimizado para CPU; no se especifican requisitos mínimos.
- Cabe en GPU consumer: sí, en todas las gamas actuales; también funciona sin GPU.
- Opciones de despliegue: `whisper.cpp` (`whisper-cli`), aplicaciones de escritorio compatibles con GGML como Handy y AutoSubs. No se documenta soporte para vLLM, TGI, Ollama ni llama.cpp.
- Latencia y throughput estimados: no disponibles en la información proporcionada; la model card solo indica que `q5_0` es "más pequeño y rápido en CPU" que `q8_0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ferkapola/whisper-large-v3-turbo-persian-v6-ggml` (este) | no disponible | no disponible | v6: 88 % segmentos en límites de frase, 1 % alucinaciones | CC-BY-4.0 | Hugging Face, GGML para whisper.cpp |
| `givia/whisper-large-v3-turbo-persian` (base) | no disponible | no disponible | mismas métricas v6 (es el origen) | CC-BY-4.0 | Hugging Face |
| Whisper Large v3 Turbo original (OpenAI) | no disponible en la información | no disponible | no disponible en la información | no disponible en la información | no disponible en la información |

La comparación se limita al modelo base del que deriva, ya que no se han proporcionado datos de otros modelos comparables.

## Limitaciones y advertencias

- El modelo está ajustado únicamente para persa (fa); no se garantiza un rendimiento correcto en otros idiomas.
- El repositorio es una cuantización comunitaria sin evaluación propia publicada; las métricas citadas proceden de las notas de la versión v6 del modelo base.
- La cuantización `q5_0` introduce una pérdida de calidad mínima según el autor, pero no se cuantifica numéricamente.
- Riesgo de alucinación en audio no vocal: la v6 lo reduce al 1 % en modo timestamp, pero no lo elimina.
- Licencia CC-BY-4.0: permite uso comercial con atribución obligatoria a `givia` como autor del entrenamiento y a `ferkapola` por la cuantización.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- No se documentan sesgos específicos ni limitaciones de contexto más allá de las propias de Whisper.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ferkapola/whisper-large-v3-turbo-persian-v6-ggml
- Modelo base: https://huggingface.co/givia/whisper-large-v3-turbo-persian
- Perfil del autor del modelo base: https://huggingface.co/givia
- whisper.cpp: https://github.com/ggml-org/whisper.cpp
