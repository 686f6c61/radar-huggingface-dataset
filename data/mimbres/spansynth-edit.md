# mimbres/spansynth-edit

## Resumen

SpanSynth-Edit es un modelo de difusión para audio desarrollado por el usuario mimbres, orientado a la síntesis y edición de mezclas musicales multi-instrumento guiadas por MIDI. El modelo resuelve un problema concreto: modificar una grabación musical existente (añadir, eliminar o alterar notas) sin necesidad de volver a interpretarla ni de disponer de las pistas por separado, regenerando únicamente la región seleccionada y usando el audio circundante como guía de timbre.

Técnicamente es un modelo de flow matching implementado sobre la librería diffusers, con un total de 480.828.384 parámetros (aproximadamente 0,48 mil millones) y un repositorio de 3,3 GB. Su pipeline es audio-to-audio y acepta como entradas un audio de referencia y una partitura MIDI revisada. Está publicado bajo licencia Apache 2.0, lo que facilita su uso comercial, y se distribuye en formato safetensors junto con el código de inferencia en el repositorio.

Es relevante ahora porque combina dos tareas que habitualmente requieren modelos separados (transcripción y síntesis) en un único flujo de edición: se transcribe el audio con YourMT3+, se edita la pianola y se regenera el fragmento afectado. El modelo está pensado para caber en hardware modesto (unos 3,9 GiB de VRAM en pico) y ofrece integración con Diffusers, una CLI propia, una demo web y un flujo de ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión con flow matching (pipeline audio-to-audio sobre diffusers) |
| Parametros totales | 480.828.384 (0,48 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio por defecto de 20,48 s por generación) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; inferencia en bfloat16) |
| Idiomas soportados | No disponible (modelo de audio, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

SpanSynth-Edit es un modelo generativo de audio basado en flow matching, la formulación de difusión continua que aprende un campo de velocidad entre una distribución de ruido y la distribución de datos. El pipeline es audio-to-audio: recibe un audio de referencia, una partitura MIDI revisada y una región temporal a regenerar, y sintetiza esa región condicionada por el contexto acústico circundante y por la información MIDI. El modelo incorpora un códec de audio cuyos pesos se descargan automáticamente junto con los del modelo principal.

La model card describe dos métodos de edición: el método por defecto, que regenera la región a partir del MIDI revisado completo (incluyendo las notas que deben permanecer iguales), y FlowEdit, que recibe además el MIDI original como fuente y permite una edición más dirigida. El entrenamiento se apoya en mezclas multi-instrumento con anotación MIDI, y el flujo de trabajo recomendado usa YourMT3+ para transcribir el audio de entrada a MIDI antes de editarlo. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Síntesis de audio musical a partir de MIDI (midi-to-audio) para mezclas multi-instrumento.
- Edición de audio existente (audio-to-audio): añadir, eliminar o modificar notas revisando el MIDI de la grabación.
- Generación localizada por región: regenera solo el fragmento seleccionado y conserva el resto de la grabación.
- Guiado por timbre: usa el audio circundante como referencia para que el fragmento generado encaje con la instrumentación.
- Dos modos de edición: método por defecto y FlowEdit con MIDI fuente.
- Integración con Diffusers mediante `SpanSynthEditPipeline` y `custom_pipeline='pipeline'`.
- CLI propia (`spansynth-edit edit`) para ejecutar ediciones desde línea de comandos.
- Compatible con GPU NVIDIA (CUDA, bfloat16), Apple Silicon (MPS) y CPU.
- Flujo de trabajo con ComfyUI y editor de pianola.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de texto o visión: es un modelo exclusivamente de audio.

## Casos de uso

- Corrección de interpretaciones musicales: un productor detecta una nota desafinada o un acorde erróneo en una toma y corrige el MIDI en esa región; el modelo regenera solo ese fragmento manteniendo el timbre del resto de la grabación.
- Reescritura de arreglos sobre una mezcla ya grabada: se añaden o eliminan instrumentos modificando la pianola y regenerando las regiones afectadas, sin necesidad de stems separados.
- Prototipado rápido de ideas musicales: a partir de un MIDI boceto, el modelo sintetiza una mezcla multi-instrumento que sirve como maqueta para evaluar el arreglo antes de la producción final.
- Restauración y limpieza de grabaciones: eliminar notas espurias o pasajes no deseados en una grabación mediante edición del MIDI transcrito con YourMT3+, regenerando únicamente el tramo problemático.
- Edición asistida en estudio: integrado en ComfyUI, permite a un técnico iterar sobre regiones concretas de una pista con un editor visual de pianola, comparando versiones sin salir del flujo de trabajo.
- Generación de variaciones controladas: con FlowEdit y el MIDI fuente, producir variantes de un mismo pasaje modificando notas concretas manteniendo la estructura armónica y el timbre de referencia.
- Docencia e investigación en síntesis musical: el modelo sirve como banco de pruebas para estudiar edición condicionada por MIDI y flow matching aplicado a audio, dado su tamaño reducido y su licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una sección de resultados y un paper en arXiv (2609.25546), pero los datos numéricos no figuran en la información proporcionada.

## Requisitos de hardware

- VRAM estimada en pico: unos 3,9 GiB en una GH200 con la configuración por defecto (recorte de 20,48 s, 16 pasos, CFG 2,0).
- VRAM recomendada por el autor: 6 GB para GPU NVIDIA con soporte de bfloat16.
- GPU recomendadas: cualquier NVIDIA con CUDA y bfloat16; el autor cita una GH200 para las mediciones. Cabe en GPU de consumo con 6 GB o más (por ejemplo, RTX 3060, RTX 4060, RTX 4070, RTX 4090).
- Apple Silicon: soportado vía Metal (PyTorch MPS); probado en un M1 Pro con 16 GB de memoria unificada y PyTorch 2.13.
- CPU: inferencia soportada, aunque sin datos de latencia publicados.
- Opciones de despliegue: Diffusers (`DiffusionPipeline` con `custom_pipeline='pipeline'`), CLI `spansynth-edit`, demo web local, Hugging Face Spaces y ComfyUI.
- Latencia y throughput: no disponibles; la configuración por defecto usa 16 pasos Euler con CFG 2,0.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni comparaciones con otros modelos de síntesis o edición musical, por lo que no es posible establecer una comparativa rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en audio musical: no procesa texto, código ni imágenes.
- La calidad de la edición depende de la precisión de la transcripción MIDI previa (YourMT3+ en el flujo recomendado); errores de transcripción se propagan al resultado.
- La generación se realiza por ventanas (20,48 s por defecto), lo que limita el tratamiento de piezas largas a ediciones por regiones.
- No se han publicado datos sobre sesgos del dataset de entrenamiento ni sobre el comportamiento con instrumentos poco representados.
- Riesgo de artefactos o inconsistencias tímbricas en las fronteras de la región regenerada, especialmente si el contexto acústico es escaso.
- No hay información sobre idiomas ni sobre cobertura geográfica o estilística del corpus de entrenamiento.
- Licencia Apache 2.0: permite uso comercial y modificación, pero conviene revisar las licencias de los pesos del códec descargados por separado y de las herramientas auxiliares (YourMT3+).
- El modelo tiene pocas descargas (17) y likes (4) en el momento de la consulta, lo que indica una validación comunitaria todavía limitada; para producción conviene evaluar su robustez con datos propios.
- La model card no detalla el número de tokens de entrenamiento ni la composición del dataset, lo que dificulta estimar su dominio de generalización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mimbres/spansynth-edit
- Paper en arXiv: https://arxiv.org/abs/2609.25546
- Repositorio en GitHub: https://github.com/mimbres/spansynth-edit
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/mimbres/spansynth-edit
- Página de demos de audio: https://mimbres.github.io/spansynth-edit/
- Configuración local de la app web: https://github.com/mimbres/spansynth-edit/blob/main/app/README.md
- Flujo de ComfyUI y editor de pianola: https://github.com/mimbres/spansynth-edit/blob/main/comfyui/README.md
