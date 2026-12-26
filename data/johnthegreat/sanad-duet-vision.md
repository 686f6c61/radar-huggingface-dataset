# johnthegreat/Sanad-Duet-Vision

## Resumen

Sanad-Duet Vision es un sistema de inferencia enroutado (denominado "decision-index") que combina dos modelos existentes: WeMM-Decision, de Rover00, y Karpo Decision 31B FP8, de MachinePulseAI. El autor, johnthegreat, no ha entrenado pesos: publica un motor de decision que agrega las salidas de ambos componentes con una ponderacion 2/3 para WeMM y 1/3 para Karpo, carga ambos modelos en una unica GPU NVIDIA RTX PRO 6000 de 96 GB y procesa las peticiones en serie.

El sistema resuelve tareas de vision por computador formuladas como preguntas de eleccion multiple con entre 2 y 255 opciones sobre una a cuatro imagenes ordenadas. Segun la model card, sobre las 12.210 peticiones publicas de Vision 0.3 el par obtiene un indice de 84,32, lo que representa +1,06 puntos sobre WeMM en solitario (83,27) y +7,34 sobre Karpo en solitario (76,98), con un intervalo de confianza al 95% emparejado de +0,40 a +1,71.

Es relevante ahora porque demuestra un patron de composicion de modelos por agregacion en lugar de entrenamiento, con un pipeline reproducible (staging de checkpoints con verificacion SHA-256, entorno aislado con Bubblewrap y evaluacion con kit fijado por commit) orientado a resultados auditables por terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida por composicion: checkpoint WeMM-Decision (BF16) mas Karpo Decision 31B FP8 sobre Gemma 4 31B-it; agregacion por decision-index con probabilidades float64 por opcion |
| Parametros totales | No disponible de forma consolidada; el componente Karpo deriva de Gemma 4 31B-it (31B) y no se declara el tamano de WeMM |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | WeMM: 262.144 posiciones de texto; Karpo: 32.768 tokens. Limite efectivo del par no disponible |
| Tipos de cuantizacion | El componente Karpo se distribuye en FP8; WeMM se carga en BF16. No se declaran otras cuantizaciones del sistema completo |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (verificados por tamano y SHA-256 en el staging); repositorio con codigo de motor |
| Entrada | Una pregunta de eleccion con 2-255 opciones y de 1 a 4 imagenes ordenadas |
| Preprocesado de imagen | Redimensionado LANCZOS con preservacion de aspecto por encima de 1.638.400 pixeles por imagen; WeMM declara limite de aspecto 200:1; Karpo usa 560 tokens suaves por imagen |
| Agregacion | Probabilidades por opcion en float64; desempate por el orden de opciones suministrado; si un componente declara rechazo por capacidad se usa el resultado del otro |

## Arquitectura y entrenamiento

El sistema no es un modelo entrenado de cero, sino un motor de decision que orquesta dos modelos. El primer componente, WeMM-Decision, proviene de Rover00 y su runtime D3 procede del equipo de vLLM Semantic Router (Decision 3.0, referencia `vllm-sr/d3`). El segundo, Karpo Decision 31B FP8, procede de MachinePulseAI y se basa en Gemma 4 31B-it, con un adaptador de vision publicado en el repositorio de datasets de MachinePulseAI y un runtime de inferencia propio (`machinepulse-ai/karpo-decision`).

La agregacion se realiza a nivel de opciones: cada componente produce una distribucion de probabilidad sobre las opciones de la pregunta, el motor la agrega con ponderacion 2/3 para WeMM y 1/3 para Karpo y resuelve los empates por el orden de las opciones. La ponderacion se selecciono a partir de resultados publicos, no de un ajuste privado. El sistema carga ambos componentes en una sola GPU de 96 GB, comprueba memoria disponible en ambos y procesa una peticion cada vez.

No hubo entrenamiento de pesos por parte del autor ni se describe RLHF, DPO o ajuste adicional. El kit de evaluacion oficial Vision 0.3 esta fijado por commit (`apolinario/decision-index`), y los autores de WeMM no declaran el solapamiento de entrenamiento con estos benchmarks, lo que supone un caveat metodologico relevante para interpretar la ganancia reportada.

## Capacidades

- Clasificacion visual por eleccion multiple: responde una pregunta con 2 a 255 opciones sobre una a cuatro imagenes ordenadas.
- Razonamiento sobre secuencias de imagenes ordenadas (hasta cuatro fotogramas por peticion), con soporte de preguntas de tipo comparativo y de orden temporal.
- Gestion de rechazo por capacidad: cada componente puede declarar rechazo y el motor recurre al resultado del otro.
- Resiliencia de memoria: comprobacion de memoria disponible del dispositivo en ambos componentes.
- Restriccion de seguridad del limite de aspecto de imagen (200:1 en WeMM) y limite de resolucion efectiva mediante redimensionado LANCZOS.
- No se declara soporte de tool calling, function calling, agentes, modo "thinking" ni audio en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Evaluacion de preguntas visuales de eleccion multiple a escala: el sistema acepta lotes de hasta 12.210 peticiones estandarizadas y produce un indice agregado auditable, adecuado para benchmarks internos con kit de evaluacion fijado.
- Control de calidad visual en lineas de produccion: con una pregunta de 2-255 opciones y hasta cuatro imagenes ordenadas, permite clasificar defectos o estados de una pieza comparando fotogramas secuenciales, usando el rechazo por capacidad del componente como senal de inseguridad.
- Comparacion de documentos o pantallas: para tareas como verificar si una captura tras un cambio mantiene un estado esperado, la combinacion de 262.144 posiciones de texto en WeMM y 560 tokens suaves por imagen en Karpo permite procesar capturas de alta resolucion.
- Triaje con imagenes medicas o de inspeccion: al devolver distribucion de probabilidad por opcion (float64) y no solo una etiqueta, se puede fijar un umbral de confianza para derivar los casos ambiguos a revision humana.
- Seleccion de respuesta mas consistente entre dos modelos: el mecanismo de agregacion ponderada con desempate explicito y el uso del resultado del otro componente cuando uno se rechaza permiten usarlo como patron de referencia en pipelines de robustez ante fallos.
- Investigacion en agregacion de modelos: la infraestructura reproducible (staging con SHA-256, Bubblewrap sin red, build de `causal_conv1d` con CUDA 13.3 y GCC 13) sirve como base para reproducir y extender experimentos de mezcla de salidas entre modelos multimodales.

## Benchmarks y rendimiento

Indice publico de Vision 0.3 sobre 12.210 peticiones publicas, mismo conjunto de peticiones para los tres brazos:

| Motor | Indice publico Vision |
|---|---:|
| Sanad-Duet Vision | 84,32 |
| WeMM FP8 en solitario | 83,27 |
| Karpo FP8 en solitario | 76,98 |

Diferencia del par frente a WeMM: +1,06 puntos, con intervalo del 95% emparejado de +0,40 a +1,71 (4.000 remuestreos bootstrap, estratificado por benchmark y agrupado por imagen o escena original). El scorer oficial reporta cobertura completa en 11 benchmarks y cuenta como incorrecto un rechazo sobre una imagen de dos fotogramas. El resultado privado y la medicion oficial de latencia los ejecutan los mantenedores del benchmark y no se publican aqui. No hay resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM: el sistema esta disenado para cargar ambos componentes en una unica GPU NVIDIA RTX PRO 6000 de 96 GB, con una peticion en vuelo a la vez.
- Almacenamiento: unos 100 GB para los checkpoints preparados, ademas del espacio para el entorno y los datos de evaluacion reconstruidos localmente.
- GPU recomendadas: NVIDIA RTX PRO 6000 96 GB (unica configuracion descrita). No se documenta ejecucion equivalente en A100, H100 ni GPUs de consumo; por el tamano del componente Karpo (31B en FP8) mas WeMM, no cabe en GPUs de consumo con seguridad sin reducir precision o dividir componentes.
- Entorno requerido: Linux x86-64, Python 3.12.16, driver NVIDIA para CUDA 13, toolkit CUDA 13.3, GCC 13, espacios de nombres Bubblewrap sin privilegios y acceso a los nodos de dispositivo de la GPU seleccionada. Se compila `causal_conv1d` desde fuente.
- Despliegue: el repositorio proporciona motor propio (`start.sh`, `stage_models.py`) con ejecucion en directorio aislado sin red; no se declara soporte para vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: no se publica latencia ni throughput; el diseno de una peticion a la vez implica que el throughput depende del tiempo de respuesta de los dos componentes en serie.
- Check de CPU: existe una comprobacion en CPU (`cpu-check` con `--sources-only`) limitada a verificar recibos de codigo y ejercitar el kit con entradas sinteticas; no es una inferencia real del modelo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento (Vision 0.3) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Sanad-Duet Vision | Composicion decision-index de dos modelos | No disponible (Karpo sobre Gemma 4 31B-it) | 262.144 (WeMM) y 32.768 (Karpo) | 84,32 | Apache 2.0 | Hugging Face, repo con codigo |
| Rover00/WeMM-Decision | Modelo de vision con runtime D3 | No disponible | 262.144 posiciones de texto | 83,27 | No disponible | Hugging Face |
| MachinePulseAI/karpo-decision-31B-FP8 | Modelo de vision sobre Gemma 4 31B-it, FP8 | 31B | 32.768 tokens | 76,98 | No disponible | Hugging Face y GitHub |

Comparativa frente a los dos componentes: el par supera a WeMM en 1,06 puntos y a Karpo en 7,34 puntos con el mismo conjunto de peticiones, a costa de duplicar la carga de memoria y procesar en serie. No se han identificado otros modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- No hay pesos nuevos: cualquier mejora o defecto depende por completo de los dos componentes y de su runtime (D3 de vLLM Semantic Router y runtime de MachinePulseAI).
- Solapamiento no declarado: los autores de WeMM no informan de solapamiento entre entrenamiento y los benchmarks Vision 0.3, por lo que el indice de 84,32 podria no transferirse a una evaluacion privada. El propio autor indica que la puntuacion privada es desconocida.
- La ponderacion 2/3-1/3 se escogio usando resultados publicos, lo que introduce riesgo de ajuste al benchmark de referencia.
- Alcance funcional restringido: una pregunta de eleccion multiple y una a cuatro imagenes por peticion; no se documentan generacion libre, tool calling ni agentes.
- Procesamiento secuencial de una peticion a la vez, lo que limita el throughput en produccion.
- La licencia Apache 2.0 es la del repositorio de este sistema; las condiciones de los componentes aguas arriba (WeMM-Decision y Karpo Decision, y su base Gemma 4 31B-it) no se detallan en la informacion disponible y deben verificarse antes de un uso comercial.
- Los datos de evaluacion (imagenes, captions y peticiones) deben mantenerse en privado y reconstruirse bajo los terminos de cada dataset del kit fijado.
- Limitaciones idiomaticas: no se declaran idiomas soportados.
- Rechazo por capacidad y limites de imagen: el redimensionado a 1.638.400 pixeles y el limite de aspecto 200:1 pueden degradar casos con imagenes extremadamente panoramicas o de alta resolucion; se documenta un rechazo incorrecto sobre una imagen de dos fotogramas.
- Riesgo de alucinacion no cuantificado; al ser tarea de clasificacion sobre opciones, los errores se manifiestan como eleccion de opcion equivocada y no como texto inventado.
- Dependencia de un entorno muy especifico (CUDA 13.3, GCC 13, Python 3.12.16, Bubblewrap) y de unos 100 GB de almacenamiento, lo que complica el despliegue fuera de Linux x86-64.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/johnthegreat/Sanad-Duet-Vision
- Checkpoint WeMM-Decision: https://huggingface.co/Rover00/WeMM-Decision/tree/1543fbfcb171c7990607369e4c17329d3a7a6385
- Runtime D3 (vLLM Semantic Router Decision 3.0): https://huggingface.co/vllm-sr/d3
- Karpo Decision 31B FP8: https://huggingface.co/MachinePulseAI/karpo-decision-31B-FP8/tree/8ad00de488988e848fb9723f05d627c5f0a82846
- Runtime de inferencia Karpo: https://github.com/machinepulse-ai/karpo-decision/tree/fd8c6f302ead32162cce76fa27170257eea10125
- Adaptador de vision de Karpo: https://huggingface.co/datasets/MachinePulseAI/karpo-decision-31B-decision-index/blob/ea4e126d4ed40ad5d4ba1e6e231a2cad0e878e27/runs/karpo-decision-31B-vision/decision_index_vision.py
- Kit oficial Vision 0.3: https://github.com/apolinario/decision-index/tree/25c6ec7b6b5f44a216c63c3a700de3a9c6d6699d
