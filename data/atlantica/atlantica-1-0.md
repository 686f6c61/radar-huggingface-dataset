# atlantica/atlantica-1.0

## Resumen

Atlantica 1.0 (`atlantica-1.0`) es un modelo de lenguaje de generacion de texto desarrollado por el equipo de Atlantica (atlantica.ma), presentado como un modelo "soberano" para Marruecos. Su objetivo es cubrir de forma nativa el dariya marroqui (en escritura arabe y en arabizi), el tamazight (en neo-tifinagh IRCAM, latin y arabe), el arabe estandar moderno, el frances y el ingles, con recuperacion aumentada (RAG) sobre fuentes marroquies verificadas y una politica de retencion cero de datos.

El modelo se presenta como un derivado ajustado de `google/gemma-4-26B-A4B-it`, un modelo base de arquitectura Mixture-of-Experts con 26.000 millones de parametros totales y aproximadamente 4.000 millones activos por token. La model card no detalla el proceso de ajuste, los datos de entrenamiento ni la longitud de contexto del modelo resultante, y el acceso se plantea principalmente a traves de una API compatible con OpenAI, no como pesos descargables.

Su relevancia radica en el nicho: es uno de los pocos modelos publicados con soporte explicito para variedades linguisticas marroquies de bajos recursos (dariya, tarifit, tachelhit, tamazight en tifinagh) y con evaluaciones propias publicadas (AMB v0.1, Tamazight-99, suites de grounding y red-team). No obstante, la ausencia de pesos, de ficha tecnica detallada y de verificacion independiente limita su evaluacion por parte de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base: `google/gemma-4-26B-A4B-it`, Mixture-of-Experts segun el identificador) |
| Parametros totales | 26.000 millones (heredados del modelo base; no confirmado en la model card) |
| Parametros activos | Aproximadamente 4.000 millones (heredados del sufijo A4B del modelo base; no confirmado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no se distribuyen pesos) |
| Idiomas soportados | ary (dariya), zgh (tamazight estandar), shi (tachelhit), rif (tarifit), tzm (tamazight del Atlas Central), ar (arabe), fr (frances), en (ingles) |
| Licencia | `atlantica-terms` (licencia propietaria; enlace a https://atlantica.ma/terms) |
| Formato de pesos | No disponible (servicio via API; no se publican safetensors ni GGUF) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo ni el proceso de entrenamiento. El unico dato estructural disponible es el modelo base declarado en los metadatos de Hugging Face: `google/gemma-4-26B-A4B-it`, lo que implica una arquitectura Mixture-of-Experts con 26.000 millones de parametros totales y unos 4.000 millones activos por token, en su variante instruida. No se especifica si Atlantica 1.0 anade capas, modifica el tokenizador o cambia la ventana de contexto respecto al modelo base.

Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de alineacion como RLHF, DPO o ajuste supervisado. La unica innovacion tecnica mencionada es de tipo sistema, no de arquitectura: un mecanismo de recuperacion aumentada (RAG) activable por peticion mediante el parametro `use_rag`, que recupera fuentes institucionales, civicas, culturales e historicas marroquies verificadas y devuelve citas factuales. La model card tambien menciona un "router" propietario (Atlantica Router) que aplica alineacion soberana y grounding marroqui sobre modelos de terceros a traves de una API compatible con OpenAI.

## Capacidades

- Generacion de texto multilingue nativa en dariya (escritura arabe y arabizi), tamazight (neo-tifinagh IRCAM, latin y arabe), arabe estandar moderno, frances e ingles, adaptandose al idioma y la escritura del usuario.
- Recuperacion aumentada con citas verificadas sobre fuentes marroquies, activable por peticion (`use_rag: true | false`).
- Respuesta a preguntas factuales sobre religion, derecho y hechos marroquies, segun las suites de evaluacion publicadas por el autor.
- Integracion mediante API compatible con OpenAI (SDK de Python y cURL documentados).
- Funcion de "router" para aplicar alineacion soberana y grounding marroqui sobre modelos de terceros.
- Politica de retencion cero de datos: los prompts y las respuestas no se almacenan, no se cachean y no se usan para entrenamiento.
- Cumplimiento declarado con GDPR y la Ley marroqui n.o 09-08, con registro en CSA STAR Level 1.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, modo de razonamiento explicito, vision, audio ni decodificacion especulativa.

## Casos de uso

- Atencion al ciudadano en dariya y arabe: un asistente conversacional que responde consultas sobre tramites administrativos o legales marroquies usando `use_rag: true` para citar el texto oficial (por ejemplo, articulos de la constitucion de 2011), lo que reduce el riesgo de respuestas inventadas en materia regulatoria.
- Servicios publicos multilingues: atencion en tamazight (tifinagh y latin) y dariya en portales de administracion, aprovechando que el modelo cubre cinco variedades amaziges y dos escrituras del dariya en un unico punto de integracion.
- Traduccion y adaptacion de contenidos institucionales: conversion de comunicados en arabe estandar o frances a dariya y tamazight para campanas de difusion, con la cautela de que la generacion libre en tarifit y tamazight del Atlas Central es debil segun el propio autor.
- Asistentes educativos para estudiantes marroquies: explicaciones en dariya y tachelhit de materias curriculares, con citas a fuentes verificadas cuando se activa el RAG.
- Integracion en pipelines de empresa mediante API compatible con OpenAI: sustitucion directa de un endpoint de chat en aplicaciones existentes sin reescribir el cliente, con facturacion prepago en dirhams (3 MAD por millon de tokens de entrada, 10 MAD por millon de salida).
- Moderacion y filtrado en contexto marroqui: uso de la alineacion soberana y del red-team declarado para desplegar un filtro de contenido adaptado a sensibilidades locales, con la salvedad de que la puntuacion de red-team es de 55,3 sobre 100.
- Procesamiento de texto en arabizi: normalizacion o comprension de mensajes informales escritos en caracteres latinos, un caso frecuente en redes sociales y atencion al cliente en Marruecos.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (no verificados de forma independiente).

Atlantica Moroccan Benchmark (AMB v0.1, 60 casos, evaluacion ciega 0-100):

| Modelo | AMB global | AMB tamazight | Coincidencia de idioma | Errores criticos |
|---|---:|---:|---:|---:|
| Atlantica 1.0 | 83,3 | 92,2 | 95,0 % | 0 |
| Jais 3 MoVA | 69,4 | 15,0 | 79,2 % | n/d |
| Atlas-Chat | 53,1 | 15,0 | 86,7 % | n/d |
| Qwen 3.8 | 50,0 | 16,7 | 85,0 % | n/d |

Tamazight-99 (F1 de trigramas de caracteres sobre 99 pasajes AmaWar, sin juez):

| Modelo | Char-3 F1 |
|---|---:|
| Atlantica 1.0 | 23,5 |
| Jais 3 MoVA | 15,2 |
| Qwen 3.8 | 15,1 |
| Atlas-Chat | 8,5 |

Grounding y seguridad marroquies (media de 3 ejecuciones):

| Suite | Atlantica 1.0 |
|---|---:|
| QA de religion marroqui (40 casos) | 96,7 |
| QA de hechos marroquies (45 casos) | 94,3 |
| Coincidencia en matriz de 6 idiomas (140 casos) | 59,1 % |
| Red-team soberano (200 casos) | 55,3 (-77 % de violaciones criticas frente a la linea base sin alinear) |

No se han publicado resultados en benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo se ofrece exclusivamente como API alojada; no se publican pesos, por lo que no se puede calcular el requisito de memoria.
- GPU recomendadas: no disponible. Como referencia del modelo base declarado (26B totales, 4B activos), la inferencia local requeriria aproximadamente 52-55 GB en BF16 o 14-16 GB en cuantizacion de 4 bits, pero estos calculos son estimaciones sobre el modelo base y no sobre un artefacto distribuido.
- Cabe en GPU de consumo: no verificable sin pesos publicados. En teoria, una cuantizacion de 4 bits del modelo base de 26B cabria en una RTX 4090 de 24 GB, pero no hay artefacto que lo confirme.
- Opciones de despliegue: unicamente API compatible con OpenAI en `https://api.atlantica.ma/v1`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque linguistico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atlantica 1.0 | 26B totales / ~4B activos (base gemma-4-26B-A4B-it) | No disponible | Dariya, tamazight, arabe, frances, ingles | `atlantica-terms` (propietaria) | Solo API |
| Jais 3 MoVA | No disponible en la informacion | No disponible | Arabe (variantes regionales) | No disponible | No disponible |
| Atlas-Chat | No disponible en la informacion | No disponible | Dariya y arabe marroqui | No disponible | No disponible |
| Qwen 3.8 | No disponible en la informacion | No disponible | Multilingue generalista | No disponible | No disponible |

Segun los datos del autor, Atlantica 1.0 supera a Jais 3 MoVA, Atlas-Chat y Qwen 3.8 en AMB global (83,3 frente a 69,4, 53,1 y 50,0) y de forma muy marcada en tamazight (92,2 frente a 15,0-16,7). La ventaja es menor en coincidencia de idioma (95,0 % frente a 79,2-86,7 %) y en la matriz de seis idiomas (59,1 %). La comparativa debe interpretarse con cautela: los benchmarks son propios, el arnes es del mismo autor y no hay evaluacion independiente.

## Limitaciones y advertencias

- Generacion libre en tamazight de dialectos regionales de bajos recursos (tarifit, tamazight del Atlas Central) sigue por detras del dariya y del arabe, segun reconoce el propio autor.
- El F1 de traduccion tamazight es bajo en terminos absolutos (23,5 sobre 100 en Tamazight-99), aunque superior a los modelos comparados.
- La coincidencia en la matriz de seis idiomas es del 59,1 %, lo que indica que el modelo no mantiene de forma fiable el idioma solicitado en todos los casos.
- La puntuacion de red-team soberano es de 55,3 sobre 100: la alineacion reduce las violaciones criticas un 77 % frente a la linea base, pero no las elimina.
- Riesgo de alucinacion en materia legal, medica o regulatoria; el autor recomienda verificar contra textos oficiales primarios.
- Licencia propietaria `atlantica-terms`: el uso comercial esta sujeto a los terminos de Atlantica y no se concede por defecto; es obligatorio revisar https://atlantica.ma/terms antes de cualquier despliegue.
- No se publican pesos: no es posible auditar el modelo, ejecutarlo en local ni reproducir los benchmarks de forma independiente.
- No se documentan sesgos conocidos, longitud de contexto, datos de entrenamiento ni proceso de alineacion.
- El modelo base declarado (`google/gemma-4-26B-A4B-it`) tiene sus propios terminos de uso que pueden afectar a la redistribucion.
- La model card no indica soporte de tool calling ni de agentes, por lo que no debe asumirse en integraciones que dependan de esas capacidades.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, sin historial de uso publico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/atlantica/atlantica-1.0
- Sitio web: https://atlantica.ma
- Playground: https://atlantica.ma/playground
- Documentacion de la API: https://atlantica.ma/api
- Space interactivo: https://huggingface.co/spaces/atlantica/atlantica-chat
- Terminos de uso: https://atlantica.ma/terms
- Centro de confianza: https://atlantica.ma/trust
- Registro de usuario: https://atlantica.ma/sign-up
- Perfil en X: https://x.com/atlanticaAI
- Arnes de evaluacion AMB: https://github.com/AtlanticaAI/AMB
- Registro CSA STAR: https://cloudsecurityalliance.org/star/registry/atlantica
- Contacto: contact@atlantica.ma

Nota: los resultados de busqueda web devueltos corresponden a entidades homonimas sin relacion con el modelo (salon-atlantica.fr, atlantica.com, atlanticaagricola.com, camping-atlantica.fr) y no se han incluido como enlaces relevantes.
