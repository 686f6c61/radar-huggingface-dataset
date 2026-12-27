# happytunesai/dettato-gguf

## Resumen
`happytunesai/dettato-gguf` es un fichero GGUF que empaqueta en un unico archivo las cuatro redes del sistema de transcripcion musical automatica **dettato**, desarrollado por KobiMusic. El modelo convierte audio (grabaciones musicales) en MIDI, tarea conocida como automatic music transcription (AMT). Las cuatro redes incluidas son el transcriptor base, un reparador de evidencias, un agrupador de notas y una red especializada en bateria.

Este repositorio concreto no es un desarrollo propio de happytunesai: se trata de una copia sin cambios de `dettato-f16.gguf` del repositorio original `kobimusic/dettato-gguf`, publicada para que la aplicacion de escritorio MidiEditor AI (a partir de la version 3.2) disponga siempre del fichero exacto con el que fue probada. La relevancia radica en que el GGUF permite ejecutar la inferencia en C++ sin dependencias de Python, tal y como implementa el proyecto `dettato.cpp`.

El total de parametros declarados en los metadatos del Hub es de 32.484.250 y el repositorio ocupa aproximadamente 0,1 GB, con un unico fichero de pesos de 74 MB en precision f16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red neuronal para transcripcion de audio a MIDI; no se detalla en la informacion proporcionada) |
| Parametros totales | 32.484.250 |
| Parametros activos | no aplica (no consta que sea un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16 (unico fichero `dettato-f16.gguf`; no se indican otras variantes) |
| Idiomas soportados | no disponible (modelo de audio/MIDI, no de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria ggml) |

## Arquitectura y entrenamiento
La informacion disponible no describe la arquitectura interna de las redes. Se sabe que el fichero GGUF agrupa cuatro componentes diferenciados: el transcriptor (`kobimusic/dettato`, revision `a0d1e354`), el reparador de evidencias (`kobimusic/dettato-evidence`, revision `5633f28e`), el agrupador (`kobimusic/dettato-grouper`, revision `5a94cea2`) y la red de bateria (`kobimusic/dettato-drums`, revision `97801f23`). El autor original convirtio estos pesos a GGUF y la copia alojada en este repositorio conserva exactamente el mismo binario, con SHA-256 `73f08bfcad22c401c1e584229f2b49cb8097a9b539cc81fd29dca573d7585480`.

No se han facilitado datos sobre volumen de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas mas alla de la propia arquitectura en cuatro etapas (transcripcion, reparacion de evidencias, agrupacion y percusion). El unico dato relevante sobre los datos de entrenamiento es la advertencia del autor de que algunos datasets usados por el agrupador y la red de bateria tienen clausulas no comerciales.

## Capacidades
- Transcripcion automatica de musica a formato MIDI (audio-to-MIDI) en una sola pasada con las cuatro redes combinadas.
- Reparacion de evidencias: revision y correccion de las detecciones iniciales del transcriptor.
- Agrupacion de notas: organizacion de las notas detectadas en pistas o grupos coherentes (instrumentos, voces).
- Separacion y transcripcion de percusion y bateria mediante una red especializada.
- Ejecucion en C++ sin Python a traves de `dettato.cpp` y del formato GGUF.
- Integracion nativa en la aplicacion de escritorio MidiEditor AI mediante el menu MidiCreator > Transcribe > "Models...".
- No se documentan capacidades de texto, razonamiento, codigo, vision, tool calling ni agentes.

## Casos de uso
- **Transcripcion de grabaciones en el editor MIDI**: cargar un archivo de audio en MidiEditor AI y obtener un fichero MIDI editable, usando directamente el GGUF para evitar dependencias de Python.
- **Extraccion de partituras para musicos y transcripciones**: partiendo de una grabacion de un instrumento polifonico, generar MIDI para su posterior edicion o reescritura.
- **Separacion de percusion en produccion musical**: usar la red de bateria para aislar y transcribir la parte ritmica de una mezcla, util en remezclas o analisis de canciones.
- **Integracion en herramientas C++ sin entorno Python**: desarrolladores que quieran incorporar transcripcion musical en aplicaciones nativas pueden enlazar `dettato.cpp` con el fichero GGUF de 74 MB.
- **Analisis musicologico y comparativa de interpretaciones**: convertir varias interpretaciones de la misma obra a MIDI y comparar notas, tiempos y agrupaciones instrumentales.
- **Prototipado de asistentes para practica instrumental**: transcribir la ejecucion de un alumno y generar representaciones MIDI para evaluacion automatica, aunque esta aplicacion no viene implementada en el repositorio y requeriria desarrollo adicional.
- **Pipeline de produccion musical asistida**: como paso previo a la cuantizacion, armonizacion o reescritura de voces en entornos DAW que acepten MIDI.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- El unico fichero disponible es de 74 MB en precision f16, por lo que la huella de memoria es muy reducida en comparacion con modelos de lenguaje.
- VRAM estimada: no disponible en la documentacion; con 32,5 millones de parametros en f16 la inferencia cabria con holgura incluso en GPU de gama baja, pero no se aporta la cifra concreta.
- GPU recomendadas: no disponibles; el formato GGUF/ggml permite ejecucion en CPU.
- Cabe en GPU de consumo: si, por tamano (74 MB); no se especifican modelos concretos (RTX 4090, etc.).
- Opciones de despliegue: `dettato.cpp` (C++), ggml/GGUF, y la aplicacion de escritorio MidiEditor AI (version 3.2 o posterior). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo de audio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| happytunesai/dettato-gguf | AMT audio-to-MIDI | 32.484.250 | GGUF (f16) | Apache-2.0 con avisos de datasets no comerciales | Hugging Face (copia) |
| kobimusic/dettato-gguf | AMT audio-to-MIDI | 32.484.250 | GGUF (incluye precision completa) | Apache-2.0 con avisos de datasets no comerciales | Hugging Face (original) |
| kobimusic/dettato | AMT (transcriptor base) | no disponible | no disponible | Apache-2.0 | Hugging Face |
| kobimusic/dettato-evidence / -grouper / -drums | Subredes AMT | no disponible | no disponible | Apache-2.0 | Hugging Face |

No se dispone de informacion sobre otros modelos de transcripcion musical de referencia en la documentacion provideda, por lo que no se incluyen comparativas cuantitativas.

## Limitaciones y advertencias
- **Licencia**: el codigo y los pesos son Apache-2.0, pero el autor advierte de que algunos datasets usados para entrenar el agrupador y la red de bateria tienen clausulas no comerciales. Conviene revisar las paginas originales antes de uso comercial.
- **Repositorio no oficial**: esta copia no esta afiliada al autor original. Para obtener actualizaciones o la version en precision completa se debe acudir a `kobimusic/dettato-gguf`.
- **Sin garantia**: el repositorio se distribuye tal cual, sin garantia de ningun tipo.
- **Alcance reducido**: el fichero esta pensado para su uso en MidiEditor AI; no se documenta su comportamiento fuera de ese contexto.
- **Sin datos de evaluacion**: no hay benchmarks publicados en la informacion disponible, por lo que no se puede valorar la precision de transcripcion sin pruebas propias.
- **Sesgos y alucinacion**: no se documentan sesgos conocidos; al ser un modelo de audio no aplica el riesgo de alucinacion textual, aunque puede generar notas espurias o omitir eventos dependiendo de la grabacion.
- **Soporte multilingue**: no aplica, pero no hay informacion sobre idiomas en los metadatos ("no disponibles").

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/happytunesai/dettato-gguf
- Repositorio original del GGUF: https://huggingface.co/kobimusic/dettato-gguf
- Codigo original: https://github.com/kobimusic/dettato
- Perfil de pesos originales: https://huggingface.co/kobimusic
- Implementacion en C++ (`dettato.cpp`): https://github.com/hidude562/dettato.cpp
- Aplicacion MidiEditor AI: https://github.com/happytunesai/MidiEditor_AI
- Submodelos: https://huggingface.co/kobimusic/dettato, https://huggingface.co/kobimusic/dettato-evidence, https://huggingface.co/kobimusic/dettato-grouper, https://huggingface.co/kobimusic/dettato-drums
