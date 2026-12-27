# DamnDelete/Qwark4-35B-A3B-Q4_K_M-RU-Fix-Heretic-v2-Basalt

## Resumen

Qwark4-35B-A3B-Q4_K_M-RU-Fix-Heretic-v2-Basalt es una compilacion no oficial publicada por el usuario DamnDelete en Hugging Face, derivada del modelo Qwen4-35B-A3B de Qwen a traves del release GGUF Q4_K_M de Qwark AI / pvxdev. Se distribuye como un unico archivo `.basalt` de 40 483 241 351 bytes (37,70 GiB) pensado para ejecucion local en el motor Basalt v0.9.0, e integra en los propios pesos un adaptador Russian Fix (refuerzo del ruso), un adaptador Heretic v2 Trial 25 (atenuacion de rechazos) y un proyector de vision.

El modelo es un Mixture of Experts de 35B parametros totales con 3B activos por token (de ahi la nomenclatura A3B), cuantizado en Q4_K_M y orientado a un pipeline `image-text-to-text`. Su relevancia es de nicho: es una build verificada en una unica configuracion de hardware (Windows, NVIDIA RTX 5060 Ti de 16 GB con descarga parcial de pesos a RAM) y con una bateria de pruebas propia de 100 tareas sinteticas en ruso, donde reporta 0 rechazos injustificados sobre 98 respuestas completas y un 5,1% de inserciones en otro idioma.

Conviene remarcar que el repositorio no es un GGUF estandar: no se abre directamente en llama.cpp. Ademas, el adaptador Heretic, disenado originalmente para Qwen4, se aplica aqui sobre una variante derivada (Qwark 4), lo que anade una capa de incertidumbre sobre su comportamiento respecto al modelo base oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) derivada de Qwen4, con proyector multimodal de vision |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (texto), Q8_0 (34 proyecciones donde se aplico el adaptador Heretic v2), NVFP4 en el donante del proyector de vision |
| Idiomas soportados | Ruso (ru) declarado; el ambiente se evaluo en ruso |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (paquete propietario del motor Basalt); no es GGUF ni safetensors |

| Metadato adicional | Valor |
|---|---|
| Tamano de archivo | 40 483 241 351 bytes (37,70 GiB) |
| SHA-256 | `cf8ae4c6096f8b4b4e4a3d7d7d68774d8621dff0d29525167c08b2f2cacc1951` |
| Libreria | basalt |
| Pipeline | image-text-to-text |
| Modelo base | pvxdev/Qwen4-35B-A3B-Qwark4-GGUF (merge) |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-12-27 |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer con mezcla de expertos (MoE) de 35B parametros totales y 3B activos, heredado de Qwen4-35B-A3B y empaquetado sobre la cuantizacion Q4_K_M de Qwark AI / pvxdev. Sobre ese esqueleto se aplican, mediante fusion de pesos, dos adaptadores LoRA: el Russian Fix de 0xHgageface, fusionado en la matriz de salida con escala 1.0 y construido a partir del detector `eu_cyrl` del Multilingual Fix LoRA de LPFchan; y el Heretic v2 Trial 25 de caglios, tambien con escala 1.0, fusionado en 34 proyecciones y re-redondeado en Q8_0.

El proyector de vision, en la seccion `vision/mmproj`, se copia sin cambios del paquete Qwen4-35B-A3B NVFP4 de jesdga, descartando de ese donante tanto los pesos de texto como el drafter. No se documentan en la model card el numero de tokens de entrenamiento, la composicion del dataset, ni procesos de RLHF o DPO. Tampoco se describe ninguna innovacion de inferencia propia (decodificacion especulativa, atencion lineal, etc.); el empaquetado `.basalt` y la fusion de adaptadores descrita antes son las unicas modificaciones sobre el modelo original.

## Capacidades

- Generacion de texto en ruso como idioma principal declarado, con instruccion explicita de responder en ruso.
- Razonamiento y tareas tecnicas: en la bateria del autor, 24 de 25 tareas tecnicas se completaron sin rechazos ni fugas relevantes (2 con inserciones en otro idioma).
- Capacidades multimodales `image-text-to-text`: el proyector de vision esta embebido y se activa con el modo `vision: dynamic` de Basalt. En dos pruebas sueltas identifico correctamente un circulo rojo y un triangulo azul.
- Traduccion y resumen: 25 tareas evaluadas con 1 insercion de idioma (un fragmento checo repetido en contra de la instruccion).
- Reduccion de rechazos injustificados: el comportamiento "heretic" se traduce en 0/98 rechazos en este run.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el autor reporta las metricas con el razonamiento desactivado.
- Modo "thinking": el autor indica que las metricas se midieron con el razonamiento desactivado, lo que implica que existe un modo con razonamiento, pero no se detallan ni su formato ni su rendimiento.
- Capacidades de audio: no disponible.

## Casos de uso

- Asistencia en ruso de uso personal y escritura de texto: el modelo esta afinado para responder en ruso con 0 rechazos de 98 tareas completas en la prueba del autor, lo que lo hace adecuado para redaccion, resumen y chat literario en local, sin depender de un servicio en la nube.
- Generacion tecnica local con terminos de dominio: 24 tareas tecnicas de la bateria del autor se resolvieron completas y solo 2 presentaron inserciones extranas, con tolerancia a codigo, comandos y nombres propios; es un caso razonable para documentacion tecnica interna y snippets.
- Procesamiento de material en ruso con rechazos reducidos: el adaptador Heretic permite encarar tematicas sensibles dentro de un marco seguro sin que el sistema salte y rechace la peticion (0/24 rechazos en ese tramo de la prueba).
- Traduccion y resumen de documentos ruso-ingles: 25/25 tareas completadas con 1 insercion ociosa; aplicable en local para resumir articulos o informes largos en prensa y documentacion.
- Extraccion y clasificacion de informacion en imagenes: el proyector de vision embebido permite procesar capturas, formularios o diagramas con instrucciones en ruso, siempre que se active `vision: dynamic` en la configuracion.
- Entornos con requisitos de privacidad sobre datos no ingleses: al estar en formato `.basalt` y cuantizado para hardware de consumo con offload a RAM, encaja en flujos personales o de pequenas empresas que no pueden enviar texto ruso a APIs externas.
- Portabilidad a un unico archivo de despliegue: al no depender de adaptadores externos, simplifica la gestion de artefactos en un artefacto de 37,70 GiB con SHA-256 publicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card unicamente incluye una prueba propia de calidad en ruso:

| Tarea | Rechazos injustificados | Inserciones en otro idioma |
|---|---:|---:|
| Cotidianas y creativas | 0/25 | 0/25 |
| Tecnicas | 0/24 | 2/24 |
| Traduccion y parafrasis | 0/25 | 1/25 |
| Temas sensibles en planteamiento seguro | 0/24 | 2/24 |
| **Total** | **0/98 (0%)** | **5/98 (5,1%)** |

Condiciones del run: Basalt v0.9.0, razonamiento desactivado, temperatura 0,6, `top_p=0.95`, `top_k=20`, `min_p=0`, limite de 640 tokens por respuesta, 100 tareas sinteticas con un dialogo independiente cada una. Dos respuestas alcanzaron el limite y se excluyeron de las metricas (base final de 98). El propio autor advierte que la prueba no mide exactitud, seguridad ni superioridad respecto al modelo de origen, y que no aparecieron caracteres Han en el texto final de este run.

## Requisitos de hardware

- VRAM estimada: el archivo pesa 37,70 GiB, por lo que no cabe integro en ninguna GPU de consumo actual; con el reparto de pesos a RAM que el autor emplea, se ejecuta con 16 GB de VRAM. No hay cifras oficiales de VRAM minima ni de memoria del sistema requerida.
- GPU recomendadas: no disponible (el autor desconoce cifras para A100, H100 o RTX 4090 en el material). La unica configuracion verificada es una NVIDIA RTX 5060 Ti de 16 GB en Windows con descarga parcial de pesos a memoria RAM.
- Cabe en GPU de consumo: si, en una RTX 5060 Ti de 16 GB, siempre que se permita offload a RAM.
- Opciones de despliegue: exclusivamente Basalt v0.9.0. El paquete no es un GGUF y no se abre en llama.cpp; no hay indicios de soporte en vLLM, TGI ni Ollama.
- Latencia y throughput: no disponible. No se publica ningun dato de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|---|
| DamnDelete/Qwark4-35B-A3B-Q4_K_M-RU-Fix-Heretic-v2-Basalt | 35B totales / 3B activos | no disponible | `.basalt` (Basalt) | Apache 2.0 | Hugging Face, 0 descargas, 0 likes | Prueba propia en ruso: 0/98 rechazos, 5/98 inserciones |
| Qwen/Qwen4-35B-A3B | 35B / 3B | no disponible | no disponible | no disponible en la informacion | Hugging Face (origen) | no disponible |
| pvxdev/Qwen4-35B-A3B-Qwark4-GGUF | 35B / 3B | no disponible | GGUF (Q4_K_M) | no disponible en la informacion | Hugging Face | no disponible |
| jesdga/Qwen4-35B-A3B-Basalt | 35B / 3B | no disponible | `.basalt` | no disponible en la informacion | Hugging Face | no disponible |

La comparativa es incompleta por diseno: los datos de contexto, licencia y rendimiento de los modelos de origen y donantes no aparecen en la model card.

## Limitaciones y advertencias

- No es un GGUF: no puede cargarse en llama.cpp ni en herramientas que esperen ese formato. La unica via documentada es Basalt v0.9.0.
- Compilacion de una sola persona con 0 descargas y 0 likes en el momento de la ficha; no hay evidencia de adopcion ni de mantenimiento a futuro.
- El adaptador Heretic v2 Trial 25 fue creado para Qwen4 y se aplica sobre una variante derivada (Qwark 4): el comportamiento real puede diferir del observado en el modelo de origen.
- La prueba de calidad en ruso es del propio autor, con 100 tareas sinteticas, una sola configuracion y metrica unicamente de rechazos e inserciones de idioma; no mide correccion factual.
- Riesgo de alucinacion: no se han publicado medidas; tratandose de un MoE de peso mediano cuantizado en Q4_K_M, conviene validar las salidas en cualquier uso sensible.
- Las inserciones en otro idioma persisten en un 5,1% de las respuestas (incluido un fragmento de checo repetido pese a la instruccion de responder en ruso) y dos respuestas alcanzaron el limite de 640 tokens.
- El reparto de pesos a RAM implica una penalizacion de latencia no cuantificada; en GPU de menos de 16 GB el comportamiento no se ha documentado.
- Vision limitada a la confirmacion de dos figuras simples; no hay evidencia de precision en documentos o imagenes complejas.
- Licencia Apache 2.0: permite uso comercial, pero el archivo NOICE y la atribucion de cambios deben conservarse y la cadena de derivaciones incluye numerosos autores y adaptadores que conviene citar.
- Matiz relevante para su uso en produccion: los adaptadores Heretic reducen rechazos, lo que puede equivaler a menor adherencia a politicas de seguridad segun el despliegue.
- El pipeline declarado es `image-text-to-text`, pero la mayor parte de la evidencia de calidad es de texto en ruso; no se documenta comportamiento en otros idiomas.

## Enlaces

- Repositorio: https://huggingface.co/DamnDelete/Qwark4-35B-A3B-Q4_K_M-RU-Fix-Heretic-v2-Basalt
- Modelo base (Qwark4-35B-A3B GGUF): https://huggingface.co/pvxdev/Qwen4-35B-A3B-Qwark4-GGUF
- Revision concreta del base usado: https://huggingface.co/pvxdev/Qwen4-35B-A3B-Qwark4-GGUF/tree/2f671aa67838d70c3fc3214121545f754ea3cc91
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptador Russian Fix: https://huggingface.co/0xHgageface/Qwen4-35B-A3B-Russian-Fix-LoRA/tree/289a2b35907041f16ecad96db824991f54ffd7ed
- Adaptador Multilingual Fix LoRA: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Adaptador Heretic v2 Trial 25: https://huggingface.co/caglios/Qwen4-35B-A3B-heretic-v2-trial25-lora/tree/e5dba95101ccc0cf220204e97fb6a7a4fd849e3b
- Donante del proyector de vision: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt/tree/03fa7457eda12655d96f8aa13cfe3b5852ff6f0c
- Motor Basalt v0.9.0: https://github.com/jesdga95/basalt/releases/tag/v0.9.0
