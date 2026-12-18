# Glacieerr/silnest-translation-models

## Resumen
`Glacieerr/silnest-translation-models` es un repositorio de copias sin modificar de los modelos de traducción de Firefox Translations (Mozilla), basados en las arquitecturas Bergamot y Marian y cuantizados a int8. El autor (Glacieerr) lo publica para uso en traducción de letras en dispositivo ("on-device lyric translation"), fijando versiones concretas de los modelos originales de Mozilla.

El repositorio contiene 83 ficheros que suman 1110,2 MB, organizados en dos variantes: `android` (los modelos que usa Firefox para Android) y `desktop.*` (modelos de escritorio más grandes para zh-Hans/ja/ko hacia inglés). Cada dirección de traducción incluye un modelo, un fichero léxico y vocabularios SentencePiece. La licencia es MPL-2.0, y los ficheros no se han modificado salvo por un prefijo de dirección añadido al nombre para que todo quepa en una sola carpeta.

Es relevante porque ofrece modelos de traducción neuronal compactos, cuantizados y listos para ejecución local sin GPU, con versiones reproducibles y hashes SHA-256 documentados, lo que facilita integrarlos en aplicaciones que traducen texto en el cliente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bergamot / Marian (transformer seq2seq para traduccion neuronal) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (ficheros `.intgemm.alphas.bin`) |
| Idiomas soportados | Direcciones es-en, fr-en, de-en, pt-en, it-en, ru-en, zh-Hans-en, zh-Hant-en, ja-en, ko-en (y variantes desktop para zh-Hans/ja/ko a en) |
| Licencia | MPL-2.0 |
| Formato de pesos | ficheros binarios intgemm (`.bin`), ficheros lexicos (`.s2t.bin`) y vocabularios SentencePiece (`.spm`); no safetensors ni GGUF |

## Arquitectura y entrenamiento
Los modelos pertenecen a la familia Firefox Translations de Mozilla, construida sobre Bergamot (un motor de traduccion neuronal en el navegador) y Marian (framework de traduccion seq2seq). Son modelos transformer encoder-decoder optimizados para inferencia en CPU mediante cuantizacion int8 con el formato intgemm y coeficientes alfa (`intgemm.alphas`). Cada direccion incluye un fichero de modelo, un fichero lexico (`.lex.50.50.*.s2t.bin`) y vocabularios SentencePiece (`.spm`).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Los ficheros son copias sin modificar de los modelos publicados por Mozilla en Remote Settings y en el repositorio `mozilla/firefox-translations-models`; la unica alteracion es el prefijo de direccion anadido al nombre de fichero.

## Capacidades
- Traduccion automatica neuronal entre las direcciones listadas (es-en, fr-en, de-en, pt-en, it-en, ru-en, zh-Hans-en, zh-Hant-en, ja-en, ko-en y variantes desktop).
- Ejecucion en dispositivo sin GPU gracias a la cuantizacion int8 y al motor intgemm.
- Procesamiento por lotes y en tiempo real en aplicaciones cliente (navegador, escritorio, movil).
- Soporte de ficheros lexicos para mejorar la cobertura terminologica.
- No incluye generacion de texto libre, razonamiento, codigo, vision, tool calling ni modo de pensamiento.

## Casos de uso
- Traduccion de letras de canciones en aplicaciones locales: el modelo traduce lineas de texto en el dispositivo sin enviar datos a servidores, reduciendo latencia y preservando la privacidad.
- Integracion en navegadores o extensiones: los modelos `android` y `desktop` estan pensados para ejecutarse en el cliente, por lo que encajan en funciones de traduccion de paginas o selecciones de texto.
- Traduccion de subtitulos o transcripciones: su tamano compacto (decenas de MB por direccion) permite traducir flujos de texto en tiempo real en equipos sin GPU.
- Aplicaciones de mensajeria o chat con traduccion integrada: la cuantizacion int8 reduce el consumo de memoria y permite ejecutar el modelo en moviles y equipos de escritorio.
- Procesamiento por lotes de documentos cortos en entornos sin conectividad: al no requerir red ni GPU, es adecuado para entornos aislados.
- Traduccion de contenido en servidores de bajos recursos: el modelo se puede servir en CPU con baja huella de memoria, aunque no se dispone de datos de throughput.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; los modelos estan cuantizados a int8 y disenados para ejecucion en CPU, por lo que no requieren VRAM.
- GPU recomendadas: no disponibles; el formato intgemm esta orientado a CPU.
- Cabe en GPU consumer: no aplica para el formato intgemm; el modelo esta pensado para CPU.
- Opciones de despliegue: el repositorio no documenta integracion con vLLM, llama.cpp, Ollama o TGI; los ficheros son binarios intgemm de Bergamot/Marian y estan pensados para el motor de Firefox Translations.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Glacieerr/silnest-translation-models (Bergamot/Marian int8) | no disponible | no disponible | MPL-2.0 | Hugging Face |
| Mozilla Firefox Translations Models (original) | no disponible | no disponible | MPL-2.0 | GitHub / Remote Settings |
| Modelos Marian NMT (Helsinki-NLP) | no disponible | no disponible | variable | Hugging Face |
| NLLB-200 (Meta) | no disponible | no disponible | CC-BY-NC 4.0 | Hugging Face |

La comparativa detallada de rendimiento no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan en la informacion disponible.
- Riesgo de alucinacion: no se documenta; al ser un modelo de traduccion seq2seq, el riesgo se manifiesta como traducciones imprecisas o perdida de matices.
- Limitaciones de contexto o idioma: solo cubre las direcciones listadas; no se documenta la longitud maxima de contexto ni los idiomas adicionales.
- Restricciones de licencia: MPL-2.0 permite uso comercial, pero exige cumplir las obligaciones de la licencia (distribucion del codigo fuente de las modificaciones, avisos de licencia).
- Caveats para produccion: los ficheros son copias sin modificar de Mozilla; el autor no garantiza mantenimiento ni actualizaciones. La integracion requiere el motor Bergamot/Marian y no se documenta compatibilidad con frameworks de inferencia estandar.

## Enlaces
- Hugging Face: https://huggingface.co/Glacieerr/silnest-translation-models
- Repositorio original de Mozilla: https://github.com/mozilla/firefox-translations-models
- Remote Settings de Mozilla: https://firefox.settings.services.mozilla.com/v1/buckets/main/collections/translations-models/records
