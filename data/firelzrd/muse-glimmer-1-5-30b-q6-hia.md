# firelzrd/Muse-Glimmer-1.5-30B-Q6-HIA

## Resumen

Muse-Glimmer-1.5-30B-Q6-HIA es un repositorio de pesos cuantizados en 6 bits (Q6_K) del modelo multimodal Muse Glimmer 1.5 30B, publicado por el usuario firelzrd y pensado para ejecutarse en vLLM junto con HIA (Hierarchical Indexed Attention), una atencion dispersa sin entrenamiento que acelera contextos largos. El modelo base es meta-models/Muse-Glimmer-1.5-30B, con 27.854.794.240 parametros almacenados en el checkpoint y una licencia Apache 2.0.

El repositorio no modifica los pesos: todos los archivos son copias exactas del GGUF Q6_K publicado por AtomicChat y de los componentes INT4 de metadatos (tokenizador, configuracion y encoder de vision) del modelo original. Su relevancia practica reside en el compromiso entre memoria y velocidad: segun el autor, estos pesos rinden en vLLM con dos RTX 3090 de forma equivalente a los Q8 (173 tokens/s en codigo para una peticion) ocupando 12,6 GiB por GPU frente a 15,3 GiB, lo que deja espacio para casi duplicar la cache KV, admitir hasta 524.288 tokens de contexto o incluir el encoder de vision.

La cuantizacion Q6_K de este GGUF resuelve 29 de 43 problemas de programacion dificiles frente a 31 del Q8_0 y 24 del INT4, segun las mediciones recogidas en la model card, con una perplejidad entre un 0,3 % y un 0,8 % superior a Q8_0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base multimodal image-text-to-text; inferido transformer denso por los parametros y el formato de pesos) |
| Parametros totales | 27.854.794.240 (metadatos de pesos del Hub) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | Hasta 524.288 tokens en el servidor vLLM con HIA |
| Tipos de cuantizacion | Q6_K (este repo), Q8 con HIA e INT4 con HIA en repositorios hermanos; conversiones de referencia Q8_0 e INT4 |
| Idiomas soportados | No disponibles (la model card cita pruebas en ingles, japones y codigo) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Muse-Glimmer-1.5-30B-Q6_K.gguf) y safetensors (carpetas INT4 e INT4-assistant) |

## Arquitectura y entrenamiento

No se proporcionan detalles del corpus de entrenamiento, del numero de tokens ni de si hubo etapas de RLHF o DPO: la model card de este repositorio es una ficha de redistribucion cuantizada y delega la descripcion del entrenamiento en el modelo original (meta-models/Muse-Glimmer-1.5-30B). La arquitectura subyacente es un modelo multimodal de texto e imagen conversacional, con un encoder de vision configurado en la carpeta INT4 y un drafter DFlash-2 (carpeta INT4-assistant) destinado a decodificacion especulativa con arboles de borradores.

La innovacion tecnica destacable es HIA (Hierarchical Indexed Attention), una atencion dispersa entrenada a cero (training-free) implementada en el motor, no en los pesos. La inferencia se ejecuta en la rama hia-vllm-plus de github.com/firelzrd/hiattn mediante un script convert_q8.py que copia los codigos y escalas de 6 bits al formato del servidor sin recuantizar; el servidor admite parte de la cache KV en RAM (hasta 9 GiB por GPU) y hasta 4 imagenes por peticion. Las versiones de HIA para llama.cpp y Gufo no usan HIA con este GGUF.

## Capacidades

- Generacion de texto conversacional multi-turno en contextos largos, con pruebas del autor sobre textos de 91.000 tokens consultados simultaneamente.
- Procesamiento de imagen y texto (pipeline image-text-to-text), hasta 4 imagenes por peticion en la configuracion recomendada.
- Razonamiento y programacion: 29 de 43 problemas de programacion dificiles resueltos con los pesos Q6_K en llama.cpp sin HIA.
- Decodificacion especulativa mediante el drafter DFlash-2 (INT4-assistant) y arboles de borradores en vLLM.
- Atencion dispersa jerarquica para reducir el coste de atencion en contextos muy largos, con 32 codigos ocultos recuperados sobre 4 textos de 91.000 tokens en la prueba del autor.
- Soporte multilingue parcial: existen mediciones en ingles, japones y codigo; no se publica la lista completa de idiomas.
- Compatibilidad con endpoints (etiqueta endpoints_compatible) y despliegue en vLLM.
- No se documenta soporte de tool calling, function calling ni modos de razonamiento con etiquetas think.

## Casos de uso

- Analisis de documentacion extensa en local: el servidor admite contextos de hasta 524.288 tokens y el autor demo 32 codigos ocultos encontrados en cuatro textos de 91.000 tokens a 45-49 tokens/s cada uno, lo que permite preguntar sobre corpus muy grandes sin trocear.
- Atencion al cliente con memoria de conversacion: la combinacion de Q6 y cache KV ampliada (hasta 9 GiB de la cache en RAM por GPU) deja casi el doble de espacio que Q8, util para sesiones multi-turno largas en una pareja de GPU de 24 GB.
- Asistencia de programacion en un clúster casero: con 173 tokens/s en una peticion de codigo sobre dos RTX 3090 con NVLink, es viable completar codigo en editores o pipelines de revision, con la salvedad de que HIA es una aproximacion y puede alterar respuestas.
- Procesamiento de capturas o escaneos: el pipeline image-text-to-text acepta hasta 4 imagenes por peticion, adecuado para resumir pantallazos, diagramas o paginas escaneadas en flujos documentales.
- Investigacion sobre atencion dispersa: sirve como banco de pruebas reproducible para comparar HIA frente a atencion completa, reproduciendo las cifras del autor (2.769 tokens/s leyendo 26.500 tokens frente a 2.725 del Q8).
- Despliegue de bajo coste en dos GPU de consumo: 12,6 GiB de pesos por GPU permiten ejecutar un modelo de 27,8 mil millones de parametros con vision y contexto largo donde un servidor de 8 bits no dejaria espacio para KV ni encoder.
- Evaluacion de cuantizacion Q6_K frente a Q8_0 e INT4: útil para investigadores que quieran reproducir las comparaciones de calidad (29/31/24 problemas resueltos) y de perplejidad.

## Benchmarks y rendimiento

Velocidad medida en vLLM sobre dos RTX 3090 con NVLink, con HIA y arboles de borradores (tokens por segundo):

| Escenario | Q6 (este repo) | Q8 |
|---|---|---|
| Codigo, una peticion | 173 | 173 |
| Prosa en ingles | 74 a 77 | 79 a 83 |
| Prosa en japones | 59 | 57 a 58 |
| Lectura de 26.500 tokens | 2.769 | 2.725 |
| Pesos por GPU | 12,6 GiB | 15,3 GiB |

Calidad de los pesos medida en llama.cpp sin HIA:

| Metrica | Q6_K | Q8_0 | INT4 |
|---|---|---|---|
| Problemas de programacion dificiles resueltos (de 43) | 29 | 31 | 24 |
| Coincidencia del siguiente token con Q8_0 | 97 a 98 % | referencia | no disponible |
| Incremento de perplejidad | 0,3 a 0,8 % | referencia | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: 12,6 GiB de pesos por GPU con el reparto en dos tarjetas; el autor indica que el servidor puede alojar parte de la cache KV en RAM, hasta 9 GiB por GPU.
- Configuracion de referencia: dos RTX 3090 con NVLink, con encoder de vision opcional y hasta 4 imagenes por peticion.
- No cabe en una unica GPU de consumo de 24 GB con contexto de 524.288 tokens, porque los pesos ocupan 12,6 GiB por GPU en el reparto de dos y la cache KV adicional es considerable.
- Opciones de despliegue: exclusivamente vLLM con la rama hia-vllm-plus de github.com/firelzrd/hiattn y conversion previa con convert_q8.py, que necesita Python con numpy, torch, gguf y safetensors, ademas de unos 25 GB extra de disco.
- El GGUF tambien es utilizable en llama.cpp para medir calidad, pero sin HIA, segun la propia model card.
- Latencia y rendimiento: 173 tokens/s en codigo y 74-77 en prosa inglesa con arboles de borradores; 2.769 tokens/s de prellenado leyendo 26.500 tokens; 45-49 tokens/s por peticion en cuatro textos de 91.000 tokens simultaneos.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Rendimiento documentado | Licencia |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Q6-HIA (este) | 27,85 M | Q6_K | hasta 524.288 tokens | 173 tokens/s en codigo; 29/43 problemas | Apache 2.0 |
| Muse-Glimmer-1.5-30B-Q8-HIA | 27,85 M | Q8 | hasta 524.288 tokens | 173 tokens/s en codigo; 31/43 problemas; 15,3 GiB/GPU | Apache 2.0 |
| Muse-Glimmer-1.5-30B-INT4-HIA | 27,85 M | INT4 | no disponible | 24/43 problemas; pesos mas pequenos | Apache 2.0 |
| Muse-Glimmer-1.5-30B (original) | 27,85 M | precision completa | no disponible | no disponible | Apache 2.0 |

No se han encontrado en la informacion disponible otros modelos comparables de otro autor.

## Limitaciones y advertencias

- HIA es una aproximacion de atencion dispersa: las respuestas pueden diferir de las obtenidas con atencion completa, por lo que no conviene usarlo sin validacion en tareas sensibles a la exactitud.
- Las pruebas con imagenes se limitaron a dos imagenes, aunque la configuracion admite hasta cuatro.
- El procedimiento de despliegue es no estandar: exige una rama concreta del repositorio hiattn, scripts propios y 25 GB adicionales de disco; no hay integracion documentada con Ollama, TGI ni llama.cpp con HIA para este GGUF.
- La cuantizacion Q6_K pierde entre un 0,3 % y un 0,8 % de perplejidad y resuelve 2 de los 43 problemas de programacion que resuelve Q8_0.
- No se publica la lista completa de idiomas ni resultados de benchmarks estandar; las evaluaciones disponibles son las del autor del repositorio.
- La licencia es Apache 2.0, pero la model card remite a una politica de uso de Meta en INT4/USAGE_POLICY.md que debe revisarse antes de un uso comercial.
- El repositorio tiene 0 descargas y 0 me gusta en el momento de la consulta, y fue creado el 30 de diciembre de 2026, por lo que la validacion por parte de la comunidad es nula.
- La atribucion de los pesos corresponde a AtomicChat y meta-models; firelzrd solo redistribuye y documenta la configuracion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/firelzrd/Muse-Glimmer-1.5-30B-Q6-HIA
- Motor HIA (rama hia-vllm-plus): https://github.com/firelzrd/hiattn
- Documentacion de configuracion HIA: https://github.com/firelzrd/hiattn/blob/hia-vllm-plus/docs/HIA.md
- Pesos Q8 con HIA: https://huggingface.co/firelzrd/Muse-Glimmer-1.5-30B-Q8-HIA
- Pesos INT4 con HIA: https://huggingface.co/firelzrd/Muse-Glimmer-1.5-30B-INT4-HIA
- Modelo original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo base cuantizado INT4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Drafter DFlash-2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4-assistant
- GGUF de origen: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-GGUF
