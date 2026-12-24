# cyttic/hmt-trocrctc-geom2-s43

## Resumen

`cyttic/hmt-trocrctc-geom2-s43` es un modelo de reconocimiento de texto manuscrito (HTR, *Handwritten Text Recognition*) desarrollado por el usuario `cyttic` como parte de un estudio de aumento de datos denominado `htr-metrics-transfer`. Se trata de una variante del modelo `trocrctc` entrenada con una estrategia de aumento geométrico concreta (`geom2`) y semilla 43, sobre el conjunto de entrenamiento `cyttic/hhd-optionb-split` excluyendo los escritores de validación.

El modelo emplea un esquema de decodificación CTC (Connectionist Temporal Classification) y está orientado al idioma hebreo (`he`), por lo que su uso previsto es la transcripción de documentos manuscritos en hebreo. Su relevancia es acotada: no es un modelo de propósito general, sino un punto concreto dentro de una experimentación reproducible cuyo objetivo es medir la transferencia de métricas entre configuraciones de aumento de datos.

Con 87,3 millones de parámetros, un repositorio de 0,3 GB y pesos en safetensors, el modelo reporta en su model card un CER de 0,0759 y un WER de 0,3357 bajo decodificación greedy sin modelo de lenguaje, sobre el conjunto de test HHD Option-B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia `trocrctc` con decodificacion CTC) |
| Parametros totales | 87.279.756 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (`he`) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible identifica el modelo dentro de la familia `trocrctc` y especifica que utiliza decodificacion CTC, lo que implica un entrenamiento que no requiere alineacion caracter a caracter entre la imagen de entrada y la secuencia de texto objetivo. No se detallan en la informacion proporcionada la arquitectura interna (codificador visual, dimensiones de capas, mecanismo de atencion), ni la composicion exacta del conjunto de datos, ni el numero de tokens o de imagenes procesadas.

El entrenamiento se realizo sobre el split de train de `cyttic/hhd-optionb-split` con exclusión de los escritores de desarrollo, aplicando la configuracion de aumento `geom2` y la semilla 43. La evaluacion se llevo a cabo sobre el test HHD Option-B con decodificacion greedy y sin modelo de lenguaje. No se menciona el uso de RLHF o DPO, algo coherente con una tarea discriminativa de reconocimiento de secuencias.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) en hebreo a partir de imagenes de documentos.
- Decodificacion CTC con alineacion implicita, adecuada para lineas de escritura de longitud variable.
- Evaluacion reproducible mediante semilla fija (43) y configuracion de aumento documentada (`geom2`).
- Entrenamiento con aumento geometrico de datos como estrategia principal de generalizacion.
- No se documentan capacidades de generacion de texto libre, razonamiento, codigo, matematicas, vision general, tool calling ni agentes.
- No se documenta soporte multilingue mas alla del hebreo.

## Casos de uso

- Digitalizacion de archivos manuscritos en hebreo: el modelo transcribe lineas de escritura manual a texto plano con una tasa de error de caracteres reportada de 0,0759, adecuada para procesos de indexacion que toleren ese nivel de ruido.
- Investigacion en aumento de datos para HTR: el sufijo `geom2` y la semilla 43 documentan una configuracion concreta, por lo que el checkpoint sirve como punto de comparacion reproducible frente a otras variantes del estudio `htr-metrics-transfer`.
- Generacion de etiquetas previas a revision humana en proyectos de patrimonio documental, donde un WER de 0,3357 exige supervision posterior de transcriptores.
- Linea base para experimentos de transferencia de metricas entre configuraciones: el modelo permite contrastar CER y WER bajo decodificacion greedy sin LM frente a variantes con LM o con otros aumentos.
- Cuerpo de evaluacion de modelos HTR hebreos: al compartir arquitectura y esquema de entrenamiento con el resto de variantes `trocrctc`, permite aislar el efecto del aumento geometrico.
- Prototipado academico de pipelines de transcripcion en hebreo con presupuesto de computo reducido: el tamano de 87 millones de parametros y los pesos safetensors facilitan la carga en entornos de investigacion.
- Aplicaciones de recuperacion de informacion sobre fondos manuscritos, donde el texto transcrito alimenta indices de busqueda aun con errores de palabra elevados.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| CER | 0,0759 | Test HHD Option-B, decodificacion greedy, sin LM |
| WER | 0,3357 | Test HHD Option-B, decodificacion greedy, sin LM |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con modelos similares dentro de la model card.

## Requisitos de hardware

- El modelo tiene 87,3 millones de parametros y un repositorio de 0,3 GB, por lo que cabe en GPU de consumo con amplio margen en cuantizacion inferior a precisión completa.
- La VRAM estimada para inferencia en precision completa se situa en torno a 0,3-0,7 GB solo para los pesos, a lo que se suma el coste de activaciones dependiente de la resolucion de imagen y de la longitud de la secuencia CTC, no cuantificada en la informacion disponible.
- GPU recomendadas: no especificadas; el tamano del modelo lo hace compatible con tarjetas de consumo como RTX 3060 o superiores y con GPUs de datacenter como A100 o H100, donde el rendimiento estaria dominado por el coste del codificador visual.
- Despliegue: no se documenta soporte explícito de vLLM, llama.cpp, Ollama ni TGI; al tratarse de un modelo con cabecera CTC y entrada de imagen, estas herramientas de inferencia de texto no son directamente aplicables.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER (HHD Option-B) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrctc-geom2-s43 | 87,3 M | no disponible | 0,0759 | CC BY-NC-SA 4.0 | Hugging Face |
| Otras variantes `cyttic/hmt-trocrctc-*` del estudio | no disponible | no disponible | no disponible | no disponible | autores en Hugging Face (`cyttic/hhd-optionb-split`) |
| Modelos HTR hebreos comparables generales | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos concretos de modelos comparables de la misma categoria (HTR en hebreo) que permitan una comparativa cuantitativa; note que el conjunto de test HHD Option-B procede del estudio del propio autor y no es un benchmark publico estandar, por lo que las comparaciones con modelos externos exigirian reentrenamiento o redespliegue.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial y la reutilizacion derivada sin compartir bajo la misma licencia.
- WER de 0,3357: aproximadamente uno de cada tres tokens de palabra contiene errores, cifra insuficiente para transcripcion automatica sin revision humana.
- Idioma restringido al hebreo de forma explicita; no se garantiza comportamiento en otros idiomas.
- Especificidad del dominio: entrenado sobre `cyttic/hhd-optionb-split` (escritores y estilo documentales concretos del dataset HHD Option-B); la generalizacion a otros corpus manuscritos no esta documentada.
- No se documenta longitud de secuencia maxima ni resolucion de imagen soportada, por lo que lineas de escritura muy largas o imagenes de alta resolucion pueden degradar el rendimiento.
- Ausencia de modelo de lenguaje en la decodificacion de referencia: los resultados reportados no incorporan correccion linguistica, y en produccion seria habitual acoplar un LM, lo que cambiaria tanto las metricas como los requisitos.
- Repositorio con 0 descargas y 0 likes en el momento de redactar la ficha: modelo experimental de investigacion, sin validacion comunitaria ni soporte.
- Riesgo de sobreajuste a las condiciones del benchmark si se emplea fuera del estudio `htr-metrics-transfer`, dado que la configuracion `geom2` esta disenada para ese contexto.
- La model card remite a un `results.json` no incluido en la informacion proporcionada; las cifras reproducidas aqui dependen de la transcripcion de ese texto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cyttic/hmt-trocrctc-geom2-s43
- Conjunto de datos citado en la model card (referencia textual, sin URL): `cyttic/hhd-optionb-split`
- No se han identificado papers, blogs, repositorios de codigo ni demos adicionales en la busqueda web proporcionada.
