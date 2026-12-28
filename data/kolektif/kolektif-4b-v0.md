# kolektif/kolektif-4b-v0

## Resumen

Kolektif-4B v0 es una publicacion de investigacion de la organizacion kolektif que adapta el modelo multimodal Qwen/Qwen3-VL-4B-Instruct (4.000 millones de parametros, licencia Apache 2.0) mediante dos adaptadores LoRA independientes entrenados con QLoRA: un adaptador lector de recibos (nota) y un adaptador de preguntas y respuestas fiscales contables en indonesio. El modelo convierte la foto de un recibo de un pequeno negocio (UMKM) en un JSON estricto con contrato `nota v2` y responde consultas sobre normativa fiscal indonesia citando documentos y articulos, rechazando responder cuando el contexto no contiene la informacion.

La relevancia del lanzamiento es metodologica mas que de rendimiento bruto: el autor publica por primera vez un banco de evaluacion propio (NotaBench, con metrica Kolektif Grade) y un conjunto de evaluacion fiscal (Kolektif-Tax-Eval v0, 150 items con 20 fuera de corpus), acompanados de bandas de semillas, controles de aumento de datos y una medicion de que la fusion de ambos adaptadores en un unico checkpoint degrada las citas fiscales unos 11 puntos. Es un ejemplo poco comun de ficha que documenta varianza de entrenamiento y limites de confianza en lugar de presentar un unico numero.

El modelo tiene ventana de contexto no disponible en la informacion proporcionada, soporta indonesio e ingles, y se distribuye exclusivamente como adaptadores PEFT (pesos safetensors) sobre los pesos base sin modificar; el repositorio ocupa 0,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje) base Qwen3-VL-4B-Instruct con dos adaptadores LoRA (PEFT) sobre el mismo modelo base |
| Parametros totales | No disponible el detalle del modelo base; los adaptadores LoRA son de rango 8 (r=8) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Base entrenable en bfloat16; entrenamiento QLoRA (cuantizacion durante el ajuste). No se publican checkpoints cuantizados (GGUF, AWQ, GPTQ) |
| Idiomas soportados | indonesio (id), ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA); los pesos base se descargan aparte de Qwen/Qwen3-VL-4B-Instruct |

## Arquitectura y entrenamiento

Los pesos base son Qwen3-VL-4B-Instruct, un modelo vision-lenguaje de 4.000 millones de parametros que procesa imagen y texto de entrada (pipeline `image-text-to-text`). Sobre el se aplican dos LoRA distintas: `reader-adapter` (r=8, 2 epocas, lr 2e-4, batch 2 con acumulacion de gradiente de 4, 600 pasos, semilla 3407), entrenada en una A10G de 24 GB durante unos 52 minutos sobre 2.400 filas formadas por 800 recibos de entrenamiento de CORD-v2 mas 1.600 degradaciones sinteticas (angulacion, desenfoque, brillo, contraste, recorte y compresion JPEG). Las etiquetas objetivo son borradores `nota v2` cuya banderas de confianza se calculan con un motor de reglas, no se aprenden.

`tax-adapter` es solo texto y se entreno con QLoRA sobre 5.513 filas (5.197 pares de pregunta-respuesta anclados a normativa mas 316 filas de rechazo), 2 epocas, 690 pasos, 817 segundos, perdida final 0.82. Las filas de rechazo se filtraron dos veces: el tema debe estar ausente del corpus y la similitud Jaccard de tokens debe ser menor o igual a 0.55 frente a cualquier pregunta de evaluacion. No se informa de un ajuste posterior con RLHF o DPO; tampoco de la composicion de token de preentrenamiento del modelo base, que es externo.

La innovacion tecnica principal del trabajo es evaluativa: la metrica Kolektif Grade exige coincidencia exacta de la multiset de lineas de articulos (`desc`, `qty`, `unit_price`, `sub`), coincidencia exacta de total, descuento, impuesto y servicio, y coincidencia exacta de `paid`, `payment_method`, `merchant` y `date`, sin contar como valida una respuesta que no sea parseable. Ademas, el autor mide sistematicamente la varianza entre semillas y el efecto de fusionar ambas LoRA en un unico checkpoint bfloat16, con el hallazgo de que la fusion conserva al lector dentro del ruido (52,0 por ciento frente a 50,5) pero cuesta unos 11 puntos de acierto documental en la tarea fiscal (53,8 por ciento frente a 43,1).

## Capacidades

- Extraccion de texto estructurado desde imagen de recibo (nota) hacia un contrato JSON `nota v2` con campos `merchant`, `date`, `total`, `paid`, `payment_method` y lineas de articulos con descripcion, cantidad, precio unitario y subtotal.
- Verificacion aritmetica y reconciliacion incluida en la propia metrica de evaluacion: en la particion de test el adaptador liberado logro total exacto en el 98,4 por ciento de los casos, articulos exactos en el 62,5 por ciento, F1 de linea 0,766, reconciliacion correcta en el 79,5 por ciento y tasa de respuesta del 100 por ciento.
- Generacion de JSON estricto como salida (structured output), apta para alimentar bases de datos contables sin postprocesado pesado.
- Preguntas y respuestas fiscales y contables en indonesio ancladas a documentos, con citas del tipo `[DOKUMEN, Pasal X]`.
- Rechazo explicito cuando la respuesta no esta en el contexto recuperado: el adaptador fiscal v2 rechaza el 95,0 por ciento de los item fuera de corpus, frente al 50,0 por ciento de la version v1.
- Protocolo de recuperacion aumentada verificado con BM25 top-3 sobre el corpus fiscal de evaluacion.
- Capacidades generales heredadas del modelo base multimodal (Qwen3-VL-4B-Instruct): generacion de texto, razonamiento, codigo, matematicas y vision; no se documentan en la informacion proporcionada detalles sobre tool calling, comportamiento agente o modo de razonamiento extendido del base tras la adaptacion.
- No se documentan capacidades de audio.

## Casos de uso

- Digitalizacion de libros contables de pequenos negocios (UMKM): se sube una foto de recibo y el adaptador lector devuelve un JSON con lineas, total y forma de pago listo para insertar en un libro mayor. Apropiado porque el entrenamiento se hizo especificamente sobre recibos de CORD-v2 con degradaciones sinteticas de camara (desenfoque, sesgo, brillo, recorte, JPEG).
- Conciliacion automatica de caja: con la reconciliacion correcta en el 79,5 por ciento de los recibos de test, el sistema puede marcar los recibos que no cuadran para revision humana en lugar de asentar ciegamente.
- Auditoria y control de gastos: el campo `payment_method` exacto, el estado `paid` y la deteccion de totales incoherentes permiten alertar de recibos pagados sin importe o con suma de lineas distinta del total.
- Asistente fiscal con citas normativas: un bot que responde consultas sobre normativa indonesia recuperando primero tres contextos con BM25 y generando la respuesta con cita `[DOKUMEN, Pasal X]`. Adecuado para entornos donde una respuesta sin respaldo normativo es peor que una negativa.
- Primera linea de triaje para no cumplimiento: el adaptador v2 se niega a responder en el 95 por ciento de casos fuera del corpus, lo que lo hace util como filtro para evitar invenciones cuando la consulta no esta cubierta por la regulacion indexada.
- Generacion de borradores contables asistidos: el borrador `nota v2` y sus banderas de confianza, calculadas por el motor de reglas y no por el modelo, pueden alimentar una interfaz que pida confirmacion humana en los campos marcados como dudosos.
- Investigacion reproducible sobre evaluacion con bandas de semillas: el repositorio incluye scripts (`contract.py`, `grade.py`, `selftest_contract.py`, `predict_local.py`, `eval_local_domain.py`) y predicciones por particion, util como plantilla para disenar evaluaciones con varianza declarada en tareas de extraccion estructurada.
- Servicio de un modelo base con dos cabezas de tarea: el hallazgo de que la fusion degrada la tarea fiscal recomienda despliegue con el base cargado una vez y dos adaptadores conmutados por tarea, lo que puede reutilizarse en arquitecturas de servidor PEFT multi-adaptador.

## Benchmarks y rendimiento

NotaBench, tarea de lector de recibos (Kolektif Grade, si un elemento falla la nota es cero sobre todos los recibos):

| Sistema | Validacion (n=100) | Test (n=200) |
|---|---:|---:|
| Qwen3-VL-4B-Instruct sin adaptador | 34,0 % | 15,5 % |
| deepseek-v4.1-flash:free (mejor linea base alojada) | 34,0 % | 23,5 % |
| Kolektif-4B reader (reader-adapter, r8-e2, semilla 3407) | 68,0 % | 52,0 % |

Detalle de la particion de test del adaptador liberado: total exacto 98,4 por ciento; articulos exactos 62,5 por ciento; F1 de linea 0,766; reconciliado 79,5 por ciento; tasa de respuesta 100 por ciento. Banda de semillas con la misma configuracion (4 semillas, test n=200): 47,5, 50,0, 50,0 y 52,0, media 49,9 con desviacion estandar 1,84; el checkpoint liberado es una de esas extracciones. Repetir la prediccion con el mismo adaptador mueve la puntuacion 0,5 puntos (un recibo), frente a los 4,5 puntos de dispersion de entrenamiento. Rango de LoRA (8, 16, 32) y epocas (1, 2, 3) no fueron palancas: todas las configuraciones ajustadas quedan entre 48,0 y 52,0 en test. Control de aumento de datos: 800 recibos base repetidos tres veces (mismas 2.400 filas, mismos 600 pasos, sin degradacion sintetica) obtuvieron 46,5 por ciento en test frente a la media aumentada de 49,9, una diferencia de 3,4 puntos (1,8 desviaciones estandar) que el autor califica de sugestiva, no probada, por ser un unico control de semilla.

Kolektif-Tax-Eval v0, 150 items (130 respondibles y 20 fuera de corpus), contextos BM25 top-3, decodificacion greedy:

| Sistema | Respondidos | Documento y pasal correctos | Numero inventado | Fuera de corpus rechazado |
|---|---:|---:|---:|---:|
| Qwen3-VL-4B-Instruct sin adaptador | 56,2 % | 26,9 % | 0/73 | 95,0 % |
| tax LoRA v1 (5.217 filas, 0,4 % de rechazo) | 98,5 % | 60,8 % | 3/128 | 50,0 % |
| tax LoRA v2 (tax-adapter, 5.513 filas, 5,7 % de rechazo) | 96,9 % | 53,8 % | 4/126 | 95,0 % |
| deepseek-v4.1-flash:free (alojado) | 77,7 % | 26,9 % | 1/101 | 100 % |

El autor advierte que v2 intercambia puntos de cita por rechazo, ambos movimientos dentro de un intervalo de confianza de mas-minus 8 puntos porcentuales, y que la afirmacion defendible es que v2 rechaza, no que v2 supere a v1 en citas.

Checkpoint fusionado (ambas LoRA fusionadas en un solo bfloat16, lector y luego fiscal, medicion del 28 de diciembre de 2026, mismo juez y mismas particiones):

| Tarea | Base mas adaptador | Checkpoint fusionado |
|---|---:|---:|
| NotaBench validacion | 68,0 % | 66,0 % |
| NotaBench test | 52,0 % | 50,5 % |
| Tax respondidos | 96,9 % | 90,0 % |
| Tax documento y pasal correctos | 53,8 % | 43,1 % |
| Tax fuera de corpus rechazado | 95,0 % | 95,0 % |

## Requisitos de hardware

- El modelo base es de 4.000 millones de parametros; los adaptadores son de rango 8 y el repositorio completo ocupa 0,2 GB, de modo que el coste de memoria dominante es cargar el base Qwen3-VL-4B-Instruct en bfloat16. El autor entreno en una A10G de 24 GB con QLoRA a rango 8, batch 2 y acumulacion de gradiente de 4, lo que indica que 24 GB bastan para el ajuste.
- Para inferencia en bfloat16, el base de 4B encaja con holgura en GPU de 16 GB y en consumer de gama alta como la RTX 4090 (24 GB); no se aportan cifras de VRAM medidas en la informacion proporcionada, por lo que deben considerarse estimaciones segun tamano.
- No se publican checkpoints cuantizados (GGUF, AWQ, GPTQ), asi que llama.cpp u Ollama requeririan cuantizar el base por cuenta propia antes de aplicar el adaptador.
- Opciones de despliegue: el ejemplo oficial usa `transformers` con `AutoModelForImageTextToText` y `peft.PeftModel` mediante `subfolder="reader-adapter"` o `subfolder="tax-adapter"`, con `torch_dtype=torch.bfloat16` y `device_map="auto"`. La documentacion no menciona vLLM, TGI ni llama.cpp.
- Latencia y throughput: no disponibles. Solo se informan tiempos de entrenamiento (52 minutos para el lector y 817 segundos para la tarea fiscal).
- La arquitectura de servido recomendada es un unico base con un adaptador por tarea, no un checkpoint fusionado, porque la fusion degrada las citas fiscales unos 11 puntos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kolektif-4B v0 (kolektif) | Base de 4B mas dos LoRA r=8 | no disponible | 52,0 % NotaBench test; 96,9 % respondidos y 53,8 % citas correctas en Tax-Eval | apache-2.0 | Repo PEFT sobre Qwen3-VL-4B-Instruct, 0,2 GB |
| Qwen3-VL-4B-Instruct sin adaptador | 4B | no disponible | 15,5 % NotaBench test; 56,2 % respondidos y 26,9 % citas correctas en Tax-Eval | apache-2.0 | Pesos base completos en Qwen |
| deepseek-v4.1-flash:free | no disponible | no disponible | 23,5 % NotaBench test; 77,7 % respondidos, 26,9 % citas correctas, 100 % de rechazo fuera de corpus | no disponible | Sirvicio alojado |
| tax LoRA v1 (kolektif) | Base de 4B mas LoRA | no disponible | 98,5 % respondidos, 60,8 % citas correctas, 50,0 % de rechazo fuera de corpus | apache-2.0 | Variante previa citada en la model card |

No hay otros modelos comparables de extraccion de recibos o de fiscalidad indonesia en la informacion proporcionada; los tres sistemas de referencia son los publicados por el propio autor en sus bancos de evaluacion.

## Limitaciones y advertencias

- Es una version de investigacion v0: los propios resultados deben leerse con la banda de semillas adjunta (media 49,9, desviacion 1,84 en test NotaBench), ya que una unica extraccion no representa el valor de la configuracion.
- La extraccion de articulos es el punto debil: solo el 62,5 por ciento de exactitud en articulos frente al 98,4 por ciento en total; el campo de articulos falla con frecuencia en recibos degradados.
- Riesgo de inventar numeros en la tarea fiscal: la evaluacion encontro 4 respuestas con numero inventado sobre 126 en tax LoRA v2; el adaptador reduce ese riesgo pero no lo elimina.
- El adaptador fiscal depende de la recuperacion: se evalua con BM25 top-3 y responde solo desde contextos citados; sin ese protocolo de recuperacion la tasa de rechazo y de acierto documental no son extrapolables.
- La fusion de los dos adaptadores en un solo checkpoint no se recomienda para la tarea fiscal, con perdida de unos 11 puntos en documento y pasal correctos.
- El adaptador fiscal es solo texto y debe aplicarse al mismo modelo base multimodal; no se documenta comportamiento sobre otras bases.
- Cobertura linguistica limitada a indonesio e ingles; no hay evaluacion en castellano ni en otras lenguas, y la terminologia fiscal esta anclada a normativa indonesia, por lo que no es transferible a otros sistemas impositivos.
- Uso comercial: la licencia Apache 2.0 del repositorio permitiria uso comercial, pero el modelo base Qwen3-VL-4B-Instruct se distribuye por separado y sus propios terminos deben verificarse.
- La evidencia del beneficio del aumento de datos sinteticos es sugestiva y no concluyente (un unico control de semilla).
- No hay checkpoints cuantizados publicados, ni datos de latencia o throughput, ni documentacion de seguridad o filtrado de contenido.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, por lo que no existe validacion de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kolektif/kolektif-4b-v0
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Conjunto de evaluacion fiscal citado en la ficha (kolektif-tax-eval-v0): referenciado en la model card, sin URL directa en la informacion disponible
- Corpus de recibos CORD-v2, usado en el entrenamiento del lector: referenciado en la model card, sin URL directa en la informacion disponible
- Otros enlaces (paper, blog, repositorio de codigo, demo): no disponibles en la informacion proporcionada
