# cstr/trocr-medieval-textualis-GGUF

## Resumen

`cstr/trocr-medieval-textualis-GGUF` es la conversión a formato GGUF del modelo `medieval-data/trocr-medieval-textualis`, un `VisionEncoderDecoderModel` basado en TrOCR (ViT-B como encoder y decoder transformer de 12 capas) ajustado para reconocimiento de escritura manuscrita medieval en escritura textualis. El modelo original parte de `microsoft/trocr-base-handwritten` y ha sido refinado sucesivamente con `medieval-data/trocr-medieval-latin-caroline` y con el corpus CATMuS/medieval (CC-BY-4.0). Cuenta con 333.921.792 parámetros y está pensado para tareas de HTR (handwritten text recognition) y OCR sobre líneas de manuscritos latinos medievales.

La relevancia de esta conversión radica en que empaqueta el modelo en un formato GGUF propiedad de CrispEmbed (`general.architecture = trocr`), con dos recetas publicadas: F16 (669,3 MB) y Q8_0 (417,8 MB). No es compatible con llama.cpp, sino exclusivamente con el runtime TrOCR de CrispEmbed. El autor documenta paridad numérica exhaustiva frente a la implementación de referencia en PyTorch (`transformers` 4.57.1) y un barrido de cuantizaciones que descarta las recetas de 4 bits y Q5/Q6_K por degradación en el texto decodificado.

El modelo resuelve un problema muy específico: la transcripción automática de manuscritos medievales en escritura textualis, un nicho de humanidades digitales donde los OCR generalistas fallan por la caligrafía gótica, las abreviaturas y la variabilidad de soportes. Su licencia MIT y su tamaño contenido (333 M de parámetros) lo hacen desplegable en CPU, lo que facilita su uso en proyectos de digitalización de archivos sin infraestructura GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VisionEncoderDecoderModel (TrOCR): ViT-B encoder + decoder transformer |
| Parametros totales | 333.921.792 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen a texto por líneas; longitud de secuencia máxima no documentada en la información proporcionada) |
| Tipos de cuantizacion | F16 y Q8_0 publicados; el autor evaluó además F32, Q6_K, Q5_K, Q4_K, Q4_0, IQ4_NL y Q5_0 (no publicados) |
| Idiomas soportados | nl, fr, es, la (neerlandés, francés, español y latín) |
| Licencia | MIT |
| Formato de pesos | GGUF (formato específico de CrispEmbed, `general.architecture = trocr`; no compatible con llama.cpp) |

Detalles arquitectónicos adicionales:

| Componente | Especificación |
|---|---|
| Encoder | ViT-B, 12 capas, dimensión 768, 12 cabezas, parches de 16, entrada 384×384, `qkv_bias=false`, GELU exacto, eps 1e-12 |
| Decoder | Transformer de 12 capas, dimensión 1024, 16 cabezas, FFN 4096, `scale_embedding=false`, GELU, layernorm de embedding, eps 1e-5 |
| Tokenizador | GPT-2 Byte-Level BPE de 50.265 tokens |
| Tokens especiales | `decoder_start_token_id=0`, `eos=2`, `pad=1` |
| Preprocesado | RGB, redimensionado bilineal (Pillow resample 2) a 384×384, escala /255, media/std 0.5 |
| Tamaño y número de tensores | 480 tensores |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TrOCR estándar: un encoder de visión ViT-B que procesa la imagen de la línea manuscrita en parches de 16×16 sobre una entrada de 384×384 píxeles, y un decoder transformer autorregresivo que genera la transcripción token a token. El `lm_head` está atado a los embeddings del decoder (`dec.d.embed_tokens.weight`). El tokenizador es un BPE Byte-Level de GPT-2 con 50.265 entradas, lo que permite representar caracteres latinos extendidos y signos de abreviatura medievales.

El entrenamiento parte de `microsoft/trocr-base-handwritten` (MIT) y se afina en dos etapas documentadas: primero sobre `medieval-data/trocr-medieval-latin-caroline` y después sobre el corpus CATMuS/medieval (revisión `e11965909ba89dea89476f665fc4d8541b0bf7a1`, configuración `default`, split de entrenamiento; el split de test contiene 22.590 líneas). La conversión a GGUF se realizó con el conversor `models/convert-trocr-to-gguf.py` del repositorio CrispEmbed en modo `--fp16` (normas y sesgos 1-D en F32), y la cuantización Q8_0 con `crispembed-quantize` a partir del F16. El autor indica que reejecutar la cuantización sobre el F16 publicado con un build CPU Release reproduce el Q8_0 byte a byte, sin overrides por tensor.

La innovación técnica principal de este repositorio no está en el modelo en sí, sino en la conversión y verificación: se documenta paridad por etapas frente a `transformers` 4.57.1 con hooks de forward (208 etapas verificadas en F32 con coseno mínimo 1,0000000 y en F16 con coseno mínimo ≥ 0,9997, texto decodificado y tokens idénticos, cero discrepancias de argmax). El autor también audita la precisión de cada tensor: los artefactos cuantizados conservan 282 tensores F32 (normas/sesgos 1-D y la tabla de posiciones 3-D, cls y pooler) y 40 tensores F16 (convolución de parche 4-D, embeddings y pesos densos del FFN de ViT), con matrices Q8_0 (158) o k-quant de 4/5/6 bits según la receta.

## Capacidades

- Reconocimiento de escritura manuscrita medieval (HTR) en escritura textualis sobre imágenes de líneas de manuscrito.
- OCR de texto impreso y manuscrito en latín, francés, neerlandés y español según los idiomas declarados.
- Generación de transcripciones token a token mediante decodificación greedy, con salida de IDs de token, texto decodificado y logits.
- Procesamiento de imagen a texto (`pipeline_tag: image-to-text`) con preprocesado integrado (RGB, 384×384, normalización media/std 0,5).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, visión general más allá de OCR de líneas, ni audio.
- Capacidades multilingües limitadas a los cuatro idiomas declarados (nl, fr, es, la), orientadas al dominio histórico.

## Casos de uso

- Digitalización de archivos medievales: el modelo transcribe líneas de manuscritos en textualis generadas por pipelines de segmentación previa; su tamaño (333 M de parámetros) permite procesar lotes grandes en CPU sin depender de GPU.
- Investigación en humanidades digitales: obtención de transcripciones preliminares de corpus latinos medievales para revisión humana, con coste computacional bajo y licencia MIT que facilita su integración en proyectos académicos.
- Integración en pipelines de CATMuS: al estar entrenado sobre CATMuS/medieval, encaja en flujos que ya usan ese corpus y su esquema de anotación, reduciendo el trabajo de postprocesado.
- Reconocimiento de texto en documentos históricos multilingües (latín, francés, neerlandés, español) en bibliotecas y archivos con fondos europeos.
- Despliegue en entornos sin GPU: la receta Q8_0 (417,8 MB) y la F16 (669,3 MB) caben en memoria de CPU convencional y se ejecutan con CrispEmbed, lo que permite montar servicios de transcripción en servidores modestos.
- Validación y comparación de cuantizaciones en investigación de formatos GGUF: el repositorio incluye barridos de cuantización con métricas de igualdad de texto decodificado, discrepancias de argmax y coseno global de logits, útil como referencia metodológica para otras conversiones.
- Extracción de texto para motores de búsqueda en fondos archivísticos: transcripción por líneas que alimenta índices de búsqueda sobre colecciones medievales digitalizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay datos de MMLU, HumanEval, GSM8K ni equivalentes, que por otra parte no aplican a un modelo de OCR/HTR).

El autor sí publica métricas de verificación de la conversión y del barrido de cuantización, que se recogen a continuación porque son los únicos datos numéricos disponibles. El panel de CER/WER sobre 60 líneas held-out de CATMuS/medieval (script_type=Textualis) se menciona en la model card, pero los valores concretos no aparecen en la información proporcionada.

Barrido de cuantización sobre 3 líneas reales de test de CATMuS (fuente F16, decodificación greedy):

| Receta | Tamaño | Líneas iguales a referencia | Discrepancias de argmax | Coseno global de logits (mín.) | Filas de etapa bajo 0,999 (por línea) |
|---|---:|---:|---:|---:|---|
| f32 | 1336,5 MB | 3/3 | 0/45 | 1,000000 | [0, 0, 0] |
| f16 | 669,3 MB | 3/3 | 0/45 | 0,999999 | [0, 0, 0] |
| q8_0 | 417,8 MB | 3/3 | 0/45 | 0,999738 | [30, 34, 30] |
| q6_k | 365,4 MB | 2/3 | 4/44 | -0,032687 | [34, 39, 73] |
| q5_k | 336,7 MB | 2/3 | 4/44 | -0,055231 | [80, 120, 115] |
| q4_k | 309,7 MB | 3/3 | 8/44 | -0,147258 | [193, 259, 193] |
| q4_0 | 309,7 MB | 2/3 | 3/44 | 0,308406 | [198, 275, 186] |
| iq4_nl | 309,7 MB | 2/3 | 4/44 | -0,049718 | [197, 267, 183] |
| q5_0 | 336,7 MB | 3/3 | 0/45 | 0,991761 | [109, 159, 119] |

Paridad por etapas frente a PyTorch (`transformers` 4.57.1) sobre una línea de test de CATMuS/medieval (PNG sin pérdida): F32, 208 etapas, todas PASS con coseno mínimo 1,0000000 y texto, tokens y argmax idénticos; F16, todas PASS con coseno mínimo ≥ 0,9997, texto y tokens idénticos y 0 discrepancias de argmax.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 333,9 M de parámetros; la receta Q8_0 ocupa 417,8 MB en disco y la F16 669,3 MB. La VRAM real depende de la implementación de CrispEmbed y no está documentada.
- GPU recomendadas: no disponible (no se especifican en la información proporcionada).
- ¿Cabe en GPU de consumo? El tamaño de los artefactos (417,8 MB y 669,3 MB) es compatible con cualquier GPU de consumo actual, pero el autor no publica requisitos de VRAM ni listas de GPU verificadas.
- Opciones de despliegue: exclusivamente CrispEmbed (runtime TrOCR integrado), con alias `-m trocr-medieval-textualis`, `-m trocr-medieval-textualis-f16`, `-m trocr-medieval-textualis-q8_0` o ruta local a un GGUF. No es compatible con llama.cpp; no se documenta soporte de vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El autor solo indica que las pruebas se realizaron en CPU (1 de enero de 2027) con un build Release de CrispEmbed.
- Nota de despliegue: la cuantización se ejecutó con `build/crispembed-quantize`; la decodificación usa greedy y el token de inicio del decoder es 0.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| `cstr/trocr-medieval-textualis-GGUF` (este modelo) | 333,9 M | No disponible | GGUF (CrispEmbed) | MIT | Hugging Face, 0 descargas |
| `medieval-data/trocr-medieval-textualis` (modelo base) | 333,9 M (mismo) | No disponible | Pesos de transformers | MIT | Hugging Face |
| `microsoft/trocr-base-handwritten` (checkpoint de partida) | No disponible en la información | No disponible | Pesos de transformers | MIT | Hugging Face |
| `medieval-data/trocr-medieval-latin-caroline` (etapa intermedia de fine-tuning) | No disponible en la información | No disponible | Pesos de transformers | No disponible en la información | Hugging Face |

Comparativa cualitativa: frente al modelo base, esta conversión añade el empaquetado GGUF y la verificación de paridad numérica, pero restringe el despliegue a CrispEmbed (el modelo base puede ejecutarse con `transformers`). Frente a `microsoft/trocr-base-handwritten`, este modelo está especializado en escritura medieval textualis y declara soporte de latín, francés, neerlandés y español. No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La conversión GGUF usa `general.architecture = trocr`, un formato propio de CrispEmbed: no funciona en llama.cpp ni en otros runtimes GGUF convencionales.
- Los artefactos de 4 bits (Q4_K, Q4_0, IQ4_NL) y los de Q5/Q6_K no se recomiendan ni se publican: el barrido del autor muestra cambio de texto decodificado en líneas y discrepancias de argmax no nulas (por ejemplo, coseno global de logits de -0,032687 en Q6_K y -0,147258 en Q4_K).
- Solo se publican F16 y Q8_0; la receta Q8_0 es la única cuantizada recomendada por el autor.
- Riesgo de alucinación en transcripción: no se documenta en la información proporcionada, pero al tratarse de un modelo de OCR generativo por líneas no se pueden descartar errores de sustitución u omisión en caligrafías degradadas.
- Sesgos conocidos: no documentados en la información disponible; el modelo se entrenó sobre CATMuS/medieval, por lo que su dominio está acotado a manuscritos medievales latinos y a la escritura textualis (más el fine-tuning previo en carolina).
- El corpus de entrenamiento CATMuS/medieval es CC-BY-4.0 y no se redistribuye; su atribución queda en los archivos `LICENSE`, `NOTICE` y `UPSTREAM.md`.
- Longitud de contexto máxima no documentada; el diseño es por líneas de imagen, no por documentos completos.
- La model card no publica el valor final de CER/WER del panel held-out, aunque menciona su existencia; cualquier afirmación de precisión debe remitirse a `tests/results/trocr-medieval/20270101/` en el repositorio CrispEmbed.
- Licencia MIT: permite uso comercial sin restricciones destacables.
- Modelo recién publicado (creado el 1 de enero de 2027) con 0 descargas y 0 likes, sin validación externa documentada.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/cstr/trocr-medieval-textualis-GGUF
- Modelo base: https://huggingface.co/medieval-data/trocr-medieval-textualis
- Etapa intermedia: https://huggingface.co/medieval-data/trocr-medieval-latin-caroline
- Checkpoint de partida: https://huggingface.co/microsoft/trocr-base-handwritten
- Runtime CrispEmbed: https://github.com/CrispStrobe/CrispEmbed
- Corpus CATMuS/medieval: no disponible (referenciado por nombre en la model card; no se incluye URL en la información proporcionada)
- Resultados de pruebas: `tests/results/trocr-medieval/20270101/` en el repositorio CrispEmbed (no se incluye URL directa en la información proporcionada)
