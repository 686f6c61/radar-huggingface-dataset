# GivAlz/cohere-transcribe-2.0-nano-cohere-metal

## Resumen

`GivAlz/cohere-transcribe-2.0-nano-cohere-metal` es una conversion no oficial del modelo de reconocimiento automatico del habla (ASR) Cohere Transcribe 2.0 Nano de CohereLabs, empaquetada especificamente para el motor cohere-metal, una herramienta de transcripcion para Macs con Apple Silicon. El modelo base esta disenado para transcribir audio en 14 idiomas y generar marcas de tiempo a nivel de palabra.

La relevancia de esta variante radica en que permite ejecutar localmente el modelo en hardware Apple Silicon sin depender de infraestructura en la nube, manteniendo la licencia Apache 2.0 del original. El repositorio ocupa aproximadamente 0,9 GB con pesos en 16 bits y no es compatible con motores de inferencia genericos: solo funciona con cohere-metal.

Al tratarse de una conversion de terceros, no esta afiliada a Cohere y toda la informacion sobre precision, idiomas y limitaciones remite a la model card del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR; arquitectura del base no detallada en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos en 16 bits (16-bit weights, configuracion por defecto de la conversion) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (formato propio de cohere-metal, exportado con `tools/export.py`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base (tipo de encoder/decoder, atencion, numero de capas o dimensiones) en la documentacion proporcionada. Se sabe que la tarea es reconocimiento automatico del habla (`automatic-speech-recognition`) con generacion de marcas de tiempo a nivel de palabra, y que el modelo soporta 14 idiomas.

El proceso de conversion consistio en exportar el modelo original `CohereLabs/cohere-transcribe-2.0-nano` (revision `d99838e`) mediante `tools/export.py` del repositorio cohere-metal (commit `6a63cfa`) con la configuracion por defecto de 16 bits. No hay datos sobre tokens de entrenamiento, composicion del dataset ni tecnicas de ajuste (RLHF, DPO, etc.).

## Capacidades

- Transcripcion de voz a texto (ASR) en 14 idiomas: arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino.
- Generacion de marcas de tiempo a nivel de palabra (`word-timestamps`), util para subtitulado y alineacion.
- Ejecucion local en Apple Silicon a traves del motor cohere-metal.
- Procesamiento de ficheros de audio (el ejemplo de uso emplea un fichero `.m4a`).
- No se documentan capacidades de traduccion, diarizacion de hablantes, tool calling ni agentes.

## Casos de uso

- Subtitulado automatico de video: el modelo genera marcas de tiempo por palabra, lo que permite construir ficheros SRT/VTT alineados con el audio en cualquiera de los 14 idiomas soportados.
- Transcripcion de reuniones en local: al ejecutarse en Apple Silicon con cohere-metal, permite transcribir grabaciones sin enviar audio a servicios en la nube, relevante para datos confidenciales.
- Actas y notas de entrevistas: transcripcion de audio mono-hablante o conversacional en espanol, ingles, frances, etc., como paso previo a resumenes con un LLM.
- Indexacion y busqueda de archivos de audio: convertir grabaciones a texto con timestamps para habilitar busqueda por palabra clave y navegacion por marcas temporales.
- Accesibilidad: generacion de transcripciones para contenido audiovisual destinado a personas con discapacidad auditiva.
- Prototipado de pipelines ASR en desarrollo: integracion rapida en scripts de linea de comandos mediante `cohere-metal transcribe` para evaluar calidad antes de desplegar en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la del modelo original para datos de precision.

## Requisitos de hardware

- VRAM/VRAM unificada estimada: no disponible de forma explicita; el repositorio ocupa 0,9 GB con pesos en 16 bits, por lo que el modelo cabe holgadamente en la memoria unificada de cualquier Mac con Apple Silicon.
- GPU recomendadas: exclusivamente Apple Silicon (requisito del motor cohere-metal). No hay soporte documentado para A100, H100 ni RTX.
- Cabe en GPU consumer: si, en equipos Mac con chip de la serie M.
- Opciones de despliegue: unicamente cohere-metal (binario `cohere-metal transcribe`). No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Motor |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano (original) | no disponible | no disponible | 14 | Apache 2.0 | ecosistema Cohere |
| Esta conversion (cohere-metal) | no disponible | no disponible | 14 | Apache 2.0 | cohere-metal (Apple Silicon) |
| Whisper (variantes) | no disponible en esta ficha | no disponible | multilingue | MIT/Apache segun variante | whisper.cpp, faster-whisper, etc. |

La comparativa con alternativas concretas no esta disponible en la informacion proporcionada; los datos de Whisper se incluyen solo como referencia de categoria y deberian verificarse en sus fichas respectivas.

## Limitaciones y advertencias

- Conversion no oficial: no esta afiliada a Cohere ni respaldada por el autor del modelo original.
- Compatibilidad restringida: solo funciona con el motor cohere-metal; no puede cargarse en frameworks ASR estandar.
- Dependencia de una herramienta de terceros: el mantenimiento y la evolucion de cohere-metal condicionan el uso del modelo.
- Precision y sesgos: no documentados en esta ficha; deben consultarse en la model card del modelo original.
- Riesgo de errores de transcripcion en audio con ruido, acentos marcados o habla solapada: no cuantificado en la informacion disponible.
- Cobertura linguistica limitada a 14 idiomas; no se documenta el rendimiento por idioma.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar los terminos del modelo base y de cohere-metal.
- Integridad del paquete: la model card recomienda verificar el download con `shasum -a 256 -c SHA256SUMS`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GivAlz/cohere-transcribe-2.0-nano-cohere-metal
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Motor cohere-metal: https://github.com/BradleyFarquharson/cohere-metal
- Script de exportacion: https://github.com/BradleyFarquharson/cohere-metal/blob/main/tools/export.py
- Commit del motor usado: https://github.com/BradleyFarquharson/cohere-metal/tree/6a63cfa0d53b4153ec0430e861e3fc058f007e48
- Revision del modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano/tree/d99838e261282b5198596c33d7a106ca66230ff0
