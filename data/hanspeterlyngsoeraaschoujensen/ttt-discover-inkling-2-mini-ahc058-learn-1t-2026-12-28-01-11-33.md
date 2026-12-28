# hanspeterlyngsoeraaschoujensen/ttt-discover-inkling-2-mini-ahc058-learn-1t-2026-12-28-01-11-33

## Resumen

`ttt-discover-inkling-2-mini-ahc058-learn-1t-2026-12-28-01-11-33` es un repositorio de adaptadores LoRA experimentales publicados por el usuario hanspeterlyngsoeraaschoujensen sobre el modelo base `thinkingmachines/Inkling-2-Mini`. No es un modelo entrenado desde cero, sino un archivo de pesos de adaptador generados durante ejecuciones de optimizacion de heuristicas del proyecto TTT-Discover, orientado a problemas de programacion competitiva de AtCoder sobre el endpoint gratuito Inkling 2 Mini de Tinker.

El repositorio tiene como objetivo permitir la reimportacion de los tensores originales de Tinker: cada directorio de paso contiene los tensores y un manifiesto con la configuracion LoRA necesaria para reanudar el entrenamiento mediante la API experimental de subida de pesos externos de Tinker. El archivo excluye explicitamente el estado del optimizador Adam (que se reinicia), el historial de experimentos y el estado de busqueda.

Por su naturaleza de artefacto de investigacion con 0 descargas y 0 likes, su relevancia es acotada: documenta un flujo de trabajo concreto de adaptacion LoRA para optimizacion de heuristicas y sirve de referencia tecnica para reproducir o continuar dichos experimentos, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: thinkingmachines/Inkling-2-Mini; adaptador LoRA) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (tensores LoRA de Tinker) |

Datos adicionales del repositorio: tamano de 1.5 GB, creado el 2026-12-28T09:57:51Z y actualizado el 2026-12-28T09:59:02Z. Etiquetas: `tinker`, `lora`, `ttt-discover`, `base_model:thinkingmachines/Inkling-2-Mini`, `base_model:adapter:thinkingmachines/Inkling-2-Mini`, `region:us`. Pipeline: no disponible (el autor lo marca como no disponible). No se indica el metodo de cuantizacion ni el tipo de tarea.

## Arquitectura y entrenamiento

El objeto publicado es un adaptador LoRA (Low-Rank Adaptation) sobre `thinkingmachines/Inkling-2-Mini`, no una arquitectura propia. La model card no describe la arquitectura del modelo base (transformer, MoE u otra), por lo que este dato queda como no disponible.

Respecto al entrenamiento, la unica informacion disponible indica que los adaptadores provienen de ejecuciones de optimizacion de heuristicas para problemas de AtCoder en el endpoint gratuito Inkling 2 Mini de Tinker, con el framework TTT-Discover. Cada paso se guarda con sus tensores originales y un manifiesto que permite reimportar los pesos mediante la API experimental de Tinker y reanudar el entrenamiento con la configuracion LoRA del manifiesto. El optimizador Adam arranca de cero (no se incluye su estado) y el archivo omite historiales de experimentos y estado de busqueda. No se detalla el numero de tokens, la composicion del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Adaptacion LoRA sobre `thinkingmachines/Inkling-2-Mini` orientada a optimizacion de heuristicas (problemas de AtCoder).
- Reimportacion de tensores y continuacion de entrenamiento mediante la API de pesos externos de Tinker con la config del manifiesto.
- Capacidades del modelo base no disponibles en la informacion proporcionada (generacion de texto, razonamiento, codigo, tool calling, agentes, multilingue, thinking mode, etc. no se documentan).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Reproduccion de experimentos TTT-Discover: reimportar los tensores del directorio de paso mediante la API de Tinker y continuar el entrenamiento LoRA para validar o extender resultados de optimizacion de heuristicas.
- Investigacion en adaptacion LoRA para programacion competitiva: partir de estos adaptadores como punto de referencia al estudiar como se comporta `Inkling-2-Mini` en problemas de AtCoder.
- Comparacion entre pasos de entrenamiento: al conservarse un directorio por paso con manifiesto, es posible auditar la evolucion de los adaptadores y comparar configuraciones.
- Base para ajuste fino posterior: usar los tensores LoRA como inicializacion para nuevos ciclos de entrenamiento con Adam reiniciado, sin arrastrar estado del experimento anterior.
- Integracion en pipelines de investigacion con Tinker: automatizar la subida y recarga de pesos externos para iterar rapidamente sobre heuristicas generadas por el modelo.
- Archivado de experimentos: dado que el repositorio omite historiales y estado de busqueda, sirve como copia compacta (1.5 GB) de los pesos adaptados para conservar y distribuir resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el tamano del repositorio (1.5 GB) corresponde a los tensores LoRA, no al modelo base.
- GPU recomendadas: no disponibles.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: reimportacion via API experimental de pesos externos de Tinker con la configuracion LoRA del manifiesto; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye modelos comparables (mismo tamano o misma tarea).

| Modelo | Parametros | Contexto | Benchmark | Licencia |
|---|---|---|---|---|
| `ttt-discover-inkling-2-mini-ahc058-learn-1t-2026-12-28-01-11-33` | no disponible (adaptador LoRA sobre Inkling-2-Mini) | no disponible | no disponible | no disponible |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un adaptador LoRA experimental, no un modelo independiente; requiere el modelo base `thinkingmachines/Inkling-2-Mini` para cualquier uso.
- La licencia no esta declarada en el repositorio; no puede asumirse uso comercial sin consultar la del modelo base y la del autor.
- El archivo no incluye el estado del optimizador Adam, historiales de experimentos ni estado de busqueda; el entrenamiento reanudado parte de Adam reiniciado.
- El manifiesto y la continuacion de entrenamiento dependen de una API experimental ("experimental external weights upload API") de Tinker, sujeta a cambios.
- No hay datos sobre idiomas, sesgos, alucinacion ni rendimiento del modelo base en la informacion disponible.
- Repositorio sin descargas ni likes y creado el mismo dia consultado; no hay evidencia de validacion externa de los adaptadores.
- No se especifica el pipeline (el propio campo figura como no disponible), por lo que no hay garantias sobre el formato de inferencia esperado.

## Enlaces

- Hugging Face: https://huggingface.co/hanspeterlyngsoeraaschoujensen/ttt-discover-inkling-2-mini-ahc058-learn-1t-2026-12-28-01-11-33
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Otros enlaces relevantes encontrados en la busqueda web: no disponibles (el unico resultado de busqueda, sobre BYDFi, no guarda relacion con el modelo).
