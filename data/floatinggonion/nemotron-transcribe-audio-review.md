# FloatinggOnion/nemotron-transcribe-audio-review

## Resumen

Nemotron Transcribe audio review es un adaptador LoRA de rango 16 desarrollado por el usuario FloatinggOnion sobre el modelo base nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B. Su funcion no es transcribir audio, sino auditar un borrador de transcripcion frente a una grabacion en ingles: el adaptador recibe la grabacion y el borrador, y propone una de tres acciones (aceptar el borrador, derivarlo a un revisor humano o sugerir una edicion local concreta). Se trata, por tanto, de un modelo de control de calidad de transcripciones, no de un ASR generico.

El adaptador se entreno para la White Circle Halo Competition y parte del checkpoint Halo SFT del modelo base, con 1,5 epocas y una etapa posterior de rejection-sampling fine-tuning con semilla 43. El entrenamiento se realizo sobre el dataset FloatinggOnion/voxpopuli-audio-review-train, derivado de VoxPopuli, y la evaluacion se hizo sobre un conjunto congelado separado (FloatinggOnion/voxpopuli-audio-review-fresh).

Es relevante porque aborda un problema practico de los pipelines de transcripcion a escala: la revision humana de borradores ASR es costosa y dificil de priorizar. Un modelo que clasifica borradores y propone ediciones locales permite enrutar solo los casos dudosos a un revisor. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano del repo es de 0,0 GB, coherente con un adaptador PEFT de pesos ligeros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer del modelo base NVIDIA Nemotron 3.5 Transcribe 30B-A4B |
| Parametros totales | no disponible (adaptador LoRA de rango 16; el modelo base tiene 30B) |
| Parametros activos | no disponible (el modelo base es A4B, es decir, 4B activos segun su nomenclatura) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | openmdw-1.1 (NVIDIA Open Model license terms) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 que se aplica sobre las proyecciones de atencion de lenguaje compartidas del modelo base NVIDIA Nemotron 3.5 Transcribe 30B-A4B. El modelo base es un transformer multimodal orientado a transcripcion de audio con nomenclatura A4B, lo que indica una arquitectura con 4B de parametros activos sobre un total de 30B (probablemente un esquema de mezcla de expertos, aunque la model card no lo detalla). El adaptador no modifica el codificador de audio ni el resto de pesos del modelo base.

El proceso de entrenamiento parte del checkpoint Halo SFT del modelo base, se ejecuta durante 1,5 epocas y continua con una etapa de rejection-sampling fine-tuning con semilla 43. Los datos de entrenamiento provienen del dataset FloatinggOnion/voxpopuli-audio-review-train, y la evaluacion se realiza sobre un conjunto congelado independiente. La model card no especifica el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Auditoria de transcripciones: compara un borrador de transcripcion con la grabacion de audio en ingles y emite una recomendacion.
- Clasificacion de tres vias: aceptar el borrador, enviarlo a un revisor humano o proponer una edicion local.
- Edicion local de transcripciones: sugiere cambios concretos sobre el borrador, manteniendo el original para revision.
- Procesamiento de audio en ingles: hereda la capacidad de entrada de audio del modelo base.
- Razonamiento sobre discrepancias: evalua diferencias de contenido entre audio y texto, aunque la model card advierte que las diferencias de redaccion aceptables pueden generar discrepancias de referencia.
- No se documenta soporte de tool calling, function calling ni comportamiento agentico multi-paso.
- No se documenta thinking mode, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Control de calidad en pipelines de transcripcion masiva: el adaptador recibe cada borrador ASR junto con su audio y decide si es aceptable, reduciendo la carga de revision manual en lotes grandes de grabaciones en ingles.
- Enrutamiento a revision humana: los borradores marcados como dudosos se derivan a un revisor, mientras los aceptados pasan directamente a publicacion, lo que permite priorizar el esfuerzo humano.
- Correccion asistida de transcripciones: el modelo propone ediciones locales concretas sobre el borrador, que el revisor aplica o descarta conservando el original.
- Auditoria de proveedores ASR: permite comparar la calidad de distintos motores de transcripcion sobre el mismo audio y detectar patrones de error sistematicos.
- Generacion de subtitulos con garantia de calidad: en flujos de subtitulado en ingles, el adaptador filtra borradores antes de la publicacion final.
- Investigacion en evaluacion de ASR: el conjunto de evaluacion congelado y el adaptador permiten estudiar la correlacion entre decisiones automaticas y juicio humano.
- Formacion de revisores: las propuestas de edicion local sirven como material de ejemplo para entrenar a revisores humanos en criterios de aceptacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se ha medido el ahorro de tiempo de los revisores ni se ha establecido la precision de las ediciones automaticas.

## Requisitos de hardware

- El adaptador en si ocupa muy poco espacio (repo de 0,0 GB), pero requiere cargar el modelo base completo de 30B parametros para la inferencia.
- VRAM estimada: no disponible de forma oficial; para un modelo de 30B en precision completa se necesitan del orden de 60 GB o mas, y en cuantizaciones de 4 bits del orden de 15-20 GB, aunque estas cifras son estimaciones generales y no estan confirmadas para este modelo base.
- GPU recomendadas: no disponible; por tamano del modelo base, cabria esperar A100/H100 para precision completa y GPUs consumer de gama alta con cuantizacion, sin confirmacion oficial.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargarse junto al modelo base mediante la libreria PEFT; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada adaptadores comparables de auditoria de transcripciones. Como referencia, el propio modelo base nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B es la alternativa natural para transcripcion directa, pero no realiza la funcion de auditoria de borradores.

| Modelo | Parametros | Contexto | Funcion | Licencia |
|---|---|---|---|---|
| Nemotron Transcribe audio review (este adaptador) | LoRA r16 sobre base 30B | no disponible | Auditoria de transcripciones | openmdw-1.1 |
| nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B | 30B (A4B) | no disponible | Transcripcion ASR | NVIDIA Open Model |
| Alternativas de auditoria de transcripciones | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta ingles; no se ha entrenado ni evaluado en otros idiomas.
- Las discrepancias de referencia pueden incluir diferencias de redaccion aceptables, lo que puede generar falsos positivos en la deteccion de errores.
- No se ha medido la precision de las ediciones automaticas ni el ahorro de tiempo de los revisores, por lo que su valor operativo no esta cuantificado.
- El adaptador depende del checkpoint exacto del modelo base en la revision de entrenamiento; usar otra revision puede degradar el comportamiento.
- Licencia openmdw-1.1 con terminos de NVIDIA Open Model: es necesario revisar las condiciones de uso comercial antes de desplegarlo en produccion.
- Riesgo de alucinacion inherente al modelo base: las propuestas de edicion deben validarse contra el audio original y conservar siempre el borrador.
- Repositorio sin descargas ni validacion comunitaria; no hay evidencia externa de robustez en dominios distintos de VoxPopuli.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/FloatinggOnion/nemotron-transcribe-audio-review
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B
- Revision del modelo base usada en entrenamiento: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B/tree/c17667641642c4265ff2b7037dd101b7d4567634
- Licencia del modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B/blob/c17667641642c4265ff2b7037dd101b7d4567634/LICENSE
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Dataset de entrenamiento: https://huggingface.co/datasets/FloatinggOnion/voxpopuli-audio-review-train
- Dataset de evaluacion: https://huggingface.co/datasets/FloatinggOnion/voxpopuli-audio-review-fresh
- Writeup de la competicion: https://huggingface.co/spaces/FloatinggOnion/nemotron-transcribe-review
