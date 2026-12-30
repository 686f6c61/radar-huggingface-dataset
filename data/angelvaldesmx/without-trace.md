# angelvaldesmx/without-trace

## Resumen

Without-Trace es un modelo de generacion de texto especializado en coreografia para animacion vectorial, desarrollado por angelvaldesmx y publicado en Hugging Face el 30 de diciembre de 2026. Se presenta como un "cerebro de coreografia" construido sobre un VLM abierto congelado (la etiqueta del repositorio apunta a la familia qwen3_5), y su tarea no es generar video ni pixeles opacos, sino hojas de coreografia editables y medibles: capas, pivotes, anclas, contactos y estados declarados de forma explicita en un formato abierto.

El problema que aborda es el de la produccion repetitiva de animacion: en lugar de entregar un clip que hay que juzgar a ojo y regenerar por completo en cada intento, el modelo emite hojas de coreografia con modos de salida declarados (`vector_rebuild`, `hybrid`, `raster_puppet`, `no_animar`), grupos `layer-*` ordenados de atras hacia delante, `transform-origin` para cada rotacion y un sistema de anclas `anchors_v2` que fija personajes y props a la escena.

Es relevante ahora porque propone una alternativa verificable a la generacion de video generativa para casos de uso seriados —educacion, canales de datos curiosos, publicidad local, formacion interna— donde priman la consistencia entre piezas y el coste casi nulo por pieza, no el fotorrealismo. El repositorio ocupa 4,6 GB e incluye pesos en safetensors y cuantizaciones GGUF; el modelo se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM abierto congelado de la familia qwen3_5) con adaptador LoRA; arquitectura exacta no disponible |
| Parametros totales | No disponible (el recuento del Hub figura como no verificado; no se infiere tamano a partir de los pesos) |
| Parametros activos | No disponible (no se declara que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (535 MB) y GGUF Q8_0 (812 MB); pesos completos en safetensors |
| Idiomas soportados | Ingles (en) y espanol (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

Without-Trace se describe en la model card como un "cerebro de coreografia" construido sobre un VLM abierto congelado. El repositorio incluye la etiqueta `lora`, lo que indica que la adaptacion al dominio de coreografia vectorial se realiza mediante un adaptador LoRA sobre dicha base congelada, dentro de la familia `qwen3_5`. La model card no detalla el numero de capas, la dimension oculta, la atencion, el contexto nativo ni otras innovaciones de arquitectura. La capacidad declarada es *text-generation* con tipo conversacional.

El entrenamiento se documenta a nivel funcional, no numerico: la model card indica que las dos rutas del modelo —generar la hoja a partir de una descripcion de escena o trabajar sobre una imagen de referencia con overlays y "puppets" anclados— se entrena como pares explicados de con y sin referencia, para que el modelo aprenda la diferencia en lugar de adivinarla. Tambien se describe un comportamiento de pipeline por el que el modelo exige una referencia cuando la identidad o la marca exigen exactitud, y una salvaguarda por la que, si un hecho no cuenta con dos fuentes verificables, el pipeline se niega en lugar de inventarlo. No se publican el numero de tokens de entrenamiento, la composicion del dataset, ni si se empleo RLHF o DPO. La model card enlaza una seccion de "Dataset" y una evaluacion denominada "Evaluation V7 (unretouched)".

## Capacidades

- Generacion de hojas de coreografia para animacion vectorial a partir de texto o de una imagen de referencia.
- Decision explicita del modo de salida por escena: `vector_rebuild` (amplitud tipica ~22 px), `hybrid` (~18 px), `raster_puppet` (~6 px) y `no_animar` (0 px).
- Estructuracion por capas semanticas: grupos `layer-*` ordenados de atras hacia delante.
- Calculo de pivotes (`transform-origin`) para rotaciones y rebotes.
- Sistema de anclas `anchors_v2`: anclas de escena (suelo, silla, mesa, puerta), ancla de personaje con raiz configurable (`feet_center`, `hip_center`, `torso_center`, `head_center`), escala relativa a escena (`height_permille`) y control de contacto.
- Produccion de SVG y otros artefactos vectoriales editables.
- Generacion de subtitulos palabra por palabra con resaltado de palabra clave y sincronizacion emocional sobre el termino exacto.
- Reparto parametrico consistente (mujer, hombre, nino, bebe, persona mayor con baston, perro, gato), pensado para mantener identidad entre episodios.
- Overlays anclados a objetos reales en la imagen de referencia y modo puppet para rostros reales o renders hiperrealistas.
- Soporte conversacional de multiples turnos segun la etiqueta del repositorio.
- Capacidades multilingues limitadas a ingles y espanol.
- Funcionamiento sin imagen de partida: la escena se describe y la hoja se genera desde cero.

## Casos de uso

- **Educacion seriada.** Un centro o academia publica un video semanal. El modelo recibe la descripcion de la leccion y la referencia del personaje de la semana anterior; la hoja de coreografia mantiene identidad, estilo y anclas constantes entre lecciones, y el pipeline verifica el dato con dos fuentes antes de dibujar la primera escena, negandose en caso contrario.
- **Canales de datos curiosos.** Formatos "Did you know" o "Sabias que" con un gancho en los tres primeros segundos. El modelo reparte una escena por frase hablada, genera subtitulos palabra por palabra con la palabra clave resaltada y hace coincidir el golpe emocional con la palabra exacta.
- **Publicidad local a bajo coste.** Una tienda necesita treinta anuncios animados al mes con la misma mascota y el mismo estilo sin contratar un animador. La model card propone entregar el logotipo o la foto del producto como referencia; los overlays se anclan al objeto real y el coste por pieza es cercano a cero en comparacion con un render por segundo.
- **Formacion y onboarding interno.** Tutoriales que deben corregirse, no regenerarse: se abre la hoja, se mueve el ancla y se vuelve a renderizar. El resultado es versionable como codigo y revisable como documento, lo que permite revisiones por pares en un proceso de documentacion tecnica.
- **Prototipado de personajes y reparto.** Con el reparto parametrico se pueden generar variantes (mujer, hombre, nino, persona mayor con baston, perro, gato) sobre las mismas anclas para explorar un casting animado antes de comprometer un render externo.
- **Rebuild de iconografia y SVG existente.** Con el modo `vector_rebuild` el modelo redibuja por capas un icono o SVG limpio y asigna pivotes y amplitudes de unos 22 px, lo que sirve para animar bibliotecas de iconos o pictogramas ya existentes.
- **Animar sobre material real.** Con una foto o panel real y el modo `hybrid`, el modelo coloca overlays anclados a los objetos de la imagen, util para explicativos sobre fotografias de producto o diagramas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no se incluyen MMLU, HumanEval, GSM8K ni metricas comparativas numeric‌as en la model card; solo se menciona una evaluacion interna "Evaluation V7 (unretouched)" sin cifras accesibles en la informacion proporcionada).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano de pesos del repo (4,6 GB en safetensors) es un dato del repositorio, no un parametro verificado; ademas, la cuantizacion GGUF reducida ocupa 535 MB (Q4_K_M) y 812 MB (Q8_0), lo que sugiere despliegue viable en equipos modestos, pero no se publican medidas de VRAM de pico.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible de forma explicita; las cuantizaciones GGUF de 535 MB y 812 MB apuntan a que el modelo cuantizado cabe en GPU de consumo habituales, sin cifras verificadas.
- Opciones de despliegue: se distribuyen archivos GGUF (Q4_K_M y Q8_0), compatibles con motores de inferencia locales de GGUF; la model card menciona tambien un Docker de agente alojado en Hugging Face y una PWA para probar el modelo. No se detalla el soporte de vLLM, TGI u otros servidores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Without-Trace (angelvaldesmx) | No disponible | No disponible | Coreografia vectorial editable sobre VLM congelado con LoRA | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| Modelos comparables de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No se identifican en la informacion proporcionada modelos alternativos de la misma categoria para comparar parametros, contexto, rendimiento y licencia. La model card contrasta Without-Trace con modelos generativos de video de tipo Runway, pero sin ofrecer tablas comparativas ni resultados.

## Limitaciones y advertencias

- **Estado de investigacion.** La propia model card lo declara: es un lanzamiento de investigacion y "la linea de salida, no el techo". Advierte de leer la seccion de limites antes de construir sobre el modelo.
- **No sirve para fotorrealismo.** El modelo no esta construido para animacion realista de rostros, animacion 3D cinematografica ni render de calidad de cine. La propia model card incluye una tabla explicita de lo que no cubre.
- **No genera voz.** El audio es una capa de produccion ajena al modelo.
- **No sustituye el criterio artistico.** No sustituye al ojo de un artista para anatomia y estilo.
- **Idiomas limitados.** Solo ingles y espanol; no hay soporte declarado para otras lenguas.
- **Riesgo de alucinacion en datos factuales.** La model card afirma que el pipeline se niega a inventar si un hecho no tiene dos fuentes verificables, pero esa salvaguarda reside en el pipeline descrito y no es una garantia del propio modelo: cualquier uso fuera de ese pipeline debe asumir el riesgo habitual de alucinacion.
- **Identidad y marca.** Cuando se requiere identidad exacta sin imagen de referencia, la model card indica que el modelo deberia pedirla en lugar de inventarla; conviene verificar en produccion que cumple ese comportamiento.
- **Datos de rendimiento ausentes.** No hay benchmarks publicados, ni contexto nativo, ni parametros totales confirmados, lo que impide dimensionar el esfuerzo de integracion solo con la informacion de la model card.
- **Restricciones de licencia.** Apache 2.0 permite uso comercial con las obligaciones habituales de atribucion, pero el modelo se apoya en un VLM abierto congelado cuyas condiciones propias deben revisarse antes de distribuir derivados.
- **Adopcion nula.** Zero descargas y cero "likes" en el momento de la consulta; el repositorio se creo y se actualizo el mismo dia (30 de diciembre de 2026), por lo que no existe historial de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/angelvaldesmx/without-trace
- Resumen en espanol: https://huggingface.co/angelvaldesmx/without-trace/blob/main/README.es.md
- GGUF Q4_K_M (535 MB): https://huggingface.co/angelvaldesmx/without-trace/blob/main/gguf/without-trace-v7-Q4_K_M.gguf
- GGUF Q8_0 (812 MB): https://huggingface.co/angelvaldesmx/without-trace/blob/main/gguf/without-trace-v7-Q8_0.gguf
- Paper, blog, repositorio de codigo, demo adicional: no disponibles en la informacion proporcionada.
