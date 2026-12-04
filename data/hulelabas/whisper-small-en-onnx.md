# hulelabas/whisper-small.en-onnx

## Resumen

Whisper small.en es un modelo de reconocimiento automatico del habla (ASR) desarrollado originalmente por OpenAI y publicado bajo licencia Apache 2.0. Esta ficha concreta, `hulelabas/whisper-small.en-onnx`, es una conversion a formato ONNX del modelo base `openai/whisper-small.en`, empaquetada para su uso con la libreria transformers.js en entornos JavaScript, incluyendo navegador con aceleracion WebGPU. El repositorio lo mantiene el usuario hulelabas (Human Learning Lab) y es una copia de los ficheros fp32 de la conversion previa de Xenova.

El modelo resuelve el problema de transcripcion de audio a texto en ingles, con un enfoque practico: ejecucion local en el cliente sin necesidad de servidores dedicados. Su relevancia actual radica en que permite desplegar ASR directamente en aplicaciones web o Node.js, eliminando la dependencia de APIs externas y reduciendo la latencia de red.

Arquitectura transformer encoder-decoder (seq2seq) con aproximadamente 244 millones de parametros, entrenada exclusivamente para ingles. El contexto de audio es de 30 segundos por ventana, con una ventana de texto de 448 tokens. El repositorio ocupa 1.0 GB y acumula 33 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | ~244 millones (small) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 30 segundos de audio por ventana; 448 tokens de texto |
| Tipos de cuantizacion | fp32 (los ficheros incluidos); el modelo base admite cuantizaciones adicionales no incluidas en este repo |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Tamano del repositorio | 1.0 GB |
| Libreria | transformers.js |
| Pipeline | automatic-speech-recognition |
| Modelo base | openai/whisper-small.en |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Whisper de OpenAI: un transformer encoder-decoder con atencion multi-cabeza estandar. El encoder procesa espectrogramas mel de 80 canales derivados del audio de entrada, y el decoder genera tokens de texto de forma autorregresiva. La variante `small` cuenta con 12 capas en encoder y decoder, dimensión oculta de 768 y 12 cabezas de atencion, sumando aproximadamente 244 millones de parametros.

Los datos de entrenamiento corresponden al modelo original de OpenAI, que utilizo 680.000 horas de audio supervisado multilingue y multitarea, aunque esta variante `.en` se especializa exclusivamente en ingles. No se dispone de informacion detallada sobre la composicion exacta del dataset ni sobre si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. La conversion a ONNX no modifica los pesos ni el entrenamiento; unicamente transforma el grafo computacional para su ejecucion con ONNX Runtime.

## Capacidades

- Transcripcion de voz a texto en ingles con puntuacion y mayusculas automaticas.
- Deteccion de actividad de voz y segmentacion implicita mediante marcas de tiempo.
- Traduccion de audio en ingles a texto en ingles (tarea nativa del modelo).
- Ejecucion en navegador mediante transformers.js con WebGPU o WebAssembly.
- Funcionamiento offline una vez descargado el modelo en el cliente.
- Procesamiento por ventanas de 30 segundos con capacidad de concatenacion para audios mas largos.
- No soporta tool calling ni function calling (es un modelo ASR puro).
- No dispone de modo de razonamiento extendido ni capacidades de vision o audio mas alla de la transcripcion.

## Casos de uso

- Transcripcion de reuniones en el navegador: una aplicacion web puede capturar el audio del microfono, enviarlo al modelo ONNX via transformers.js y mostrar la transcripcion en tiempo real sin que el audio abandone el dispositivo del usuario, lo que reduce riesgos de privacidad y elimina costes de API.
- Subtitulado automatico de videos: integrado en un editor web, el modelo genera subtitulos en ingles a partir de la pista de audio, aprovechando la ventana de 30 segundos para procesar clips y concatenar resultados.
- Asistentes de voz para aplicaciones de productividad: un cliente de notas puede transcribir dictados por voz directamente en el navegador, usando WebGPU para acelerar la inferencia en equipos con GPU integrada o dedicada.
- Accesibilidad en formularios y herramientas web: campos de texto que aceptan entrada por voz para usuarios con dificultades motoras, ejecutando el modelo localmente sin depender de servicios externos.
- Analisis de llamadas de atencion al cliente: procesamiento batch de grabaciones en ingles para extraer transcripciones y alimentar sistemas de analisis de sentimiento o busqueda, desplegando el modelo en Node.js con ONNX Runtime.
- Prototipado rapido de pipelines ASR: investigadores que necesitan validar una hipotesis de transcripcion sin configurar infraestructura de GPU pueden cargar el modelo en un navegador y obtener resultados inmediatos con la API de transformers.js.
- Educacion y aprendizaje de idiomas: aplicaciones que evaluan la pronunciacion en ingles transcribiendo el audio del estudiante y comparandolo con un texto de referencia, todo en el cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas de WER (word error rate) ni comparaciones cuantitativas con otros modelos. El modelo base `openai/whisper-small.en` cuenta con evaluaciones publicadas por OpenAI, pero no se reproducen aqui al no estar presentes en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1 GB para los pesos, mas overhead de activaciones y buffers de ONNX Runtime (estimacion orientativa de 1,5 a 2,5 GB en GPU).
- GPU recomendadas: cualquier GPU con soporte WebGPU en navegador (integradas modernas, Apple Silicon, NVIDIA serie RTX 20 o superior); en servidor, T4, L4, A10 o superiores.
- Cabe en GPU de consumo: si, en la mayoria de GPUs integradas y dedicadas recientes con al menos 2 GB de memoria disponible.
- Opciones de despliegue: transformers.js (navegador y Node.js), ONNX Runtime Web, ONNX Runtime Node. No se incluyen pesos en formato GGUF ni safetensors en este repositorio, por lo que llama.cpp y Ollama no son aplicables directamente a estos ficheros.
- Latencia y throughput: no disponible en la informacion proporcionada. Dependera del backend (WebGPU vs. WASM) y del hardware del cliente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| hulelabas/whisper-small.en-onnx | ~244 M | 30 s audio | en | Apache 2.0 | ONNX | Hugging Face |
| openai/whisper-small.en | ~244 M | 30 s audio | en | Apache 2.0 | PyTorch (safetensors/bin) | Hugging Face |
| Xenova/whisper-small.en | ~244 M | 30 s audio | en | Apache 2.0 | ONNX | Hugging Face |
| openai/whisper-base.en | ~74 M | 30 s audio | en | Apache 2.0 | PyTorch | Hugging Face |

La diferencia principal frente a `openai/whisper-small.en` es el formato: este repositorio ofrece pesos ONNX listos para transformers.js, mientras que el original requiere conversion. Respecto a `Xenova/whisper-small.en`, es una copia de sus ficheros fp32, sin cambios funcionales. Frente a `whisper-base.en`, este modelo tiene mas parametros y previsiblemente mejor precision, a costa de mayor consumo de recursos.

## Limitaciones y advertencias

- Solo soporta ingles; no transcribe ni traduce otros idiomas.
- Ventana de audio limitada a 30 segundos por inferencia; audios mas largos requieren segmentacion y concatenacion manual, con riesgo de errores en las fronteras.
- Riesgo de alucinacion en segmentos con silencio, ruido o audio de baja calidad, produciendo texto inventado o repetitivo.
- Sesgos inheridos del entrenamiento original de OpenAI, que pueden afectar a la transcripcion de determinados acentos, dialectos o vocabulario especializado.
- No incluye cuantizaciones en este repositorio; el tamano de 1.0 GB puede ser excesivo para clientes con ancho de banda limitado.
- El rendimiento en navegador depende de la disponibilidad de WebGPU; en navegadores sin soporte, la inferencia por WASM es considerablemente mas lenta.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base y de la conversion original de Xenova.
- No apto para transcripcion en tiempo real de audio continuo sin un mecanismo externo de segmentacion y buffering.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hulelabas/whisper-small.en-onnx
- Modelo base: https://huggingface.co/openai/whisper-small.en
- Conversion original de Xenova: https://huggingface.co/Xenova/whisper-small.en
- Documentacion de transformers.js: https://huggingface.co/docs/transformers.js
