# chameleon-ai/nemotron-3-diarization

## Resumen

`chameleon-ai/nemotron-3-diarization` es un paquete de pesos en formato `.oasr` para el runtime OpenASR, derivado del modelo NVIDIA Nemotron 3 Diarization. Su funcion es la diarizacion de hablantes: segmentar una grabacion de audio en turnos de voz atribuidos a distintos interlocutores. No transcribe: la transcripcion se delega en un modelo ASR independiente (por ejemplo, `xasr-zh-en`), y la identificacion nominal de voces requiere ademas un speaker embedder.

El paquete esta pensado para ejecucion local sin Python en tiempo de inferencia, con inferencia escrita en Rust y soporte de CPU y GPU. Incluye dos niveles de cuantizacion (fp16 de 199 MB y q8_0 de 107 MB) y el modelo base subyacente emplea Sortformer, con capacidad de seguir hasta 8 hablantes, incluyendo solapamientos. El repo ocupa 0,3 GB.

Su relevancia actual radica en que ofrece diarizacion anonima (etiquetas locales de hablante sin enrolamiento de voz) dentro de un runtime portable y ligero, lo que facilita integrar separacion de hablantes en pipelines de audio en produccion sin dependencias de Python ni servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sortformer (diarizacion de hablantes, hasta 8 hablantes con solapamiento) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 y q8_0 (tiers publicados) |
| Idiomas soportados | no disponible (el modelo produce actividad de hablante, no texto) |
| Licencia | OpenMDW-1.1 (heredada del modelo upstream de NVIDIA) |
| Formato de pesos | `.oasr` (contenedor respaldado por GGUF); base en GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es NVIDIA Nemotron 3 Diarization, basado en Sortformer, una arquitectura orientada a la diarizacion de hablantes que predice actividad de voz por hablante y maneja hasta 8 hablantes simultaneos, incluyendo turnos solapados. El paquete `.oasr` se genera a partir de `audio-cpp/Nemotron-3-Diarization-GGUF` mediante el importador de OpenASR: se renombran tensores, se omite una cabeza auxiliar extra y se almacenan las matrices de proyeccion en FP16. El contenedor `.oasr` esta respaldado por GGUF y conserva en f32 los tensores sensibles a la paridad numerica.

No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La unica modificacion respecto al modelo original es la conversion de formato; el copyright y la licencia upstream se mantienen.

## Capacidades

- Diarizacion de hablantes: genera actividad de hablante por turnos, con seguimiento de hasta 8 hablantes.
- Manejo de solapamientos: Sortformer detecta turnos de voz concurrentes entre hablantes.
- Modo anonimo: etiquetado local de hablantes sin enrolamiento de voz ni speaker embedder.
- Ejecucion nativa en OpenASR: inferencia en Rust, sin Python en tiempo de ejecucion, optimizada para CPU y GPU.
- Integracion con ASR: se combina con un modelo de transcripcion separado para obtener transcripciones etiquetadas por hablante.
- Identificacion nominal opcional: requiere un speaker embedder y suficiente voz limpia.
- No realiza transcripcion ni generacion de texto por si mismo.

## Casos de uso

- Actas de reuniones: segmentar una grabacion de reunion en turnos de hablante y combinarla con un modelo ASR para producir transcripciones etiquetadas por interlocutor, aprovechando el seguimiento de hasta 8 hablantes.
- Analisis de entrevistas y focus groups: separar automaticamente las intervenciones de cada participante en grabaciones locales, sin enviar audio a la nube.
- Investigacion cualitativa: preprocesar corpus de audio para medir tiempos de habla y patrones de interaccion por hablante antes del analisis manual.
- Sistemas de subtitulado con etiquetas de hablante: enriquecer subtitulos con identificadores de interlocutor para contenido con multiples voces.
- Pipelines de audio en produccion sin Python: desplegar la diarizacion dentro de un runtime Rust (OpenASR) en entornos donde no se permite un stack Python, usando el pack q8_0 de 107 MB para reducir huella.
- Procesamiento en el borde o en portatil: al ser paquetes de 107-199 MB con inferencia en CPU/GPU, es viable diarizar grabaciones locales en equipos sin GPU dedicada.
- Moderacion y auditoria de llamadas: detectar cuantos interlocutores participan y sus turnos en grabaciones de atencion al cliente, como paso previo a la revision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; los tamanos de pack (199 MB en fp16, 107 MB en q8_0) sugieren una huella de memoria muy reducida, apta para CPU.
- GPU recomendadas: no especificadas; el runtime OpenASR soporta CPU y GPU sin modelos concretos listados.
- GPU de consumo: por el tamano del pack, es previsible que quepa en practicamente cualquier GPU de consumo, aunque no hay datos oficiales que lo confirmen.
- Opciones de despliegue: runtime OpenASR (`openasr pull nemotron-3-diarization:fp16` o `:q8`), con inferencia nativa en Rust; el modelo base esta disponible en GGUF para audio.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos de rendimiento en la informacion proporcionada. A nivel de licencia y formato, este paquete se distingue por ser un contenedor `.oasr` para OpenASR con ejecucion sin Python, mientras que el modelo upstream de NVIDIA y la conversion GGUF de audio.cpp son las alternativas directas de la misma familia.

| Modelo | Formato | Licencia | Notas |
|---|---|---|---|
| chameleon-ai/nemotron-3-diarization | `.oasr` (fp16, q8_0) | OpenMDW-1.1 | Runtime OpenASR, sin Python |
| audio-cpp/Nemotron-3-Diarization-GGUF | GGUF | OpenMDW-1.1 | Conversion BF16 para audio.cpp |
| nvidia/Nemotron-3-Diarization | no disponible | OpenMDW-1.1 | Modelo original de NVIDIA |

## Limitaciones y advertencias

- El modelo no transcribe: requiere un modelo ASR separado para obtener texto.
- La identificacion nominal de hablantes (nombre real) no es directa; necesita un speaker embedder y voz limpia suficiente.
- No hay informacion sobre sesgos, idiomas soportados ni comportamiento fuera de dominios de audio concretos.
- Riesgo de alucinacion no aplica en el sentido habitual (no genera texto), pero la precision de la diarizacion depende de la calidad del audio y de los solapamientos.
- Licencia OpenMDW-1.1: es necesario revisar sus terminos para uso comercial y redistribucion; al redistribuir hay que conservar la licencia y los avisos de origen.
- El paquete es una conversion de formato del modelo upstream; no incorpora mejoras de calidad respecto al original.
- Cualquier uso en produccion debe validar la precision de la diarizacion en el dominio concreto de audio, dado que no hay benchmarks publicados.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/chameleon-ai/nemotron-3-diarization
- Modelo base GGUF: https://huggingface.co/audio-cpp/Nemotron-3-Diarization-GGUF
- Modelo original de NVIDIA: https://huggingface.co/nvidia/Nemotron-3-Diarization
- Repositorio OpenASR: https://github.com/QuintinShaw/openasr
- Web de OpenASR: https://openasr.org
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
