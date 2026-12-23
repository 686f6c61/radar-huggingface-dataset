# 0yh/unig2p

## Resumen

UniG2P v0.4.0 es un modelo multimodal de conversion grafema-a-fonema (G2P, grapheme-to-phoneme) desarrollado por el usuario 0yh (repositorio GitHub yh2237/unig2p). Su proposito es transformar texto escrito en representaciones foneticas (IPA, kana, pinyin, ARPAbet, hangul) para alimentar sistemas de sintesis de voz (TTS) y reconocimiento de voz, sin depender de diccionarios externos ni de reglas de normalizacion de texto por idioma.

El modelo cubre 16 idiomas (japones, ingles, chino, coreano, espanol, portugues, frances, aleman, neerlandes, vietnamita, fines, rumano, sueco, suajili, cantonés e islandes) y se distribuye como un unico archivo ONNX cuantizado en INT8 de 92,43 MB. Emplea una arquitectura de transformer encoder-only de 8 capas con 128 expertos MoE dispersos (88,9M de parametros), CTC auto-condicionado en dos etapas y un refinador convolucional/FFN de 3 capas.

Su relevancia actual reside en que elimina la necesidad de diccionarios de pronunciacion y reglas de normalizacion especificas por idioma, lo que simplifica el despliegue de pipelines TTS multilingues en produccion con latencias muy bajas en CPU (11,18 ms p50 para 20 caracteres con un solo hilo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only de 8 capas + MoE disperso top-1 a nivel de token (128 expertos) + CTC auto-condicionado en 2 etapas (capas 4 y 6) + CTC con sobremuestreo 6x + refinador Conv/FFN de 3 capas |
| Parametros totales | 88,9M |
| Parametros activos | no disponible (MoE top-1 a nivel de token; no se detalla el numero exacto de parametros activos por token) |
| Longitud de contexto | 192 caracteres (troceado automatico para textos mas largos) |
| Tipos de cuantizacion | INT8 (archivo ONNX cuantizado de 92,43 MB) |
| Idiomas soportados | 16: ja, en, zh, ko, es, pt, fr, de, nl, vi, fi, ro, sv, sw, yue, is |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (INT8), un unico archivo `unig2p.int8.onnx` |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-only de 8 capas con un bloque MoE disperso top-1 a nivel de token que contiene 128 expertos, sumando 88,9M de parametros. Sobre esa columna vertebral se aplica CTC auto-condicionado en dos etapas (en las capas 4 y 6), seguido de un CTC con sobremuestreo 6x y un refinador final de 3 capas convolucionales/FFN. El modelo no tiene nodos de bucle ni tensores externos, lo que permite empaquetarlo en un unico grafo ONNX.

El entrenamiento se realizo desde cero ("scratch-built") con datos 100% Apache-2.0, MIT o de dominio publico, sin tokenizer y sin diccionario. No se especifica en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO (no aplicables a un modelo G2P). Entre las innovaciones destacables figuran: CTC auto-condicionado en dos etapas, CTC con sobremuestreo 6x, MoE disperso top-1 a nivel de token, chunking automatico para textos de mas de 192 caracteres, saneado de saltos de linea y emojis, diccionarios de sobrescritura del usuario (`--dict` / `load_overrides`), streaming por frases (`predict_stream`) y soporte de acento tonal japones (`kana_accent`).

## Capacidades

- Conversion grafema-a-fonema multilingue en 16 idiomas con un unico modelo.
- Formatos de salida: `kana_pron`, `kana`, `kana_accent`, `ipa`, `arpabet`, `pinyin`, `pinyin_pron` y `hangul_pron` (experimental).
- Acento tonal japones (`kana_accent`) con F1 de frase del 92,82% y nucleo de mora del 91,69%.
- Code-switching entre idiomas (cambio de idioma dentro de una misma frase).
- Troceado automatico de textos largos (mas de 192 caracteres) y streaming por frases.
- Diccionarios de sobrescritura deterministas para heteronimos raros y nombres propios de dominio.
- Saneado de saltos de linea y emojis seguro por linea.
- Ejecucion en CPU con un solo hilo y baja latencia.
- No dispone de tool calling, function calling ni capacidades de agente, al no ser un modelo generativo de texto.
- No dispone de vision, audio ni modo de razonamiento (thinking).

## Casos de uso

- Sintesis de voz (TTS) multilingue en produccion: el modelo convierte texto a IPA o kana en 11-19 ms en CPU, lo que permite alimentar motores TTS neuronales o basados en concatenacion sin diccionarios externos ni reglas de normalizacion por idioma.
- Aplicaciones de lectura en voz alta en dispositivos de borde (edge): al ejecutarse en ONNX INT8 con un solo hilo de CPU y 92,43 MB, cabe en moviles, Raspberry Pi o navegadores via onnxruntime-web, habilitando lectores de pantalla y asistentes offline.
- Sistemas de pronunciacion asistida para aprendizaje de idiomas: el modelo genera transcripciones IPA o ARPAbet para mostrar al usuario como se pronuncia una palabra o frase en cualquiera de los 16 idiomas soportados.
- Normalizacion fonetica para reconocimiento de voz (ASR): convierte transcripciones ortograficas a representaciones foneticas consistentes para alinear y entrenar modelos acusticos, especialmente en idiomas con ortografia no transparente (ingles, frances, cantonés).
- Doblaje y localizacion automatica: el soporte de code-switching y de 16 idiomas permite procesar guiones con mezcla de idiomas y generar transcripciones foneticas para cada segmento en un unico pipeline.
- Acento tonal japones para TTS expresivo: la salida `kana_accent` (F1 de frase 92,82%) permite generar sintesis japonesa con patrones de acento correctos, algo critico para la naturalidad en japones.
- Post-procesado de subtitulos y audiolibros: el troceado automatico de textos largos y el streaming por frases permiten procesar capitulos completos de forma incremental sin agotar memoria.

## Benchmarks y rendimiento

Resultados publicados en la model card para la version v0.4.0 (y comparativa con v0.3.0):

| Suite | Metrica | v0.3.0 | v0.4.0 |
|---|---|---|---|
| `es_ipa_dict` (1.000) | 1 - PER | 100,00% | 100,00% |
| `sw_ipa_dict` (1.000) | 1 - PER | 100,00% | 100,00% |
| `vi_ipa_dict` (1.000) | 1 - PER | 99,92% | 99,87% |
| `ro_ipa_dict` (1.000) | 1 - PER | 99,67% | 99,68% |
| `fi_ipa_dict` (1.000) | 1 - PER | 99,58% | 99,59% |
| `pt_ipa_dict` (1.000) | 1 - PER | 99,50% | 99,47% |
| `fr_ipa_dict` (1.000) | 1 - PER | 99,38% | 99,40% |
| `ja_ita` (420) | 1 - kana CER | 98,76% | 98,71% |
| `ko_ipa_dict` (1.000) | 1 - PER | 98,68% | 98,65% |
| `ja_jsut` (2.831) | 1 - kana CER | 98,18% | 98,21% |
| `ja_rohan` (4.146) | 1 - kana CER | 97,92% | 97,61% |
| `is_ipa_dict` (1.000) | 1 - PER | 97,54% | 97,42% |
| `nl_ipa_dict` (1.000) | 1 - PER | 97,03% | 96,93% |
| `de_ipa_dict` (1.000) | 1 - PER | 96,77% | 96,67% |
| `zh_cpp_polyphone` (1.000) | Target acc | 95,50% | 95,40% |
| `ja_jvs_nonpara` (1.000) | 1 - CER | 95,35% | 95,29% |
| `zh_aishell3` (23.941) | 1 - toned syllable ER | 94,79% | 94,73% |
| `sv_ipa_dict` (1.000) | 1 - PER | 94,14% | 94,15% |
| `ja_jkyb_parakeet` (2.000) | Hit acc | 94,25% | 94,00% |
| `ko_ugtphon` (272) | 1 - IPA CER | 93,31% | 93,27% |
| `en_ipa_dict` (1.000) | 1 - PER | 92,41% | 92,51% |
| `ja_ipa_dict` (1.000) | 1 - PER | 92,44% | 92,41% |
| `en_cmudict_oov` (2.000) | 1 - PER | 90,36% | 90,87% |
| `yue_ipa_dict` (1.000) | 1 - PER | 82,53% | 87,45% |
| `en_wiki_homograph` (500) | 2-choice acc | 85,40% | 86,40% |
| `en_sig21` (1.806) | 1 - PER | 84,94% | 85,31% |
| `ja_tts_g2p_bench` (160) | 2-choice acc | 64,38% | 81,88% |
| `zh_ipa_dict` (1.000) | 1 - PER | 71,14% | 70,53% |
| `ja_accent` (JSUT 200) | Phrase F1 / Mora nucleus | 92,60% / 91,22% | 92,82% / 91,69% |
| Override check (1.189 spans) | Span exact | 99,58% | 99,58% |

Latencia publicada en CPU con 1 hilo (p50): 11,18 ms (20 caracteres fijos), 11,70 ms (20 caracteres naturales) y 19,15 ms (50 caracteres naturales).

## Requisitos de hardware

- Inferencia en CPU: el modelo esta disenado para ejecutarse en CPU con 1 hilo (p50 de 11-19 ms segun longitud), por lo que no requiere GPU.
- VRAM estimada: no aplica en el caso de ejecucion en CPU; el archivo ONNX ocupa 92,43 MB en disco y en memoria.
- GPU recomendadas: no disponibles en la informacion proporcionada; el modelo se distribuye como ONNX para onnxruntime, por lo que puede acelerarse con proveedores CUDA o TensorRT si el runtime lo permite, aunque no se documentan cifras.
- GPU de consumo: no aplica, ya que el despliegue objetivo es CPU.
- Opciones de despliegue: onnxruntime (libreria `unig2p_ort`), con `UniG2POnnx.from_pretrained("0yh/unig2p")`, `predict`, `predict_batch` (con `exact=True` por defecto) y `predict_stream`.
- Latencia y throughput: 11,18 ms / 11,70 ms / 19,15 ms p50 para 20 y 50 caracteres en CPU de 1 hilo; no se publica throughput en lote.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos G2P (como eSpeak NG, Phonemizer, Gruut o modelos G2P neuronales) en la informacion disponible. Los datos disponibles permiten comparar unicamente la version v0.3.0 frente a v0.4.0 del propio modelo (ver tabla de benchmarks).

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| UniG2P v0.4.0 | 88,9M | 192 caracteres | Apache-2.0 | ONNX en Hugging Face |
| Alternativas G2P | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- `ko/hangul_pron` es experimental; para coreano en produccion se recomienda `ko/ipa` (98,65%).
- `yue/ipa` funciona bien en palabras de diccionario (87,45%), pero las frases largas de cantonés libre siguen siendo experimentales por las restricciones del presupuesto UTF-8 de las barras tonales en el CTC 6x; se planea ampliar el vocabulario en v0.5.0.
- `predict_batch` usa `exact=True` por defecto (ejecucion secuencial por elemento, identica a `predict`); con `exact=False` se activa la ejecucion ONNX en lote, que puede presentar pequenas derivas de escala por lote en INT8 `DynamicQuantizeLinear`.
- El runtime es estrictamente 0-dict / 0-TN (sin reglas de normalizacion de texto por idioma); aunque los numeros, unidades y horas comunes estan destilados en los pesos, se recomienda un front-end externo de normalizacion de texto para monedas, simbolos (`℃`, `〒`), numeros y titulos en ARPAbet ingles y expresiones europeas de moneda y hora.
- Los heteronimos raros y nombres propios de dominio pueden sobrescribirse de forma determinista con `--dict`, `load_overrides` o `OverrideRule`.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de pronunciacion incorrecta en palabras fuera de dominio, siglas, extranjerismos o idiomas con baja cobertura (cantonés, chino en `zh_ipa_dict` con 70,53%).
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Restricciones de licencia: Apache-2.0, permite uso comercial; los datos de entrenamiento son 100% Apache-2.0, MIT o de dominio publico.
- Caveat de produccion: el modelo no incluye normalizacion de texto, por lo que en pipelines reales de TTS conviene anteponer un modulo TN y un diccionario de sobrescritura para dominios especificos.

## Enlaces

- Hugging Face: https://huggingface.co/0yh/unig2p
- GitHub: https://github.com/yh2237/unig2p
