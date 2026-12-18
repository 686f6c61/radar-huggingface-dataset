# loubb/pianopoet

## Resumen

PianoPoet es un modelo conjunto para transcripcion y renderizacion de piano solista expresivo. Desarrollado por un equipo de investigacion vinculado a Sony (el repositorio de codigo se aloja en la organizacion `sony` de GitHub), resuelve dos tareas complementarias con un unico modelo autorregresivo: convertir audio en MIDI (transcripcion) y convertir MIDI en audio (renderizacion), con la particularidad de que la renderizacion puede condicionarse a una grabacion de referencia corta para transferir caracteristicas expresivas.

El modelo se distribuye en dos checkpoints en formato safetensors: los pesos del modelo conjunto (`pianopoet.safetensors`) y los de un codec de audio neuronal propio denominado PianoPoet DAC (`pianopoet-dac.safetensors`). El repositorio ocupa 2,0 GB. Se publica bajo licencia Apache 2.0 y esta asociado al articulo arXiv 2612.11981, "PianoPoet: Unifying Piano Transcription and Rendering via Autoregressive Modeling".

Su relevancia radica en unificar en una sola arquitectura autorregresiva dos pipelines que tradicionalmente se abordan por separado (transcripcion AMT y sintesis/renderizacion expresiva), lo que habilita casos de uso como la edicion de interpretaciones, la transferencia de estilo entre grabaciones y la generacion de audio pianistico a partir de partituras simbolicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo autorregresivo conjunto con codec de audio neuronal (PianoPoet DAC); no disponible el detalle de bloques |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica / no disponible (modelo de audio, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (dos checkpoints: `pianopoet.safetensors` y `pianopoet-dac.safetensors`) |

## Arquitectura y entrenamiento

PianoPoet se presenta como un modelo autorregresivo que unifica transcripcion (audio a MIDI) y renderizacion (MIDI a audio). La renderizacion admite condicionamiento sobre una grabacion de referencia corta, lo que permite transferir caracteristicas expresivas de una interpretacion a otra. El modelo se apoya en un codec de audio neuronal propio, PianoPoet DAC, cuyos pesos se publican por separado; este codec tokeniza el audio en representaciones discretas que el modelo autorregresivo puede modelar.

El checkpoint principal se entrena sobre MAESTRO, un corpus estandar de piano clasico con alineaciones de audio y MIDI. Para la fase de transcripcion se emplean tecnicas de aumento de forma de onda: el repositorio incluye un archivo `assets.tar.gz` con respuestas al impulso y grabaciones de ruido de fondo que deben extraerse en la raiz del repositorio de codigo. No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion detallada del dataset ni de si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Transcripcion de piano solista de audio a MIDI de forma expresiva.
- Renderizacion de MIDI a audio de piano.
- Renderizacion condicionada a una grabacion de referencia corta (transferencia de estilo expresivo).
- Modelado autorregresivo de audio mediante el codec PianoPoet DAC.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, tool calling, agentes ni multilingue, al tratarse de un modelo especifico de audio.

## Casos de uso

- Transcripcion de grabaciones de piano a MIDI: el modelo convierte una interpretacion de piano solista en una representacion simbolica editable, util para musicologos, transcriptores y herramientas de notacion.
- Renderizacion expresiva de partituras MIDI: a partir de un MIDI se genera audio de piano con dinamica y articulacion, evitando sintetizadores rigidos.
- Transferencia de estilo entre interpretaciones: usando una grabacion de referencia corta como condicion, se puede renderizar un MIDI con el fraseo y la expresividad de otro pianista.
- Edicion y correccion de interpretaciones: transcribir una grabacion, modificar notas en el MIDI y volver a renderizar manteniendo caracteristicas expresivas de la toma original.
- Generacion de datos aumentados para entrenamiento: producir pares audio-MIDI sinteticos con variaciones expresivas para entrenar otros sistemas de transcripcion.
- Investigacion en modelado musical autorregresivo: el modelo y su codec DAC sirven como base para experimentos de representacion discreta de audio y generacion condicionada.
- Sistemas de practica musical: comparar la transcripcion de una interpretacion del estudiante con la partitura de referencia y renderizar una version expresiva como guia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 2,0 GB, lo que da una cota inferior aproximada del peso de los checkpoints, pero no se especifica la memoria necesaria en ejecucion.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el tamano del repositorio (2,0 GB) sugiere que los pesos caben en GPU de consumo modernas, pero no hay confirmacion en la documentacion.
- Opciones de despliegue: no disponible; el codigo de referencia se distribuye en el repositorio de GitHub del proyecto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables (parametros, contexto, rendimiento o licencia) para establecer una comparativa cuantitativa. La propuesta diferencial de PianoPoet frente a sistemas separados de transcripcion y sintesis es la unificacion en un unico modelo autorregresivo con renderizacion condicionada por referencia.

## Limitaciones y advertencias

- El modelo esta especializado en piano solista; no se documenta su comportamiento en otros instrumentos, ensembles o generos.
- Entrenado sobre MAESTRO (piano clasico), por lo que puede generalizar peor a otros estilos (jazz, pop, piano contemporaneo).
- No hay informacion publicada sobre sesgos, tasas de alucinacion en transcripcion ni errores tipicos.
- No se documentan limitaciones de longitud de contexto ni de idioma (no aplica).
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; conviene revisar las condiciones del repositorio de codigo asociado.
- Requiere descargar y extraer `assets.tar.gz` (respuestas al impulso y ruido) para reproducir el pipeline de transcripcion; sin estos assets el comportamiento puede diferir.
- El proyecto tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, por lo que no hay evidencia comunitaria de robustez en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/loubb/pianopoet
- Paper (arXiv): https://arxiv.org/abs/2612.11981
- Codigo (GitHub): https://github.com/sony/pianopoet-open
- Demo: https://zzaudio.github.io/pianopoet-demopage/
- Checkpoint principal: https://huggingface.co/loubb/pianopoet/resolve/main/pianopoet.safetensors
- Codec DAC: https://huggingface.co/loubb/pianopoet/resolve/main/pianopoet-dac.safetensors
- Assets de entrenamiento: https://huggingface.co/loubb/pianopoet/resolve/main/assets.tar.gz
