# heykunal123/polytalk-v2-ct2-int8

## Resumen

PolyTalk AI v2 (`heykunal123/polytalk-v2-ct2-int8`) es un modelo de traduccion automatica neuronal (NMT) derivado de `facebook/nllb-200-1.3B` de Meta, afinado con QLoRA durante 15.000 pasos y exportado a CTranslate2 en cuantizacion INT8. El autor, heykunal123, lo presenta como el motor backend v2 de su proyecto PolyTalk AI, orientado a inferencia de baja latencia en CPU y GPU.

El modelo cubre 28 lenguas y variedades: 15 idiomas indicos (hindi, asamés, bengalí, tamil, telugu, etc.), 7 codigos personalizados para lenguas tribales y regionales del noreste de la India y hinglish (garo, khasi, karbi, nagamés, angami, kokborok y hinglish romanizado), y 6 idiomas globales o de pivote (ingles, espanol, frances, aleman, japones y chino). Para ello se amplio el vocabulario de NLLB de 256.206 a 256.213 tokens, anadiendo 7 tokens de idioma nuevos en los IDs 256206-256212.

Su relevancia practica reside en dos puntos: por un lado, extiende la cobertura de NLLB-200 a lenguas de bajos recursos del noreste indio que no tienen etiqueta nativa en el modelo base; por otro, el empaquetado INT8 en CTranslate2 reduce el peso a aproximadamente 1,4 GB, lo que facilita el despliegue en servidores sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (base NLLB-200-1.3B) |
| Parametros totales | 1.3B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (CTranslate2); el adaptador QLoRA se fusiono en pesos FP16 antes de cuantizar |
| Idiomas soportados | 28 lenguas y variedades: en, hi, as, bn, brx, mni, lus, grt, kha, mjw, njm, trp, ne, pa, gu, mr, ta, te, kn, ml, or, ur, sa, es, fr, de, ja, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (`model.bin`, ~1,4 GB) |

Datos adicionales: tamano del vocabulario de 256.213 tokens; libreria `ctranslate2`; pipeline `translation`.

## Arquitectura y entrenamiento

El modelo parte de `facebook/nllb-200-1.3B`, un transformer encoder-decoder de 1,3B de parametros disenado para traduccion multilingue. Sobre esa base se aplico un ajuste fino con QLoRA durante 15.000 pasos de optimizacion (checkpoint de la fase 3 segun la model card), tras lo cual el adaptador se fusiono en los pesos FP16 y el conjunto se exporto a CTranslate2 con cuantizacion INT8.

La innovacion tecnica principal es la ampliacion del vocabulario: se anadieron 7 tokens de idioma (IDs 256206-256212) para garo (`grt_Latn`), hinglish (`hin_Latn`), khasi (`kha_Latn`), karbi (`mjw_Latn`), nagamés (`nag_Latn`), angami (`njm_Latn`) y kokborok (`trp_Latn`), con la correspondiente extension del tokenizer y de las capas de embedding y cabeza LM. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

La model card advierte de un detalle operativo importante: `AutoTokenizer` de versiones recientes de `transformers` codifica los espacios con marcadores byte-level `Ġ`, mientras que el `shared_vocabulary.json` exportado por CTranslate2 usa marcadores SentencePiece `▁`. Pasar tokens `Ġ` directamente a `translator.translate_batch()` provoca desajustes de espacio y degrada la salida; es necesario convertir los IDs a tokens estilo SentencePiece antes de la inferencia y revertir la conversion al decodificar.

## Capacidades

- Traduccion automatica neuronal entre las 28 lenguas y variedades soportadas, en cualquier direccion permitida por el modelo base.
- Cobertura de lenguas indicas principales: hindi, asamés, bengalí, nepalí, punyabí, guyaratí, maratí, tamil, telugu, kannada, malayu, odia, urdu, sánscrito y bodo.
- Soporte de 7 codigos personalizados para lenguas del noreste de la India y hinglish: garo, khasi, karbi, nagamés, angami, kokborok y hinglish romanizado.
- Idiomas globales de pivote: ingles, espanol, frances, aleman, japones y chino.
- Inferencia en CPU y GPU mediante CTranslate2, con pesos INT8 de ~1,4 GB.
- No se mencionan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido; el modelo es exclusivamente de traduccion.

## Casos de uso

- Traduccion de contenidos administrativos y educativos a lenguas del noreste de la India: el modelo permite traducir desde ingles o hindi hacia garo, khasi, karbi, nagamés, angami o kokborok usando los tokens personalizados anadidos al vocabulario, algo que el NLLB-200 base no cubre de forma nativa.
- Localizacion de interfaces y documentacion de producto para el mercado indio: con 15 lenguas indicas y 6 globales en un unico checkpoint INT8 de ~1,4 GB, se puede servir un endpoint multilingue sin cargar varios modelos.
- Traduccion de conversaciones con hinglish: el token `hin_Latn` permite tratar texto hindi romanizado (frecuente en redes sociales y atencion al cliente) sin transliterar previamente a devanagari.
- Despliegue en servidores sin GPU: al estar exportado a CTranslate2 INT8, el modelo cabe en memoria de CPU y ofrece latencia baja para volumenes moderados de traduccion por lotes.
- Traduccion de noticias y boletines regionales: la combinacion de asamés, bodo, manipuri y mizo con ingles cubre medios del noreste indio que rara vez tienen soporte en modelos comerciales.
- Pivote multilingue en pipelines de datos: usar ingles o hindi como lengua puente para traducir entre dos lenguas indicas o tribales cuando no existe par directo bien entrenado.
- Procesamiento por lotes de corpus para investigacion linguistica: el formato CTranslate2 y la licencia Apache 2.0 facilitan generar traducciones a gran escala para estudios de lenguas de bajos recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,4 GB para los pesos INT8; el consumo real depende del tamano de lote y de la longitud de las secuencias.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, cualquier GPU con 4 GB o mas de VRAM deberia poder ejecutar el modelo en INT8.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 4 GB o mas (por ejemplo, GTX 1650, RTX 3050 y superiores), aunque el autor no publica requisitos verificados.
- Opciones de despliegue: CTranslate2 (`ctranslate2.Translator`), que es el runtime para el que esta empaquetado; no se mencionan conversiones a vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| PolyTalk AI v2 (este modelo) | 1.3B | no disponible | 28 (incluye 7 codigos personalizados del noreste indio y hinglish) | Apache 2.0 | Exportado a CTranslate2 INT8 (~1,4 GB) |
| facebook/nllb-200-1.3B | 1.3B | no disponible | 200 | CC-BY-NC 4.0 (segun la ficha publica del modelo base) | Modelo base; sin los 7 tokens personalizados |
| heykunal123/polytalk-ai-lora-nllb-1.3b | 1.3B | no disponible | no disponible | no disponible | Version anterior del mismo autor, en formato LoRA |

La comparativa con otros modelos de traduccion de la misma categoria (por ejemplo, M2M-100 o modelos NMT comerciales) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion y errores de traduccion, especialmente en las 7 lenguas con tokens personalizados, cuyo entrenamiento se realizo en solo 15.000 pasos y sin datos publicados sobre el corpus.
- La model card no documenta sesgos conocidos ni evaluaciones de calidad por idioma; se desconoce el rendimiento real en cada par de traduccion.
- Problema conocido de tokenizer: usar marcadores `Ġ` en lugar de `▁` con CTranslate2 degrada la salida; hay que convertir los IDs antes de la inferencia.
- La model card enumera "28 lenguas" pero la tabla final agrupa aleman, japones y chino en una sola fila (codigos `deu_Latn`, `jpn_Jpan`, `zho_Hans`), por lo que el recuento exacto de lenguas efectivas debe verificarse en el tokenizer.
- Restricciones de licencia: el modelo se publica como Apache 2.0, pero el modelo base NLLB-200 de Meta tiene licencia CC-BY-NC 4.0; conviene revisar la compatibilidad antes de un uso comercial, ya que la informacion disponible no aclara como se resuelve esa discrepancia.
- No hay resultados de benchmarks publicados, por lo que no se puede avalar la calidad frente a alternativas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia (15 de diciembre de 2026): es un modelo reciente y sin validacion externa.
- No se especifican limitaciones de longitud de contexto ni de dominio; el modelo esta orientado exclusivamente a traduccion y no soporta otras tareas.

## Enlaces

- Hugging Face: https://huggingface.co/heykunal123/polytalk-v2-ct2-int8
- Version anterior del autor: https://huggingface.co/heykunal123/polytalk-ai-lora-nllb-1.3b
- Modelo base: https://huggingface.co/facebook/nllb-200-1.3B
- CTranslate2 (runtime de inferencia): https://github.com/OpenNMT/CTranslate2
