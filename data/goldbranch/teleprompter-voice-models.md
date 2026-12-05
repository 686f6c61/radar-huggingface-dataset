# goldbranch/teleprompter-voice-models

## Resumen

Teleprompter voice models es un repositorio espejo que aloja copias sin modificar de tres modelos de reconocimiento automatico del habla (ASR) de la familia Vosk, publicados originalmente por Alpha Cephei Inc. y por el colaborador Yehor Smoliakov. El repositorio lo mantiene el usuario goldbranch y su funcion es servir como fuente de descarga alternativa para la aplicacion Android Teleprompter, que verifica el tamano y el hash SHA-256 de cada archivo y recurre a alphacephei.com si este espejo no esta disponible.

No se trata de un modelo entrenado por el autor del repositorio, sino de una redistribucion de artefactos ya existentes: los tres archivos son identicos byte a byte a los publicados en el sitio oficial de Vosk. Cubren ruso, ucraniano e ingles estadounidense, con tamanos comprimidos de entre 41 y 144 MB, lo que los situa en la gama ligera y apta para ejecucion en dispositivos moviles.

La relevancia de esta ficha es practica: documenta las caracteristicas de los modelos Vosk small subyacentes (arquitectura Kaldi, decodificacion en el dispositivo, licencia Apache 2.0) y aclara que el repositorio no aporta pesos nuevos ni mejoras de rendimiento, sino solo disponibilidad y verificacion de integridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kaldi (modelos acusticos y de lenguaje empaquetados en formato Vosk) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ASR por streaming, sin ventana de contexto definida) |
| Tipos de cuantizacion | no disponible (los archivos distribuidos son los paquetes originales de Vosk) |
| Idiomas soportados | Ruso, ucraniano, ingles (EE. UU.) |
| Licencia | Apache 2.0 |
| Formato de pesos | Archivos ZIP con modelos Vosk/Kaldi (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

Los tres artefactos son modelos Vosk construidos sobre la herramienta Kaldi. Vosk empaqueta en un unico archivo comprimido el modelo acustico, el modelo de lenguaje y los ficheros de configuracion necesarios para la decodificacion en streaming. La variante "small" esta pensada para ejecucion local en dispositivos con recursos limitados, como telefonos Android, y no requiere conexion a red durante la inferencia.

El repositorio no documenta el proceso de entrenamiento: no se indica el numero de horas de audio, la composicion del corpus, ni si hubo ajuste fino o tecnicas de aumento de datos. Los modelos rusos e ingleses proceden de Alpha Cephei Inc.; el ucraniano lo publica Yehor Smoliakov y esta vinculado a su proyecto speech-recognition-uk. No se describe ninguna innovacion tecnica adicional mas alla del propio pipeline de Kaldi/Vosk.

## Capacidades

- Reconocimiento automatico del habla en ruso, ucraniano e ingles estadounidense.
- Decodificacion en streaming, adecuada para reconocimiento en tiempo real.
- Ejecucion completamente local en el dispositivo, sin dependencia de servicios en la nube.
- Integracion con la aplicacion Teleprompter en su modo de seguimiento de voz.
- Verificacion de integridad mediante SHA-256 y comprobacion de tamano por parte del cliente.
- No se documentan capacidades de traduccion, diarizacion, puntuacion automatica ni marcado de tiempos por palabra.

## Casos de uso

- Seguimiento de voz en teleprompter movil: la aplicacion usa el modelo para detectar en que punto del guion va el orador y desplazar el texto automaticamente, gracias a la decodificacion en streaming y al reducido tamano del paquete.
- Dictado offline en Android: el modelo permite transcribir notas de voz sin conexion, util en entornos con conectividad limitada o por requisitos de privacidad.
- Subtitulado local de audio en ruso, ucraniano o ingles: se puede alimentar audio pregrabado al decodificador para generar transcripciones sin enviar datos a terceros.
- Asistentes de voz embebidos: integracion en aplicaciones que necesitan comandos de voz en uno de los tres idiomas sin coste por llamada a API.
- Espejo de distribucion con verificacion criptografica: el repositorio sirve como CDN alternativo para aplicaciones que ya usan Vosk y necesitan comprobar la integridad de los archivos descargados.
- Prototipado de pipelines ASR en investigacion: permite montar rapidamente un reconocedor Kaldi ligero para experimentos con corpus en ruso, ucraniano o ingles sin entrenar desde cero.
- Accesibilidad: transcripcion en vivo de conversaciones para personas con dificultades auditivas en un dispositivo movil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Los paquetes comprimidos ocupan 46 MB (ruso), 144 MB (ucraniano) y 41 MB (ingles); el modelo descomprimido requiere algo mas de espacio en disco.
- Estan disenados para ejecucion en CPU de telefonos Android, sin necesidad de GPU.
- VRAM estimada: no aplica, ya que la inferencia se realiza en CPU.
- No se dispone de datos de latencia ni de throughput en la informacion proporcionada.
- Opciones de despliegue: librerias Vosk para Android, Python, Java, C# y otras plataformas; no son compatibles con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- No cabe esperar aceleracion por GPU con los runtimes habituales de Vosk.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Tamano del paquete | Licencia | Ejecucion local |
|---|---|---|---|---|---|
| Vosk small (este repositorio) | ASR Kaldi | ru, uk, en | 41-144 MB | Apache 2.0 | Si, en dispositivo |
| Whisper small (OpenAI) | ASR transformer | Multilingue | Cientos de MB | MIT | Si, requiere mas recursos |
| Wav2Vec2 base (Meta) | ASR transformer | Multilingue con ajuste | Cientos de MB | Apache 2.0 / MIT segun variante | Si, con GPU recomendada |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene modelos nuevos: es un espejo, por lo que cualquier limitacion de los Vosk small originales se aplica integramente.
- Los modelos small sacrifican precision frente a variantes de mayor tamano; son adecuados para voz clara y entornos poco ruidosos.
- No se documentan sesgos especificos, pero los modelos ASR heredan los sesgos de sus corpus de entrenamiento (acentos, registros y demografia subrepresentados).
- Riesgo de alucinacion y de transcripciones erroneas, especialmente en audio con ruido, solapamiento de hablantes o vocabulario tecnico.
- Cobertura limitada a tres idiomas; no hay soporte para espanol ni para otros idiomas en este repositorio.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el texto completo en el archivo LICENSE y respetar la atribucion a los autores originales (Alpha Cephei Inc. y Yehor Smoliakov).
- El ucraniano incluye el texto de la licencia como COPYING dentro del propio archivo; no eliminar ese fichero al redistribuir.
- No se garantiza la disponibilidad futura del espejo; la aplicacion ya contempla el fallback a alphacephei.com.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/goldbranch/teleprompter-voice-models
- Modelos oficiales de Vosk: https://alphacephei.com/vosk/models
- Modelo ucraniano de Yehor Smoliakov en Hugging Face: https://huggingface.co/Yehor/vosk-uk
- Proyecto speech-recognition-uk: https://github.com/egorsmkv/speech-recognition-uk
- Sitio de Alpha Cephei (Vosk): https://alphacephei.com/vosk/
