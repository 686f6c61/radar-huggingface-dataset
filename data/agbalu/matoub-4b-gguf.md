# agbalu/Matoub-4B-GGUF

## Resumen

Matoub-4B-GGUF es la distribucion en formato GGUF de Matoub-4B, un modelo de sintesis de voz (text-to-speech) condicionado por referencia desarrollado por agbalu. Genera audio mono a 24 kHz a partir de texto en cabilio (kabyle, taqbaylit), una lengua bereber hablada principalmente en Argelia, y permite clonacion de voz a partir de una grabacion de referencia acompanada de su transcripcion exacta. El modelo base tiene 4.000 millones de parametros y esta construido sobre la familia Boson Higgs TTS 3, cuyos terminos de licencia se mantienen aplicables.

La relevancia de esta publicacion radica en que ofrece pesos autonomos en GGUF (BF16, Q8_0 y Q4_K) con el codec integrado, de modo que no hace falta descargar componentes adicionales, y en que documenta mediciones de memoria pico y RTF sobre una H100 NVL MIG 3g.47gb. Es uno de los pocos modelos TTS con clonacion de voz disponibles para cabilio, un idioma con escasa cobertura en herramientas comerciales.

El modelo se ejecuta mediante audio.cpp (verificado en v0.9.4) con el family `higgs_audio_tts` y backend CUDA en SM90. No es un GGUF de texto generico: requiere un runtime que soporte esa familia de audio. El repositorio ocupa 19,6 GB e incluye los tres archivos de cuantizacion, configuracion y tokenizadores embebidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de sintesis de voz condicionado por referencia (familia Boson Higgs TTS 3) con codec de audio integrado; detalles internos de la arquitectura del generador no disponibles |
| Parametros totales | 4B (segun el nombre del modelo base; desglose no disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible; el ejemplo de uso fija `--max-tokens 1500` y las mediciones usan un limite de 600 posiciones |
| Tipos de cuantizacion | BF16 (9,724 GB decimales), Q8_0 (5,934 GB), Q4_K (3,912 GB); Q4_0 descartado tras resultados peores; los 528 tensores del codec se mantienen siempre en FP32 |
| Idiomas soportados | cabilio (kab / taqbaylit) |
| Licencia | agbalu-community-model-1.0 (uso no comercial gratuito; uso comercial requiere acuerdo aparte) mas licencia upstream Boson Higgs TTS 3 Research and Non-Commercial |
| Formato de pesos | GGUF (con configuracion y tokenizadores embebidos) |

## Arquitectura y entrenamiento

Matoub-4B es un modelo de sintesis de voz condicionado por referencia que produce audio mono a 24 kHz. La model card de esta distribucion GGUF no detalla la arquitectura interna del generador ni los datos de entrenamiento (numero de tokens, composicion del corpus, uso de RLHF o DPO). Lo que si se documenta es que el modelo deriva de Boson Higgs TTS 3 y que la cuantizacion se aplica unicamente a los tensores elegibles del generador, mientras que los 528 tensores del codec de audio se conservan en FP32 con valores verificados frente al modelo original.

El pipeline de inferencia es de dos etapas: procesamiento de la referencia de voz (grabacion mas transcripcion exacta) y decodificacion de la forma de onda. En el runtime nativo de audio.cpp no se incluyen el ASR, la verificacion de hablante ni la seleccion multi-candidato que si estan presentes en la interfaz Python del modelo base. Las mediciones publicadas usan temperatura 0,8, top-p 0,8 y top-k 30, con un unico intento de decodificacion por peticion.

## Capacidades

- Sintesis de voz en cabilio a 24 kHz mono a partir de texto.
- Clonacion de voz condicionada por una grabacion de referencia y su transcripcion exacta.
- Preserva la identidad de voz de la referencia, con variacion entre grabaciones (segun la model card del modelo base).
- Soporte de cuantizacion para reducir huella de memoria manteniendo el codec en FP32.
- Ejecucion mediante audio.cpp con CUDA en SM90; CPU y otros aceleradores no estan cualificados en esta version.
- No dispone de tool calling, agentes, vision ni otras capacidades multimodales: es un modelo especifico de TTS.
- No se documenta modo thinking ni etiquetas think.

## Casos de uso

- Audiolibros y narracion en cabilio: el modelo sintetiza texto en kab con una voz de referencia autorizada, util para producir contenido en una lengua con poca oferta de locucion profesional. Se usaria con textos normalizados y una referencia limpia de un solo hablante.
- Doblaje y subtitulado de material educativo: permite generar pistas de voz en cabilio para cursos, documentales o videos comunitarios, manteniendo consistencia de voz mediante la misma referencia.
- Accesibilidad para personas con discapacidad visual: lectura de documentos y noticias en kab a traves de un pipeline que normalice el texto y llame a audio.cpp con el modelo Q4_K para reducir requisitos de memoria.
- Preservacion linguistica y archivo oral: clonacion de voces de hablantes con permiso para conservar muestras de pronunciacion y generar material de aprendizaje de la lengua.
- Asistentes de voz para interfaces comunitarias: integracion en aplicaciones locales que respondan en cabilio, usando el modelo en una GPU de consumo o en un servidor con CUDA.
- Investigacion en TTS de bajos recursos: el modelo sirve como linea base cuantizada (Q4_K frente a BF16) para estudios de calidad, con metricas ya publicadas de CER, similitud de hablante y SQUIM.
- Generacion de avisos y locuciones institucionales: mensajes cortos en kab para radios comunitarias o servicios publicos, siempre que se cuente con permiso de uso de la voz de referencia y se identifique el audio como sintetico.

## Benchmarks y rendimiento

Mediciones publicadas en la model card sobre una H100 NVL MIG 3g.47gb, con cuatro casos de texto/referencia y dos semillas por caso:

| Formato | Memoria pico de dispositivo (GB) | RTF en salidas completadas | Completadas / intentadas |
|---|---:|---:|---:|
| BF16 | 9,904 | 0,290 | 5 / 8 |
| Q8_0 | 6,694 | 0,284 | 4 / 8 |
| Q4_K | 4,716 | 0,138 | 5 / 8 |

El RTF es tiempo de sintesis dividido por la duracion del audio generado (menor es mas rapido) e incluye el procesamiento de la referencia y la decodificacion de la onda, pero excluye la carga del modelo y la evaluacion de calidad. La memoria es un pico muestreado por encima del uso en reposo, no un requisito minimo de hardware. Los autores advierten que los subconjuntos de peticiones completadas difieren entre formatos, por lo que los valores no deben interpretarse como una ratio de aceleracion controlada.

Comparacion de calidad en las cuatro peticiones completadas tanto por Q4_K como por BF16 nativo (280 caracteres normalizados):

| Metrica | Q4_K | BF16 |
|---|---:|---:|
| CER Fadhma-300M | 7,14 % | 8,21 % |
| Cosine WeSpeaker | 0,542 | 0,546 |
| Calidad SQUIM predicha | 4,180 | 4,191 |

Los autores senalan que esta muestra pequena respalda Q4_K como opcion compacta, pero no prueba calidad equivalente para todos los hablantes y textos. Q8_0 se ofrece por preferencia de precision, no como ganador medido de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: 4,7 GB de pico con Q4_K, 6,7 GB con Q8_0 y 9,9 GB con BF16 (mediciones sobre H100 NVL MIG 3g.47gb, por encima del uso en reposo).
- GPU recomendadas: H100 (SM90, backend CUDA verificado); no se han cualificado CPU ni otros aceleradores en esta version.
- GPU de consumo: no hay datos publicados de ejecucion en RTX 4090 u otras GPU consumer; la memoria pico de Q4_K (4,7 GB) sugiere que cabria en tarjetas de 8 GB o mas, pero no esta verificado por el autor.
- Opciones de despliegue: audio.cpp v0.9.4 (commit `f7ac446fb75e594a6913c846bea6c85b637f6ac0`) con el family `higgs_audio_tts` y backend CUDA; un cargador GGUF de solo texto no es suficiente. La interfaz Python del modelo base Matoub-4B es la alternativa documentada.
- Latencia y throughput: RTF de 0,138 (Q4_K), 0,284 (Q8_0) y 0,290 (BF16) en las salidas completadas; no se publican valores de latencia absoluta ni throughput en tiempo real fuera de esas mediciones.
- Tasa de finalizacion: entre 4 y 5 peticiones completadas de 8 intentadas segun formato, con repeticiones o limite alcanzado en el resto.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos TTS comparables en cabilio dentro de la informacion proporcionada. La comparativa se limita a los formatos del propio modelo y a la referencia a Boson Higgs TTS 3 como modelo upstream.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Matoub-4B-GGUF (Q4_K) | 4B | no disponible | RTF 0,138; CER 7,14 % en panel de 4 casos | agbalu-community-model-1.0 + Boson no comercial | GGUF en Hugging Face |
| Matoub-4B-GGUF (BF16) | 4B | no disponible | RTF 0,290; CER 8,21 % en panel de 4 casos | idem | GGUF en Hugging Face |
| Matoub-4B (base, Python) | 4B | no disponible | no disponible en esta ficha | idem | Hugging Face |
| Boson Higgs TTS 3 | no disponible | no disponible | no disponible | Boson Higgs TTS 3 Research and Non-Commercial | upstream |

## Limitaciones y advertencias

- La identidad de voz y la pronunciacion varian segun la grabacion de referencia; se requiere una referencia limpia de un solo hablante y su transcripcion exacta.
- Riesgo de repeticiones o de alcanzar el limite de generacion: solo 4 o 5 de 8 peticiones se completaron en las mediciones; un limite mayor de tokens no garantiza finalizacion.
- El runtime nativo de audio.cpp no incluye ASR, verificacion de hablante ni seleccion multi-candidato presentes en la interfaz Python; esas funciones deben aportarse externamente.
- Solo se ha cualificado CUDA en SM90; CPU y otros aceleradores no estan verificados en esta version.
- Licencia restrictiva: uso no comercial gratuito para desarrollo personal, educacion, investigacion y comunidad; el uso empresarial, servicios de pago, trabajo para clientes y salidas monetizadas requieren un acuerdo comercial aparte con agbalu, ademas de las permisos upstream de Boson, que agbalu no puede conceder ni renunciar.
- Los ejemplos de uso de la model card no otorgan permiso comercial.
- El modelo solo cubre cabilio; no se documenta soporte multilingue ni traduccion.
- Uso etico de la clonacion: emplear solo voces con permiso e identificar el audio sintetico de forma adecuada.
- La muestra de evaluacion de calidad es muy pequena (4 peticiones, 280 caracteres normalizados), por lo que las cifras de CER, similitud y SQUIM no deben generalizarse.
- Repositorio con 46 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario limitados.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/agbalu/Matoub-4B-GGUF
- Modelo base Matoub-4B: https://huggingface.co/agbalu/Matoub-4B
- Licencia del modelo: https://huggingface.co/agbalu/Matoub-4B-GGUF/resolve/main/LICENSE-MODEL
- Contacto comercial: mailto:abderahmane.ainouche.ai@gmail.com
- Runtime audio.cpp v0.9.4 (commit de referencia): `f7ac446fb75e594a6913c846bea6c85b637f6ac0`
