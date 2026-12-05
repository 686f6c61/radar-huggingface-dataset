# coffeecatai/whisper-small-gguf

## Resumen

whisper-small-gguf es una conversion a formato GGUF del modelo de reconocimiento automatico del habla (ASR) openai/whisper-small, publicada por el usuario coffeecatai. El modelo original de OpenAI es un transformer encoder-decoder entrenado para transcripcion y traduccion de audio a texto, con aproximadamente 244 millones de parametros. Esta version no introduce cambios en los pesos ni en el entrenamiento: es un empaquetado del checkpoint original en un formato optimizado para inferencia local con la familia de herramientas GGUF.

La relevancia de esta publicacion es practica: permite ejecutar whisper-small en entornos con recursos limitados mediante runtimes compatibles con GGUF (por ejemplo llama.cpp con soporte de audio, o bindings especificos), sin depender de PyTorch ni de la infraestructura de Transformers. Al tratarse de una cuantizacion Q8_0, el modelo conserva una precision numerica alta respecto al original y reduce el espacio en disco.

Se trata, sin embargo, de un repositorio con muy poca traccion (0 descargas, 0 likes en el momento de la consulta) y una model card minima que no aporta detalles sobre el proceso de conversion, los parametros exactos de cuantizacion ni los resultados de validacion. Cualquier uso en produccion deberia acompanarse de una evaluacion propia del modelo convertido frente al original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | ~244 millones (whisper-small) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s en Whisper original) |
| Tipos de cuantizacion | Q8_0 |
| Idiomas soportados | no disponible en la model card (Whisper original soporta multilingue) |
| Licencia | MIT |
| Formato de pesos | GGUF (archivo whisper-small-Q8_0.gguf, comprimido con zstd como .zst) |

## Arquitectura y entrenamiento

El modelo base, openai/whisper-small, es un transformer encoder-decoder con atencion estandar, disenado para tareas de ASR. El encoder procesa espectrogramas mel de audio y el decoder genera la transcripcion de forma autoregresiva. Whisper fue entrenado por OpenAI sobre una gran coleccion de audio y texto supervisado multilingue, con tareas mixtas de transcripcion, traduccion al ingles y deteccion de idioma. Los detalles exactos de composicion del dataset y numero de tokens no se recogen en la informacion disponible.

Esta publicacion concreta no reentrena ni ajusta el modelo: solo convierte los pesos a GGUF con cuantizacion Q8_0. No hay informacion en la model card sobre el script de conversion, la version de las herramientas empleadas ni verificaciones de equivalencia numerica frente al original. Tampoco se documenta si se han preservado todos los tensores necesarios para las tareas multilingues del modelo original.

## Capacidades

- Transcripcion de audio a texto en multiples idiomas (heredadas de whisper-small; la lista exacta no se detalla en la model card).
- Traduccion de audio a texto en ingles, tal como soporta el modelo base.
- Deteccion de idioma a partir del audio.
- Procesamiento de segmentos de audio de hasta 30 segundos en la arquitectura original de Whisper.
- Inferencia local sin dependencia de PyTorch, al estar en formato GGUF.
- No se documenta soporte de tool calling, function calling, agentes ni modos de razonamiento extendido (no aplica a un modelo ASR).
- No se documenta soporte de vision ni audio adicional mas alla del propio ASR.

## Casos de uso

- Transcripcion de reuniones y notas de voz: whisper-small es adecuado para generar actas automaticas de conversaciones cortas o segmentadas en bloques de hasta 30 segundos, con la ventaja de ejecutarse en local gracias al formato GGUF.
- Subtitulado de videos en entornos sin GPU dedicada: la cuantizacion Q8_0 reduce el peso del modelo a unos pocos cientos de MB, lo que permite generar subtitulos en estaciones de trabajo convencionales.
- Prototipado de asistentes de voz: integracion en pipelines de captura de audio y transcripcion en tiempo casi real para validar flujos de producto antes de invertir en modelos mayores.
- Procesamiento por lotes de archivos de audio en servidores modestos: al no requerir PyTorch, el despliegue con runtimes GGUF simplifica la imagen de contenedor y reduce dependencias.
- Investigacion y docencia: util para experimentar con tecnicas de cuantizacion y comparar la calidad del modelo GGUF frente al checkpoint original de OpenAI.
- Traduccion de contenido hablado a ingles: uso del modo de traduccion de Whisper para generar versiones en ingles de audio en otros idiomas.
- Sistemas de transcripcion offline en dispositivos con almacenamiento limitado, aprovechando el tamano reducido del archivo Q8_0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de WER (word error rate), comparaciones con el modelo original ni validaciones de la cuantizacion Q8_0.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,3-0,5 GB en Q8_0 para el modelo en si, mas memoria para buffers de audio y runtime; cifras orientativas, no verificadas en la model card.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) puede ejecutar whisper-small con holgura; tambien es viable en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 2 GB o mas de VRAM; tambien en CPU con rendimiento aceptable para audio corto.
- Opciones de despliegue: runtimes compatibles con GGUF con soporte de audio (por ejemplo llama.cpp con extensiones de audio o bindings especificos); no se documentan opciones como vLLM, TGI u Ollama para este repositorio concreto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| coffeecatai/whisper-small-gguf | ~244 M | no disponible | GGUF (Q8_0) | MIT | Hugging Face (0 descargas) |
| openai/whisper-small | ~244 M | ventana de audio de 30 s | safetensors / PyTorch | MIT | Hugging Face (oficial) |
| openai/whisper-base | ~74 M | ventana de audio de 30 s | safetensors / PyTorch | MIT | Hugging Face (oficial) |
| openai/whisper-medium | ~769 M | ventana de audio de 30 s | safetensors / PyTorch | MIT | Hugging Face (oficial) |

La comparativa se limita a la familia Whisper porque no se dispone de datos de rendimiento de esta conversion que permitan contrastarla con alternativas de otros autores.

## Limitaciones y advertencias

- Repositorio con muy poca validacion: 0 descargas y 0 likes en el momento de la consulta, sin evidencia de pruebas de calidad.
- La model card no documenta el proceso de conversion ni verificaciones de equivalencia con el modelo original; existe riesgo de diferencias sutiles en la salida.
- Los archivos superiores a 1 MB estan comprimidos con zstd (.zst) y deben descomprimirse antes de su uso; un paso adicional que puede provocar errores si se ignora.
- Whisper-small, como modelo ASR, puede presentar errores de transcripcion en audio con ruido, acentos marcados o vocabulario tecnico; no se han publicado tasas de error para esta conversion.
- No hay informacion sobre sesgos especificos del modelo convertido; el modelo base de OpenAI puede heredar sesgos presentes en sus datos de entrenamiento.
- La licencia MIT permite uso comercial, pero conviene revisar el archivo NOTICE y las condiciones del modelo original de OpenAI.
- No se documenta el soporte multilingue efectivo de esta conversion concreta; la lista de idiomas figura como no disponible.
- No apto para tareas de razonamiento, generacion de codigo o agentes: es un modelo especializado en ASR.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/coffeecatai/whisper-small-gguf
- Modelo base: https://huggingface.co/openai/whisper-small
- Repositorio de OpenAI Whisper (codigo): https://github.com/openai/whisper
- Paper de Whisper: https://arxiv.org/abs/2212.04356
