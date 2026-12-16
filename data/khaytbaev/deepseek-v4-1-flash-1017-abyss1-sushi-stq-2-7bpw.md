# khaytbaev/DeepSeek-V4.1-Flash-1017-Abyss1-Sushi-STQ-2.7bpw

## Resumen

`khaytbaev/DeepSeek-V4.1-Flash-1017-Abyss1-Sushi-STQ-2.7bpw` es una cuantizacion de terceros publicada por el usuario khaytbaev sobre el modelo `MoonMath-ai/DeepSeek-V4.1-Flash-1017-uncensored`, a su vez derivado de la familia DeepSeek-V4.1-Flash. Se trata de un checkpoint con modificaciones de tipo "abliterated" y "uncensored" (eliminacion o atenuacion de los mecanismos de rechazo del modelo original) y comprimido mediante el esquema STQ (Sushi) a 2,7 bits por peso (bpw), orientado a ejecucion en Apple Silicon.

El repositorio ocupa 400,1 GB, lo que indica un modelo de gran tamano cuantizado de forma agresiva; sin embargo, la informacion disponible no especifica el numero de parametros totales ni activos, ni la arquitectura interna mas alla de la etiqueta `deepseek_v41`. La licencia declarada es MIT y el acceso esta restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargarlo.

Su relevancia es limitada y experimental: cuenta con 2 descargas y 0 likes, no tiene pipeline declarado ni idiomas documentados, y no se han publicado benchmarks. Debe tratarse como un artefacto de cuantizacion comunitario, no como un lanzamiento oficial de DeepSeek.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `deepseek_v41` (familia DeepSeek V4.1; detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | STQ (Sushi) a 2,7 bpw; etiqueta `fp8` presente en el repo |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 400,1 GB) |

## Arquitectura y entrenamiento

La informacion disponible solo identifica la arquitectura mediante la etiqueta `deepseek_v41`, correspondiente a la familia DeepSeek V4.1, y el pipeline de cuantizacion STQ (Sushi) a 2,7 bits por peso. No se documentan en la ficha el numero de capas, la dimension del modelo, el tipo de atencion, ni si emplea mezcla de expertos (MoE). Tampoco se especifican los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO.

El modelo base declarado es `MoonMath-ai/DeepSeek-V4.1-Flash-1017-uncensored`, con una variante intermedia `beamster/DeepSeek-V4.1-Flash-1017-Sushi-STQ-2.7bpw`. Las etiquetas `uncensored` y `abliterated` indican que se han aplicado tecnicas de edicion de pesos para reducir los comportamientos de rechazo del modelo original; no se detalla la metodologia ni el impacto sobre capacidades. La cuantizacion a 2,7 bpw es una compresion muy agresiva, pensada para reducir el espacio en disco y la memoria necesaria en equipos Apple Silicon, a costa de una perdida de fidelidad numerica no cuantificada en la informacion disponible.

## Capacidades

- Generacion de texto autoregresiva, heredada del modelo base DeepSeek-V4.1-Flash (capacidades concretas no verificadas en esta ficha).
- Razonamiento y codigo: presumibles por la familia base, sin datos de evaluacion disponibles.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas del repo esta vacio).
- Modo "uncensored"/"abliterated": el modelo ha sido modificado para reducir rechazos, lo que afecta al comportamiento en consultas sensibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Inferencia local en Apple Silicon: el formato STQ a 2,7 bpw y la etiqueta `apple-silicon` apuntan a ejecucion en Mac con memoria unificada, reduciendo el espacio en disco frente a pesos fp16 o fp8.
- Investigacion sobre cuantizacion extrema: util como caso de estudio para medir la degradacion de calidad a 2,7 bpw frente al modelo base sin cuantizar.
- Estudio de tecnicas de abliteration: permite comparar el comportamiento del modelo modificado frente al original en tareas de seguridad y rechazo.
- Experimentos de evaluacion de robustez: analizar como la combinacion de cuantizacion agresiva y edicion de pesos afecta a la coherencia y a la tasa de alucinacion.
- Pruebas de despliegue en entornos con memoria limitada: validar si un modelo de este tamano comprimido a 2,7 bpw es viable en hardware de consumo.
- Reproduccion de pipelines de cuantizacion STQ: el repositorio sirve como referencia para replicar el proceso sobre otros checkpoints de la misma familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable. El repo ocupa 400,1 GB en disco; a 2,7 bpw, la memoria necesaria en inferencia depende del numero de parametros, que no se ha verificado. No se debe inferir el tamano a partir del recuento de parametros sin verificar.
- GPU recomendadas: no disponibles. La etiqueta `apple-silicon` sugiere ejecucion en Mac con memoria unificada de gran capacidad (equipos con 64 GB o mas, segun el tamano real del modelo, no confirmado).
- Compatibilidad con GPU de consumo: no confirmada; un repo de 400 GB excede con claridad la memoria de cualquier GPU de consumo individual.
- Opciones de despliegue: no se documentan en la informacion disponible (no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI para el formato STQ).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| khaytbaev/DeepSeek-V4.1-Flash-1017-Abyss1-Sushi-STQ-2.7bpw | no disponible | no disponible | STQ 2,7 bpw | MIT | Gated, 2 descargas |
| beamster/DeepSeek-V4.1-Flash-1017-Sushi-STQ-2.7bpw | no disponible | no disponible | STQ 2,7 bpw | no disponible | Modelo base intermedio |
| MoonMath-ai/DeepSeek-V4.1-Flash-1017-uncensored | no disponible | no disponible | no disponible | no disponible | Modelo base declarado |

No se dispone de datos de rendimiento ni de especificaciones detalladas de las alternativas para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Cuantizacion a 2,7 bpw: compresion muy agresiva que puede degradar la calidad, la coherencia y la precision en tareas de razonamiento y codigo; no hay evaluacion publicada que cuantifique la perdida.
- Modificacion "uncensored"/"abliterated": reduce los rechazos del modelo, lo que incrementa el riesgo de generar contenido inapropiado o danoso y complica su uso en produccion con requisitos de seguridad.
- Riesgo de alucinacion: no evaluado; la combinacion de cuantizacion extrema y edicion de pesos puede aumentar la probabilidad de respuestas incorrectas.
- Idiomas y contexto: no documentados, por lo que no se puede garantizar soporte multilingue ni una ventana de contexto concreta.
- Licencia MIT declarada, pero el acceso es restringido (gated) y requiere aceptar condiciones en Hugging Face; conviene verificar las condiciones del modelo base antes de un uso comercial.
- Repositorio de terceros con 2 descargas y 0 likes: sin validacion comunitaria, sin pipeline declarado y sin benchmarks; no recomendado para entornos de produccion sin evaluacion propia.
- El recuento de parametros no esta verificado; no se deben inferir requisitos de VRAM a partir del tamano del repo.

## Enlaces

- Hugging Face: https://huggingface.co/khaytbaev/DeepSeek-V4.1-Flash-1017-Abyss1-Sushi-STQ-2.7bpw
- Modelo base intermedio: https://huggingface.co/beamster/DeepSeek-V4.1-Flash-1017-Sushi-STQ-2.7bpw
- Modelo base declarado: https://huggingface.co/MoonMath-ai/DeepSeek-V4.1-Flash-1017-uncensored
