# ilsvls/whisper-large-v3-turbo-coreai-pal8-ane

## Resumen

`ilsvls/whisper-large-v3-turbo-coreai-pal8-ane` es un paquete de artefactos de ejecucion para Core AI del modelo de reconocimiento automatico del habla Whisper Large-v3 Turbo de OpenAI, empaquetado especificamente para su ejecucion sobre el Neural Engine (ANE) de Apple Silicon. No se trata de un checkpoint original entrenado por el autor, sino de una conversion del modelo publicado por `mashbox-labs/whisper-large-v3-turbo-coreml-ane`, que a su vez deriva del checkpoint oficial `openai/whisper-large-v3-turbo` (revision `41f01f3f`).

El paquete contiene programas `.aimodel` compilados (encoder para ventanas de audio de 10, 20 y 30 segundos, y decoders para distintas formas de batch de tokens), cada uno con su programa `main.mlirb` y metadatos. El sufijo PAL8 hace referencia al esquema de paletizacion/cuantizacion de pesos empleado en la conversion a 8 bits, orientado a reducir el peso en memoria y acelerar la inferencia en el ANE.

Su relevancia es practica: permite ejecutar un modelo Whisper grande en hardware de consumo Apple (Mac con chip M-series) sin depender de la nube, con licencia MIT y un tamano de repositorio de 3,9 GB. El modelo no es cargable mediante `transformers.from_pretrained`; requiere el runtime Core AI de Apple en macOS sobre hardware compatible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) convertido a Core AI / Core ML para Apple Neural Engine |
| Parametros totales | no disponible (el modelo base Whisper Large-v3 Turbo es la referencia; el paquete no declara el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventanas de audio de 10, 20 y 30 segundos (encoders separados) |
| Tipos de cuantizacion | PAL8 (paletizacion a 8 bits) segun el nombre del paquete |
| Idiomas soportados | no disponible en la informacion proporcionada (Whisper Large-v3 es multilingue, pero el paquete no lo declara) |
| Licencia | MIT |
| Formato de pesos | paquetes `.aimodel` con programa compilado `main.mlirb` y metadatos (no safetensors, no GGUF) |

## Arquitectura y entrenamiento

El artefacto es una conversion de inferencia, no un modelo entrenado por el autor. La arquitectura subyacente es Whisper Large-v3 Turbo de OpenAI, un transformer encoder-decoder para reconocimiento automatico del habla. La conversion separa el encoder en tres programas (`encoder10`, `encoder20`, `encoder30`) para ventanas de audio de 10, 20 y 30 segundos, y genera varios decoders para las formas de batch de tokens soportadas. Cada paquete `.aimodel` incluye el programa compilado `main.mlirb` y metadatos asociados.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni procesos de RLHF o DPO en la informacion proporcionada; esos detalles corresponden al modelo original de OpenAI y no se reproducen aqui. La innovacion tecnica del paquete es la compilacion para el Apple Neural Engine con cuantizacion PAL8, que busca ejecutar el modelo en el acelerador neuronal de Apple Silicon en lugar de CPU o GPU. El paquete Core ML equivalente se publica por separado en `ilsvls/whisper-large-v3-turbo-coreml-pal8-ane`.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) mediante el pipeline `automatic-speech-recognition`.
- Procesamiento de audio en ventanas de 10, 20 y 30 segundos gracias a los tres encoders incluidos.
- Ejecucion local en el Neural Engine de Apple Silicon, sin dependencia de servicios en la nube.
- Inferencia por lotes de tokens mediante los distintos decoders incluidos.
- Capacidades multilingues: no declaradas en el paquete; dependen del modelo base Whisper Large-v3 Turbo, pero no se confirman en la informacion disponible.
- No se declara soporte de tool calling, agentes ni modos de razonamiento extendido.

## Casos de uso

- Transcripcion local de reuniones en macOS: cargar los paquetes `.aimodel` con el runtime Core AI y procesar el audio en ventanas de 30 segundos, aprovechando el ANE para reducir el consumo energetico frente a CPU.
- Subtitulado offline de video: integrar el encoder de 30 segundos en un pipeline de generacion de subtitulos para contenido grabado, sin enviar audio a terceros.
- Dictado por voz en aplicaciones de escritorio: usar ventanas cortas de 10 o 20 segundos para transcripciones de baja latencia en herramientas nativas de macOS.
- Procesamiento por lotes de archivos de audio en un Mac: recorrer una carpeta de grabaciones y transcribirlas con el decoder adecuado a la forma de batch, sin coste por API.
- Prototipado de asistentes de voz en Apple Silicon: validar la calidad de transcripcion de Whisper Large-v3 Turbo en hardware de consumo antes de decidir un despliegue en servidor.
- Investigacion en privacidad de datos: ejecutar transcripcion sobre material sensible en local, manteniendo el audio dentro del dispositivo.
- Evaluacion comparativa de cuantizacion PAL8: medir la perdida de calidad frente al checkpoint original en tareas de transcripcion concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon con Neural Engine compatible y macOS con el runtime Core AI de Apple.
- VRAM: no disponible; el paquete ocupa 3,9 GB en disco y se ejecuta sobre memoria unificada del sistema Apple Silicon.
- GPU recomendadas: no aplica GPU discreta; el destino es el ANE. Para el modelo base Whisper Large-v3 Turbo en otras plataformas se requieren GPUs como A100, H100 o RTX 4090, pero no es el caso de este paquete.
- Cabe en hardware de consumo Apple (Mac con chip M-series) sujeto a la memoria unificada disponible y a la compatibilidad del runtime.
- Opciones de despliegue: runtime Core AI de Apple exclusivamente; no es compatible con vLLM, llama.cpp, Ollama ni TGI, ni con `transformers.from_pretrained`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ilsvls/whisper-large-v3-turbo-coreai-pal8-ane | no disponible | ventanas de 10/20/30 s | `.aimodel` (Core AI) | MIT | Hugging Face, 54 descargas |
| ilsvls/whisper-large-v3-turbo-coreml-pal8-ane | no disponible | ventanas de 10/20/30 s | Core ML | MIT | Hugging Face |
| mashbox-labs/whisper-large-v3-turbo-coreml-ane | no disponible | no disponible | Core ML | no disponible en la informacion | Hugging Face |
| openai/whisper-large-v3-turbo | no disponible en la informacion | ventanas de 30 s | safetensors (checkpoint original) | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- No es un checkpoint original: es un artefacto de runtime especifico de plataforma y no se puede cargar con `transformers.from_pretrained`.
- Depende del runtime Core AI de Apple y de hardware Apple Silicon compatible; no es portable a Linux, Windows ni GPUs de otros fabricantes.
- La cuantizacion PAL8 puede introducir perdida de precision en la transcripcion frente al checkpoint original; no se documentan metricas de degradacion.
- El paquete no declara los idiomas soportados; la cobertura multilingue debe verificarse empiricamente contra el modelo base.
- No se documentan sesgos, tasa de alucinacion ni comportamiento en audio ruidoso para esta conversion concreta.
- La licencia MIT del paquete no exime de verificar las condiciones del modelo base de OpenAI y de los artefactos intermedios de los que deriva.
- El repositorio tiene muy poca traccion (54 descargas, 0 likes) y no hay evidencia de validacion por terceros; conviene evaluarlo antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ilsvls/whisper-large-v3-turbo-coreai-pal8-ane
- Paquete Core ML equivalente: https://huggingface.co/ilsvls/whisper-large-v3-turbo-coreml-pal8-ane
- Origen de la conversion Core ML: https://huggingface.co/mashbox-labs/whisper-large-v3-turbo-coreml-ane
- Checkpoint original: https://huggingface.co/openai/whisper-large-v3-turbo
