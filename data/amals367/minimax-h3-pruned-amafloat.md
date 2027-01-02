# AmaLS367/MiniMax-H3-Pruned-AmaFloat

## Resumen

MiniMax-H3-Pruned-AmaFloat es una version podada y recomprimida del modelo de difusion MiniMax-H3 de MiniMaxAI, distribuida por el usuario AmaLS367 en un formato propietario llamado AmaFloat. Se trata de un modelo text-to-video con generacion conjunta de audio (text-to-audio-video) que permite generar clips con sonido en ComfyUI a partir de texto, de primer y ultimo fotograma (FL2VA) o de una imagen de referencia (Ref2VA). La innovacion principal es el formato AmaFloat: mantiene los pesos comprimidos en VRAM y restaura cada capa a sus valores BF16 exactos justo antes de ejecutarla.

La relevancia practica reside en la reduccion de huella: los ficheros pasan de 40,2 GB en BF16 a 27,9 GB en AmaFloat (un 30,7 % menos), lo que permite ejecutar el modelo en una GPU de 32 GB como una RTX 5090 o, con streaming de pesos desde SSD, incluso en una RTX 3050 de 4 GB con 16 GB de RAM. El repositorio ocupa 55,7 GB e incluye dos variantes de workflow.

Los parametros exactos del modelo base no se detallan en la informacion proporcionada; la model card solo menciona que la version completa del H3 tiene 33B de parametros, por lo que la variante podada seria algo menor, sin cifra confirmada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | difusion (modelo base MiniMax-H3, podado mediante AdaLN); detalles de bloque no disponibles |
| Parametros totales | no disponible (el H3 completo tiene 33B segun la model card; la variante podada no especifica cifra) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | AmaFloat (compresion sin perdida de pesos BF16) y BF16 |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license-agreement (etiquetada como other) |
| Formato de pesos | .amaf.safetensors (safetensors con formato AmaFloat); el base en BF16 |

## Arquitectura y entrenamiento

El modelo es un modelo de difusion para generacion de video con audio, derivado de MiniMax-H3 de MiniMaxAI, en su variante podada mediante AdaLN y redistribuida por Comfy-Org. La model card no describe la arquitectura interna del bloque (tipo de transformer de difusion, encoder de texto, VAE de video o codec de audio), por lo que esos detalles quedan como no disponibles. Lo que si se especifica es que el podado afecta a los parametros de AdaLN (adaptive layer norm), reduciendo el tamanio del checkpoint sin cambiar el procedimiento de inferencia.

La contribucion tecnica del repositorio es AmaFloat, un formato de compresion sin perdida disenado para modelos grandes: los tensores se almacenan comprimidos en VRAM y se descomprimen capa a capa a sus valores BF16 exactos justo antes de la ejecucion, de modo que el resultado numerico es identico al BF16 original. El autor indica que todos los tensores estan verificados. No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF o DPO, ya que el repositorio solo redistribuye pesos ya entrenados por el equipo de MiniMax.

## Capacidades

- Generacion de video a partir de texto con audio sincronizado (pipeline text-to-video y text-to-audio-video).
- Generacion condicionada por primer y ultimo fotograma (workflow FL2VA).
- Generacion condicionada por imagen o video de referencia (workflow Ref2VA), con entradas tipo `<Picture 1>`.
- Generacion de clips de al menos 124 frames a 960 x 544 y 50 pasos de denoising.
- Soporte de LoRA turbo de 4 pasos para acelerar la inferencia en hardware de gama baja.
- Integracion con ComfyUI como entorno de ejecucion principal.
- Capacidades multilingues, tool calling y agentes: no aplicables o no disponibles en un modelo de difusion de este tipo.

## Casos de uso

- Prototipado de video publicitario: generar clips cortos con sonido (5 segundos o 124 frames) en calidad 960 x 544 para validar guiones y storyboards antes de produccion, usando el workflow FL2VA con primer y ultimo fotograma para fijar la composicion.
- Contenido para redes sociales desde un equipo de escritorio: con una RTX 5090 de 32 GB se obtiene un clip completo en 6 o 7 minutos, lo que encaja en flujos de publicacion diaria sin infraestructura de servidor.
- Animacion de personajes a partir de una sola imagen: el workflow Ref2VA permite mantener la identidad visual de un personaje usando una imagen como `<Picture 1>` y generar escenas nuevas con coherencia.
- Iteracion creativa en estaciones de trabajo con poca VRAM: la ruta de streaming de pesos desde SSD permite generar un clip de 5 segundos en aproximadamente 11 minutos en una RTX 3050 de 4 GB con 16 GB de RAM y LoRA turbo de 4 pasos.
- Integracion en pipelines de ComfyUI para automatizacion editorial: generacion por lotes de clips con audio para banners, intros o fondos animados, aprovechando que el formato AmaFloat mantiene los pesos comprimidos en VRAM.
- Demos y evaluacion de calidad de modelos de difusion: el formato sin perdida permite comparar resultados entre BF16 y AmaFloat sin introducir ruido de cuantizacion, util para validaciones internas de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card si ofrece mediciones de inferencia:

| Configuracion | Resolucion / frames / pasos | Tiempo por paso de denoising | Clip completo (prompt a MP4) |
|---|---|---|---|
| FL2VA en GPU limitada a 32.607 MiB (NVIDIA L40S limitada) | 960 x 544, 124 frames, 50 pasos | 7,1 s | 6 a 7 min |
| Ref2VA en GPU limitada a 32.607 MiB (NVIDIA L40S limitada) | 960 x 544, 124 frames, 50 pasos | 7,7 s | 7 min |
| RTX 3050 4 GB + 16 GB RAM, LoRA turbo 4 pasos, 5 s de video | 960 x 544 | no disponible | aproximadamente 11 min |

Nota: las mediciones a 32 GB se tomaron en una NVIDIA L40S con la memoria limitada, no en una RTX 5090 real; la velocidad en una GPU de escritorio sera diferente por el uso de memoria del propio sistema.

## Requisitos de hardware

- VRAM para inferencia con AmaFloat: 27,9 GB de pesos comprimidos; se ha validado con una limitacion de 32.607 MiB (equivalentes a una RTX 5090).
- Alternativa sin AmaFloat: 40,2 GB en BF16, lo que exige al menos 48 GB de VRAM para cargar el modelo completo, o mas de 80 GB si se usa con margen.
- GPU recomendadas: NVIDIA L40S (48 GB) o RTX 5090 (32 GB) para ejecucion completa; GPUs de datacenter H100 o A100 no se mencionan en la informacion, aunque por capacidad no habria impedimento.
- GPU de consumo: cabe en RTX 5090 (32 GB) con AmaFloat; con streaming de pesos tambien se ha probado en una RTX 3050 de 4 GB con 16 GB de RAM.
- Requisitos de software: Linux y \`amafloat-torch\` 0.4.1 o superior para el modo de streaming en GPU de 4 GB; ComfyUI como interfaz de ejecucion.
- Opciones de despliegue: ComfyUI; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion de este tipo). La libreria declarada es amafloat.
- Rendimiento medido: 7,1 s por paso en FL2VA y 7,7 s por paso en Ref2VA a 960 x 544, 124 frames y 50 pasos; 6 a 7 minutos por clip completo en el caso FL2VA y 7 minutos en Ref2VA.

## Comparativa con modelos similares

| Modelo | Parametros | Licencia | Formato / tamanio | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MiniMax-H3-Pruned-AmaFloat | no disponible (base H3 de 33B) | minimax-h3-community-license-agreement | AmaFloat, 27,9 GB | Hugging Face, ComfyUI | Text-to-audio-video, workflows FL2VA y Ref2VA |
| MiniMax-H3-AmaFloat (completo) | 33B (segun model card) | minimax-h3-community-license-agreement | AmaFloat, no disponible | Hugging Face | Mismo formato, sin podado AdaLN |
| MiniMax-H3 (base, BF16) | no disponible | minimax-h3-community-license-agreement | BF16, 40,2 GB | Hugging Face, Comfy-Org | Version original sin recomprimir |

El resto de modelos comparables de la misma categoria no aparecen referenciados en la informacion proporcionada, por lo que no se dispone de comparacion de benchmarks.

## Limitaciones y advertencias

- Licencia geografica: el autor advierte de que la MiniMax H3 license no cubre el uso en la Union Europea, Reino Unido, Corea del Sur ni Estados Unidos, tanto para los pesos como para los videos generados. Esto afecta de forma directa a usuarios en Espana.
- Al ser un modelo de difusion podado, puede haber perdida de fidelidad respecto al H3 completo; el autor no publica comparativa cuantitativa entre ambas versiones.
- Las pruebas de rendimiento a 32 GB se hicieron en una L40S con la memoria limitada, no en una RTX 5090 real; el rendimiento en escritorio puede diferir.
- Los videos mas largos o de mayor resolucion que 960 x 544 y 124 frames no han sido probados segun la model card.
- La generacion de audio es parte nativa del modelo; el autor aclara que el sonido es tenue por diseno.
- Riesgo de alucinacion visual y artefactos propios de modelos de difusion: no se documenta ninguna evaluacion de sesgos.
- Sesgos, idiomas soportados y detalles de cuantizacion: no disponibles.
- Formato propietario: requiere la libreria \`amafloat-torch\` y no es intercambiable con pipelines estandar sin adaptacion.
- Repositorio sin descargas registradas en el momento de la consulta (0 descargas), lo que reduce el soporte comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/AmaLS367/MiniMax-H3-Pruned-AmaFloat
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Modelo completo AmaFloat: https://huggingface.co/AmaLS367/MiniMax-H3-AmaFloat
- Repositorio AmaFloat: https://github.com/AmaLS367/AmaFloat
- Documentacion de modelos grandes en portatil: https://github.com/AmaLS367/AmaFloat/blob/master/docs/big-models-laptop.md#minimax-h3
- Variante de Comfy-Org del modelo base: https://huggingface.co/Comfy-Org/MiniMax-H3
- Licencia: LICENSE incluido en el repositorio de Hugging Face
