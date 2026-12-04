# greg-gajda/gliner_multi_pii-v1-onnx-q8-emb4-pl-en

## Resumen

GLiNER multi PII v1 ONNX q8 emb4 pl en es una version cuantizada y con vocabulario podado del modelo urchade/gliner_multi_pii-v1, orientada a la deteccion de informacion personal identificable (PII) en textos en polaco e ingles sobre dispositivos de recursos limitados. El autor, greg-gajda, parte de un export ONNX en fp32 generado con la herramienta oficial de GLiNER y aplica dos transformaciones: poda del vocabulario de mDeBERTa-v3 de 250.105 a 98.206 tokens (los usados realmente en polaco e ingles) y cuantizacion mixta (8 bits para los MatMul del encoder y la cabeza, 4 bits para la tabla de embeddings). El resultado es un grafo ONNX de unos 220 MB, con licencia Apache 2.0 y salida declarada como identica bit a bit al modelo de vocabulario completo en las entradas de prueba.

El modelo resuelve la tarea de reconocimiento de entidades nombradas zero-shot guiado por etiquetas: se le pasan etiquetas como "person", "address" o "bank account number" y devuelve los spans detectados con su puntuacion. Es relevante para despliegues en Android y en entornos on-device donde no se puede asumir una GPU, ya que el autor documenta el uso con onnxruntime-android 1.31.1 o superior y el execution provider de CPU por defecto.

La arquitectura subyacente es GLiNER (paper arXiv:2311.08526), un modelo tipo token-classification construido sobre el backbone mDeBERTa-v3, con un head que puntua spans candidatos condicionado por las etiquetas de texto. La ventana efectiva heredada del modelo base limita la puntuacion a las primeras 384 palabras de la entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiNER sobre backbone mDeBERTa-v3, export ONNX (opset 21, IR 10) |
| Parametros totales | no disponible (repo de 0,2 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 384 palabras puntuadas por inferencia; backbone entrenado a 512 tokens, de los que 29 los ocupa el prompt de etiquetas |
| Tipos de cuantizacion | 8 bits simetrico (block size 32) en MatMul del encoder y la cabeza; 4 bits simetrico (block size 32, por fila) en la tabla de embeddings; resto en fp32 |
| Idiomas soportados | polaco e ingles (vocabulario podado); otras lenguas latinas degradan de forma gradual; CJK no visto en el corpus de poda pasa a `[UNK]` |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model_q8_emb4_pl_en.onnx`), mas `gliner_config.json`, `tokenizer.json`, `tokenizer_config.json` e `id_map.json` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura GLiNER del modelo base: un encoder transformer (mDeBERTa-v3) que produce representaciones de palabras y un head que evalua spans candidatos contra representaciones de las etiquetas de texto proporcionadas en tiempo de inferencia. No se ha reentrenado nada; el autor solo modifica el grafo exportado. El vocabulario se poda a partir de 1M de pares de frases ingles-polaco de ParaCrawl y de los textos polaco e ingles de eaddario/imatrix-calibration (unos 35M de tokens en polaco y 26M en ingles, mas copias con ruido OCR y siete documentos sinteticos). Se conservan todos los tokens usados por ese texto, todas las piezas de un solo caracter salvo caracteres CJK no vistos, y los tokens especiales; se eliminan los 100 tokens `<extra_id_*>` que GLiNER no emplea.

La cuantizacion se aplica con `onnxruntime.quantization.matmul_nbits_quantizer.MatMulNBitsQuantizer` sobre el export fp32 (opset 19), elevando el grafo a opset 21 / IR 10 para soportar datos int4. Los MatMul con pesos constantes del encoder y la cabeza pasan a 8 bits simetricos con block size 32 y `accuracy_level=4`; el Gather de embeddings (98.206 x 768) pasa a 4 bits por fila; los productos de atencion, la LSTM bidireccional y el resto quedan en fp32. Ademas se reescribe la constante del grafo que localiza los slots de etiqueta comparando `input_ids` con el id de `<<ENT>>`. El autor justifica la equivalencia funcional: un tokenizador Unigram mantiene la segmentacion de una palabra mientras todas sus piezas sigan en el vocabulario, y cada fila de embedding se cuantiza de forma independiente.

## Capacidades

- Reconocimiento de entidades nombradas zero-shot guiado por etiquetas arbitrarias en texto (personas, direcciones, fechas, telefonos, correos, IBAN, documentos de identidad, numeros de registro, organizaciones).
- Deteccion de PII para redaccion y anonimizacion de documentos en polaco e ingles.
- Salida de spans con puntuacion de confianza por entidad, apta para umbrales configurables.
- Inferencia on-device en Android mediante onnxruntime-android con execution provider de CPU.
- Ejecucion en CPU sin GPU, gracias a la cuantizacion mixta y a la poda de vocabulario.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito; es exclusivamente token-classification.

## Casos de uso

- Redaccion de PII en pipelines documentales: el modelo detecta nombres, direcciones y fechas con puntuaciones altas (0,7-1,0) y permite sustituirlos antes de almacenar o enviar el texto a terceros; conviene combinarlo con regex validados por checksum para identificadores nacionales e IBAN.
- Cumplimiento de RGPD en backends de atencion al cliente: se puede ejecutar en el propio dispositivo del agente o del usuario para enmascarar datos antes de que el texto salga del terminal, reduciendo la exposicion de datos personales.
- Anonimizacion previa a entrenamiento de modelos: filtrar corpus en polaco e ingles para eliminar PII antes de usarlos en fine-tuning, aprovechando el bajo coste de inferencia en CPU.
- Aplicaciones Android de gestion documental: integracion con onnxruntime-android 1.31.1 o superior y el execution provider de CPU por defecto, con un grafo de 220 MB que cabe en el almacenamiento de un movil moderno.
- Enmascarado en formularios y correos: deteccion de numeros de identidad, cuentas bancarias y telefonos en texto libre, con umbral bajo (0,10-0,15) para no perder identificadores estructurados que puntuan entre 0,1 y 0,3.
- Procesamiento por lotes en servidores sin GPU: al ser ONNX y ejecutarse en CPU, se puede desplegar en contenedores ligeros con onnxruntime para preprocesar grandes volumenes de documentos en polaco e ingles.
- Verificacion de datos en entornos regulados: extraccion de entidades para auditar si un documento contiene datos personales antes de su publicacion o archivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta una evaluacion cualitativa sobre siete documentos sinteticos en polaco e ingles, con salida declarada identica bit a bit al modelo de vocabulario completo, y una medida de cobertura del vocabulario podado: 0,05 % de palabras polacas y 0,08 % de palabras inglesas segmentadas de forma distinta (aproximadamente un token extra cada una, +0,02-0,04 % de tokens en total) sobre los textos de calibracion, sin palabras convertidas en `[UNK]` salvo seis ocurrencias CJK.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el grafo ocupa 220 MB en disco y esta pensado para ejecucion en CPU, por lo que la memoria necesaria en inferencia es del orden de unos cientos de MB.
- GPU recomendadas: no se documentan; el modelo esta disenado para CPU y Android.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 1 GB de memoria libre, aunque no es el escenario objetivo.
- Opciones de despliegue: onnxruntime (Python, con `pip install "gliner[onnx]"` y ONNX Runtime >= 1.31), onnxruntime-android 1.31.1 o superior con execution provider de CPU por defecto. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles.
- Requisitos de runtime: versiones antiguas de ONNX Runtime pueden carecer de los kernels `MatMulNBits` de 8 bits o `GatherBlockQuantized` de 4 bits.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| greg-gajda/gliner_multi_pii-v1-onnx-q8-emb4-pl-en | no disponible (220 MB en disco) | 384 palabras | pl, en | Apache 2.0 | ONNX cuantizado | Version podada y cuantizada del base; on-device |
| urchade/gliner_multi_pii-v1 | no disponible | 384 palabras | multilingue | no disponible en la informacion | safetensors/PyTorch (no confirmado) | Modelo base, vocabulario completo de 250.105 tokens |
| greg-gajda/gliner_multi_pii-v1-onnx-q8-emb4 | no disponible (293 MB en disco) | 384 palabras | multilingue | Apache 2.0 | ONNX cuantizado | Misma receta de cuantizacion sin poda de vocabulario |

No se dispone de datos de benchmarks para establecer una comparacion cuantitativa de rendimiento entre estas variantes.

## Limitaciones y advertencias

- Solo se ha comprobado sobre siete documentos sinteticos en polaco e ingles; el autor recomienda medir el recall sobre datos propios antes de usarlo para redaccion.
- Los identificadores estructurados (numeros de documento y de expediente) suelen puntuar entre 0,1 y 0,3; con umbrales altos se pierden, por lo que conviene bajarlos a 0,10-0,15 y complementar con regex validados por checksum para identificadores nacionales, fiscales e IBAN.
- Solo se puntuan las primeras 384 palabras de la entrada (la puntuacion cuenta como palabra); el texto mas largo se trunca sin error. Hay que trocear documentos largos respetando tambien el limite de 512 tokens del backbone menos los 29 tokens del prompt de etiquetas.
- El tokenizador de este repositorio tiene ids distintos a los del modelo base; es obligatorio usar el tokenizer incluido y no el original.
- En lenguas latinas distintas del polaco y el ingles la tokenizacion se degrada gradualmente; los caracteres CJK no vistos en el corpus de poda se convierten en `[UNK]`.
- Riesgo de alucinacion y falsos positivos inherente a un modelo NER zero-shot; las puntuaciones no deben interpretarse como probabilidades calibradas.
- No se documentan sesgos especificos, pero al derivar de mDeBERTa-v3 y de un corpus ParaCrawl puede heredar sesgos de ese material.
- Licencia Apache 2.0, que permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia; no se especifican restricciones adicionales.
- Para produccion, el preprocesado y postprocesado (division en palabras, tokenizacion SentencePiece, decodificacion de spans) debe replicar exactamente el codigo Python de GLiNER, o los resultados diferiran.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/greg-gajda/gliner_multi_pii-v1-onnx-q8-emb4-pl-en
- Variante sin poda de vocabulario: https://huggingface.co/greg-gajda/gliner_multi_pii-v1-onnx-q8-emb4
- Modelo base: https://huggingface.co/urchade/gliner_multi_pii-v1
- Dataset de calibracion citado: https://huggingface.co/datasets/eaddario/imatrix-calibration
- Paper de GLiNER: https://arxiv.org/abs/2311.08526
