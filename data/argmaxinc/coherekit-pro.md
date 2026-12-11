# argmaxinc/coherekit-pro

## Resumen

CohereKit Pro es un paquete de pesos para reconocimiento automatico del habla (ASR) desarrollado por Argmax, Inc., que adapta los modelos Cohere Transcribe para su ejecucion local sobre Apple Silicon mediante Core ML. Se distribuye a traves de la libreria WhisperKit y esta empaquetado en formato cuantizado y comprimido, con un tamano de repositorio de 1,8 GB. El modelo resuelve el problema de desplegar transcripcion de audio en dispositivo (on-device) en hardware de Apple sin depender de servicios en la nube.

La relevancia de este lanzamiento radica en su caracter de producto con acceso restringido (gated): no es un modelo abierto en el sentido habitual, sino un componente del Argmax Pro SDK que requiere registro, aceptacion de una licencia propia (argmax-fmod-license) y el uso del SDK comercial de Argmax para funcionar. La model card es extremadamente escueta y no documenta arquitectura, parametros, contexto ni idiomas, por lo que buena parte de las especificaciones tecnicas quedan como no disponibles en la informacion proporcionada.

El repositorio se creo el 8 de diciembre de 2026 y se actualizo tres dias despues, con cero descargas y cero likes en el momento de la consulta, lo que sugiere un lanzamiento muy reciente o de circulacion limitada al ecosistema del SDK.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR de Cohere Transcribe adaptado a Core ML; la model card no detalla la arquitectura interna) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (en ASR se refiere a la ventana de audio procesable; no documentada) |
| Tipos de cuantizacion | cuantizado y comprimido (los tags indican "quantized" y "compressed"; no se especifica el esquema exacto, p. ej. int8 o paletizacion) |
| Idiomas soportados | no disponible |
| Licencia | argmax-fmod-license (licencia propia de Argmax; enlace a LICENSE_NOTICE.txt en el repo) |
| Formato de pesos | Core ML (compatible con WhisperKit / Argmax Pro SDK); no se distribuyen safetensors ni GGUF |
| Tamano del repositorio | 1,8 GB |
| Pipeline | automatic-speech-recognition |
| Libreria | whisperkit |
| Acceso | restringido (gated): requiere empresa, correo corporativo y aceptacion de la licencia |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo. Lo que si se puede afirmar es que se trata de una conversion de los modelos Cohere Transcribe a formato Core ML, optimizada para inferencia en Apple Silicon dentro del runtime WhisperKit. Los tags del repositorio confirman el uso de pesos cuantizados y comprimidos, una practica habitual para reducir huella de memoria y acelerar la inferencia en dispositivos Apple (CPU, GPU y Neural Engine).

No se documentan en la model card el volumen de datos de entrenamiento, la composicion del dataset, ni si hubo etapas de ajuste fino, RLHF o DPO. Tampoco se describen innovaciones tecnicas como decodificacion especulativa o atencion lineal. Cualquier afirmacion sobre estos puntos seria especulativa y no se incluye.

## Capacidades

- Transcripcion automatica de voz a texto (ASR) sobre audio, segun el pipeline declarado.
- Ejecucion local en dispositivo (on-device) en hardware Apple, sin envio de audio a servidores externos.
- Inferencia optimizada mediante Core ML y el runtime WhisperKit.
- Pesos cuantizados y comprimidos orientados a reducir consumo de memoria y latencia.
- Integracion con el Argmax Pro SDK como via de uso soportada.
- Soporte de tool calling, agentes, vision, audio generativo, modo de razonamiento o capacidades multilingues explicitas: no disponible en la informacion proporcionada.

## Casos de uso

- Transcripcion de reuniones en local: el modelo permite convertir audio de reuniones en texto directamente en un Mac con Apple Silicon, manteniendo el contenido sensible dentro del dispositivo y sin costes por minuto de API.
- Subtitulado de video en flujos de edicion: integrado en una aplicacion macOS mediante el Argmax Pro SDK, puede generar subtitulos a partir de pistas de audio de forma automatizada, aprovechando la aceleracion Core ML.
- Dictado en aplicaciones de productividad: al ejecutarse on-device, habilita funciones de dictado con baja dependencia de red, adecuado para entornos con conectividad limitada o requisitos de privacidad.
- Notas clinicas o legales con requisitos de confidencialidad: el procesamiento local evita transferir grabaciones a terceros, lo que facilita el cumplimiento de politicas internas de proteccion de datos.
- Indexacion y busqueda de archivos de audio: transcripcion por lotes de grabaciones archivadas para generar indices de texto consultables, usando el SDK para orquestar el procesamiento en equipos Apple.
- Prototipado de asistentes de voz: desarrolladores que construyen interfaces conversacionales pueden usar el modelo como capa ASR dentro de una pipeline mayor gestionada por el SDK de Argmax.
- Accesibilidad: generacion de transcripciones en tiempo casi real para personas con discapacidad auditiva en aplicaciones nativas de macOS o iOS, siempre que el SDK lo soporte en la plataforma objetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo esta pensado para memoria unificada de Apple Silicon, no para GPU discretas con VRAM separada.
- GPU recomendadas: no aplica en el sentido tradicional; el hardware objetivo es Apple Silicon (series M1, M2, M3, M4 y posteriores). No se documentan modelos concretos de chip soportados.
- Compatibilidad con GPU de consumo (NVIDIA/AMD): no disponible; el formato Core ML y el runtime WhisperKit estan orientados a Apple.
- Opciones de despliegue: Argmax Pro SDK con WhisperKit sobre Core ML. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI, que ademas no son runtimes de ASR.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Huella en disco: aproximadamente 1,8 GB para el repositorio completo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / audio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CohereKit Pro (argmaxinc) | ASR Core ML on-device | no disponible | no disponible | argmax-fmod-license (propietaria) | Gated, requiere Argmax Pro SDK |
| Whisper (OpenAI) | ASR transformer | 39 M a 1,55 B segun variante | ventana de 30 s por segmento | MIT | Abierta en Hugging Face y multiples runtimes |
| WhisperKit (Argmax, modelos base) | ASR Core ML on-device | segun variante de Whisper | segun variante de Whisper | MIT (heredada de Whisper) | Abierta |
| Parakeet / otros ASR de NVIDIA NeMo | ASR (FastConformer, etc.) | variable | variable | variable (a menudo CC-BY-4.0) | Abierta |

La comparacion cuantitativa de rendimiento no es posible con los datos disponibles: la model card de CohereKit Pro no publica metricas de WER ni comparaciones con alternativas.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, tasas de alucinacion ni comportamiento en audio ruidoso; se desconoce su robustez fuera de las condiciones de evaluacion de Argmax.
- Idiomas soportados no especificados: no se puede asumir cobertura multilingue sin verificacion.
- Licencia propietaria (argmax-fmod-license): el uso comercial esta sujeto a los terminos del SDK de Argmax y a la aceptacion de la licencia; no es un modelo de codigo abierto.
- Acceso restringido: requiere registro con correo corporativo y aprobacion, lo que limita su evaluacion independiente y su uso en investigacion abierta.
- Dependencia del Argmax Pro SDK: los pesos no son utilizables con runtimes genericos como llama.cpp u ONNX Runtime sin trabajo adicional.
- Plataforma limitada a Apple Silicon; no hay soporte documentado para Linux, Windows o aceleradores NVIDIA.
- Cero descargas y cero likes en el momento de la consulta: ausencia de validacion comunitaria independiente.
- Al ser un modelo ASR, no debe esperarse de el generacion de texto libre, razonamiento ni tool calling; cualquier uso en ese sentido queda fuera de su proposito declarado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/argmaxinc/coherekit-pro
- Aviso de licencia: https://huggingface.co/argmaxinc/coherekit-pro/blob/main/LICENSE_NOTICE.txt
- SDK de Argmax (informacion): https://www.argmaxinc.com/#SDK
- Registro en Argmax Pro SDK: https://app.argmaxinc.com
