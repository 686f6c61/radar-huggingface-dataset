# MezzoImmersion/mezzo-listening-packs

## Resumen

Mezzo listening packs es un repositorio de modelos de reconocimiento de voz y alineamiento forzado (forced alignment) distribuido por MezzoImmersion. Contiene seis exports ONNX cuantizados a 8 bits de los modelos wav2vec2-large-xlsr-53 de Jonatas Grosman, uno por idioma: español, francés, alemán, italiano, portugués y ruso. El objetivo declarado es alinear un audiolibro con su texto para que la aplicación Mezzo resalte las palabras a medida que el narrador las lee.

El repositorio no entrena modelos nuevos: empaqueta exports ONNX ya existentes (de XDcobra, Poulpidot y onnx-community) y aplica cuantización dinámica con ONNX Runtime usando `weight_type=QUInt8` únicamente en operadores MatMul y Gemm. Cada archivo pesa aproximadamente 350 MB, lo que suma los 2,1 GB del repositorio, y está pensado para inferencia local en dispositivos de usuario final.

Es relevante para desarrolladores que necesiten alineamiento forzado multilingüe ligero y portable en formato ONNX, con dependencia exclusiva de ONNX Runtime y licencia Apache 2.0, sin necesidad de GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2-large-xlsr-53 (transformer encoder con cabeza CTC) |
| Parametros totales | no disponible (wav2vec2-large, aproximadamente 300M en el modelo base; cifra exacta no indicada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio a 16 kHz; salida de una fila de logits por cada 20 ms) |
| Tipos de cuantizacion | INT8 dinamica (QUInt8 en MatMul y Gemm) sobre ONNX Runtime |
| Idiomas soportados | es, fr, de, it, pt, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (6 archivos `read_along_*_int8.onnx`) |

## Arquitectura y entrenamiento

Los modelos base son los wav2vec2-large-xlsr-53 fine-tuneados por Jonatas Grosman para cada idioma, derivados de `facebook/wav2vec2-large-xlsr-53` de Meta AI y entrenados sobre Common Voice y otros corpus de voz abiertos. La arquitectura es un encoder transformer con cabeza de clasificación CTC, que produce logits por frame sobre el vocabulario del modelo base (`vocab.json`).

MezzoImmersion no ha realizado entrenamiento adicional: parte de exports ONNX públicos (XDcobra para español, alemán e italiano; Poulpidot para francés; onnx-community para portugués y ruso) y aplica cuantización dinámica con ONNX Runtime, restringida a operadores MatMul y Gemm con `weight_type=QUInt8`. La entrada esperada es `input_values` con audio mono a 16 kHz normalizado a media cero y varianza unitaria; la salida son `logits` con una fila cada 20 ms de audio.

## Capacidades

- Reconocimiento de voz (ASR) mediante decodificación CTC en seis idiomas europeos.
- Alineamiento forzado entre audio y transcripción, pensado para resaltar palabras sincronizadas con la narración de audiolibros.
- Inferencia local en formato ONNX con ONNX Runtime, sin necesidad de framework de deep learning completo.
- Procesamiento de audio a 16 kHz mono con salida temporal de 20 ms por frame.
- No incluye tool calling, agentes, visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Sincronización de audiolibros con texto: el modelo genera logits CTC por frame que, combinados con la transcripción del libro, permiten alinear cada palabra con su marca temporal y resaltarla durante la reproducción.
- Aplicaciones de lectura asistida (karaoke de libros): integrado en apps móviles o de escritorio que resaltan el texto a medida que el narrador avanza, usando ONNX Runtime para inferencia local sin conexión.
- Subtitulado automático ligero en seis idiomas: la salida CTC a 20 ms por frame sirve para generar marcas de tiempo por palabra o por segmento en pipelines de transcripción sin GPU.
- Transcripción de notas de voz o entrevistas multilingües: al cubrir es, fr, de, it, pt y ru, un único pipeline ONNX puede gestionar contenido en varios idiomas europeos.
- Verificación de pronunciación o lectura: comparando la transcripción CTC del audio con un texto de referencia se detectan desviaciones en lectura en voz alta.
- Indexación y búsqueda de contenido hablado: transcripción offline de archivos de audio para construir índices de búsqueda textual en aplicaciones de gestión documental o podcasts.
- Evaluación de calidad de locución: alineamiento forzado para medir pausas, velocidad de lectura y cobertura de texto en grabaciones de narradores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de los archivos (aproximadamente 350 MB por idioma en INT8) la inferencia cabe en CPU y en GPU de gama media con memoria modesta.
- GPU recomendadas: no disponibles; el formato ONNX con cuantización dinámica está orientado a ejecución en CPU y dispositivos con ONNX Runtime.
- Cabe en consumer GPU: sí, previsiblemente en cualquier GPU con al menos 1 GB de VRAM libre, aunque no se especifican cifras oficiales.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), integración en aplicaciones móviles y de escritorio mediante el runtime de ONNX; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a modelos de audio).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Mezzo listening packs | no disponible (base wav2vec2-large, ~300M aprox.) | no disponible | es, fr, de, it, pt, ru | Apache 2.0 | ONNX INT8 |
| jonatasgrosman/wav2vec2-large-xlsr-53-spanish | no disponible (wav2vec2-large) | no disponible | es | Apache 2.0 | PyTorch / safetensors |
| facebook/wav2vec2-large-xlsr-53 | no disponible (wav2vec2-large) | no disponible | multilingue (53 idiomas en XLSR) | Apache 2.0 | PyTorch / safetensors |
| onnx-community exports de wav2vec2-xlsr | no disponible | no disponible | por idioma | Apache 2.0 | ONNX |

La diferencia principal frente a los modelos base es el empaquetado: Mezzo listening packs ofrece seis idiomas en ONNX cuantizado a 8 bits, listo para ONNX Runtime, mientras que los modelos de Jonatas Grosman y de Meta se distribuyen en formato PyTorch/safetensors y requieren convertir y cuantizar manualmente.

## Limitaciones y advertencias

- El repositorio no es un modelo entrenado por MezzoImmersion, sino una recopilación de exports de terceros cuantizados; la calidad depende íntegramente de los modelos base de Jonatas Grosman.
- La cuantización dinámica INT8 en MatMul y Gemm puede introducir una degradación de precisión en la transcripción y en la alineación respecto a los modelos en punto flotante; no se publican métricas de esa degradación.
- No se incluyen resultados de benchmarks ni evaluaciones de error (WER, precisión de alineamiento) en la información disponible.
- El repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026, por lo que no hay evidencia pública de uso o validación externa.
- La salida está limitada a los seis idiomas incluidos; el modelo base XLSR-53 soporta más idiomas, pero estos exports no los cubren.
- La licencia Apache 2.0 permite uso comercial, pero al ser obras derivadas conviene conservar los avisos de atribución de los modelos base y de los exports originales.
- El uso previsto es alineamiento forzado en audiolibros; no está validado para otros dominios de audio (ruido, conversación espontánea, música).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MezzoImmersion/mezzo-listening-packs
- Modelo base español: https://huggingface.co/jonatasgrosman/wav2vec2-large-xlsr-53-spanish
- Modelo base francés: https://huggingface.co/jonatasgrosman/wav2vec2-large-xlsr-53-french
- Modelo base alemán: https://huggingface.co/jonatasgrosman/wav2vec2-large-xlsr-53-german
- Modelo base italiano: https://huggingface.co/jonatasgrosman/wav2vec2-large-xlsr-53-italian
- Modelo base portugués: https://huggingface.co/jonatasgrosman/wav2vec2-large-xlsr-53-portuguese
- Modelo base ruso: https://huggingface.co/jonatasgrosman/wav2vec2-large-xlsr-53-russian
- Modelo original de Meta AI: https://huggingface.co/facebook/wav2vec2-large-xlsr-53
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
