# Allinsama/handy-computer__whisper-large-v3-gguf

## Resumen

`Allinsama/handy-computer__whisper-large-v3-gguf` es una conversión a GGUF de `openai/whisper-large-v3`, el modelo de reconocimiento automático del habla de OpenAI, preparada para su uso con el runtime [transcribe.cpp](https://github.com/handy-computer/transcribe.cpp). El modelo resuelve transcripción multilingüe de audio, detección automática del idioma y traducción de voz a inglés, con soporte para 99 idiomas. La conversión está portada desde el commit upstream `06f233f` de `openai/whisper-large-v3`, fijado el 25 de abril de 2026, y validada frente a la referencia de transformers en el commit `0a26478` de transcribe.cpp el 13 de septiembre de 2026.

La arquitectura es un transformer encoder-decoder con 1.543.516.688 parámetros de pesos completos, ventanas de audio de 30 segundos y decodificación por fragmentos para audio de larga duración. La familia v3 añade cantonés (`yue`) y emplea una entrada mel de 128 bins. El repositorio ocupa 8,2 GB e incluye cinco cuantizaciones GGUF (F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M), que van desde 3,11 GB hasta 997 MB y mantienen un WER en LibriSpeech test-clean entre el 1,81 % y el 1,86 %, cifra inferior al 2,01 % que OpenAI reporta para el modelo original en esa misma partición.

Es relevante ahora porque permite ejecutar un modelo ASR de referencia completamente en local, con licencia Apache 2.0, en hardware de consumo y con pérdidas mínimas por cuantización (1,81 % en F16 frente a 1,86 % en Q4_K_M). La model card del autor declara 0 descargas y 0 likes en el momento de la consulta, así que la procedencia del repositorio es reciente y poco auditable fuera de los datos de la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3), entrada mel de 128 bins, ventanas de 30 s |
| Parametros totales | 1.543.516.688 (metadatos del Hub) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible como contexto textual; ventana de audio de 30 s con decodificacion por fragmentos para audio largo |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M (GGUF) |
| Idiomas soportados | 99: af, am, ar, as, az, ba, be, bg, bn, bo, br, bs, ca, cs, cy, da, de, el, en, es, et, eu, fa, fi, fo, fr, gl, gu, haw, ha, he, hi, hr, ht, hu, hy, id, is, it, ja, jw, ka, kk, km, kn, ko, la, lb, ln, lo, lt, lv, mg, mi, mk, ml, mn, mr, ms, mt, my, ne, nl, nn, no, oc, pa, pl, ps, pt, ro, ru, sa, sd, si, sk, sl, sn, so, sq, sr, su, sv, sw, ta, te, tg, th, tk, tl, tr, tt, uk, ur, uz, vi, yi, yo, yue, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base `openai/whisper-large-v3`) |
| Libreria / runtime | transcribe.cpp |
| Tamano del repo | 8,2 GB |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo usa la arquitectura Whisper de OpenAI: un transformer encoder-decoder. El encoder procesa espectrogramas mel de 128 bins extraídos de ventanas de audio de 30 segundos; el decoder genera tokens de texto autoregresivamente, condicionado por tokens especiales de idioma, tarea (transcripción o traducción) y marcas temporales. Para audio de más de 30 segundos se aplica decodificación por fragmentos. La variante v3, respecto a v2, incorpora el cantonés (`yue`) y aumenta la resolución de entrada mel de 80 a 128 bins.

Esta ficha describe una conversión de pesos, no un entrenamiento nuevo: los pesos proceden de `openai/whisper-large-v3` en el commit `06f233f` y han sido convertidos y cuantizados a GGUF para transcribe.cpp. Los detalles de composición del dataset de entrenamiento original, número de tokens, uso de RLHF/DPO o datos de audio no están disponibles en la información proporcionada.

Innovaciones operativas declaradas en la model card de la conversión: soporte de decodificación por fragmentos (`streaming: false`), detección de idioma (`lang_detect: true`), traducción de voz a inglés (`translate: true`) y marcas temporales a nivel de segmento (`timestamps: segment`).

## Capacidades

- Transcripción automática de voz multilingüe en 99 idiomas, con el español entre ellos.
- Detección automática del idioma del audio (`lang_detect: true`).
- Traducción de voz a texto en inglés desde cualquiera de los idiomas soportados (`translate: true`).
- Marcas temporales a nivel de segmento (`timestamps: segment`).
- Decodificación de audio de larga duración mediante fragmentos de 30 segundos.
- Ejecución en CPU y GPU con backend transcribe.cpp; la model card reporta tiempos reales en CPU, Vulkan y Metal.
- No soporta streaming incremental (`streaming: false`).
- No incluye generación de texto, razonamiento, visión, tool calling ni capacidades de agente: es exclusivamente un modelo ASR.

## Casos de uso

- Subtitulado automático de vídeo y audio: transcribir contenido en 99 idiomas con marcas temporales a nivel de segmento para generar subtítulos SRT/VTT, usando el fragmentado de 30 segundos para largometrajes y pódcast.
- Traducción de audio a inglés: convertir entrevistas, ruedas de prensa o clases grabadas en cualquier idioma soportado a texto en inglés con la tarea `translate`, sin pasar por un sistema de traducción textual intermedio.
- Actas y transcripción de reuniones: procesar grabaciones de reuniones en local con Q4_K_M (997 MB) en un portátil con CPU, evitando enviar audio sensible a servicios en la nube.
- Atención al cliente y call centers: transcribir llamadas grabadas para posterior búsqueda, análisis de sentimiento o generación de resúmenes, con la detección de idioma integrada para audios con idioma desconocido.
- Investigación en lingüística de campo: transcribir grabaciones de idiomas con pocos recursos (sw, ha, yo, mi, etc.); la model card aporta cifras de WER de referencia por idioma en Fleurs con Q8_0 para calibrar la utilidad esperada.
- Archivado y accesibilidad de bibliotecas audiovisuales: indexar catálogos de audio y vídeo mediante transcripción con `timestamps: segment` y búsqueda textual posterior sobre la transcripción.
- Pipelines offline embebidos: ejecutar el modelo en dispositivos sin GPU mediante transcribe.cpp y el peso cuantizado Q4_K_M (997 MB), con un factor de tiempo real de 0,97 en Ryzen 4750U en CPU.

## Benchmarks y rendimiento

WER en LibriSpeech test-clean (2.620 enunciados, batch size 1, sin marcas temporales) por cuantización:

| Cuantizacion | Tamano | WER LibriSpeech test-clean |
|---|---|---|
| F16 | 3,11 GB | 1,81 % |
| Q8_0 | 1,67 GB | 1,82 % |
| Q6_K | 1,30 GB | 1,83 % |
| Q5_K_M | 1,16 GB | 1,84 % |
| Q4_K_M | 997 MB | 1,86 % |
| Referencia OpenAI (base, sin cuantizar) | — | 2,01 % |

WER en Fleurs (Q8_0, excepto donde se indica CER) para los idiomas con mejores resultados: es 2,70; it 2,54; pt 3,88; en 4,03; de 4,13; pl 4,69; ru 4,96; ca 4,97; fr 5,39; nl 5,42; id 6,08; uk 6,28; tr 6,51; fi 7,73; sv 7,80; nb 8,19; vi 8,74; ro 9,20; sk 9,25. En caracteres: ja 4,81; ko 4,89; zh 7,98; th 8,78; yue 22,06.

Peor rendimiento en Fleurs (Q8_0): sd 184,2; my 143,39 (CER); am 132,7; sn 115,38; as 104,77; km 101,09 (CER); lo 100,28 (CER); ml 100,17; yo 97,26; ka 93,97; so 91,10; ps 89,14; uz 86,28; lb 85,67; ha 85,65; mn 85,60; ca 4,97 y oc 69,15; mt 68,79; gu 66,38; te 65,84; jv 64,72; pa 57,39; bn 55,03.

Rendimiento en tiempo real (RTF, Q8_0):

| Hardware | Backend | RTF |
|---|---|---|
| Apple M4 Max | CPU | 3,67 |
| Apple M4 Max | Metal | 17,25 |
| AMD Ryzen 4750U | CPU | 0,97 |
| AMD Ryzen 4750U | Vulkan | 1,99 |

Un RTF superior a 1 indica procesamiento más rápido que el tiempo real; los valores anteriores implican que el modelo es varias veces más rápido que el audio en hardware de consumo.

## Requisitos de hardware

- VRAM/RAM estimada según cuantización: 997 MB para Q4_K_M, 1,16 GB para Q5_K_M, 1,30 GB para Q6_K, 1,67 GB para Q8_0 y 3,11 GB para F16, más el espacio intermedio del espectrograma mel y de las activaciones (no cuantificado en la documentación disponible).
- Cabe en tarjetas gráficas de consumo: cualquier GPU con 4 GB o más de VRAM puede cargar F16; con Q4_K_M basta con 1 GB adicional para el modelo y margen para activaciones.
- GPUs recomendadas: no se especifican modelos concretos en la documentación. Los únicos datos de rendimiento publicados son CPU y GPU integradas en Apple M4 Max (Metal, RTF 17,25) y AMD Ryzen 4750U (Vulkan, RTF 1,99), además de CPU pura (RTF 3,67 en M4 Max y 0,97 en Ryzen 4750U).
- Despliegue: transcribe.cpp, librería para la que se generan los GGUF. No se declara compatibilidad oficial con llama.cpp, Ollama, vLLM ni TGI en la información disponible.
- Latencia y throughput: no publicados como valores absolutos; solo los ratio RTF citados anteriormente. Con RTF 17,25 en Metal sobre M4 Max, el procesamiento de una hora de audio se completaría en aproximadamente 3,5 minutos (cálculo derivado del RTF).
- CPU: en Ryzen 4750U la transcripción es en tiempo real (RTF 0,97), lo que la hace apta para uso interactivo en portátiles con CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/ventana | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Allinsama/handy-computer__whisper-large-v3-gguf (Q4_K_M–F16) | 1.543.516.688 | 30 s por ventana, decodificacion por fragmentos | LibriSpeech test-clean: 1,81–1,86 % WER | Apache 2.0 | GGUF en HF (repo con 0 descargas) |
| openai/whisper-large-v3 (base) | 1.543.516.688 | 30 s por ventana | LibriSpeech test-clean: 2,01 % WER autorreportado | Apache 2.0 | safetensors en HF |
| whisper-large-v3-turbo | No disponible en la informacion proporcionada | No disponible | No disponible | Apache 2.0 (modelo base de OpenAI) | No disponible en la informacion |
| Modelos ASR locales alternativos (p. ej. Whisper en llama.cpp) | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación con datos verificables es con el modelo base `openai/whisper-large-v3`, que reporta un WER de 2,01 % frente al 1,81–1,86 % obtenido por las cuantizaciones de esta conversión; la diferencia puede deberse a metodología de decodificación, y la model card la atribuye a que ambas cifras son WER de audio corto decodificado sin marcas temporales.

## Limitaciones y advertencias

- Riesgo de alucinación: los sistemas Whisper tienden a generar texto plausible en segmentos de silencio o audio ininteligible; la model card no documenta mecanismos de mitigación específicos.
- Idiomas con rendimiento muy degradado: en Fleurs con Q8_0, idiomas como sd (184,2 % WER), am (132,7 %), sn (115,38 %) o as (104,77 %) quedan muy por encima del 100 %, lo que indica transcripciones inservibles. Los idiomas con escritura no latina como km, lo, my, ja, ko, zh y yue se evalúan con CER y algunos superan el 100 %.
- El mejor rendimiento se concentra en idiomas europeos: es (2,70 %), it (2,54 %), pt (3,88 %), en (4,03 %), de (4,13 %); fuera de ese bloque la calidad es heterogénea.
- No soporta streaming incremental (`streaming: false`), lo que limita su uso en aplicaciones de dictado o subtitulado en vivo sin trocear el audio externamente.
- Requiere transcribe.cpp como runtime: no hay compatibilidad declarada con otros motores, lo que añade dependencia de un proyecto de terceros.
- Licencia Apache 2.0, sin restricciones documentadas para uso comercial, tanto en el modelo base como en la conversión.
- El repositorio de la conversión es de un autor individual (Allinsama), con 0 descargas y 0 likes en el momento de la consulta; conviene validar los pesos frente al modelo base antes de producción.
- Las cifras de WER de LibriSpeech sin commit de procedencia fueron publicadas antes de existir trazabilidad; la model card advierte explícitamente de ello.
- El repositorio ocupa 8,2 GB y contiene las cinco cuantizaciones; para despliegue conviene descargar únicamente el fichero GGUF de la cuantización elegida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Allinsama/handy-computer__whisper-large-v3-gguf
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Commit upstream fijado: https://huggingface.co/openai/whisper-large-v3/commit/06f233f
- Transcribe.cpp (repositorio): https://github.com/handy-computer/transcribe.cpp
- Transcribe.cpp (commit de validación): https://github.com/handy-computer/transcribe.cpp/tree/0a26478
- Paper de referencia (arXiv): https://arxiv.org/abs/2212.04356
- Pesos GGUF referenciados en la model card (repositorio handy-computer): https://huggingface.co/handy-computer/whisper-large-v3-gguf
