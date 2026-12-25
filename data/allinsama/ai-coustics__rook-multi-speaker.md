# Allinsama/ai-coustics__rook-multi-speaker

## Resumen

Rook Multi Speaker es un modelo de mejora de voz (speech enhancement) de tipo speech-to-speech desarrollado por ai-coustics, orientado a la escucha humana en llamadas y aplicaciones de audio en tiempo real. A diferencia de los modelos de la familia Quail de la misma empresa, que están optimizados para la precisión de motores de reconocimiento de voz (STT), Rook prioriza la calidad perceptual: elimina ruido, reverberación y distorsión manteniendo la inteligibilidad para una persona que escucha la conversación.

El modelo se distribuye como un artefacto cerrado que solo puede ejecutarse a través del SDK propietario `aic-sdk` (disponible para Python, Rust, C/C++, Node.js y WebAssembly) y requiere una clave de licencia. Trabaja a tasas de muestreo de hasta 48 kHz con una latencia de 30 ms, no necesita GPU y no depende de ONNX, lo que lo hace desplazable en entornos de telefonía y videoconferencia con recursos limitados.

Es relevante ahora porque cubre un nicho que los modelos de denoising orientados a ASR no atienden bien: la mejora perceptiva de audio multi-hablante en tiempo real a ancho de banda completo (48 kHz), con latencia de decenas de milisegundos, sin requisitos de aceleración hardware y con una API de procesamiento por bloques pensada para integrarse en pipelines de audio en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Independiente del idioma (language-agnostic) |
| Licencia | ai-coustics-model-license (licencia propietaria, `license: other`) |
| Formato de pesos | no disponible (consumo exclusivo mediante `aic-sdk`, variante `rook-ms-l-48khz`; tamano del repo 0,1 GB) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo (tipo de red, numero de parametros, mecanismo de procesamiento) ni sobre el conjunto de datos de entrenamiento, el numero de tokens o las tecnicas de alineacion utilizadas. La model card unicamente describe el comportamiento funcional: es un modelo speech-to-speech de mejora perceptiva de voz que reduce ruido, reverberacion y distorsion en audio mono, con soporte de multiples tasas de muestreo de entrada y salida de hasta 48 kHz, y con procesamiento por bloques con una latencia de 30 ms.

Como innovaciones tecnicas destacables documentadas, el modelo expone un parametro en tiempo de ejecucion (`EnhancementLevel`, de 0.0 a 1.0) mediante el cual se puede ajustar la intensidad de la mejora sin recargar el modelo, algo util para calibrar el procesado frente a un motor STT o a condiciones acusticas concretas. El procesamiento se realiza bloque a bloque a traves de `Processor.process()` sobre audio float32 en formato mono, con un tamano de bloque determinado por `ProcessorConfig.optimal(model, sample_rate=...)`, lo que permite cumplir requisitos de tiempo real en pipelines de audio. Requiere una clave de SDK (`aic-sdk-key`) para inicializar el procesador.

## Capacidades

- Mejora perceptiva de voz para escucha humana: reduccion de ruido de fondo, dereverberacion y supresion de distorsion.
- Procesamiento de audio multi-hablante (nombre del modelo: "Multi Speaker"), adecuado para conversaciones con varios participantes.
- Speech-to-speech: la entrada es audio y la salida es audio mejorado, sin transcripcion intermedia.
- Soporte de multiples tasas de muestreo de entrada y salida, con calidad de audio de hasta 48 kHz.
- Independiente del idioma: no depende de reconocimiento linguistico, por lo que aplica a cualquier idioma.
- Procesamiento en tiempo real con latencia declarada de 30 ms, mediante API de bloques.
- Ajuste dinamico de la intensidad de mejora (`EnhancementLevel`, 0.0 a 1.0) en tiempo de ejecucion.
- Ejecucion sin GPU y sin dependencia de ONNX.
- Integracion via SDK en Python, Rust, C/C++, Node.js y WebAssembly (paquete `aic-sdk`).
- No dispone de generacion de texto, razonamiento, codigo, tool calling ni capacidades de agentes: es un modelo de audio puro.

## Casos de uso

- Videoconferencia en tiempo real: el modelo puede limpiar el audio de cada participante bloque a bloque con 30 ms de latencia antes de mezclarlo en el flujo de conferencia, lo que permite entregar voz mas clara a los asistentes sin anadir retardo perceptible en la conversacion.
- Telefonia VoIP y llamadas de larga distancia: la dereverberacion y el denoising sobre audio mono lo hacen adecuado para enlaces con ruido de fondo o ecos, manteniendo la inteligibilidad para el oyente humano a tasas de muestreo telefonicas o superiores.
- Grabacion y post-procesado de entrevistas o podcasts multi-hablante: al soportar hasta 48 kHz y ser independiente del idioma, puede aplicarse sobre grabaciones con varios ponentes y ruido ambiental para obtener una mezcla mas limpia sin depender de modelos ASR.
- Sistemas de megafonia, intercomunicadores y salas de reunion: el procesado por bloques y la ausencia de requisitos de GPU permiten desplegarlo en dispositivos embebidos o en gateways de audio con CPU moderada.
- Accesibilidad auditiva en tiempo real: aplicaciones que asisten a personas con dificultad para seguir una conversacion pueden procesar el audio antes de reproducirlo, reduciendo la carga cognitiva causada por ruido y reverberacion.
- Atencion al cliente con operador humano: en centros de contacto donde la llamada se escucha por personas (no solo por un bot), Rook es la eleccion recomendada por el propio autor frente a Quail, que esta orientado a la precision del STT.
- Prototipado de productos de audio mediante agentes de codigo: el autor ofrece un servidor MCP (`https://mcp.ai-coustics.com/mcp`) que proporciona un token temporal, documentacion y ficheros del modelo para probar el procesado sin registro previo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo aporta datos de rendimiento operativo (latencia de 30 ms, procesamiento sin GPU a hasta 48 kHz) y cifras comparativas de la familia Quail (hasta 43 % menos errores de palabra para Quail Voice Focus y hasta 30 % de reduccion de WER para Quail Multi Speaker), pero no de Rook Multi Speaker frente a metricas objetivas como PESQ, STOI o DNSMOS.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo no requiere GPU y se ejecuta en CPU.
- GPU recomendadas: no aplica (el autor indica explicitamente "no GPU needed").
- Compatibilidad con GPU consumer: innecesaria; el despliegue objetivo es CPU, tanto en servidores como en dispositivos.
- Opciones de despliegue: exclusivamente mediante el SDK `aic-sdk` (Python, Rust, C/C++, Node.js, WebAssembly). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que el artefacto no sigue el formato de pesos de un LLM ni emplea ONNX.
- Latencia: 30 ms declarados por el autor.
- Throughput estimado: no disponible.
- Tamano del repositorio: aproximadamente 0,1 GB, lo que sugiere que el artefacto cabe holgadamente en memoria de dispositivos embebidos.
- Requisito adicional: clave de SDK obtenida en developers.ai-coustics.com (prueba gratuita de 30 dias, sin tarjeta de credito); existe un token temporal via servidor MCP para prototipado con agentes de codigo.

## Comparativa con modelos similares

| Modelo | Familia | Uso previsto | Tasas de muestreo | Latencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Rook Multi Speaker | Rook (ai-coustics) | Escucha humana: conferencia y telefonia | Hasta 48 kHz, multiples tasas de entrada | 30 ms | ai-coustics-model-license (propietaria) | SDK `aic-sdk` con clave obligatoria |
| Quail Voice Focus | Quail (ai-coustics) | Aislamiento del hablante principal para agentes de voz y STT | 16 kHz (utilizable en pipelines de 8 kHz) | No disponible | ai-coustics-model-license | SDK `aic-sdk` |
| Quail Multi Speaker | Quail (ai-coustics) | Preprocesado para STT en entornos ruidosos y multi-hablante | 8 y 16 kHz | No disponible | ai-coustics-model-license | SDK `aic-sdk` |
| VAD Multi Speaker | VAD (ai-coustics) | Deteccion de actividad vocal robusta al ruido | No disponible | No disponible | ai-coustics-model-license | SDK `aic-sdk` |

La propia documentacion del autor recomienda Quail Voice Focus o Quail Multi Speaker para casos de uso de Voice AI (agentes y transcripcion), reservando Rook Multi Speaker para escucha humano a humano. El numero de parametros, contexto y rendimiento cuantitativo no estan disponibles para ninguno de los modelos comparados.

## Limitaciones y advertencias

- Licencia propietaria (`ai-coustics-model-license`, `license: other`): el uso comercial, la redistribucion y las condiciones de despliegue estan sujetos a los terminos de https://ai-coustics.com/legal/model-license; es obligatorio revisarlos antes de integrar el modelo en produccion.
- Requiere una clave de SDK vinculada a una cuenta: aunque hay una prueba gratuita de 30 dias, el modelo no es ejecutable sin registro, lo que afecta a entornos air-gapped, auditorias de dependencias y despliegues de larga duracion.
- No es adecuado para Voice AI: el autor desaconseja explicitamente su uso en pipelines de STT o agentes de voz, para los que recomienda la familia Quail.
- Input mono: el ejemplo oficial exige audio de un solo canal (`wf.getnchannels() == 1`), por lo que el audio estereo o multicanal debe convertirse previamente.
- Procesamiento por bloques fijo: el uso en tiempo real depende de respetar `config.block_size`; en el ejemplo, los bloques finales incompletos no se procesan (el rango se corta en `len(pcm) - config.block_size + 1`), lo que puede truncar el final de un fichero si no se rellena el audio.
- Arquitectura, parametros, datos de entrenamiento y sesgos no estan documentados, por lo que no es posible evaluar sesgos acusticos (por ejemplo, frente a determinados perfiles de voz, idiomas o tipos de ruido) a partir de la informacion disponible.
- Riesgo de artefactos de procesado: al ser una mejora perceptiva, un valor alto de `EnhancementLevel` puede eliminar componentes utiles de la senal en entornos con voz muy debil; no se aportan metricas objetivas que acoten ese riesgo.
- No se dispone de informacion sobre benchmarks, consistencia entre tasas de muestreo ni comportamiento con senales musicales o no vocales.
- Al ser un modelo de audio puro, no ofrece generacion de texto, razonamiento, codigo ni tool calling; cualquier necesidad de procesamiento linguistico debe cubrirse con otro componente.

## Enlaces

- Modelo en Hugging Face (forks de Allinsama): https://huggingface.co/Allinsama/ai-coustics__rook-multi-speaker
- Modelo original de ai-coustics: https://huggingface.co/ai-coustics/rook-multi-speaker
- Web de ai-coustics: https://ai-coustics.com/
- Licencia del modelo: https://ai-coustics.com/legal/model-license
- Paquete `aic-sdk` en PyPI: https://pypi.org/project/aic-sdk/
- Claves de SDK y playground: https://developers.ai-coustics.com (login: https://developers.ai-coustics.com/login)
- Servidor MCP para agentes de codigo: https://mcp.ai-coustics.com/mcp
- Documentacion de Rook Multi Speaker: https://docs.ai-coustics.com/models/perceptual-speech-enhancement/rook-multi-speaker
- Quickstart del SDK: https://docs.ai-coustics.com/models/get-started/sdk-quickstart
- Documentacion general: https://docs.ai-coustics.com
- Quickstart para LiveKit: https://docs.ai-coustics.com/models/get-started/livekit
- Quail Voice Focus: https://huggingface.co/ai-coustics/quail-voice-focus
- Quail Multi Speaker: https://huggingface.co/ai-coustics/quail-multi-speaker
- VAD Multi Speaker: https://huggingface.co/ai-coustics/vad-multi-speaker
- VAD Voice Focus: https://huggingface.co/ai-coustics/vad-voice-focus
- Tyto (diagnostico de fallos en stacks de Voice AI): https://huggingface.co/ai-coustics/tyto
