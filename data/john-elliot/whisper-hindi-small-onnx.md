# John-Elliot/whisper-hindi-small-onnx

## Resumen

Whisper Hindi small (ONNX) es una conversion al formato ONNX del modelo de reconocimiento automatico del habla (ASR) vasista22/whisper-hindi-small, desarrollado originalmente por el SPRING Lab del IIT Madras. El modelo se basa en la arquitectura Whisper small de OpenAI (transformer encoder-decoder) y esta especializado en transcripcion de audio en hindi. Esta publicacion, a cargo de John-Elliot, no reentrena el modelo: unicamente lo convierte a ONNX con cuantizacion q8 para su ejecucion en el navegador mediante transformers.js.

La relevancia de esta version radica en su orientacion a inferencia local en el cliente: al estar cuantizada a 8 bits y empaquetada en ONNX, permite transcribir audio en hindi directamente en el navegador sin depender de un servidor, con un tamano de repositorio de aproximadamente 0,3 GB. Incluye las cross-attentions necesarias para generar marcas de tiempo a nivel de palabra.

Se trata de un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, pensado para desarrolladores que necesiten ASR en hindi dentro de aplicaciones web. La ficha se limita a los datos disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small) |
| Parametros totales | no disponible (la variante Whisper small ronda los 244 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio tipica de Whisper: 30 s por segmento, no confirmado en la fuente) |
| Tipos de cuantizacion | q8 (cuantizacion a 8 bits en ONNX) |
| Idiomas soportados | hindi (hi) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (con cross-attentions para timestamps a nivel de palabra) |

## Arquitectura y entrenamiento

El modelo subyacente es vasista22/whisper-hindi-small, un ajuste fino del Whisper small de OpenAI realizado por el SPRING Lab del IIT Madras y especializado en hindi. La arquitectura es la estandar de Whisper: un encoder-decoder transformer que procesa espectrogramas de audio mel y genera transcripciones de forma autorregresiva. La version publicada aqui es una conversion a ONNX con cuantizacion q8, conservando las cross-attentions para permitir la extraccion de marcas de tiempo por palabra.

No se dispone en la informacion proporcionada de detalles sobre el volumen de datos de entrenamiento, la composicion del corpus, ni sobre si se aplicaron tecnicas de RLHF o ajuste supervisado adicionales mas alla del fine-tuning original del modelo base. La conversion a ONNX no modifica los pesos mas alla de la cuantizacion; el merito del entrenamiento corresponde integramente a los autores originales.

## Capacidades

- Reconocimiento automatico del habla (ASR) en hindi.
- Generacion de marcas de tiempo a nivel de palabra gracias a las cross-attentions incluidas en la conversion.
- Ejecucion en el navegador mediante transformers.js, sin backend.
- Inferencia local en el cliente con pesos cuantizados a 8 bits.
- No se documentan capacidades de traduccion, tool calling, agentes ni multimodalidad mas alla del audio de entrada.

## Casos de uso

- Transcripcion de audio en hindi en aplicaciones web: el modelo se ejecuta en el navegador con transformers.js, de modo que el audio del usuario no abandona el dispositivo, lo que resulta adecuado para aplicaciones con requisitos de privacidad.
- Subtitulado de video en hindi: las cross-attentions permiten generar timestamps por palabra, utiles para alinear subtitulos con el audio.
- Busqueda por voz en hindi: transcripcion en cliente de consultas habladas para alimentar un buscador o un asistente sin enviar audio a un servidor.
- Accesibilidad: dictado y conversion de voz a texto para usuarios de hindi en herramientas web, aprovechando que el modelo cabe en un repositorio de 0,3 GB y se ejecuta localmente.
- Notas de reunion o clases: transcripcion de grabaciones cortas en hindi con marcas temporales para revisar fragmentos concretos.
- Prototipado rapido de ASR en hindi: al estar en ONNX y ser compatible con transformers.js, sirve para validar una interfaz de transcripcion sin desplegar infraestructura de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al ejecutarse en ONNX q8 dentro del navegador, el consumo depende del dispositivo del cliente y no de una GPU de servidor.
- GPU recomendadas: no disponible; el modelo esta pensado para ejecucion en cliente (CPU o GPU integrada del navegador).
- Compatibilidad con GPU de consumo: no disponible; no se documentan requisitos de A100, H100 ni RTX.
- Opciones de despliegue: transformers.js (navegador); otras opciones no documentadas en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| John-Elliot/whisper-hindi-small-onnx | no disponible | no disponible | hindi | Apache-2.0 | ONNX q8 |
| vasista22/whisper-hindi-small (modelo base) | no disponible | no disponible | hindi | Apache-2.0 | safetensors (no confirmado) |
| Whisper small (OpenAI) | no disponible en la fuente | no disponible | multilingue | MIT (no confirmado en la fuente) | varios |

No se dispone de datos de rendimiento comparado en la informacion proporcionada; la comparativa se limita a licencia, idioma y formato.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en hindi; no se garantiza un comportamiento correcto en otros idiomas.
- La cuantizacion q8 puede introducir una ligera perdida de precision frente al modelo base en punto flotante.
- Riesgo de alucinacion y de transcripciones inexactas en audio con ruido, acentos marcados o vocabulario tecnico, comun en modelos ASR.
- No se documentan sesgos especificos; al derivar de un corpus de entrenamiento no descrito en la fuente, no puede evaluarse su cobertura dialectal.
- Licencia Apache-2.0: permite uso comercial, pero conviene conservar la atribucion a los autores originales (SPRING Lab, IIT Madras) y al autor de la conversion.
- Repositorio con cero descargas y cero likes: sin validacion comunitaria documentada; conviene probarlo antes de usarlo en produccion.
- No se documentan requisitos de hardware, latencia ni limites de longitud de audio mas alla de los propios de Whisper.

## Enlaces

- Hugging Face: https://huggingface.co/John-Elliot/whisper-hindi-small-onnx
- Modelo base: https://huggingface.co/vasista22/whisper-hindi-small
