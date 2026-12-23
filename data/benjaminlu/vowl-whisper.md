# BenjaminLu/vowl-whisper

## Resumen

vowl-whisper es un repositorio de copia fijada (pinned mirror) publicado por el usuario BenjaminLu que empaqueta el modelo de reconocimiento automatico del habla OpenAI Whisper large-v3 turbo convertido a Core ML para su uso con WhisperKit. No es un modelo entrenado por el autor: el contenido es una copia sin modificar de la conversion de Argmax (whisperkit-coreml) junto con los ficheros de tokenizador de openai/whisper-large-v3, con el objetivo de que la aplicacion Boxvox disponga de una fuente estable de descarga en su primer arranque.

El interes practico del repositorio es de disponibilidad y reproducibilidad: fija commits concretos de las fuentes originales para evitar que cambios o retiradas en otros repositorios rompan la aplicacion. El modelo subyacente, Whisper large-v3 turbo, es un transformer encoder-decoder para transcripcion y traduccion de voz, con unos 809 millones de parametros y una ventana de audio de 30 segundos por chunk.

Al estar orientado a Core ML y WhisperKit, su despliegue natural es en dispositivos Apple (macOS, iOS) con aceleracion por Neural Engine o GPU Metal, y no en stacks de servidor basados en PyTorch o CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3 turbo) convertido a Core ML |
| Parametros totales | Aproximadamente 809 millones (heredados de whisper-large-v3-turbo; no se indica en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos por chunk (heredada de Whisper); no se indica en la model card |
| Tipos de cuantizacion | No disponible (la model card no detalla precisiones del paquete Core ML) |
| Idiomas soportados | No disponible en la model card; Whisper large-v3 turbo cubre multitud de idiomas segun OpenAI |
| Licencia | MIT (modelo y conversion Core ML); tokenizador bajo Apache 2.0 |
| Formato de pesos | Paquete Core ML para WhisperKit (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper large-v3 turbo de OpenAI, un transformer encoder-decoder disenado para reconocimiento automatico del habla y traduccion de voz. La variante turbo reduce el numero de capas del decoder respecto a large-v3 para acelerar la inferencia manteniendo el encoder de large-v3. No se ha realizado ningun entrenamiento adicional en este repositorio: la model card indica explicitamente que ningun fichero fue modificado y que todo el credito corresponde a OpenAI (modelo) y a Argmax (conversion a Core ML).

La conversion a Core ML esta pensada para ejecutarse con WhisperKit en Apple Silicon, aprovechando el Neural Engine y Metal. El repositorio incluye dos carpetas: `openai_whisper-large-v3-v20240930_turbo/` (pesos Core ML copiados de argmaxinc/whisperkit-coreml en el commit `0f63a7800b00dd0226abd051b906c246e1907482`) y `openai_whisper-large-v3-tokenizer/` (tokenizer.json, tokenizer_config.json y config.json copiados de openai/whisper-large-v3 en el commit `06f233fe06e710322aca913c1bc4249a0d71fce1`). No se documentan datos de entrenamiento, procesos de RLHF/DPO ni innovaciones tecnicas propias.

## Capacidades

- Transcripcion de voz a texto (automatic speech recognition) en audio de hasta 30 segundos por chunk, con encadenado para audios mas largos.
- Traduccion de voz a texto en ingles (capacidad heredada de Whisper large-v3 turbo, no detallada en la model card).
- Deteccion de idioma y transcripcion multilingue (heredada de Whisper; la model card no lista idiomas concretos).
- Ejecucion local en dispositivos Apple mediante Core ML y WhisperKit.
- No se documentan capacidades de tool calling, agentes, vision ni audio generativo.

## Casos de uso

- Transcripcion local en aplicaciones macOS/iOS: integracion via WhisperKit para convertir voz en texto sin enviar audio a la nube, aprovechando la aceleracion Core ML en Apple Silicon.
- Subtitulado de video y podcast en escritorio: procesado por chunks de 30 segundos con el paquete Core ML para generar subtitulos sin depender de servicios externos.
- Dictado en aplicaciones de productividad: entrada de voz en editores o notas con latencia baja en dispositivos Apple gracias a la variante turbo.
- Asistentes de voz offline: transcripcion previa a un modulo de comprension o comandos en aplicaciones de escritorio que requieren privacidad.
- Archivado reproducible en pipelines de build: el repositorio sirve como fuente fijada por commit para que el primer arranque de Boxvox descargue siempre los mismos artefactos.
- Evaluacion de ASR en entornos Apple: banco de pruebas para comparar Whisper large-v3 turbo en Core ML frente a otras variantes en hardware de Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de WER, latencia ni comparativas.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 1.6 GB; la inferencia en Core ML depende del dispositivo, pero el tamano del paquete sugiere una huella de memoria del orden de 1-2 GB.
- GPU recomendadas: hardware Apple con Neural Engine o GPU Metal (Apple Silicon M1/M2/M3/M4 y equivalentes en iPhone/iPad); no esta pensado para GPU NVIDIA.
- Cabe en hardware de consumo: si, en equipos Apple Silicon de gama consumer; no aplica a RTX 4090 ni similares por el formato Core ML.
- Opciones de despliegue: WhisperKit (libreria indicada en el repo), Core ML en macOS/iOS. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BenjaminLu/vowl-whisper | ~809 M (heredados) | 30 s de audio por chunk | Core ML (WhisperKit) | MIT | Hugging Face, copia fijada |
| openai/whisper-large-v3-turbo | ~809 M | 30 s de audio por chunk | PyTorch/safetensors | MIT | Hugging Face, oficial |
| argmaxinc/whisperkit-coreml | ~809 M (varias variantes) | 30 s de audio por chunk | Core ML (WhisperKit) | MIT | Hugging Face, fuente original de la conversion |

vowl-whisper no aporta mejoras tecnicas frente a sus fuentes: su diferencia es ser una copia fijada por commit para uso interno de Boxvox.

## Limitaciones y advertencias

- No es un modelo original: cualquier mejora o correccion debe buscarse en openai/whisper-large-v3-turbo o argmaxinc/whisperkit-coreml.
- La model card no documenta idiomas soportados, precisiones de cuantizacion ni metricas de rendimiento; la evaluacion debe hacerse contra las fuentes originales.
- Formato Core ML: no es directamente utilizable en stacks CUDA/PyTorch sin reconversion.
- Riesgo de alucinacion propio de Whisper en audio con ruido, silencios largos o voces superpuestas.
- La licencia MIT del modelo y conversion convive con Apache 2.0 del tokenizador; conviene conservar ambos avisos en redistribuciones.
- El repositorio tiene muy pocas descargas (145) y ningun like, por lo que su mantenimiento y soporte no estan garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/BenjaminLu/vowl-whisper
- Aplicacion Boxvox: https://getboxvox.com
- Conversion Core ML original: https://huggingface.co/argmaxinc/whisperkit-coreml
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Modelo turbo: https://huggingface.co/openai/whisper-large-v3-turbo
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
