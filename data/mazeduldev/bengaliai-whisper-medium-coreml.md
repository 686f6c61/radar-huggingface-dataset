# mazeduldev/bengaliai-whisper-medium-coreml

## Resumen

`mazeduldev/bengaliai-whisper-medium-coreml` es una conversión a Core ML de un modelo de la familia Whisper de tamano medium, orientada aparentemente a tareas de reconocimiento automatico del habla (ASR) en el contexto de la competicion Bengal AI. El repositorio lo publica el usuario `mazeduldev` en Hugging Face y se distribuye bajo licencia Apache 2.0. Su proposito practico es ejecutar inferencia de audio a texto en el ecosistema de Apple (Core ML), lo que permite desplegar el modelo en dispositivos macOS, iOS y iPadOS sin depender de un servidor externo.

El modelo hereda la arquitectura encoder-decoder transformer de Whisper, pero la model card publicada no incluye ninguna descripcion tecnica, datos de entrenamiento ni resultados de evaluacion. El repositorio tiene cero descargas y cero likes en el momento de la consulta y fue creado el 25 de diciembre de 2026, por lo que debe considerarse un artefacto reciente y sin validacion comunitaria.

Su relevancia es limitada pero concreta: para desarrolladores que necesiten un Whisper medium en formato Core ML y no quieran realizar la conversion por su cuenta, este repositorio ofrece los pesos ya transformados. La ausencia de documentacion obliga a verificar manualmente el contenido del paquete antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (familia Whisper, variante medium) segun el nombre del repositorio; no detallada en la model card |
| Parametros totales | No disponible (el nombre indica variante medium de Whisper, aproximadamente 769 millones, dato no confirmado en la ficha) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (Whisper trabaja con ventanas de audio de 30 segundos, dato no explicitado en la model card) |
| Tipos de cuantizacion | No disponible (formato Core ML; el README no indica precisiones) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (según el nombre del repositorio); no se detalla el empaquetado exacto |

## Arquitectura y entrenamiento

El nombre del repositorio indica que se trata de una variante medium de Whisper convertida a Core ML. Whisper emplea una arquitectura encoder-decoder basada en transformer, con un encoder que procesa representaciones mel-espectrales del audio y un decoder autorregresivo que genera tokens de texto, incluyendo tokens especiales para deteccion de idioma, marcas de tiempo y transcripcion. La model card no aporta ningun detalle sobre la arquitectura efectiva del artefacto publicado.

No hay informacion sobre el proceso de entrenamiento: no se indica el numero de tokens, la composicion del dataset, si hubo ajuste fino sobre el modelo original de OpenAI, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documenta el procedimiento de conversion a Core ML (herramienta utilizada, version de `coremltools`, precision de los pesos ni si se aplico cuantizacion). Cualquier afirmacion sobre innovaciones tecnicas seria especulativa y no esta respaldada por la informacion disponible.

## Capacidades

- Reconocimiento automatico del habla (ASR): transcripcion de audio a texto, capacidad implicita en la familia Whisper segun el nombre del repositorio, no confirmada en la model card.
- Procesamiento de audio en dispositivos Apple mediante Core ML, lo que habilita inferencia local en macOS, iOS e iPadOS.
- Deteccion de idioma y marcas de tiempo: capacidades estandar de Whisper, no verificadas en este artefacto concreto.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas del repositorio esta vacio).
- Capacidades especiales (modo de pensamiento, vision, audio adicional): no disponibles.

## Casos de uso

- Transcripcion de reuniones en local en macOS: el modelo puede ejecutarse con el framework Core ML sin enviar audio a la nube, lo que resulta adecuado para entornos con requisitos de privacidad. Requiere validar antes la calidad de la conversion.
- Subtitulado de video en aplicaciones iOS: al estar en formato Core ML, puede integrarse en una app nativa para generar subtitulos con marcas de tiempo, siempre que se confirme el soporte de timestamps en el artefacto.
- Dictado por voz en aplicaciones de escritorio: el modelo podria alimentar un flujo de captura de voz a texto en macOS mediante `CoreML` y `AVFoundation`, evitando dependencias de red.
- Investigacion en ASR para bengali: el nombre del repositorio sugiere un uso orientado a la competicion Bengal AI; el modelo seria util como punto de partida para experimentos de ajuste fino o evaluacion, aunque la model card no confirma el idioma de entrenamiento.
- Prototipado rapido de pipelines de audio: al estar preconvertido, ahorra el trabajo de conversion desde PyTorch a Core ML, lo que acelera la validacion de ideas en entornos Apple.
- Evaluacion comparativa de despliegue en edge: sirve para medir latencia y consumo de memoria de un Whisper medium en hardware Apple frente a alternativas GGUF o ONNX, como parte de un estudio de viabilidad.
- Transcripcion offline en dispositivos sin conectividad: aplicaciones de campo o entornos aislados donde no hay acceso a APIs de terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Un Whisper medium en precision float16 suele requerir del orden de 1,5 a 2 GB de memoria, pero este dato no esta confirmado para el artefacto Core ML publicado.
- GPU recomendadas: no disponible. Al ser un modelo Core ML, el objetivo natural es el hardware Apple (chips de la serie M y Neural Engine); no se documenta compatibilidad con GPU NVIDIA.
- Cabe en GPU de consumo: no disponible. Es plausible que quepa en GPUs de consumo con 4 GB o mas de VRAM si se exporta a otro formato, pero no hay datos en la ficha.
- Opciones de despliegue: Core ML (formato indicado por el nombre del repositorio). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no son aplicables directamente a Core ML.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mazeduldev/bengaliai-whisper-medium-coreml | No disponible (nombre indica variante medium) | No disponible | Core ML | Apache 2.0 | Hugging Face, 0 descargas |
| openai/whisper-medium | Aproximadamente 769 millones | Ventanas de audio de 30 s | PyTorch / safetensors | MIT (modelo original de OpenAI) | Ampliamente disponible |
| whisper.cpp (variantes GGUF) | Segun variante (tiny a large) | Ventanas de audio de 30 s | GGUF | MIT | Ampliamente disponible |

La comparativa se basa en el nombre del repositorio y en el conocimiento general de la familia Whisper; la model card no proporciona datos que permitan una comparacion cuantitativa de rendimiento frente a estas alternativas.

## Limitaciones y advertencias

- Ausencia total de documentacion: la model card solo contiene la linea de licencia, sin descripcion, ejemplos de uso ni instrucciones de carga.
- Idioma no confirmado: el campo de idiomas esta vacio; no se puede asegurar que el modelo transcriba bengali ni ningun otro idioma concreto.
- Riesgo de alucinacion: los modelos Whisper son conocidos por generar texto plausible en segmentos de silencio o ruido; no hay evaluacion publicada para este artefacto.
- Sesgos: no disponibles; no se documenta la composicion del dataset de entrenamiento ni posibles sesgos de idioma o acento.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar que la conversion respete los terminos del modelo base de OpenAI (MIT) y de cualquier dataset utilizado.
- Sin validacion comunitaria: cero descargas y cero likes; el repositorio no ha sido probado publicamente.
- Compatibilidad: al ser Core ML, el despliegue queda restringido al ecosistema Apple; no es directamente usable en servidores Linux con GPU NVIDIA.
- Riesgo de conversion defectuosa: no se documenta la herramienta ni la precision de la conversion, por lo que la fidelidad respecto al modelo original es incierta.

## Enlaces

- Hugging Face: https://huggingface.co/mazeduldev/bengaliai-whisper-medium-coreml
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
