# didmar/ja-furigana

## Resumen

`ja-furigana` es un modelo neuronal especializado en la predicción de lecturas kana (furigana / *yomi*) de texto japonés con conciencia de contexto. Lo desarrolla `didmar` y se distribuye en Hugging Face con pesos SafeTensors en FP32 y grafos ONNX exportados en FP16 e INT8, pensados tanto para inferencia en servidor como en navegador (WebGPU/WASM).

El problema que resuelve es la desambiguación de kanji polifónicos y de fenómenos de sandhi numeral-contador y lecturas de partículas: `生物` (*なまもの* frente a *せいぶつ*), `日本橋` (*にほんばし* frente a *にっぽんばし*), `20日` (*はつか*) o `は` (*ハ/ワ*). No es un motor G2P completo orientado a síntesis de voz: no genera fonemas IPA/OpenJTalk, acentos tonales ni fronteras prosódicas.

La arquitectura combina un encoder de caracteres DeBERTa-v2 japonés derivado de `ku-nlp/deberta-v2-base-japanese-char-wwm` con un scorer de nodos de retícula y un CRF de primer orden sobre un DAG. Se ofrece en dos variantes: `small-6l` (77,0 M de parámetros) y `base-12l` (119,5 M), con ventana de 510 caracteres más `[CLS]`/`[SEP]`. Su relevancia actual radica en que iguala o supera en precisión a motores clásicos como `pyopenjtalk-plus` y a modelos de frontera evaluados en el mismo benchmark, con un tamaño lo bastante reducido para ejecutarse en el navegador.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de caracteres DeBERTa-v2 (6 o 12 capas) + scorer de nodos de retícula con atención (15,3 M de parámetros) + CRF de primer orden sobre DAG |
| Parametros totales | 77,0 M (`small-6l`) / 119,5 M (`base-12l`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 510 caracteres por ventana más `[CLS]`/`[SEP]` |
| Tipos de cuantizacion | FP32 (SafeTensors), FP16 con cuantización solo de pesos (ONNX), INT8 dinámico per-channel QUInt8 con QAT (ONNX) |
| Idiomas soportados | Japonés (`ja`) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | SafeTensors (FP32) y ONNX dividido en `encoder_*.onnx` + `scorer_*.onnx` (FP16 e INT8) |

## Arquitectura y entrenamiento

El modelo adapta el marco Lattice-CRF descrito por Hu et al. (2026, `arXiv:2609.19805`) sobre un encoder japonés de caracteres con word-wise masking. La columna vertebral tiene 6 capas en la variante `small-6l` y 12 en `base-12l`, y produce estados ocultos de 768 dimensiones. El scorer de nodos proyecta esos estados de 768 a 512, concatena la representación del span de superficie con embeddings aprendidos de caracteres de lectura (256 a 512) y embeddings posicionales por segmento para superficie y lectura, ejecuta 2 capas de self-attention y 2 capas de cross-attention sobre la memoria completa de la frase, añade un MLP de prior léxico de 8 dimensiones (`lexical_proj`) y emite un potencial escalar por nodo de retícula. La decodificación se resuelve con un CRF de primer orden con matriz de transiciones aprendible de 10 × 8 (8 tipos de nodo más BOS/EOS), guardada en `model_meta.json`.

El entrenamiento combina destilación entre arquitecturas desde un conjunto profesor de 684 M de parámetros (`DeBERTa-v2-large` + `ModernBERT-Ja-310M`) con pérdida KL y de margen de ruta, lexical dropout y entrenamiento consciente de cuantización (QAT) para minimizar la pérdida al pasar a INT8. La exportación ONNX está dividida en dos grafos emparejados para que el llamador ejecute el encoder una vez por ventana y agrupe los nodos de la retícula por longitud `T = len(superficie) + len(lectura)`, lo que elimina aproximadamente el 80 % del relleno por padding tanto en WebGPU como en WASM/CPU. Los grafos declarados no contienen operadores foráneos a WebGPU. El repositorio incluye además dos diccionarios de apoyo: `lexicon_v5_pruned.tsv.gz` (7,6 MB, 851.564 superficies con indicadores de fuente y priors de UniDic) y `furigana_splits.tsv.gz` (8,4 MB, tabla de división ruby por kanji de JmdictFurigana).

## Capacidades

- Predicción de lecturas kana con conciencia de contexto sobre retículas de palabras en japonés.
- Desambiguación de kanji polifónicos según el contexto de frase (`生物` como *なまもの* o *せいぶつ*; `日本橋` como *にほんばし* o *にっぽんばし*).
- Resolución de sandhi entre numerales y contadores (`4月1日` como *しがつついたち*, `1日3回` como *いちにちさんかい*, `20日` como *はつか*, `20歳` como *はたち*).
- Lectura de partículas con su valor alternativo en contexto (`は` como *ハ/ワ*, `へ` como *ヘ/エ*, `を` como *ヲ/オ*).
- Generación de furigana por kanji apta para marcado `<ruby>`.
- Generación de lectura completa de la frase en katakana.
- Empaquetado para despliegue cliente: ONNX FP16 e INT8 con ejecución en WebGPU y WASM.
- Integración con diccionarios léxicos (UniDic y JmdictFurigana) para priorizar candidatos.

## Casos de uso

- Furigana automático en páginas web y aplicaciones de lectura: el modelo recibe la retícula de la frase y devuelve la lectura por kanji para inyectarla como etiquetas `<ruby>`; la variante `small-6l` con INT8 (92 MB de encoder + 15 MB de scorer) permite hacerlo en el propio cliente sin servidor.
- Ayuda a la lectura para estudiantes de japonés: anotación de textos largos divididos en ventanas de hasta 510 caracteres, con lecturas contextuales correctas en nombres propios y contadores que los diccionarios estáticos suelen fallar.
- Normalización de texto para pipelines de TTS: producir la lectura kana previa a una etapa de fonemización externa, resolviendo los casos polifónicos antes de entregar el texto al sintetizador.
- Procesamiento de documentos (OCR y extracción): adjuntar lecturas a contenido extraído de PDF, escaneos o formularios para indexación fonética y búsqueda por sonido.
- Construcción de corpus con anotación de lectura: etiquetado masivo de textos japoneses con `yomi` a nivel de kanji para entrenar o evaluar otros sistemas.
- Diccionario y estudio léxico interactivo: resaltado de lecturas en visores de manga, subtítulos o lectores de ebooks mediante la extensión de Firefox del proyecto y el paquete Python solo-ONNX.
- Evaluación de calidad de reconocimiento en dominios concretos: verificación de que nombres propios, fechas y contadores se leen correctamente comparando contra el diccionario léxico incluido.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre conjuntos de evaluación que, según el autor, no formaron parte del entrenamiento:

| Modelo | Params | JKYB-Parakeet Relaxed (Strict) | JKYB Sent PER | `jvs_nonpara_kana` All / Pure-JP CER | ROHAN4600 Strict (Free-Var) M-1 | ROHAN Full CER | KU WAC Pure-JP CER (Exact) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `pyopenjtalk-plus` (UniDic) | — | 96,46 % | 0,65 % | 0,63 % / 0,55 % | 94,37 % | — | 1,27 % (81,15 %) |
| `GPT-5.2` (Hu et al. 2026) | — | 98,48 % | 0,40 % | — / 0,55 % | — | — | — |
| `Claude Opus 4.6` (Hu et al. 2026) | — | 99,18 % | 0,25 % | — / 0,52 % | — | — | — |
| `ja-furigana` `small-6l` | 77,0 M | 99,02 % (98,95 %) | 0,28 % | 0,58 % / 0,42 % | 97,81 % (98,04 %) | 0,60 % | 0,65 % (90,16 %) |
| `ja-furigana` `base-12l` | 119,5 M | 99,22 % (99,14 %) | 0,24 % | 0,49 % / 0,33 % | 98,03 % (98,26 %) | 0,53 % | 0,58 % (90,16 %) |

Fidelidad de cuantización (subconjunto JKYB-677): en `base-12l` el INT8 con QAT iguala al FP16 con una precisión Relajada del 99,56 % en ambos formatos. La model card menciona además un 0,188 % que aparece truncado en el texto disponible, por lo que no se puede reproducir el dato completo.

## Requisitos de hardware

- VRAM estimada en FP32 para `small-6l`: el archivo `model.safetensors` ocupa 294 MB, por lo que la inferencia en PyTorch requiere holgadamente menos de 1 GB de VRAM más el estado de la retícula.
- VRAM estimada en FP32 para `base-12l`: `model.safetensors` ocupa 456 MB; cabe en cualquier GPU de consumo con 2 GB o más.
- ONNX `small-6l`: 119 MB (encoder FP16) + 29 MB (scorer FP16) o 92 MB + 15 MB en INT8.
- ONNX `base-12l`: 201 MB (encoder FP16) + 29 MB (scorer FP16) o 147 MB + 15 MB en INT8.
- Cabe en GPU de consumo (GTX 1060 6 GB, RTX 3060, RTX 4090), en GPUs de datacenter (A100, H100) sin aprovechamiento, y en CPU mediante WASM o el paquete Python solo-ONNX.
- Opciones de despliegue: ejecución en navegador con WebGPU/WASM (runtime JavaScript del repositorio MIT), paquete Python solo-ONNX, y PyTorch con los SafeTensors. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo autoregresivo generativo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Params | JKYB-Parakeet Relaxed | KU WAC Pure-JP CER | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| `ja-furigana` `base-12l` | Neuronal Lattice-CRF sobre DeBERTa-v2 | 119,5 M | 99,22 % | 0,58 % | CC-BY-SA-4.0 | Hugging Face + ONNX + runtime MIT |
| `ja-furigana` `small-6l` | Neuronal Lattice-CRF sobre DeBERTa-v2 | 77,0 M | 99,02 % | 0,65 % | CC-BY-SA-4.0 | Hugging Face + ONNX + runtime MIT |
| `pyopenjtalk-plus` (UniDic) | Motor G2P clásico | — | 96,46 % | 1,27 % | dependiente del proyecto | Herramienta de escritorio/libreta |
| `Claude Opus 4.6` (cifras de Hu et al. 2026) | LLM generalista cerrado | — | 99,18 % | no disponible | propietaria | API comercial |
| `GPT-5.2` (cifras de Hu et al. 2026) | LLM generalista cerrado | — | 98,48 % | no disponible | propietaria | API comercial |

## Limitaciones y advertencias

- No es un motor G2P completo: no produce fonemas IPA/OpenJTalk, acento tonal, fronteras prosódicas ni devozing vocálico; no sirve como sustituto directo de OpenJTalk en síntesis de voz sin una etapa posterior.
- Las palabras en latín o inglés (`Wi-Fi`, `GPU`, etc.) se dejan sin cambio; no se generan lecturas katakana para extranjerismos.
- El alcance es exclusivamente japonés: no se ha validado en otros idiomas ni en japonés arcaico o dialectal.
- Sesgos: los priors provienen de UniDic y JmdictFurigana, por lo que la cobertura y los sesgos de esos diccionarios se trasladan al modelo en superficies poco frecuentes, nombres propios y neologismos.
- Riesgo de alucinación en lecturas de entidades raras o fuera de vocabulario: el modelo asigna potenciales a nodos de retícula generados léxicamente, así que una segmentación errónea produce una lectura plausible pero incorrecta.
- Ventana limitada a 510 caracteres por pasada; frases muy largas requieren segmentación y pueden perder contexto en los bordes de ventana.
- Licencia CC-BY-SA-4.0: el uso comercial está permitido, pero las obras derivadas deben compartirse bajo la misma licencia y con atribución; conviene revisar la compatibilidad si se integra en productos propietarios.
- El modelo base `ku-nlp/deberta-v2-base-japanese-char-wwm` impone sus propios términos, que deben verificarse antes de redistribuir pesos.
- En producción, usar la variante INT8 con QAT reduce el tamaño sin pérdida apreciable según la model card, pero el dato de fidelidad citado está parcialmente truncado en la documentación disponible.
- El repositorio contiene únicamente pesos, vocabularios, metadatos y diccionarios; el código de inferencia vive en otro repositorio con licencia MIT y debe obtenerse aparte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/didmar/ja-furigana
- Runtime de inferencia y extensión de Firefox: https://github.com/didmar/ja-furigana
- Demo en navegador: https://didiermarin.com/ja-furigana/
- Modelo base: https://huggingface.co/ku-nlp/deberta-v2-base-japanese-char-wwm
- Artículo de referencia citado en la model card: `arXiv:2609.19805` (Hu et al., 2026); no se proporciona URL directa en la información disponible.
