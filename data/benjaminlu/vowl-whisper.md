# BenjaminLu/vowl-whisper

## Resumen

vowl-whisper es un repositorio de Hugging Face mantenido por BenjaminLu que empaqueta una copia fijada (pinned) de Whisper large-v3 turbo de OpenAI, convertida a Core ML para su uso con WhisperKit, junto con los ficheros del tokenizador de Whisper large-v3. No es un modelo entrenado de nuevo: es un snapshot inmutable pensado para que la aplicacion Vowl descargue el modelo de voz en su primer arranque sin depender de que ficheros alojados en otros repositorios cambien o desaparezcan.

El modelo base es openai/whisper-large-v3-turbo, un sistema de reconocimiento automatico del habla (ASR) de tipo encoder-decoder transformer. La version turbo reduce el numero de capas del decoder respecto a large-v3 para acelerar la inferencia manteniendo una calidad cercana. La conversion a Core ML la realiza Argmax (whisperkit-coreml), lo que permite ejecutar la inferencia de forma nativa en el ecosistema Apple (Core ML / Neural Engine).

Su relevancia es de tipo operativo: para desarrolladores que despliegan Vowl o WhisperKit en macOS/iOS, este repositorio garantiza reproducibilidad y disponibilidad del artefacto exacto. Para evaluar el modelo en si, la referencia tecnica es openai/whisper-large-v3-turbo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3 turbo) |
| Parametros totales | no disponible en la informacion proporcionada |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible; artefacto convertido a Core ML para WhisperKit |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | MIT (modelo y conversion Core ML); tokenizador Apache 2.0 |
| Formato de pesos | Core ML (carpeta `openai_whisper-large-v3-v20240930_turbo/`); tokenizador en JSON |
| Tamano del repositorio | 1.6 GB |
| Pipeline | automatic-speech-recognition |
| Libreria | whisperkit |

## Arquitectura y entrenamiento

El artefacto deriva de Whisper large-v3 turbo de OpenAI, un modelo encoder-decoder de tipo transformer disenado para transcripcion y traduccion de voz. La variante turbo reduce el coste computacional del decoder frente a large-v3, lo que acelera la generacion de tokens de texto a partir de la salida del encoder de audio. La conversion a Core ML, realizada por Argmax y publicada en `argmaxinc/whisperkit-coreml` (commit `0f63a7800b00dd0226abd051b906c246e1907482`), traduce los pesos al formato Core ML para ejecucion con WhisperKit.

Los ficheros del tokenizador (`tokenizer.json`, `tokenizer_config.json`, `config.json`) se copian de `openai/whisper-large-v3` en el commit `06f233fe06e710322aca913c1bc4249a0d71fce1`. Segun la model card, ningun fichero ha sido modificado: el repositorio es una copia fiel con fines de fijacion de versiones. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de ajuste (RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) mediante pipeline `automatic-speech-recognition`.
- Ejecucion nativa en el ecosistema Apple a traves de Core ML y WhisperKit (macOS, iOS y plataformas compatibles).
- Traduccion de voz a texto en ingles, heredada de la familia Whisper large-v3 (segun el modelo base; no detallado en la informacion proporcionada).
- Deteccion de idioma y transcripcion multilingue, heredadas de Whisper large-v3 (no detallado en la informacion proporcionada).
- Versionado reproducible: el repositorio fija commits concretos de las fuentes originales, lo que evita cambios inesperados en produccion.
- No se documentan capacidades de tool calling, agentes, vision ni audio generativo.

## Casos de uso

- Transcripcion de reuniones en macOS/iOS: la aplicacion Vowl descarga este snapshot en el primer arranque y transcribe audio localmente con Core ML, sin depender de servicios en la nube ni de que el repositorio original cambie.
- Subtitulado de video en aplicaciones Apple: integracion con WhisperKit para generar subtitulos a partir de pistas de audio en tiempo casi real, aprovechando la aceleracion del Neural Engine.
- Notas de voz a texto en apps de productividad: dictado y conversion de grabaciones a texto estructurado en dispositivos Apple con inferencia local.
- Pipelines de accesibilidad: transcripcion en directo para personas con dificultades auditivas en aplicaciones nativas, con la ventaja de que el modelo es un artefacto fijado y verificable.
- Archivado y busqueda de audio: transcripcion por lotes de grabaciones historicas para indexacion y busqueda textual, usando el formato Core ML en equipos Apple.
- Reproducibilidad en entornos de investigacion: uso del snapshot como referencia estable en experimentos de ASR, garantizando que todos los equipos ejecutan exactamente la misma conversion y tokenizador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 1.6 GB en disco; el consumo en memoria de inferencia no esta detallado en la informacion proporcionada.
- GPU recomendadas: el artefacto esta en formato Core ML, por lo que el hardware objetivo son equipos Apple con Neural Engine (chips de la serie M y A). No se documentan requisitos para GPU NVIDIA.
- Cabe en hardware consumer: si, en equipos Apple compatibles con Core ML/WhisperKit; no se especifican modelos concretos.
- Opciones de despliegue: WhisperKit (libreria declarada), Core ML; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BenjaminLu/vowl-whisper | no disponible | no disponible | Core ML (WhisperKit) | MIT (tokenizador Apache 2.0) | Hugging Face, snapshot fijado |
| openai/whisper-large-v3-turbo | no disponible | no disponible | PyTorch/safetensors | MIT | Hugging Face (modelo base) |
| argmaxinc/whisperkit-coreml | no disponible | no disponible | Core ML | MIT | Hugging Face (fuente de la conversion) |
| openai/whisper-large-v3 | no disponible | no disponible | PyTorch/safetensors | MIT | Hugging Face (fuente del tokenizador) |

La diferencia clave de vowl-whisper frente a sus fuentes no es tecnica sino de empaquetado: fija commits concretos y agrupa modelo y tokenizador en un unico repositorio para consumo reproducible por parte de Vowl.

## Limitaciones y advertencias

- No es un modelo original: cualquier evaluacion de calidad debe hacerse sobre openai/whisper-large-v3-turbo, no sobre este snapshot.
- Los ficheros no han sido modificados; los creditos corresponden a OpenAI (modelo) y Argmax (conversion Core ML).
- El formato Core ML limita el despliegue a entornos compatibles (ecosistema Apple); no es directamente utilizable en stacks basados en PyTorch, vLLM o llama.cpp.
- La licencia MIT del modelo convive con la Apache 2.0 del tokenizador; conviene revisar ambas para uso comercial y redistribucion.
- No se dispone de informacion sobre sesgos, tasas de alucinacion, cobertura de idiomas ni limites de contexto en la documentacion proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada fuera de la aplicacion Vowl.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BenjaminLu/vowl-whisper
- Proyecto Vowl: https://github.com/BenjaminLu/vowl
- Conversion Core ML de origen: https://huggingface.co/argmaxinc/whisperkit-coreml
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Tokenizador de origen: https://huggingface.co/openai/whisper-large-v3
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
