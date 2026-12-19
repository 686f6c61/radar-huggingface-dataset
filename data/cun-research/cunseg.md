# cun-research/CunSeg

## Resumen

CunSeg es un segmentador de palabras para vietnamita distribuido en formato ONNX por cun-research, pensado para inferencia en CPU y entornos offline o de borde. Resuelve la segmentacion de palabras en vietnamita, un paso previo habitual en pipelines de NLP para un idioma en el que las fronteras entre palabras no estan marcadas de forma explicita y afectan directamente a tareas posteriores como POS tagging, NER o analisis sintactico.

El modelo combina embeddings de silabas con una CNN multi-kernel sobre caracteres y una TCN dilatada con etiquetado B/I, destilada del segmentador RDRsegmenter (licencia Apache-2.0). El repositorio incluye ademas un motor nativo basado en reglas (`cun-seg.bin`, 0.17 MB) que reproduce exactamente al profesor, y cuatro perfiles neuronales ONNX (balanced, max, lite y nano) con tamanos entre 0.68 MB y 8.00 MB. Su relevancia actual radica en que ofrece una alternativa ligera y sin dependencias de Java a VnCoreNLP o RDRsegmenter, con latencias de fracciones de milisegundo por frase en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embeddings de silabas + CNN multi-kernel sobre caracteres + TCN dilatada con etiquetado B/I (segmentacion de palabras) |
| Parametros totales | No disponible (tamanos de artefacto: 0.68 MB nano, 1.16 MB lite, 2.11 MB balanced, 8.00 MB max) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 estatica (QDQ) en los perfiles balanced, lite y nano; FP32 en el perfil max |
| Idiomas soportados | Vietnamita (vi) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`cun-seg.onnx`, `cun-seg-max.onnx`, `cun-seg-lite.onnx`, `cun-seg-nano.onnx`) y motor nativo binario (`cun-seg.bin`) |

## Arquitectura y entrenamiento

CunSeg es un modelo de etiquetado de tokens (B/I) que segmenta texto vietnamita en palabras. La arquitectura descrita en la model card combina embeddings a nivel de silaba con una CNN multi-kernel sobre caracteres y una red convolucional temporal dilatada (TCN). Se destila del motor nativo basado en reglas RDRsegmenter, de licencia Apache-2.0, que actua como profesor y garantiza paridad exacta con el en el motor `cun-seg.bin`. Los perfiles neuronales se entrenaron sobre aproximadamente 1.2 millones de frases reales de Wikipedia y web, junto con variantes transformadas: mayusculas aleatorias, markdown, numeros, direcciones y texto sin espacios.

Los ficheros INT8 estan cuantizados de forma estatica (QDQ), de modo que las ejecuciones por lotes producen las mismas etiquetas que con batch=1. Los vocabularios son especificos de cada perfil (`vocab.json` para balanced y max, `vocab-lite.json` para lite, `vocab-nano.json` para nano); mezclarlos corrompe silenciosamente los identificadores fuera de vocabulario. El repositorio incluye `SHA256SUMS` y `manifest.json` para verificar la integridad de los ficheros.

## Capacidades

- Segmentacion de palabras en vietnamita con etiquetado B/I sobre silabas, orientada a pipelines de tokenizacion.
- Inferencia en CPU sin dependencias de Java, compatible con el ecosistema ONNX Runtime.
- Funcionamiento offline y en entornos de borde gracias a artefactos de entre 0.68 MB y 8.00 MB.
- Motor nativo basado en reglas con paridad exacta con RDRsegmenter, pensado como referencia y como opcion por defecto del wrapper de Python.
- Robustez frente a entradas atipicas: texto en NFD, mayusculas aleatorias, texto sin diacriticos, markdown y codigo, numeros, direcciones y telefonos, emojis y cambios de codigo.
- Compatibilidad declarada con VnCoreNLP y RDRsegmenter en cuanto a formato de salida.
- No es un modelo generativo: no realiza tool calling, razonamiento multi-paso ni generacion de texto.

## Casos de uso

- Preprocesado para NLP vietnamita: segmentar texto antes de POS tagging, NER o analisis sintactico, donde las fronteras de palabra afectan a la precision de las etiquetas posteriores.
- Busqueda y recuperacion de informacion: indexar documentos vietnamitas con segmentacion coherente para mejorar la coincidencia de terminos compuestos en motores de busqueda.
- Analisis de opiniones y redes sociales: procesar texto con emojis, mayusculas y alargamientos de chat; la model card reporta F1 de 0.9983 en el grupo `emoji_social` con el perfil balanced.
- Procesamiento en dispositivos de borde: desplegar el perfil nano (0.68 MB) en moviles o sistemas embebidos con CPU, con latencias p50 de 0.42 ms por frase corta en un hilo.
- Pipelines offline sin Java: sustituir VnCoreNLP o RDRsegmenter en entornos donde no se permite JVM, manteniendo un F1 de 0.8419 frente a 0.8422 en el conjunto gold63 y reduciendo el arranque en frio de 20.92 s a 0.183 s.
- Normalizacion de texto para entrenamiento de modelos: generar corpus segmentados de forma consistente a partir de Wikipedia o web, con throughput de 40.876 a 64.410 silabas por segundo en un hilo de CPU.
- Extraccion de entidades en dominios estructurados: el modelo mantiene F1 de 0.9992 en direcciones y telefonos y 1.0000 en numeros con el perfil balanced, util en formularios y documentos administrativos.

## Benchmarks y rendimiento

Resultados declarados por el autor (word-F1 sobre conjuntos de test congelados, nunca usados en entrenamiento):

| Conjunto de test | balanced | lite | nano |
|---|---:|---:|---:|
| silver_test (held-out del profesor) | 0.9990 | 0.9991 | 0.9981 |
| hard12_lower (12 ensayos, minusculas) | 0.9979 | 0.9979 | 0.9960 |
| wiki_test (Wikipedia, articulos held-out) | 0.9900 | 0.9894 | 0.9871 |
| web_test (FineWeb-2, fuera de dominio) | 0.9925 | 0.9917 | 0.9882 |
| oov (silabas fuera de vocabulario) | 0.9977 | 0.9986 | 0.9986 |
| UD-VTB gold | 0.9736 | 0.9752 | 0.9730 |
| UD-TueCL gold | 0.9037 | 0.9011 | 0.9021 |
| UDD gold92 | 0.8395 | 0.8333 | 0.8286 |

Comparativa con otros sistemas sobre la misma entrada (datos publicos):

| Sistema | VTB Gold | TueCL Gold | UDD gold92 | UDD silver* |
|---|---:|---:|---:|---:|
| CunSeg native (teacher-exact) | 0.9822 | 0.9042 | 0.8571 | 0.9722 |
| CunSeg -lite FP32 | 0.9756 | 0.9019 | 0.8336 | 0.9714 |
| CunSeg -lite INT8 | 0.9752 | 0.9011 | 0.8333 | 0.9712 |
| PyVi | 0.9743 | 0.9174 | 0.8074 | 0.9563 |
| CunSeg -max FP32 | 0.9739 | 0.9037 | 0.8381 | 0.9711 |
| CunSeg balanced INT8 (por defecto) | 0.9736 | 0.9037 | 0.8395 | 0.9710 |
| CunSeg -nano INT8 | 0.9730 | 0.9021 | 0.8286 | 0.9695 |
| Dictionary max-match | 0.9611 | 0.9119 | 0.8099 | 0.9440 |
| Underthesea | 0.9570 | 0.8994 | 0.7647 | 1.0000 |
| Stanza (tokenize) | 0.9361 | 0.8673 | 0.7500 | 0.7935 |
| Whitespace | 0.7525 | 0.6967 | 0.5874 | 0.5572 |

* Las etiquetas silver de UDD fueron producidas por el pipeline de Underthesea: su 1.0 es acuerdo con la referencia, no precision.

Comparativa en 63 frases anotadas manualmente (gold63):

| Backend | word-F1 | exact | ms/frase en caliente | arranque en frio |
|---|---:|---:|---:|---:|
| VnCoreNLP (Java, GPL) | 0.8422 | 0.413 | 0.254 | 20.92 s |
| RDRsegmenter (Java, Apache-2.0) | 0.8422 | 0.413 | 0.421 | no disponible |
| CunSeg native (`cun-seg.bin`) | 0.8422 | 0.429 | no disponible | no disponible |
| CunSeg balanced INT8 (`cun-seg.onnx`) | 0.8419 | 0.444 | 0.831 | 0.183 s |

Velocidad en CPU, un hilo, llamada completa `segment()`:

| Perfil | Frase corta p50 | Texto largo |
|---|---:|---:|
| balanced | 0.65 ms | 40.876 silabas/s |
| lite | 0.49 ms | 56.487 silabas/s |
| nano | 0.42 ms | 64.410 silabas/s |

Entradas atipicas (referencia: motor nativo sobre el mismo texto transformado), word-F1:

| Grupo | balanced | lite | nano |
|---|---:|---:|---:|
| nfd_input | 1.0000 | 0.9991 | 0.9973 |
| random_case | 0.8470 | 0.8438 | 0.8346 |
| upper_all | 0.9963 | 0.9975 | 0.9958 |
| title_every | 0.9140 | 0.9326 | 0.9029 |
| no_diacritics | 0.9991 | 0.9985 | 0.9982 |
| no_space_punct | 0.9939 | 0.9914 | 0.9897 |
| elongated_chat | 0.9963 | 0.9974 | 0.9940 |
| line_broken | 0.9810 | 0.9788 | 0.9774 |
| dialogue_dash | 0.9983 | 0.9992 | 0.9983 |
| markdown_code | 0.9017 | 0.9026 | 0.9026 |
| numbers | 1.0000 | 1.0000 | 1.0000 |
| address_phone | 0.9992 | 0.9992 | 0.9992 |
| codeswitch | 1.0000 | 0.9994 | 0.9988 |
| emoji_social | 0.9983 | 0.9993 | 0.9984 |

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo esta disenado para inferencia en CPU. El perfil balanced ocupa 2.11 MB, lite 1.16 MB, nano 0.68 MB y max 8.00 MB en disco y en memoria.
- GPU recomendadas: no se especifican; el modelo usa ONNX Runtime y puede ejecutarse en CPU o en GPU mediante proveedores de ejecucion de ONNX Runtime, sin datos de rendimiento GPU publicados.
- Cabe en cualquier GPU de consumo y en CPU de bajo perfil, dado el tamano inferior a 10 MB.
- Opciones de despliegue: ONNX Runtime, con wrapper de Python incluido en el repositorio; motor nativo `cun-seg.bin` para el modo basado en reglas. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: en CPU con un hilo, p50 de 0.65 ms por frase corta (balanced), 0.49 ms (lite) y 0.42 ms (nano); en texto largo, 40.876, 56.487 y 64.410 silabas por segundo respectivamente. Arranque en frio de 0.183 s para balanced, frente a 20.92 s de VnCoreNLP.

## Comparativa con modelos similares

| Sistema | Enfoque | Licencia | Tamanos | VTB Gold | UDD gold92 | Arranque en frio |
|---|---|---|---:|---:|---:|---:|
| CunSeg balanced INT8 | CNN + TCN sobre ONNX | Apache-2.0 | 2.11 MB | 0.9736 | 0.8395 | 0.183 s |
| VnCoreNLP / RDRsegmenter | Reglas en Java | GPL / Apache-2.0 | no disponible | 0.9822 (nativo) | 0.8571 (nativo) | 20.92 s |
| PyVi | Segmentador vietnamita en Python | no disponible | no disponible | 0.9743 | 0.8074 | no disponible |
| Underthesea | Pipeline NLP vietnamita | no disponible | no disponible | 0.9570 | 0.7647 | no disponible |
| Stanza (tokenize) | Modelo neuronal multilingue | no disponible | no disponible | 0.9361 | 0.7500 | no disponible |

CunSeg destaca por su licencia permisiva, su ausencia de dependencia de Java y su arranque en frio dos ordenes de magnitud inferior al de VnCoreNLP, con una precision en VTB Gold ligeramente inferior al motor de reglas nativo (0.9736 frente a 0.9822) pero superior a PyVi, Underthesea y Stanza en UDD gold92.

## Limitaciones y advertencias

- Solo soporta vietnamita; no hay capacidades multilingues declaradas.
- El rendimiento cae en entradas con mayusculas aleatorias (word-F1 0.8470 en balanced) y en markdown o codigo (0.9017), por lo que conviene normalizar el texto antes de segmentar en esos casos.
- Los vocabularios son especificos de cada perfil; mezclarlos corrompe silenciosamente los identificadores fuera de vocabulario.
- Los resultados de UDD silver miden acuerdo con la referencia de Underthesea, no precision real.
- El conjunto UDD gold92 tiene solo 92 frases, por lo que las cifras asociadas tienen alta varianza.
- Es un modelo de segmentacion, no generativo: no debe usarse para tareas de generacion, razonamiento o agentes.
- No se dispone de informacion sobre sesgos, contexto maximo ni comportamiento con texto muy largo mas alla de los datos de throughput.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones de los datos de entrenamiento (Wikipedia, web y UDD-1) si se redistribuye el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/cun-research/CunSeg
- Repositorio GitHub: https://github.com/cun-research/CunSeg
- Documentacion de benchmarks: `docs/BENCHMARKS.md` en la release del repositorio
- Dataset UDD-1: https://huggingface.co/datasets/undertheseanlp/UDD-1
- RDRsegmenter (profesor, Apache-2.0): no disponible en la informacion proporcionada
- VnCoreNLP: no disponible en la informacion proporcionada
