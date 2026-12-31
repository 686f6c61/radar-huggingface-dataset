# Alian134/Omega-Arsenal-31B-Final-EXL3

## Resumen

Omega-Arsenal-31B-Final-EXL3 es una coleccion de cuantizaciones EXL3 (formato ExLlamaV3) del modelo ReadyArt/Omega-Arsenal-31B-Final, un fine-tune de la familia Gemma 4 orientado a roleplay, narrativa creativa y contenido NSFW sin alinear. Lo publica el usuario Alian134 con el objetivo declarado de hacer viable el modelo en tarjetas graficas de 16 GB de VRAM, algo imposible con los pesos completos en BF16.

El repositorio incluye cuatro variantes de cuantizacion (2.70, 2.74, 2.88 y 2.88bpw-v2) con pesos en GPU de entre 12,1 y 12,8 GB, calibradas con secuencias de hasta 13.312 tokens y con perfiles de sensibilidad especificos del fine-tune. La variante recomendada, 2.74bpw, emplea un promedio de 2,74 bits por peso con cabeza de salida en 8 bits, embeddings en BF16 sin cuantizar y torre de vision a 6,00 bpw.

Su relevancia practica radica en las cifras de longitud de contexto que documenta el autor con cache_mode 6,4: hasta 58.368 tokens en configuracion estandar de escritorio y 70.656 tokens en el techo de 16 GB, para la variante 2.74bpw. Los metadatos del Hub declaran 7.622.881.516 parametros de pesos completos, cifra que no coincide con la denominacion "31B" del modelo base; el dato se recoge tal cual aparece y se marca como no verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Gemma 4, con atencion de ventana deslizante y torre de vision (Gemma4VisionModel / bloque SigLIP). Detalles de capas no disponibles |
| Parametros totales | 7.622.881.516 segun metadatos del Hub (etiquetado como 31B en el nombre del modelo; discrepancia no aclarada por el autor) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | Hasta 262.144 tokens en el modelo base segun la metodologia de evaluacion; en 16 GB con EXL3: 58.368 (2.74bpw, escritorio estandar) a 70.656 (2.74bpw, techo maximo) con cache_mode 6,4 |
| Tipos de cuantizacion | EXL3 en 2.70 bpw, 2.74 bpw, 2.88 bpw y 2.88 bpw-v2; embeddings BF16 sin cuantizar; cabeza de salida 8 bits; torre de vision 6,00 bpw (VB6) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (heredada del modelo base; el autor no documenta restricciones especificas del fine-tune) |
| Formato de pesos | Safetensors en formato EXL3 para ExLlamaV3 / TabbyAPI |
| Libreria | exllamav3 |
| Tamano del repositorio | 59,9 GB (incluye las cuatro variantes) |
| Modelo base | ReadyArt/Omega-Arsenal-31B-Final |
| Modalidad | Texto y vision |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de la familia Gemma 4 con atencion de ventana deslizante y un modulo de vision que procesa imagenes mediante embeddings SigLIP (Gemma4VisionModel). El detalle arquitectonico expuesto por la model card se limita al proceso de cuantizacion, no al entrenamiento del base. No se documentan numero de tokens de preentrenamiento, composicion del dataset original ni uso de RLHF o DPO en el fine-tune, por lo que esos datos figuran como no disponibles.

La innovacion tecnica del repositorio esta en la receta de cuantizacion. La variante 2.74bpw usa 2,74 bits por peso de media (excluyendo la cabeza de salida), con escalado automatico por canal de la salida que elige escalas de 8 o 16 bits por capa segun el error, y perfilado de sensibilidad especifico del fine-tune combinado con atribucion de sensibilidad del base (noise_attrib.json de Gemma 4). El modelo de calibracion consta de 240 secuencias de 12.288 tokens (2,95 millones de tokens) mezclando roleplay multi-turno, ficcion creativa, fichas de personaje, lore enciclopedico, dialogo y preguntas de instruccion y logica. Para reducir el error en las capas mas relevantes, se recortan las protecciones globales de atencion sobredimensionadas de builds anteriores (calibrados con 8k), liberando bits para las capas MLP de razonamiento y generacion creativa. La torre de vision usa 6,00 bpw (VB6), elegida tras medir similitud coseno de 0,996350, RMSE de 0,121885 y SQNR de 21,34 dB frente al BF16 sin cuantizar.

## Capacidades

- Generacion de texto en estilo conversacional y narrativo, con enfasis en roleplay multi-turno, ficcion creativa y fichas de personaje.
- Modo de razonamiento activable mediante la etiqueta booleana enable_thinking en el chat template.
- Capacidad de vision: procesamiento de imagenes mediante la torre de vision cuantizada a 6,00 bpw, con contexto de vision de aproximadamente 33.000 tokens en tarjetas de 16 GB.
- Razonamiento aritmetico de varios pasos y logica, evaluado por el autor en pruebas de 16 filas con secuencias de matematica y logica.
- Capacidad instructiva: respuestas a preguntas de instruccion con seguimiento de restricciones negativas de formato, segun la auditoria multi-turno del autor.
- Contenido NSFW y comportamiento "unaligned" (sin alineamiento de seguridad), segun las etiquetas del repositorio.
- Idiomas concretos y soporte de tool calling o function calling: no disponibles en la informacion proporcionada.

## Casos de uso

- Roleplay multi-turno de larga duracion: con hasta 58.368 tokens de contexto en 2.74bpw sobre 16 GB, el modelo mantiene coherencia de personaje y memoria de turnos anteriores en sesiones extensas, un escenario explicitamente calibrado por el autor.
- Escritura de ficcion y narrativa serializada: el dataset de calibracion incluye ficcion creativa y fichas de personaje, y el perfil de cuantizacion prioriza las capas MLP creativas, por lo que la degradacion frente al BF16 es menor en este dominio (KLD de 0,578722 en la fila de roleplay para 2.74bpw).
- Generacion de contenido adulto o NSFW en entornos privados: las etiquetas roleplay y nsfw indican que el fine-tune no aplica rechazos de contenido sensible; el despliegue debe aislarse en instalaciones controladas y cumple la licencia Apache 2.0.
- Personajes conversacionales o compania virtual sobre GPU de consumo: 12,3 GB de pesos en 2.74bpw caben en tarjetas de 16 GB (RTX 4060 Ti 16GB, RTX 4080, RTX 5080), con cache_mode 6,4 y chunk_size 2048 segun las recomendaciones del autor.
- Asistente con entrada de imagen en escritorio: con vision activada (vision_offload false), el encoder de ~490 MB permanece en GPU y deja aproximadamente 33.000 tokens de contexto multimodal en el techo de 16 GB.
- Evaluacion de calidad de cuantizaciones: los datos de KLD por filas (roleplay, instruccion, matematicas) permiten usar este repositorio como referencia comparativa frente a IQ4_XS y otras variantes EXL3.
- Procesamiento de documentos largos con la etiqueta think activada: las pruebas del autor entierran seis pistas en 12 turnos dentro de texto de Pride and Prejudice, lo que sugiere uso para analisis de documentos largos con razonamiento explicito.

## Benchmarks y rendimiento

Datos de la model card: KLD sobre 16 filas no vistas (131.056 tokens, secuencias de 8.192 tokens, vocabulario completo de 262.144 en float32 frente a log-probabilidades BF16), con cache_mode 6,4.

| Cuantizacion | KLD global (16 filas) | Acuerdo top-1 | Roleplay (fila 1) | Instruccion (fila 10) | Matematicas / logica (fila 14) |
|---|---|---|---|---|---|
| 2.88bpw-v2 | 0,501140 | 79,18 % | 0,483139 | 0,749804 | 0,535066 |
| 2.74bpw | 0,591784 | 77,37 % | 0,578722 | 0,896300 | 0,714237 |
| 2.88bpw | 0,525276 | 78,94 % | 0,497416 | 0,818724 | 0,581806 |
| 2.70bpw | 0,598519 | 76,82 % | 0,564447 | 0,918146 | 0,743610 |
| i1-IQ4_XS | 0,475880 | 78,93 % | 0,493473 | 0,651682 | 0,464633 |

Seleccion del bitrate de vision (embeddings SigLIP frente a BF16 sin cuantizar):

| Bitrate de vision | Similitud coseno | RMSE | SQNR | Contexto de vision en 16 GB | Notas |
|---|---|---|---|---|---|
| VB4 (4,02 bpw) | 0,952367 | 0,438280 | 10,23 dB | 39.936 | Deriva visible en detalles pequenos y de bajo contraste |
| VB6 (6,00 bpw, seleccionado) | 0,996350 | 0,121885 | 21,34 dB | 34.816 | +11,1 dB mas limpio que VB4 y +5k de contexto frente a VB8 |
| VB8 (8,00 bpw) | 0,999677 | 0,037616 | 31,55 dB | 29.696 | Salida visual casi identica a VB6 a costa de 5k de contexto |

Tabla de limites de contexto recomendados por el autor (cache_mode 6,4 en la mayoria de filas):

| Modo | Escritorio estandar | Techo maximo 16 GB | cache_mode | chunk_size | vision | vision_offload |
|---|---|---|---|---|---|---|
| 2.74bpw | 58.368 (57k) | 70.656 (69k) | 6,4 | 2048 | false | false |
| 2.70bpw | 62.464 (61k) | 74.752 (73k) | 6,4 | 2048 | false | false |
| 2.88bpw / 2.88bpw-v2 | 40.960 (40k) | 54.272 (53k) | 6,4 | 2048 | false | false |
| 2.88bpw | 32.768 (32k) | 46.080 (45k) | 6,6 | 2048 | false | false |
| Vision habilitada (VB6) | 20.480 (20k) | 33.792 (33k) | 6,4 | 2048 | true | false |

No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion proporcionada.

## Requisitos de hardware

- VRAM para pesos en GPU: 12,1 GB (2.70bpw), 12,3 GB (2.74bpw), 12,8 GB (2.88bpw y 2.88bpw-v2). Los embeddings en BF16 residen en RAM del sistema (0 MB de VRAM en ExLlamaV3). El encoder de vision a 6,00 bpw ocupa aproximadamente 490 MB si permanece en GPU.
- GPU recomendadas: cualquier GPU con 16 GB de VRAM, como RTX 4060 Ti 16GB, RTX 4080, RTX 4080 Super, RTX 5080 o RTX A4000. En tarjetas de 24 GB o mas (RTX 4090, A100 40/80GB, H100) caben las variantes con contexto mas largo o con vision activa sin recortes agresivos.
- Cabe en GPU de consumo: si, en el rango de 16 GB con las configuraciones documentadas. No cabe en GPUs de 8, 10 o 12 GB con pesos de 12,1 a 12,8 GB.
- Opciones de despliegue: ExLlamaV3 y TabbyAPI (formato nativo). No hay pesos GGUF publicados en este repositorio; requiere herramientas compatibles con EXL3, no llama.cpp, Ollama ni TGI.
- Ajustes de TabbyAPI recomendados por el autor: max_batch_size 1 (el valor por defecto de 4 bloquea la carga en tarjetas de 16 GB), chunk_size 2048, vision_offload false para ganar contexto de vision, cache_mode 6,4 frente a 4,4 por menor pico de VRAM, y EXL3_QC_STAGING=0 para recuperar 3.000 a 4.000 tokens adicionales a cambio de un prefill aproximadamente un 30 % mas lento.
- Latencia y throughput estimados: no disponibles como cifras absolutas. Unica referencia relativa: EXL3_QC_STAGING=0 reduce el prefill en torno al 30 %.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Formato |
|---|---|---|---|---|---|
| Omega-Arsenal-31B-Final-EXL3 2.74bpw | 7.622.881.516 en metadatos (etiquetado 31B) | 58.368 en 16 GB (estandar) | KLD 0,591784 (16 filas) | Apache 2.0 | EXL3 / safetensors |
| Omega-Arsenal-31B-Final-EXL3 2.88bpw-v2 | Idem | 40.960 en 16 GB (estandar) | KLD 0,501140 (16 filas) | Apache 2.0 | EXL3 / safetensors |
| i1-IQ4_XS (misma base, cuantizacion GGUF) | Idem | No disponible | KLD 0,475880, top-1 78,93 % | Apache 2.0 (misma base) | GGUF |
| ReadyArt/Omega-Arsenal-31B-Final (BF16) | Idem | Hasta 262.144 segun metodologia de evaluacion | Referencia del KLD | Apache 2.0 | Safetensors |

Comparativa frente a fine-tunes de roleplay de otras familias: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Discrepancia de parametros: los metadatos del Hub indican 7.622.881.516 parametros, no los 31.000 millones que sugiere el nombre. Conviene verificar el modelo base antes de planificar requisitos de memoria.
- Cuantizacion de baja precision: 2,70 a 2,88 bpw produce acuerdo top-1 del 76,8 % al 79,2 % frente a BF16; la perdida es especialmente visible en matematicas y logica (KLD 0,71 en la fila 14 para 2.74bpw) y en instrucciones (0,90 en la fila 10).
- Riesgo de alucinacion: alta probabilidad en un modelo desalineado de roleplay; las restricciones de formato negativo solo se probaron en la auditoria del autor.
- Contenido sensible: marcado not-for-all-ns, etiquetas nsfw y unaligned. No dispone de salvaguardas de contenido y no debe exponerse a terminales publicos o usuarios no verificados.
- Estabilidad a contexto largo: los limites de 57k a 73k dependen de una configuracion concreta (cache_mode 6,4, chunk_size 2048, max_batch_size 1); con los valores por defecto de TabbyAPI la carga puede fallar en 16 GB.
- Soporte de encuadernacion limitado: sin variantes GGUF publicadas, lo que impide desplegar en llama.cpp, Ollama o servicios basados en GGUF.
- Idiomas: no se documenta que idiomas conserva el fine-tune ni si el castellano esta bien cubierto.
- Licencia: Apache 2.0 heredada, pero el modelo base es un fine-tune de Gemma 4; conviene revisar los terminos de la licencia de Gemma 4 aplicables al uso comercial del producto derivado.
- Metadatos pobres: 0 likes, 188 descargas y pipeline no disponible; el micro-cuarto del autor no declara idiomas ni datos de entrenamiento.

## Enlaces

- Repositorio principal: https://huggingface.co/Alian134/Omega-Arsenal-31B-Final-EXL3
- Variante 2.88bpw-v2: https://huggingface.co/Alian134/Omega-Arsenal-31B-Final-EXL3/tree/main?not-for-all-audiences=true
- Variante 2.74bpw: https://huggingface.co/Alian134/Omega-Arsenal-31B-Final-EXL3/tree/2.74bpw?not-for-all-audiences=true
- Variante 2.88bpw: https://huggingface.co/Alian134/Omega-Arsenal-31B-Final-EXL3/tree/2.88bpw?not-for-all-audiences=true
- Variante 2.70bpw: https://huggingface.co/Alian134/Omega-Arsenal-31B-Final-EXL3/tree/2.70bpw?not-for-all-audiences=true
- Modelo base: https://huggingface.co/ReadyArt/Omega-Arsenal-31B-Final
