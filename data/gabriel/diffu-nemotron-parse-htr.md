# Gabriel/diffu-nemotron-parse-htr

## Resumen

diffu-nemotron-parse-htr es un modelo de lectura de documentos manuscritos (HTR, *handwritten text recognition*) desarrollado por el usuario Gabriel como ajuste fino de NVIDIA Nemotron 3.5 Parse. Toma como entrada la imagen RGB de una pagina y devuelve su texto en orden de lectura, junto con una caja delimitadora y una clase para cada bloque detectado. Esta pensado especificamente para archivos historicos manuscritos en sueco, un dominio donde los OCR generalistas fallan por la caligrafia cursiva, la ortografia antigua y la mezcla de texto corrido, listas y tablas.

El modelo cuenta con 630,8 millones de parametros, una arquitectura `nemotron_parse` con interfaz conversacional de imagen a texto, y un formato de salida en Markdown estructurado. Su relevancia actual reside en que combina un error de caracteres (CER) del 3,73 % en las 172 paginas de texto corrido del conjunto de test con opciones de despliegue amplias: Transformers, vLLM con procesadores de logits personalizados, exportacion ONNX en float16 (1,4 GB) y paquetes para navegador con WebGPU. Incluye ademas un modelo borrador para decodificacion especulativa.

No es una publicacion oficial de NVIDIA, y el autor lo indica explicitamente en la model card. La revision del 26 de diciembre de 2026 reentreno los pesos con conjuntos publicos de escritura manuscrita de otros idiomas (noruego, danes, aleman, suizo, neerlandes y latin) y por recompensa, de modo que las cifras publicadas corresponden en su mayoria a la revision anterior salvo indicacion contraria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `nemotron_parse` (pipeline `image-text-to-text`, `custom_code`) |
| Parametros totales | 630.800.504 (0,63 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | exportacion ONNX en float16 (1,4 GB); no se detallan otras |
| Idiomas soportados | sueco (`sv`) |
| Licencia | openmdw-1.1 (campo `license: other` con `license_name: openmdw-1.1`) |
| Formato de pesos | safetensors, ONNX, paquetes WebGPU (onnxruntime-web) |

Metadatos adicionales del Hub: 580 descargas, 1 like, tamano del repositorio 15,9 GB, modelo base `nvidia/Nemotron-3.5-Parse`, libreria `transformers`, creado el 7 de diciembre de 2026 y actualizado el 26 de diciembre de 2026.

## Arquitectura y entrenamiento

El modelo se construye sobre NVIDIA Nemotron 3.5 Parse (0,63 B parametros), que el autor cita como base, mediante ajuste fino (`base_model_relation: finetune`). La arquitectura declarada es `nemotron_parse`, empaquetada con codigo propio (`custom_code`, `trust_remote_code=True`), y su interfaz es la de un modelo `image-text-to-text` que consume una imagen por pagina y genera una secuencia estructurada en Markdown con cajas y clases. El prompt de tarea recomendado es fijo: `</s><s><predict_bbox><predict_classes><output_markdown><predict_text_in_pic>`, lo que indica que el control de tarea se codifica mediante tokens especiales de prediccion de bbox, clases, salida Markdown y texto dentro de imagen.

En cuanto a los datos de entrenamiento, la model card no detalla numero de tokens ni composicion exacta del dataset. Si indica que la revision del 26 de diciembre de 2026 se entreno adicionalmente con conjuntos publicos de escritura manuscrita (noruego, danes, aleman, suizo, neerlandes y latin) mezclados con paginas propias, y despues por recompensa (*reward*). El autor menciona tambien 974 paginas de 5 volumenes no vistos en entrenamiento (954 sin tablas) como conjunto de evaluacion, y 195 paginas de test con listas y tablas. No se documentan detalles de RLHF o DPO clasicos, solo la fase de optimizacion por recompensa. Se incluye un modelo borrador en `dflash2/` para decodificacion especulativa y una exportacion ONNX verificada con la misma regla de decodificacion.

## Capacidades

- Reconocimiento de texto manuscrito sobre paginas completas de archivo (HTR/OCR), en RGB y una pagina por imagen.
- Salida en orden de lectura con caja delimitadora y clase para cada bloque.
- Salida estructurada en Markdown para texto corrido, listas y tablas (las tablas y listas se evaluan por separado).
- Generacion de texto con interfaz conversacional (`image-text-to-text`) y soporte de tokens especiales de tarea.
- Control de repeticiones mediante `no_repeat_ngram_size=10` y, en servicio vLLM, procesadores de logits `NoRepeatNGram` y `RepetitionStop` mas un middleware `DropRepeatedBlocks`.
- Decodificacion especulativa mediante modelo borrador incluido en `dflash2/`.
- Ejecucion en Transformers, vLLM (builds con soporte nativo de Nemotron 3.5 Parse) y via ONNX/WebGPU en navegador.
- Multilingue: el modelo solo declara sueco como idioma, aunque la revision actual se entreno con escritura manuscrita de otros idiomas para mejorar la generalizacion.
- No se documentan capacidades de tool calling, agentes, vision generalista ni audio.

## Casos de uso

- Digitalizacion de libros de actas de archivos parroquiales o municipales suecos: se alimenta una imagen por pagina y se obtiene texto en orden de lectura con cajas y clases, util para generar transcripciones revisables y facsimiles alineados.
- Extraccion de listas e inventarios historicos: el modelo devuelve Markdown estructurado y sus clases permiten separar encabezados, entradas y tablas en un pipeline de catalogacion posterior.
- Control de calidad de transcripciones humanas: procesar un lote de paginas, comparar contra transcripciones existentes y priorizar la revision por CER (3,73 % en texto corrido en el test).
- Busqueda y recuperacion sobre fondos manuscritos: convertir miles de paginas a texto con vLLM para alimentar un indice de busqueda a texto completo en el catalogo de un archivo.
- Despliegue en el navegador del archivista: los paquetes WebGPU de `onnx/web/` (1,44 GB con el borrador) permiten leer paginas localmente sin subir imagenes a servidores externos.
- Revision rapida en mesa de lectura con Transformers en una GPU consumer: inferencia por pagina con `max_new_tokens=4000` y las reglas de decodificacion recomendadas.
- Generacion de facsimiles interactivos: usar las cajas delimitadoras y las clases por bloque para resaltar regiones sobre la imagen original en un visor documental.

## Benchmarks y rendimiento

La model card publica resultados en CER sobre conjuntos propios; no se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos disponibles son:

| Escenario | Metrica | Valor | Notas |
|---|---|---|---|
| 172 paginas de texto corrido del test (Transformers) | CER | 3,73 % | `no_repeat_ngram_size=10`, `repetition_penalty=1.0`, 15 dic 2026 |
| 169 paginas de texto corrido (Transformers) | CER | 3,74 % vs 3,99 % | 1.0 frente a 1.1; mejor en 118 paginas, peor en 34 |
| 974 paginas de 5 volumenes no vistos | CER | 4,55 % | penalty 1.1, medido antes del cambio a 1.0 |
| 954 paginas de 5 volumenes sin tablas | CER | 4,40 % | penalty 1.1 |
| 172 paginas de texto corrido en vLLM (config del autor) | CER | 3,77 % vs 4,05 % | 1.0 frente a 1.1, vLLM `0.35.0rc1.dev833` |
| 954 paginas de desarrollo sin tablas en vLLM | CER | 3,99 % vs 4,35 % | 1.0 frente a 1.1 |
| 195 paginas de test (Transformers, 1.0) | CER | 5,33 % frente a 5,23 % | incluye listas y tablas; una peticion pierde ~1/3 del texto |
| 195 paginas de test (ONNX float16 frente a PyTorch) | CER | 5,20 % frente a 5,23 % | 7 dic 2026, misma regla de decodificacion |
| 26 paginas de test con listas o tablas | comparativa 1.0 vs 1.1 | mejor en 19, peor en 3 | penalty 1.0 frente a 1.1 |

Estos resultados proceden de la model card del autor y no se han contrastado de forma independiente en la informacion disponible.

## Requisitos de hardware

- Inferencia con 0,63 B parametros: se espera que quepa en tarjetas consumer (RTX 3090, RTX 4080, RTX 4090) incluso en precision completa; con la exportacion ONNX float16 el peso es de 1,4 GB. No se publica una estimacion de VRAM explicita para Transformers en bfloat16.
- Para lotes grandes de paginas se recomienda servir con vLLM en GPU de centro de datos; el autor cita builds de vLLM `0.33.0rc1.dev234` y `0.35.0rc1.dev833`, y NVIDIA valido `0.32.1rc1.dev505`. La version estable vLLM 0.26.0 no soporta el modelo.
- Opciones de despliegue documentadas: Transformers (`AutoModel`/`AutoProcessor` con `trust_remote_code=True`), vLLM con `--trust-remote-code`, `--logits-processors`, `--override-generation-config` y middleware `drop_repeated_blocks`, exportacion ONNX float16 en `onnx/` y paquetes WebGPU en `onnx/web/` (1,44 GB con borrador).
- `--mm-processor-cache-gb 0` desactiva la cache del procesador multimodal en vLLM; conviene para ahorrar memoria con paginas grandes.
- Latencia y throughput: no disponible. El repo incluye `logitsprocs` y `serving` dentro de la ruta `PYTHONPATH=./reader/logitsprocs:./reader/serving`, lo que indica que la velocidad optimizada de vLLM se mide con esos procesadores.

## Comparativa con modelos similares

No se dispone de modelos comparables evaluados con la misma metrica en la informacion proporcionada. Como referencia de linaje, el modelo base declarado es NVIDIA Nemotron 3.5 Parse; no hay datos publicados de ese modelo en la informacion disponible para comparar CER.

| Modelo | Parametros | Contexto | HTR sueco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| diffu-nemotron-parse-htr | 630,8 M | no disponible | CER 3,73 % en texto corrido (test propio) | openmdw-1.1 | Hugging Face, ONNX y WebGPU |
| nvidia/Nemotron-3.5-Parse (base) | 0,63 B segun la model card del ajuste | no disponible | no disponible | no disponible | Hugging Face |
| Otros OCR/HTR generalistas | no disponible | no disponible | no disponible | no disponible | no disponible |

La search web devuelta no contiene resultados relevantes sobre modelos comparables: los enlaces encontrados corresponden a organizaciones y entidades sin relacion con el modelo.

## Limitaciones y advertencias

- No es una publicacion oficial de NVIDIA; el ajuste y el mantenimiento corresponden al autor del repositorio.
- La model card advierte de que las cifras de resultados de la revision anterior (`e8eb92af`) no estan recalculadas para la revision del 26 de diciembre de 2026 en la mayoria de casos; tomarlas como referencia, no como garantia.
- Riesgo de degradacion con `repetition_penalty=1.0` en paginas con listas o tablas: una peticion de inventario pierde aproximadamente un tercio del texto, y el CER agregado sobre 195 paginas sube de 5,23 % a 5,33 %.
- Requiere `no_repeat_ngram_size=10` en Transformers y los procesadores de logits/middleware en vLLM; sin esas salvaguardas, el modelo puede entrar en bucles de repeticion en listas largas.
- La salida espera una sola pagina por imagen en RGB; es necesario cortar aperturas de dos paginas por el pliegue. No se documenta soporte de imagenes multi-pagina.
- Idioma declarado solo sueco: el rendimiento en otros idiomas manuscritos puede ser inferior, aunque la revision actual incorpora datos de noruego, danes, aleman, suizo, neerlandes y latin.
- Licencia `openmdw-1.1` con campo `license: other`: consultar el fichero `LICENSE` del repositorio antes de usarlo en produccion comercial.
- No se documentan sesgos conocidos especificos, pero al ser un OCR de archivo historico hereda el sesgo de las grafias y convenciones de los fondos empleados en entrenamiento.
- Riesgo de alucinacion caracteristico de modelos generativos de imagen a texto: conviene validar las transcripciones contra las cajas delimitadoras y la clase de cada bloque antes de dar por buena una pagina.
- Requiere `transformers` reciente, `torchvision` y `timm`; ademas `trust_remote_code=true`, lo que implica ejecutar codigo propio del repositorio.
- Las cifras de CER proceden de evaluaciones del propio autor y no se ha verificado su reproducibilidad de forma independiente en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gabriel/diffu-nemotron-parse-htr
- Modelo base: https://huggingface.co/nvidia/Nemotron-3.5-Parse
- Proyecto diffu: https://github.com/Borg93/diffu2
- Modelo borrador y ONNX: `dflash2/README.md` y `onnx/README.md` dentro del repositorio del modelo
- No se encontraron otros enlaces relevantes en los resultados de busqueda web proporcionados.
