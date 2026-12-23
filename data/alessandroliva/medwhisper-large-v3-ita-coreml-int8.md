# alessandroliva/medwhisper-large-v3-ita-coreml-int8

## Resumen

MedWhisper Large ITA · Core ML INT8 es una conversion del modelo de reconocimiento automatico del habla (ASR) ReportAId/medwhisper-large-v3-ita, orientado a voz medica en italiano, a formato Core ML cuantizado a 8 bits para su ejecucion en dispositivo con WhisperKit en iOS 18 y versiones posteriores. La conversion la ha realizado el usuario alessandroliva (Amuni) y se publica bajo licencia AGPL-3.0.

El modelo deriva de la familia Whisper large-v3 de OpenAI, afinada por ReportAId para dominio medico en italiano. Esta variante no anade entrenamiento: solo transforma los pesos del encoder y decoder a INT8 y los empaqueta como directorios Core ML compilados junto con el frontend de espectrograma Mel de tipo Argmax y el tokenizador original.

Su relevancia es practica: permite transcripcion de voz en local en dispositivos Apple sin depender de la nube, algo critico en entornos clinicos por privacidad de datos de paciente. El repositorio ocupa 0,8 GB y esta pensado para investigacion y experimentacion, sin validacion clinica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper large-v3 (transformer encoder-decoder) convertido a Core ML |
| Parametros totales | no disponible (heredados de Whisper large-v3, ~1.550 M en el modelo original) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | INT8 (pesos de encoder y decoder cuantizados a 8 bits) |
| Idiomas soportados | italiano (it) |
| Licencia | AGPL-3.0 |
| Formato de pesos | Core ML compilado (.mlmodelc) + ficheros JSON de configuracion y tokenizador |

## Arquitectura y entrenamiento

La arquitectura subyacente es Whisper large-v3, un transformer encoder-decoder con frontend de espectrograma Mel. El encoder procesa la señal de audio y el decoder genera tokens de texto de forma autorregresiva. En esta conversion, el frontend utiliza el espectrograma Mel de tipo Argmax y se conserva el tokenizador original del modelo base.

No se ha realizado ningun entrenamiento adicional en esta conversion. El afinado al dominio medico italiano proviene del modelo base ReportAId/medwhisper-large-v3-ita, del que no se dispone de detalles de dataset, numero de tokens ni proceso de ajuste en la informacion proporcionada. La unica transformacion aplicada es la cuantizacion a 8 bits de los pesos grandes del encoder y decoder y el empaquetado en formato Core ML para WhisperKit.

## Capacidades

- Reconocimiento automatico del habla en italiano, con especializacion en vocabulario y expresiones del ambito medico.
- Transcripcion en dispositivo (on-device) en iOS 18 y posteriores mediante WhisperKit.
- Ejecucion local sin conexion a red, lo que permite procesar audio sin enviar datos a servidores externos.
- Procesamiento de audio en ventanas de hasta 30 segundos, con segmentacion para grabaciones mas largas.
- Salida de texto con puntuacion y estructura propios del tokenizador de Whisper.
- No dispone de tool calling, capacidades de agente, vision, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripcion de consultas medicas en dispositivo: el modelo convierte grabaciones de voz de una consulta en texto en un iPhone o iPad sin salida de datos a la nube, lo que encaja con requisitos de privacidad de datos de paciente.
- Dictado clinico de notas: un facultativo dicta observaciones y el modelo las transcribe localmente para incorporarlas a la historia clinica, aprovechando el vocabulario medico del ajuste.
- Aplicaciones de accesibilidad para personal sanitario: transcripcion en tiempo real de conversaciones o instrucciones en entornos donde no hay conectividad fiable.
- Investigacion en ASR medico: uso como punto de partida para experimentar con cuantizacion INT8 y despliegue Core ML en pipelines de evaluacion de reconocimiento de voz clinica.
- Prototipado de asistentes de voz para triaje: integracion en apps iOS que capturan sintomas dictados por el paciente y los convierten en texto para su posterior procesamiento.
- Evaluacion comparativa de cuantizacion: comparar la calidad de transcripcion de esta variante INT8 frente al modelo base en FP16 en el mismo corpus medico italiano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de WER, latencia ni comparativas cuantitativas con el modelo base.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el repositorio ocupa 0,8 GB, por lo que se espera un consumo de memoria en torno a 1 GB en dispositivo con pesos INT8.
- GPU recomendadas: no aplica en el sentido de GPU de datacenter; el modelo esta disenado para Neural Engine y GPU integrada de chips Apple (serie A y M).
- Compatibilidad con hardware consumer: si, en dispositivos Apple con iOS 18 o superior; no esta pensado para GPU NVIDIA ni para ejecucion en servidores x86.
- Opciones de despliegue: WhisperKit (framework de Argmax) sobre Core ML; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| medwhisper-large-v3-ita-coreml-int8 (este) | ~1.550 M (heredados) | 30 s por ventana | italiano | AGPL-3.0 | Core ML INT8 |
| ReportAId/medwhisper-large-v3-ita | ~1.550 M | 30 s por ventana | italiano | no disponible | safetensors (presumible) |
| Whisper large-v3 (OpenAI) | ~1.550 M | 30 s por ventana | multilingue | MIT | safetensors, GGUF, Core ML |
| Whisper large-v3-turbo | ~809 M | 30 s por ventana | multilingue | MIT | safetensors, GGUF |

La ventaja de esta variante es el despliegue on-device en iOS con cuantizacion INT8; su limitacion frente a Whisper large-v3 es el alcance monolingue en italiano y la licencia AGPL-3.0, mas restrictiva que la MIT del modelo original.

## Limitaciones y advertencias

- Sin validacion clinica: la model card advierte explicitamente de que esta conversion no ha sido validada en entorno clinico; nombres, dosis y negaciones deben verificarse contra la grabacion.
- Riesgo de alucinacion en ASR: como todo modelo Whisper, puede generar texto plausible en segmentos de silencio o ruido.
- Cuantizacion INT8: la reduccion de precision a 8 bits puede degradar ligeramente la calidad de transcripcion frente al modelo base en FP16.
- Licencia AGPL-3.0: impone obligaciones de copyleft en caso de distribucion o servicio en red; revisar compatibilidad antes de uso comercial.
- Alcance de idioma limitado al italiano; no soporta otros idiomas.
- Dependencia de plataforma: solo ejecutable en dispositivos Apple con iOS 18 o superior mediante WhisperKit.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin evidencia comunitaria de uso en produccion.
- Requiere descargar conjuntamente los tres directorios Core ML compilados y los cinco ficheros JSON preservando sus rutas.

## Enlaces

- Hugging Face: https://huggingface.co/alessandroliva/medwhisper-large-v3-ita-coreml-int8
- Modelo base: https://huggingface.co/ReportAId/medwhisper-large-v3-ita
- WhisperKit (Argmax): https://github.com/argmaxinc/WhisperKit
- Whisper large-v3 (OpenAI): https://huggingface.co/openai/whisper-large-v3
