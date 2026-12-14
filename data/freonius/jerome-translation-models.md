# Freonius/jerome-translation-models

## Resumen

Freonius/jerome-translation-models es un repositorio espejo de los modelos de traducción automática neuronal de Firefox Translations, publicados originalmente por Mozilla. No se trata de un modelo único, sino de una colección de pares de traducción bidireccionales (y algunos unidireccionales) entre el inglés y 57 idiomas, empaquetados para su uso offline por la aplicación de escritura Jerome mediante la librería `fxtranslate` escrita en Rust. Los pesos son copias byte a byte de los archivos que Firefox descarga desde Remote Settings (colección `translations-models-v2`), sin modificaciones.

La relevancia de este repositorio es práctica: ofrece traducción automática local, sin conexión y con requisitos de hardware mínimos, gracias a modelos Marian compactos (arquitecturas tiny, base y base-memory) cuantizados a int8. Cada par de idiomas ocupa entre 13 y 48 MB, lo que permite ejecutar traducción en un navegador o en un portátil modesto sin GPU dedicada. El repositorio completo suma 2,5 GB.

La licencia MPL-2.0 permite uso comercial y modificación, siempre que se respeten las obligaciones de copyleft a nivel de archivo. El repositorio está pensado como infraestructura de distribución para Jerome, no como un modelo entrenado por el autor del espejo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder), variantes tiny, base y base-memory |
| Parametros totales | No disponible (no se publican recuentos por variante) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (intgemm, formato `model.*.intgemm.alphas.bin.zst`) |
| Idiomas soportados | 57 idiomas: af, ar, az, be, bg, bn, bs, ca, cs, da, de, el, en, es, et, eu, fa, fi, fr, gl, gu, he, hi, hr, hu, id, is, it, ja, kn, ko, lt, lv, ml, mr, ms, nb, nl, pl, pt, ro, ru, sk, sl, sq, sr, sv, ta, te, th, tl, tr, ug, uk, ur, vi, zh |
| Licencia | MPL-2.0 |
| Formato de pesos | `.intgemm.alphas.bin.zst` (int8 comprimido con zstd), vocabulario SentencePiece `.spm.zst` y shortlist léxica `.s2t.bin.zst` |

## Arquitectura y entrenamiento

Cada par de idiomas es un modelo Marian independiente, la arquitectura de traducción neuronal de código abierto desarrollada por Microsoft Research y adoptada por Mozilla para Firefox Translations. El repositorio incluye tres tamaños: tiny (aproximadamente 14 MB por par), base (hasta 48 MB, presente en en-ko y en-ru) y base-memory (aproximadamente 24 MB, la mayoría de pares). Los modelos están cuantizados a int8 mediante intgemm, lo que reduce el tamaño y acelera la inferencia en CPU.

Cada carpeta `<source>-<target>/<version>/` contiene tres o cuatro archivos: el modelo int8, el vocabulario SentencePiece (dos vocabularios en los pares con chino y japonés) y la shortlist léxica que restringe el espacio de búsqueda del decodificador. Los pares sin inglés se traducen pivotando a través del inglés. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del corpus ni si se aplicaron técnicas de RLHF o ajuste fino; esa información corresponde a la documentación de Mozilla, no a este espejo.

## Capacidades

- Traducción automática neuronal entre inglés y 57 idiomas, en ambos sentidos cuando existe el par directo.
- Traducción pivote vía inglés para pares sin modelo directo (por ejemplo, de alemán a francés a través de en-de y en-fr).
- Ejecución completamente offline, sin llamadas a servicios externos.
- Inferencia en CPU con cuantización int8, sin necesidad de GPU.
- Soporte de SentencePiece para tokenización multilingüe, incluidos alfabetos no latinos (árabe, cirílico, devanagari, han, hangul, tailandés).
- Integración con la librería `fxtranslate` (Rust) y con el ecosistema Firefox Translations.
- No soporta tool calling, function calling, agentes, visión, audio ni modos de razonamiento; es exclusivamente un modelo de traducción.

## Casos de uso

- Traducción de documentos offline en la aplicación Jerome: el modelo se descarga una vez y permite traducir textos sin conexión, útil en entornos con requisitos de privacidad o conectividad limitada.
- Traducción integrada en navegador: al ser los mismos pesos que usa Firefox, se pueden reutilizar en extensiones o clientes web que necesiten traducción local sin enviar contenido a servidores.
- Procesamiento por lotes de corpus multilingües: con 57 idiomas y modelos de 14 a 48 MB, se pueden desplegar decenas de pares en un solo servidor CPU para traducir grandes volúmenes de texto a bajo coste.
- Traducción en dispositivos de gama baja: los modelos tiny (unos 14 MB) caben en memoria de móviles y Raspberry Pi, permitiendo traducción en tiempo real en hardware restringido.
- Preprocesamiento para pipelines de NLP: traducir al inglés antes de aplicar modelos de análisis de sentimiento, clasificación o extracción de entidades entrenados solo en inglés.
- Traducción de interfaces y contenido de aplicaciones: integración en herramientas de escritorio que necesiten localizar cadenas de texto sin depender de APIs de pago.
- Traducción pivote para idiomas sin par directo: usar en-de y en-fr para obtener de-fr cuando no exista modelo directo, con la pérdida de calidad que ello implica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas BLEU, COMET ni comparaciones cuantitativas con otros sistemas de traducción.

## Requisitos de hardware

- VRAM: no aplica; los modelos están diseñados para inferencia en CPU con int8.
- RAM estimada: entre 50 y 150 MB por par de idiomas cargado, incluyendo modelo, vocabulario y shortlist; el repositorio completo requiere 2,5 GB en disco.
- GPU: no necesaria. Cualquier CPU x86-64 o ARM moderna puede ejecutar la inferencia; intgemm aprovecha instrucciones AVX2/AVX-512 en x86.
- Cabe en cualquier dispositivo consumer, incluidos móviles y sistemas embebidos.
- Opciones de despliegue: librería `fxtranslate` (Rust), integración en Firefox Translations; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo de lenguaje generativo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Tamano por par | Licencia | Ejecucion |
|---|---|---|---|---|---|
| Freonius/jerome-translation-models | Marian int8 | 57 | 14-48 MB | MPL-2.0 | CPU offline |
| Helsinki-NLP/opus-mt | Marian | Cientos de pares | 70-300 MB | CC-BY-4.0 | CPU/GPU |
| NLLB-200 (Meta) | Transformer denso | 200 | 600 MB-2,5 GB | CC-BY-NC-4.0 | GPU recomendada |
| M2M-100 (Meta) | Transformer denso | 100 | 400 MB-2,3 GB | MIT | GPU recomendada |

Los modelos de Mozilla priorizan tamaño reducido y ejecución en CPU frente a la cobertura y calidad de sistemas más grandes como NLLB-200, que requiere GPU y tiene licencia no comercial. Opus-MT es la alternativa más cercana en filosofía (Marian, licencia permisiva), pero con pesos de mayor tamaño y sin la cuantización int8 específica para navegador.

## Limitaciones y advertencias

- Al ser un espejo, la calidad, los sesgos y las limitaciones son las de los modelos originales de Mozilla; el autor del repositorio no los ha entrenado ni evaluado.
- No se publican métricas de calidad por par de idiomas; el rendimiento varía notablemente entre pares y entre variantes tiny, base y base-memory.
- La traducción pivote a través del inglés acumula errores en pares sin modelo directo.
- Los modelos tiny tienen menor calidad que los base y base-memory; conviene verificar el par concreto antes de usarlo en producción.
- No hay información sobre longitud máxima de secuencia ni sobre el comportamiento con textos muy largos.
- La licencia MPL-2.0 permite uso comercial, pero exige compartir las modificaciones de los archivos cubiertos bajo la misma licencia; conviene revisar las obligaciones antes de redistribuir.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción fuera de la aplicación Jerome.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Freonius/jerome-translation-models
- Proyecto Firefox Translations (Mozilla): https://github.com/mozilla/translations
- Librería fxtranslate (Rust): https://crates.io/crates/fxtranslate
