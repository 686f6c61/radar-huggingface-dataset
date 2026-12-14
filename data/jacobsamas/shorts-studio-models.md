# jacobsamas/shorts-studio-models

## Resumen

`jacobsamas/shorts-studio-models` es un repositorio de modelos de reconocimiento automatico del habla (ASR) para siete idiomas de la India, empaquetados en formato ggml de 8 bits (q8_0) para su uso con whisper.cpp. No se trata de un modelo entrenado desde cero ni de una familia nueva: cada fichero es una conversion de formato de un modelo Whisper original ya publicado, realizada por el autor del repositorio para integrar subtitulos automaticos offline en la aplicacion Shorts Studio.

Los modelos subyacentes son variantes de OpenAI Whisper de tamano *small* (excepto el de bengali, basado en *medium*) afinadas por el SPRING Lab del IIT Madras (usuario `vasista22`) para hindi, tamil, telugu, kannada y gujarati, por `vrclc` para malayalam y por `bengaliAI` para bengali. La relevancia practica del repositorio es la distribucion: al estar en ggml q8_0, los ficheros se ejecutan en CPU sin necesidad de GPU ni de conexion a internet, lo que facilita el despliegue en dispositivos modestos.

El repositorio ocupa 2,7 GB y no registra descargas ni interacciones en el momento de la consulta. Su valor esta en la curacion y el empaquetado, no en una contribucion arquitectonica o de entrenamiento propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper de OpenAI) |
| Parametros totales | ~244 M (variantes *small*); ~769 M (bengali, *medium*) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio por ventana (ventana nativa de Whisper) |
| Tipos de cuantizacion | q8_0 (8 bits) en formato ggml |
| Idiomas soportados | hindi, tamil, telugu, kannada, gujarati, malayalam, bengali |
| Licencia | Apache-2.0 |
| Formato de pesos | ggml (`.bin`), para whisper.cpp; el repositorio tambien incluye la etiqueta onnx |

## Arquitectura y entrenamiento

Cada fichero corresponde a la arquitectura Whisper original: un transformer encoder-decoder con atencion completa, entrenado por OpenAI para transcripcion y traduccion de voz, con espectrogramas Mel como entrada y ventanas de 30 segundos. Los modelos *small* tienen 12 capas de encoder y 12 de decoder con 768 dimensiones de modelo; el *medium* de bengali tiene 24 capas en cada bloque y 1024 dimensiones.

El autor del repositorio no ha entrenado ni afinado nada: la model card indica explicitamente que "nothing here was retrained" y que cada fichero es una conversion de formato del modelo original. El afinamiento para cada idioma lo realizaron los equipos originales (SPRING Lab del IIT Madras para cinco idiomas, `vrclc` para malayalam y `bengaliAI` para bengali) partiendo de los pesos de OpenAI Whisper. No se dispone de informacion sobre volumen de datos de afinamiento, composicion del corpus ni uso de tecnicas de RLHF o DPO en la informacion proporcionada.

La innovacion tecnica del repositorio es la conversion a ggml q8_0, que reduce el peso de los ficheros y permite inferencia en CPU con whisper.cpp, sin dependencias de CUDA ni de frameworks de deep learning completos.

## Capacidades

- Transcripcion de voz a texto (speech-to-text) en siete idiomas de la India: hindi, tamil, telugu, kannada, gujarati, malayalam y bengali.
- Generacion de subtitulos con marcas de tiempo, apta para postproduccion de video.
- Ejecucion offline en CPU mediante whisper.cpp, sin GPU ni conexion de red.
- Un modelo por idioma, lo que evita confusiones entre lenguas y simplifica el enrutado en produccion.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No dispone de modo thinking, vision, audio adicional ni capacidades de agente.
- No traduce: la salida es transcripcion en el idioma de entrada (Whisper base soporta traduccion, pero no se documenta su uso en este empaquetado).
- Capacidad multilingue limitada a los siete idiomas listados; no se garantiza comportamiento en otros.

## Casos de uso

- Generacion de subtitulos para videos cortos: Shorts Studio puede transcribir audio en hindi, tamil o bengali y producir subtitulos con marcas de tiempo usando whisper.cpp en local, sin coste por API ni envio de audio a terceros.
- Postproduccion offline en estudios pequenos: el modelo q8_0 corre en CPU, de modo que un editor puede subtitular material en varias lenguas indias en un portatil sin GPU dedicada.
- Archivado y busqueda de contenido audiovisual: transcribir un catalogo de videos en tamil o telugu permite indexar y buscar por texto dentro de la biblioteca.
- Accesibilidad para audiencias sordas: generar subtitulos en lenguas regionales de la India para contenido educativo o divulgativo que de otro modo no tendria transcripcion.
- Herramientas de creacion de contenido para creadores regionales: un creador que publica en kannada o malayalam puede automatizar los subtitulos de sus videos con un unico binario y sin infraestructura en la nube.
- Investigacion en ASR de bajos recursos: el repositorio sirve como punto de partida reproducible para comparar el rendimiento de las variantes *small* y *medium* en lenguas indias, ya que los pesos originales estan enlazados.
- Prototipado rapido de pipelines de voz: al estar en ggml, se integra en scripts de linea de comandos y en aplicaciones de escritorio sin necesidad de Python ni de dependencias pesadas.
- Transcripcion de entrevistas o reuniones en hindi o gujarati: el modelo *small* ofrece un equilibrio razonable entre velocidad y precision para audio de voz clara en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas WER, MMLU ni comparativas numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada: no aplica en el formato distribuido; los ficheros ggml q8_0 estan pensados para inferencia en CPU. Como referencia, un Whisper *small* en q8_0 ocupa del orden de 250-300 MB y un *medium* en q8_0 del orden de 800 MB-1 GB.
- GPU recomendadas: no son necesarias. Si se desea aceleracion, whisper.cpp admite CUDA y Metal, y funcionaria en RTX 3060/4090, A100 o H100, aunque el modelo es demasiado pequeno para aprovecharlas.
- Cabe en cualquier GPU de consumo e incluso en Raspberry Pi y moviles de gama media, al estar orientado a CPU.
- Opciones de despliegue: whisper.cpp (formato nativo), y conversiones adicionales a otros runners compatibles con ggml. El repositorio tambien etiqueta onnx, aunque no se detalla que ficheros ONNX incluye.
- Latencia y throughput: no disponibles. En CPU, un Whisper *small* q8_0 suele transcribir audio en tiempo real o mas rapido en procesadores modernos, pero no hay mediciones publicadas para estos ficheros concretos.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| shorts-studio-models (este repo) | ~244 M / ~769 M | 7 lenguas indias | 30 s de audio | Apache-2.0 | ggml q8_0 |
| OpenAI Whisper small | ~244 M | ~99 idiomas | 30 s de audio | MIT | safetensors, ggml |
| OpenAI Whisper medium | ~769 M | ~99 idiomas | 30 s de audio | MIT | safetensors, ggml |
| vasista22/whisper-hindi-small | ~244 M | hindi | 30 s de audio | Apache-2.0 | safetensors |

La diferencia frente a Whisper original es el afinamiento especifico por lengua india y el empaquetado q8_0 listo para whisper.cpp. Frente a los modelos `vasista22` originales, este repositorio solo cambia el formato y agrupa siete idiomas en un unico artefacto.

## Limitaciones y advertencias

- No es un modelo nuevo: cualquier limitacion de los modelos originales (sesgos del corpus de afinamiento, errores en audio con ruido o acentos no representados) se hereda sin cambios.
- Riesgo de alucinacion en pasajes de silencio o ruido: Whisper tiende a inventar texto cuando no hay habla clara; conviene aplicar umbrales de confianza y deteccion de silencio.
- Cobertura limitada a siete idiomas; no se garantiza calidad en otras lenguas ni en code-switching entre hindi e ingles, frecuente en contenido real.
- El modelo de bengali es *medium*, mas pesado y lento en CPU que el resto de variantes *small*.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia de cada modelo original enlazado (todos Apache-2.0 segun la model card) y la de OpenAI Whisper (MIT) para los pesos base.
- El repositorio no registra descargas ni validacion de la comunidad; no hay evidencia publica de calidad en produccion.
- El autor no documenta el proceso de conversion ni incluye scripts reproducibles en la informacion disponible.
- No se dispone de informacion sobre el rendimiento en audio de mas de 30 segundos: whisper.cpp segmenta automaticamente, pero la calidad en audios largos depende de esa segmentacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jacobsamas/shorts-studio-models
- Modelo original hindi: https://huggingface.co/vasista22/whisper-hindi-small
- Modelo original tamil: https://huggingface.co/vasista22/whisper-tamil-small
- Modelo original telugu: https://huggingface.co/vasista22/whisper-telugu-small
- Modelo original kannada: https://huggingface.co/vasista22/whisper-kannada-small
- Modelo original gujarati: https://huggingface.co/vasista22/whisper-gujarati-small
- Modelo original malayalam: https://huggingface.co/vrclc/Whisper-small-Malayalam
- Modelo original bengali: https://huggingface.co/bengaliAI/tugstugi_bengaliai-asr_whisper-medium
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- whisper.cpp: https://github.com/ggerganov/whisper.cpp
