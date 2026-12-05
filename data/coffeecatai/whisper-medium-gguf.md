# coffeecatai/whisper-medium-gguf

## Resumen

Whisper medium en formato GGUF es una conversion del modelo de reconocimiento automatico del habla (ASR) `openai/whisper-medium` de OpenAI al formato GGUF, publicada por el usuario coffeecatai. El objetivo es permitir la ejecucion del modelo en herramientas que consumen GGUF, como whisper.cpp o llama.cpp, sin necesidad de disponer del checkpoint original en formato PyTorch. El repositorio contiene un unico archivo cuantizado en Q8_0, `whisper-medium-Q8_0.gguf`, que se distribuye comprimido con zstd.

Whisper medium es un modelo encoder-decoder de tipo transformer, entrenado por OpenAI para transcripcion y traduccion de voz a texto, con aproximadamente 769 millones de parametros y una ventana de audio de 30 segundos por inferencia. Esta publicacion no introduce cambios en los pesos ni en el entrenamiento: es una conversion de formato de un modelo ya existente, por lo que sus capacidades y limitaciones son las del modelo original.

La relevancia de esta ficha es practica: ofrece una ruta de despliegue local y ligera del modelo en entornos con recursos limitados, a costa de una cuantizacion de 8 bits y de la ausencia de documentacion adicional por parte del autor de la conversion. El repositorio tiene un tamano de 0,8 GB y, en el momento de la consulta, no registra descargas ni interacciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | aproximadamente 769 millones (modelo base `openai/whisper-medium`); no confirmado en la model card de la conversion |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | Q8_0 (unico archivo publicado) |
| Idiomas soportados | no disponible en la informacion proporcionada (el modelo base es multilingue) |
| Licencia | MIT |
| Formato de pesos | GGUF, distribuido comprimido con zstd (`.gguf.zst`) |

## Arquitectura y entrenamiento

La conversion conserva la arquitectura del modelo base: un transformer encoder-decoder con atencion multi-cabeza, disenado para recibir espectrogramas log-Mel de audio y generar tokens de texto. Whisper medium se entreno originalmente con un corpus multitarea y multilingue de audio supervisado, combinando transcripcion, traduccion al ingles y prediccion de marcas temporales. No se dispone de informacion en la model card sobre el proceso de conversion, la herramienta empleada ni verificaciones de fidelidad respecto al checkpoint original.

El unico detalle tecnico documentado por el autor es la cuantizacion Q8_0 y la compresion zstd de los archivos de mas de 1 MB, que deben descomprimirse antes de su uso. No se documentan cambios en los pesos, fine-tuning adicional, RLHF ni innovaciones de decodificacion.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) heredado de Whisper medium.
- Traduccion de voz a texto hacia ingles, segun las capacidades del modelo base.
- Deteccion de idioma y transcripcion multilingue, segun el modelo base; no verificado en esta conversion.
- Prediccion de marcas temporales a nivel de segmento, segun el modelo base.
- Ejecucion en inferencia local mediante runtimes compatibles con GGUF.
- No se documentan capacidades de tool calling, agentes, vision ni audio generativo.

## Casos de uso

- Transcripcion local de reuniones y entrevistas: el modelo puede procesar audio en segmentos de hasta 30 segundos y generar transcripciones sin enviar datos a servicios externos, lo que resulta adecuado para entornos con requisitos de privacidad.
- Subtitulado de video: la salida con marcas temporales del modelo base permite generar subtitulos alineados con el audio en pipelines de postproduccion.
- Prototipado en aplicaciones de escritorio: al estar en GGUF, se integra en herramientas ligeras como whisper.cpp, lo que facilita pruebas rapidas en portatiles sin GPU dedicada.
- Indexacion y busqueda de archivos de audio: la transcripcion permite convertir grabaciones en texto indexable para busqueda semantica o sistemas de gestion documental.
- Asistentes de accesibilidad: transcripcion en tiempo casi real de conversaciones para personas con discapacidad auditiva, ejecutada en local.
- Analisis de llamadas de atencion al cliente: transcripcion por lotes de grabaciones para extraer metricas y patrones, con el modelo desplegado en infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q8_0 ocupa aproximadamente 0,8 GB comprimido; el modelo descomprimido requiere del orden de 1 GB o algo mas en memoria, segun el runtime.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para el modelo en Q8_0; tambien es viable en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: whisper.cpp, llama.cpp y otros runtimes compatibles con GGUF; requiere descomprimir el archivo `.zst` antes de cargarlo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Observaciones |
|---|---|---|---|---|
| coffeecatai/whisper-medium-gguf | aprox. 769 M (heredado) | GGUF Q8_0 | MIT | Conversion no oficial, sin benchmarks publicados |
| openai/whisper-medium | aprox. 769 M | PyTorch (safetensors/bin) | MIT | Modelo original, requiere framework de inferencia |
| openai/whisper-small | aprox. 244 M | PyTorch | MIT | Menor precision y menor coste computacional |
| openai/whisper-large-v3 | aprox. 1550 M | PyTorch | MIT | Mayor precision, requiere mas recursos |

No se dispone de datos de rendimiento comparativo para esta conversion concreta.

## Limitaciones y advertencias

- Conversion no oficial: no hay documentacion sobre el proceso de conversion ni verificacion de fidelidad respecto al checkpoint original.
- Cuantizacion Q8_0: puede introducir una degradacion menor de la precision respecto al modelo en precision completa; no cuantificada en la informacion disponible.
- Compresion zstd: los archivos deben descomprimirse antes de su uso, lo que anade un paso operativo.
- Sesgos y alucinaciones: hereda los sesgos del corpus de entrenamiento de Whisper y el riesgo de transcripciones incorrectas en audio ruidoso, con acentos marcados o en idiomas de bajos recursos.
- Limitacion de contexto: el modelo base procesa ventanas de 30 segundos; audios mas largos requieren segmentacion manual.
- Licencia MIT: permite uso comercial, pero conviene revisar el archivo `NOTICE` del repositorio por si incluye atribuciones adicionales.
- Sin senales de adopcion: cero descargas y cero likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/coffeecatai/whisper-medium-gguf
- Modelo base: https://huggingface.co/openai/whisper-medium
