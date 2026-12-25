# cstr/MOSS-Transcribe-Diarize-JA-NSFW-GGUF

## Resumen

MOSS-Transcribe-Diarize-JA-NSFW-GGUF es la conversion a formato GGUF del modelo de reconocimiento automatico del habla (ASR) y diarizacion de hablantes en japones `jaykwok/MOSS-Transcribe-Diarize-JA-NSFW`, un fine-tune derivado de la familia OpenMOSS MOSS-Transcribe-Diarize especializado en dialogo adulto en japones. La publica el usuario cstr en Hugging Face el 25 de diciembre de 2026, con licencia Apache 2.0 y etiqueta `not-for-all-audiences`.

El modelo resuelve dos tareas conjuntas sobre audio de entrada: transcribir el texto en japones y etiquetar que hablante pronuncia cada segmento (diarizacion), integrando encoder, adaptador, decoder y tokenizador en un unico archivo ejecutable con el runtime CrispASR. Su relevancia practica radica en que permite ejecutar localmente, en CPU, un pipeline de transcripcion con separacion de hablantes sin dependencias de servicios en la nube, algo util para contenido sensible que no puede salir a infraestructura de terceros.

Se distribuyen dos ficheros: una conversion f16 (con parametros unidimensionales en float32) y una cuantizacion Q8_0 que mantiene encoder, adaptador y embeddings en punto flotante mientras cuantiza 196 tensores del decoder. No se ha realizado entrenamiento adicional en la conversion. La longitud de contexto y el numero de parametros no estan indicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder + adaptador + decoder (familia MOSS-Transcribe-Diarize, detalle exacto no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16 (float32 para parametros 1D) y Q8_0 (196 tensores del decoder cuantizados) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un archivo por variante con encoder, adaptador, decoder y tokenizador) |

## Arquitectura y entrenamiento

El modelo pertence a la familia MOSS-Transcribe-Diarize de OpenMOSS, adaptada para ASR y diarizacion de hablantes simultaneas. La conversion GGUF empaqueta el encoder de audio, un adaptador, el decoder autoregresivo y el tokenizador en cada fichero, de modo que el runtime CrispASR puede cargar el modelo completo desde un solo archivo sin componentes externos. En la variante f16 los parametros unidimensionales se almacenan en float32; en la Q8_0 se cuantizan 196 tensores del decoder y se mantienen en punto flotante el encoder, el adaptador y los embeddings atados al decoder, decision orientada a preservar la calidad acustica y de representacion.

El fine-tune original es obra de jaykwok, que parte de `OpenMOSS-Team/MOSS-Transcribe-Diarize` y lo especializa en dialogo adulto en japones. La model card no detalla volumen de tokens, composicion del dataset, ni si se empleo RLHF o DPO; remite a la ficha del modelo base para esta informacion. El proceso de conversion no implica entrenamiento adicional. Segun el autor, tanto la conversion f16 como la Q8_0 superaron una prueba corta de sesion en CPU con audio japones, mientras que el comportamiento en audio de larga duracion y el rendimiento en CUDA quedan sin verificar.

Para la inferencia, el autor recomienda decodificacion greedy (beam size 1, sin muestreo) con una penalizacion de repeticion de 1.10, valor por defecto 1.0 en el runtime. Esta recomendacion requiere una build nativa de CrispASR que incluya el pull request #768.

## Capacidades

- Reconocimiento automatico del habla en japones, orientado a conversaciones adultas.
- Diarizacion de hablantes: etiqueta los segmentos transcritos con el hablante que los emite.
- Salida por segmentos con texto asociado, mediante la API `transcribe` del runtime CrispASR.
- Entrada de audio mono a 16 kHz en float32.
- Decodificacion greedy o con muestreo configurable y penalizacion de repeticion ajustable.
- Ejecucion local en CPU con el runtime CrispASR, sin servicios externos.
- No se documentan capacidades de vision, audio generativo, tool calling ni agentes.

## Casos de uso

- Transcripcion de archivos de audio para personas con discapacidad auditiva en contenido en japones: el modelo genera texto con marcas de hablante, lo que agiliza la subtitulacion de podcast o materiales con varias voces.
- Archivado y busqueda en audio de larga duracion: permite indexar grabaciones japonesas con diarizacion para localizar intervenciones de un hablante concreto. Es adecuado para contenidos que no pueden enviarse a APIs en la nube.
- Analisis de conversaciones en investigacion de contenidos multimedia en japones: el modelo produce transcripciones etiquetadas por hablante que sirven de base para estudios de turnos de palabra, aunque el autor no ha verificado el comportamiento en audio largo.
- Generacion de subtitulos con atribucion de hablante en produccion pequena: la decodificacion greedy recomendada (beam 1, penalizacion 1.10) da resultados deterministas y reproducibles en CPU.
- Prototipado en estaciones sin GPU: la variante Q8_0 y la f16 pueden ejecutarse en CPU con CrispASR, lo que permite integrar el pipeline en portatiles o servidores sin acelerador.
- Procesado respetuoso con la privacidad de audio sensible: al ejecutarse localmente, el material adulto o confidencial no necesita salir del equipo del usuario.
- Extraccion de datos para moderacion o analisis de riesgos: la combinacion de transcripcion y diarizacion en japones facilita revisar contenido marcado como `not-for-all-audiences` con trazabilidad por hablante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo indica que ambas conversiones superaron una prueba corta de sesion en CPU con audio japones; el comportamiento en audio de larga duracion y el rendimiento en CUDA estan sin verificar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamano de parametros del modelo no esta indicado en la ficha; la variante Q8_0 ocupa aproximadamente 1 byte por parametro del decoder cuantizado, mas encoder, adaptador y embeddings en punto flotante).
- GPU recomendadas: no disponible; el autor no documenta pruebas en GPU concreta (A100, H100, RTX 4090 u otras) y deja CUDA sin verificar.
- Capacidad en GPU de consumo: no disponible; el modelo esta pensado para ejecutarse en CPU con CrispASR y no se aportan medidas de memoria en VRAM.
- Opciones de despliegue: runtime CrispASR (build nativa con el pull request #768 para la penalizacion de repeticion). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; solo se menciona una prueba corta en CPU sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Diarizacion | Idioma | Licencia | Formato |
|---|---|---|---|---|---|---|
| cstr/MOSS-Transcribe-Diarize-JA-NSFW-GGUF | no disponible | no disponible | si | ja | Apache 2.0 | GGUF (f16, Q8_0) |
| jaykwok/MOSS-Transcribe-Diarize-JA-NSFW | no disponible | no disponible | si | ja | no disponible en la informacion | no disponible |
| OpenMOSS-Team/MOSS-Transcribe-Diarize | no disponible | no disponible | si | no disponible | no disponible | no disponible |

La comparativa cuantitativa de rendimiento no puede completarse con la informacion disponible: ni los parametros ni los resultados de evaluacion de ninguno de los tres modelos aparecen en la ficha. La diferencia principal entre ellos es que esta publicacion anade el empaquetado GGUF para CrispASR y una cuantizacion Q8_0 parcial.

## Limitaciones y advertencias

- Sesgos: el modelo es un fine-tune especializado en dialogo adulto en japones; no se documenta su comportamiento con otros registros, acentos o calidad de audio.
- Alucinacion y repeticiones: el autor recomienda penalizacion de repeticion 1.10 con decodificacion greedy, lo que sugiere riesgo de bucles de repeticion con los valores por defecto; el comportamiento en audio largo no esta verificado.
- Cobertura idiomatica: solo japones (ja); no se garantiza funcionamiento en otros idiomas.
- Restricciones de licencia: el fichero GGUF indica Apache 2.0, pero la licencia del fine-tune base no se especifica en la informacion disponible y debe comprobarse antes de uso comercial. Existe ademas la etiqueta `not-for-all-audiences`, con implicaciones de contenido que conviene revisar.
- Estado de publicacion: el autor remite a la pestana Files para verificar el estado de publicacion de los dos ficheros; conviene comprobar los SHA-256 listados.
- Verificacion incompleta: las pruebas se limitan a una sesion corta en CPU; el rendimiento en CUDA y en audio largo no esta validado.
- Dependencia del runtime: la penalizacion de repeticion recomendada exige una build nativa de CrispASR con el pull request #768; sin ella se aplica el valor por defecto 1.0.
- Descargas y likes: el repositorio registra 0 descargas y 0 likes en el momento de la captura, sin senal de adopcion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/cstr/MOSS-Transcribe-Diarize-JA-NSFW-GGUF
- Modelo base (fine-tune original): https://huggingface.co/jaykwok/MOSS-Transcribe-Diarize-JA-NSFW
- Modelo origine OpenMOSS: https://huggingface.co/OpenMOSS-Team/MOSS-Transcribe-Diarize
- Instrucciones de conversion y documentacion de CrispASR: https://github.com/CrispStrobe/CrispASR/blob/d934afe138d60db30d975a0c67be11a930270461/docs/moss-diarize-ja.md
- Pull request de CrispASR con soporte de penalizacion de repeticion: https://github.com/CrispStrobe/CrispASR/pull/768
