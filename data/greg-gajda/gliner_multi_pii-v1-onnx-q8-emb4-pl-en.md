# greg-gajda/gliner_multi_pii-v1-onnx-q8-emb4-pl-en

## Resumen

`gliner_multi_pii-v1-onnx-q8-emb4-pl-en` es una version cuantizada y optimizada para despliegue en dispositivo del modelo GLiNER de deteccion de informacion personal identificable (PII) y reconocimiento de entidades nombradas (NER), publicado por el desarrollador greg-gajda. Parte del modelo base `urchade/gliner_multi_pii-v1` y lo transforma en un grafo ONNX con pesos en int8 y embeddings en 4 bits, ademas de podar el vocabulario de mDeBERTa-v3 de 250.105 a 98.206 tokens especificos para polaco e ingles, reduciendo el tamano del archivo de 293 MB a 220 MB sin alterar las salidas del modelo.

La relevancia de esta ficha radica en su orientacion a la inferencia en el borde: el modelo esta pensado para ejecutarse en Android con `onnxruntime-android` 1.31.1 o superior, sin GPU dedicada, lo que lo hace adecuado para aplicaciones de redaccion de datos sensibles en movil o entornos con recursos limitados. GLiNER es un modelo de NER de tipo zero-shot que permite especificar las etiquetas de entidades en tiempo de inferencia, lo que lo diferencia de los NER clasicos con clases fijas.

El modelo conserva las limitaciones del original (ventana efectiva de 384 palabras, backbone entrenado con 512 tokens) y anade las propias de la cuantizacion y la poda de vocabulario: las lenguas de escritura latina distintas del polaco y el ingles degradan gradualmente, y los caracteres chinos, japoneses y coreanos no presentes en el corpus de calibracion se convierten en `[UNK]`. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (mDeBERTa-v3) con cabeza GLiNER para extraccion de spans y clasificacion zero-shot |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens de backbone; 384 palabras efectivas de entrada (la puntuacion cuenta como palabra); el prompt de etiquetas consume 29 tokens para 9 etiquetas |
| Tipos de cuantizacion | int8 en pesos de matrices (MatMulNBits), embeddings en 4 bits (GatherBlockQuantized), una multiplicacion matricial en fp32 |
| Idiomas soportados | polaco (pl), ingles (en); otras lenguas latinas de forma degradada; CJK no visto en calibracion produce `[UNK]` |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 21, IR 10) con metadatos `lokam.vocab = pl-en-98206`; tokenizer SentencePiece podado en `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo es una version cuantizada del GLiNER multi-PII original de urchade, que a su vez se basa en el encoder mDeBERTa-v3. GLiNER emplea una arquitectura que combina un encoder transformer con una cabeza que puntua spans candidatos y los clasifica contra las etiquetas proporcionadas en tiempo de inferencia, lo que permite NER zero-shot sin reentrenamiento. El grafo ONNX tiene como entradas `input_ids`, `attention_mask`, `words_mask`, `text_lengths`, `span_idx` (int64) y `span_mask` (bool), y produce `logits` con forma `[batch, words, 12, labels]`.

El proceso de optimizacion aplicado por el autor consta de dos pasos. Primero, la poda de vocabulario: se seleccionaron los tokens utilizados en 1 millon de pares de frases ingles-polaco de ParaCrawl mas los textos de calibracion de `eaddario/imatrix-calibration` (aproximadamente 35 millones de tokens en polaco y 26 millones en ingles), incluyendo copias con ruido OCR (diacriticos eliminados, confusiones rn/m, l/1, O/0). Se conservaron 98.206 de los 250.105 tokens de mDeBERTa-v3, y se reescribio la constante del id `<<ENT>>` dentro del grafo para que la deteccion de slots de etiquetas siguiera funcionando. Segundo, la cuantizacion: se aplico `MatMulNBitsQuantizer` de `onnxruntime.quantization` sobre una exportacion ONNX en fp32 generada con `export_to_onnx` de GLiNER (opset 19), dejando una de las 81 multiplicaciones matriciales en fp32 para recuperar la mayor parte de la precision perdida respecto a fp32 sin coste medible en velocidad. No se dispone de informacion sobre el entrenamiento original (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Reconocimiento de entidades nombradas zero-shot: las etiquetas se especifican en tiempo de inferencia, sin necesidad de reentrenar el modelo.
- Deteccion de PII en textos en polaco e ingles: personas, direcciones, fechas de nacimiento, telefonos, correos electronicos, numeros de cuenta bancaria, numeros de documento de identidad, numeros de registro y organizaciones.
- Clasificacion de spans con puntuaciones de confianza por entidad, utiles para umbrales de redaccion ajustables.
- Procesamiento por lotes mediante las dimensiones `batch` de las entradas ONNX.
- Inferencia en dispositivo (Android) con `onnxruntime-android` y el proveedor de ejecucion CPU por defecto.
- No se menciona soporte de tool calling, agentes, vision, audio ni modo de razonamiento en la informacion disponible.

## Casos de uso

- Redaccion de PII en aplicaciones moviles: el modelo puede ejecutarse en Android con ONNX Runtime y marcar nombres, direcciones y telefonos en textos antes de enviarlos a un servidor, evitando la salida de datos sensibles del dispositivo. Su tamano de 220 MB y la cuantizacion int8/4 bits lo hacen viable en telefonos de gama media.
- Cumplimiento de RGPD en pipelines de datos: integrado como paso previo al almacenamiento o al registro de documentos, permite anonimizar campos personales en textos polacos e ingleses con un umbral de 0.10 que captura el 99,1 % de lo que el modelo fp32 marca a 0.15.
- Preprocesamiento de documentos legales y administrativos: el ejemplo de la model card (contratos con nombres y direcciones en polaco) muestra su uso para extraer partes, domicilios y fechas en flujos de digitalizacion.
- Enmascaramiento en herramientas de atencion al cliente: el modelo puede procesar transcripciones o correos antes de que lleguen a un agente o a un sistema de analitica, reduciendo la exposicion de datos personales.
- Deteccion de identificadores estructurados combinada con regex: la model card recomienda emparejarlo con expresiones regulares validadas por checksum para documentos nacionales, numeros fiscales e IBAN, ya que los identificadores estructurados suelen puntuar bajo (0.1-0.3) y requieren validacion adicional.
- Anonimizacion de corpus para entrenamiento o publicacion: util para preparar datasets en polaco e ingles eliminando entidades personales antes de compartirlos o usarlos en investigacion.
- Filtrado en el borde para asistentes de escritura: el modelo puede senalar PII mientras el usuario redacta, con latencia propia de un modelo pequeno cuantizado en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card reporta una evaluacion propia de fidelidad frente a fp32:

| Metrica | Resultado |
|---|---|
| Chunks de texto evaluados frente a fp32 | 634 |
| Documentos sinteticos evaluados frente a etiquetas gold | 7 |
| Cobertura de vocabulario en texto no visto (polaco) | 0,05 % de palabras segmentadas de forma distinta |
| Cobertura de vocabulario en texto no visto (ingles) | 0,08 % de palabras segmentadas de forma distinta |
| Incremento de tokens por resegmentacion | +0,02-0,04 % en total |
| Recall a umbral 0.10 frente a fp32 a 0.15 | 99,1 % de las entidades marcadas |

## Requisitos de hardware

- VRAM estimada: no aplica para el caso principal de uso en CPU; el archivo ONNX ocupa 220 MB y el modelo completo en memoria es del orden de cientos de MB.
- GPU recomendadas: no especificadas; el modelo esta disenado para CPU. Cualquier GPU con soporte de ONNX Runtime puede acelerar la inferencia, pero no se proporcionan datos de rendimiento.
- Dispositivos de consumo: viable en Android con `onnxruntime-android` 1.31.1 o superior; requiere que el runtime incluya los kernels de 8 bits `MatMulNBits` y de 4 bits `GatherBlockQuantized`.
- Opciones de despliegue: ONNX Runtime (Python con `gliner[onnx]` o Android); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| greg-gajda/gliner_multi_pii-v1-onnx-q8-emb4-pl-en | no disponible | 384 palabras efectivas | pl, en (otras latinas degradadas) | Apache 2.0 | ONNX int8/4 bits |
| urchade/gliner_multi_pii-v1 (modelo base) | no disponible | 384 palabras efectivas | multilingue | no disponible en la informacion | safetensors / PyTorch |
| greg-gajda/gliner_multi_pii-v1-onnx-q8-emb4 (version previa) | no disponible | 384 palabras efectivas | multilingue (vocabulario completo) | Apache 2.0 | ONNX int8/4 bits |

La comparativa con otros modelos NER de la misma categoria (por ejemplo, alternativas basadas en GLiNER o en modelos token-classification multilingues) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Ventana efectiva de 384 palabras: la entrada mas larga se trunca sin error, por lo que los documentos deben dividirse en fragmentos que respeten tanto el limite de palabras como el de 512 tokens del backbone.
- Identificadores estructurados con puntuaciones bajas: numeros de documento y de expediente suelen puntuar entre 0.1 y 0.3, por lo que la model card recomienda combinarlos con regex validadas por checksum en lugar de confiar solo en el modelo.
- Evaluacion limitada: la precision se midio frente a fp32 en 634 chunks, pero frente a etiquetas gold solo en siete documentos sinteticos; el autor recomienda medir el recall sobre datos propios antes de usar el modelo para redaccion.
- Degradacion multilingue: el vocabulario podado mantiene el polaco y el ingles; otras lenguas latinas se segmentan en mas tokens y degradan gradualmente, y los caracteres CJK no vistos en calibracion se convierten en `[UNK]`.
- Tokenizer propio obligatorio: los ids de token difieren de los del modelo base, por lo que debe usarse el tokenizer de este repositorio.
- Dependencia de version de runtime: se requiere ONNX Runtime 1.31 o superior; versiones anteriores pueden carecer de los kernels de cuantizacion necesarios.
- Riesgo de alucinacion y sesgos: no se documentan sesgos especificos ni tasas de alucinacion en la informacion disponible; como todo modelo NER, puede producir falsos positivos y falsos negativos en entidades ambiguas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y del dataset de calibracion si se redistribuye.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/greg-gajda/gliner_multi_pii-v1-onnx-q8-emb4-pl-en
- Version previa (todo int8): https://huggingface.co/greg-gajda/gliner_multi_pii-v1-onnx-q8-emb4
- Modelo base: https://huggingface.co/urchade/gliner_multi_pii-v1
- Dataset de calibracion: https://huggingface.co/datasets/eaddario/imatrix-calibration
- Paper de GLiNER (arXiv:2311.08526): https://arxiv.org/abs/2311.08526
