# hoangquocvietuet/sailor2-8b-viet-unwrap

## Resumen

sailor2-8b-viet-unwrap es un adaptador QLoRA publicado por el usuario hoangquocvietuet sobre el modelo base sail/Sailor2-8B-Chat. Su funcion es reescribir parrafos en vietnamita que suenan "a maquina" para que lean como escritos por una persona nativa, aplicando el minimo numero de cambios posible: conserva hechos, cifras y nombres propios, y devuelve el texto intacto cuando ya suena natural. No traduce, no resume, no verifica datos y no compone contenido nuevo; edita un borrador existente.

La version documentada en este repositorio es la 3b, que fue la entrada del autor a la competicion White Circle Halo en la pista ft-hf hasta el 9 de diciembre de 2026, fecha en la que la entrada paso al adaptador v7 (publicado en un repositorio aparte). El adaptador se entreno durante 3 epocas sobre los datos v3, que anaden publicaciones y comentarios de redes sociales a los cuatro registros anteriores. Se conservan como puntos de comparacion las versiones 1 (sin datos sociales), 2 (dos epocas sobre datos v2) y 3a (dos epocas sobre datos v3).

El modelo cubre seis registros de entrada: narrativa, noticia, blog, foro, publicacion en red social y comentario en red social. El codigo contempla un septimo registro (giải thích, "explicacion") que no tiene filas de entrenamiento. La relevancia practica es acotada pero clara: es una herramienta de post-edicion estilistica para vietnamita, no un modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | adaptador LoRA/QLoRA (PEFT) sobre transformer decoder-only (base Sailor2-8B-Chat) |
| Parametros totales | no disponible (el adaptador ocupa 0,7 GB en el repo; el base es un modelo de 8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Sailor2-8B-Chat, no declarada en la model card) |
| Tipos de cuantizacion | QLoRA en entrenamiento; el adaptador se sirve en safetensors y se combina con el base en bfloat16 |
| Idiomas soportados | vietnamita (vi) |
| Licencia | Apache-2.0 (la del modelo base, sin terminos adicionales) |
| Formato de pesos | safetensors (adaptador PEFT); requiere cargar el base por separado |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA sobre sail/Sailor2-8B-Chat, un modelo conversacional de 8B parametros especializado en el sudeste asiatico. La model card no detalla la configuracion interna de LoRA (rango, alpha, modulos objetivo), por lo que esos hiperparametros no estan disponibles. La inferencia se realiza con decodificacion greedy (do_sample=False, num_beams=1) y max_new_tokens=400, que es el ajuste usado en la evaluacion.

El conjunto de datos hoangquocvietuet/viet-unwrap-vi (v3) contiene 14.242 filas de entrenamiento y 1.497 de validacion, distribuidas en cinco tipos: reuse (6.684 filas de parrafo humano real emparejado con una reescritura maquinica y devuelto al original), soc (2.463 filas, 397 publicaciones y 2.066 comentarios, reescritura sintetica con voz de LLM emparejada de vuelta al texto humano), keep (3.573 filas, 1.231 de ellas sociales, texto ya natural donde el objetivo es identico a la entrada, para entrenar la no-operacion), t1 (1.079 borradores de profesor generados desde notas facticas compactas en ingles) y t2 (443 filas de texto humano con un tell inyectado y verificado por escaner, conservadas solo si un verificador confirma que no cambio ningun hecho). Las filas sociales representan el 25,94% del total de entrenamiento (en v2 eran el 30,05%).

La innovacion tecnica principal no esta en la arquitectura sino en el diseno del dataset: el uso de pares de ida y vuelta (humano a maquina a humano) y de ejemplos negativos de no-operacion para ensenar al modelo cuando no debe tocar el texto. El prompt de entrenamiento y evaluacion se construye con una unica funcion (prompt.py) para garantizar que ambos ven la misma instruccion, con un unico turno de usuario y el delimitador literal `<doan-van>`.

## Capacidades

- Reescritura estilistica de parrafos en vietnamita para eliminar el "tono maquina" conservando hechos, cifras y nombres propios.
- Edicion minima: devuelve el texto sin cambios cuando ya suena natural (capacidad de no-operacion entrenada explicitamente).
- Cobertura de seis registros: narrativa (văn kể), noticia (tin báo), blog (blog chia sẻ), foro (diễn đàn), publicacion en red social (bài đăng mạng xã hội) y comentario en red social (bình luận mạng xã hội).
- Preservacion de jerga, argot de internet y abreviaturas habituales en el registro de comentario social.
- Salida restringida al parrafo reescrito, sin preambulos ni explicaciones.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito segun la informacion disponible.
- No es multilingue: solo vietnamita.

## Casos de uso

- Post-edicion de articulos periodisticos generados por LLM: el modelo recibe un parrafo de noticia con tono maquinico y devuelve una version con voz humana manteniendo intactos los datos y nombres citados, lo que permite publicar borradores asistidos sin una revision estilistica manual completa.
- Limpieza de blogs corporativos: una empresa que redacta en vietnamita con asistencia de IA puede pasar cada parrafo por el adaptador para eliminar giros artificiales antes de publicar, con la garantia de que las cifras y nombres de producto no se alteran.
- Moderacion y humanizacion de comentarios en plataformas: en el registro de comentario social el modelo conserva jerga y abreviaturas, util para reescribir respuestas automaticas de atencion al cliente que suenan robotizadas sin perder el tono coloquial del usuario.
- Preparacion de contenido para foros y comunidades: los textos generados por plantillas o por LLM en el registro de foro se reescriben para integrarse con el estilo de la comunidad, respetando la opinion original del autor.
- Control de calidad editorial en pipelines de contenido: al devolver el texto intacto cuando ya es natural, el adaptador puede insertarse como paso opcional en un pipeline de publicacion sin degradar textos que ya pasaban la revision humana.
- Creacion de datasets de estilo: el adaptador sirve para generar pares (texto maquinico, texto humanizado) que alimenten otros entrenamientos o evaluaciones de naturalidad en vietnamita, dado su diseno de edicion minima y preservacion factica.
- Normalizacion de publicaciones en redes sociales: marcas que publican en vietnamita pueden pasar sus borradores por el registro social-post para que el texto mantenga un tono cotidiano y conserve los saltos de linea y el punto de vista del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el modelo fue puntuado con decodificacion greedy y max_new_tokens=400, pero no incluye las metricas obtenidas ni comparaciones numericas con otras versiones o modelos.

## Requisitos de hardware

- El adaptador pesa 0,7 GB, pero requiere cargar el modelo base sail/Sailor2-8B-Chat completo para inferencia.
- VRAM estimada para el base en bfloat16: aproximadamente 16 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 24 GB o mas.
- Cuantizacion del base a 8 bits o 4 bits (por ejemplo, con bitsandbytes) reduce el requisito a unos 10-12 GB y 6-8 GB respectivamente, aunque la model card no documenta configuraciones cuantizadas del adaptador.
- GPU recomendadas: A100 40/80 GB, H100 para despliegue de alto throughput; RTX 4090 (24 GB) es suficiente para el base en bfloat16 con margen ajustado.
- Cabe en GPU de consumo de gama alta (RTX 4090, RTX 3090 de 24 GB) si se usa el base en bfloat16 o cuantizado; en GPUs de 12-16 GB solo con cuantizacion agresiva.
- Opciones de despliegue: transformers + peft (el metodo documentado), vLLM con soporte de adaptadores LoRA, TGI con adaptadores; llama.cpp y Ollama requeririan fusionar el adaptador con el base y convertir a GGUF, algo no documentado por el autor.
- Latencia y throughput: no disponibles. La decodificacion greedy con max_new_tokens=400 es el unico parametro de generacion documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sailor2-8b-viet-unwrap (3b) | adaptador sobre 8B | no disponible | reescritura estilistica en vietnamita | Apache-2.0 | Hugging Face |
| sailor2-8b-viet-unwrap-v7 | adaptador sobre 8B | no disponible | misma tarea, entrada actual de la competicion | Apache-2.0 (segun base) | Hugging Face |
| sail/Sailor2-8B-Chat (base) | 8B | no disponible | chat generalista multilingue del sudeste asiatico | Apache-2.0 | Hugging Face |

La model card no proporciona comparaciones con modelos de terceros ni metricas que permitan situar el adaptador frente a alternativas genericas de reescritura. Las unicas comparaciones documentadas son internas: versiones 1, 2, 3a y 3b del propio adaptador, con diferencias en datos (presencia o no de filas sociales) y numero de epocas.

## Limitaciones y advertencias

- Ambito estrictamente limitado: solo edita texto en vietnamita; no traduce, no resume, no verifica hechos y no genera contenido nuevo.
- El registro giải thích existe en el codigo pero no tiene filas de entrenamiento, por lo que su comportamiento en ese registro no esta validado.
- Riesgo de alteracion factica: aunque el modelo se entrena para conservar hechos, cifras y nombres, no hay garantia formal y se recomienda revision humana en contextos sensibles.
- Riesgo de alucinacion en la reescritura: al ser un modelo generativo, puede introducir cambios no solicitados en textos largos o fuera de los seis registros entrenados.
- Sesgos: la model card no documenta analisis de sesgos; el dataset mezcla fuentes con licencias distintas y la composicion puede introducir sesgos de estilo o de registro.
- Licencia del adaptador Apache-2.0, pero los datos de entrenamiento (hoangquocvietuet/viet-unwrap-vi) son un paquete de licencia mixta: la card y el campo license de cada fila definen los terminos de cada fuente, lo que exige revision antes de uso comercial del modelo derivado.
- La version 3b ya no es la entrada activa de la competicion; el autor mantiene el v7 como version recomendada, por lo que 3b debe tratarse como punto de comparacion documentado.
- Sin datos publicados de benchmarks, latencia ni throughput, la evaluacion en produccion requiere pruebas propias.
- El prompt debe construirse con la funcion build_user documentada y el delimitador literal `<doan-van>`; desviarse del formato de entrenamiento puede degradar la calidad de la reescritura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hoangquocvietuet/sailor2-8b-viet-unwrap
- Version activa de la competicion (v7): https://huggingface.co/hoangquocvietuet/sailor2-8b-viet-unwrap-v7
- Modelo base: https://huggingface.co/sail/Sailor2-8B-Chat
- Dataset de entrenamiento: https://huggingface.co/datasets/hoangquocvietuet/viet-unwrap-vi
