# beshkenadze/murmur-translation-ct2

## Resumen

`beshkenadze/murmur-translation-ct2` es un repositorio de modelos de traducción automática neuronal derivados de la familia OPUS-MT (`tc-big`) de Helsinki-NLP, convertidos a CTranslate2 y cuantizados a int8 para su uso en el dispositivo dentro de la aplicación Murmur. El autor, beshkenadze, publica estos checkpoints con el objetivo de que la traducción se ejecute en CPU mientras la GPU queda reservada para el reconocimiento de voz.

El repositorio incluye rutas de traducción centradas en inglés para 24 lenguas oficiales de la UE más ruso y ucraniano, con direcciones `ru-en` y `en-ru` como casos destacados. La conversión a int8 reduce el tamaño aproximadamente 3,9 veces respecto a float32 con una pérdida de calidad mínima (-0,06 chrF++ en FLORES+ devtest ru→en, dentro del ruido de medida).

Es relevante porque demuestra un flujo de despliegue práctico para traducción neuronal en local: checkpoints Marian/OPUS-MT convertidos con `ct2-opus-mt-converter`, con metadatos de procedencia y etiquetas de idioma destino para desambiguar rutas multilingües como `en-ru`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian / OPUS-MT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (CTranslate2) |
| Idiomas soportados | ru, en (repositorio con catalogo de 24 lenguas UE + ru, uk) |
| Licencia | CC BY 4.0 |
| Formato de pesos | CTranslate2 (modelo convertido); repositorio de 11,3 GB |

## Arquitectura y entrenamiento

Los modelos subyacentes son checkpoints OPUS-MT `tc-big` de Helsinki-NLP / Tatoeba-MT, es decir, arquitectura Marian transformer encoder-decoder entrenada por el proyecto Tatoeba-Challenge. La única modificación aplicada es la conversión a CTranslate2 4.8.2 con `ct2-opus-mt-converter --quantization int8`; los pesos no se alteran más allá de la cuantización.

El repositorio no documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo ajuste con RLHF o DPO. Sí se indica que `en-ru` es un checkpoint de grupo (`eng->zle`) con un archivo `target_tag.txt`: la etiqueta de idioma destino debe anteponerse al texto fuente para seleccionar entre ruso, ucraniano y bielorruso. Para llamadores nativos que proporcionan piezas SentencePiece sin procesar, los modelos convertidos de Transformers añaden explícitamente el EOS fuente mediante `config.json`, replicando el preprocesado de `MarianTokenizer`.

## Capacidades

- Traducción automática neuronal bidireccional entre ruso e inglés (`ru-en`, `en-ru`).
- Catálogo de rutas centradas en inglés para las 24 lenguas oficiales de la UE más ruso y ucraniano.
- Rutas directas adicionales como ruso-finés; otras combinaciones usan dos pasadas OPUS a través del inglés.
- Selección de variante lingüística mediante etiquetas de destino (`>>por<<` para portugués europeo; `target_tag.txt` para `en-ru`).
- Ejecución en CPU con CTranslate2 int8, pensada para aplicaciones de escritorio con GPU ocupada por otro componente (reconocimiento de voz).
- Metadatos de procedencia por carpeta (`provenance.json`) con modelo upstream, hash/revisión, licencia original, versión del conversor, tokenizadores, etiqueta de idioma destino y una traducción de prueba.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Traducción local en aplicaciones de escritorio: el modelo se ejecuta en CPU con CTranslate2 int8 mientras la GPU atiende el reconocimiento de voz, evitando contención de recursos en portátiles.
- Subtitulado y transcripción multilingüe: tras un sistema ASR, la ruta `ru-en` o `en-ru` traduce segmentos cortos con latencia de cientos de milisegundos por frase.
- Traducción sin conexión en dispositivos con recursos limitados: el checkpoint `ru-en` ocupa 253 MB en disco, viable en equipos sin GPU dedicada.
- Procesamiento por lotes en servidores sin GPU: CTranslate2 permite inferencia CPU eficiente para volúmenes moderados de documentos.
- Aplicaciones de privacidad estricta: al no requerir servicios en la nube, los textos no salen del dispositivo.
- Integración en pipelines de localización: el catálogo de 24 lenguas UE facilita traducciones automáticas de borradores antes de revisión humana.
- Traducción de contenido multilingüe con desambiguación: usar `target_tag.txt` en `en-ru` para dirigir la salida a ruso, ucraniano o bielorruso según el público.

## Benchmarks y rendimiento

Medido por el autor en FLORES+ devtest ru→en, 1012 filas, beam 1, un hilo, Apple M1 Max:

| Modelo | chrF++ | BLEU | p50 | En disco |
|---|---|---|---|---|
| bergamot student (realtime tier) | 56,79 | 29,55 | 12 ms | 22,5 MB |
| este, `ru-en` (int8) | 60,40 | 35,50 | 378 ms | 253 MB |

La cuantización int8 supone -0,06 chrF++ frente a float32, considerado dentro del ruido, con una reducción de tamaño de 3,9x.

## Requisitos de hardware

- VRAM estimada: no aplica en el caso de uso previsto (inferencia en CPU); no se proporcionan cifras de VRAM para GPU.
- GPU recomendadas: no disponible; el diseño está orientado a CPU.
- Cabe en consumer GPU: no disponible; sí cabe en CPU de consumo (checkpoint `ru-en` de 253 MB en disco).
- Opciones de despliegue: CTranslate2 (runtime nativo), con conversión desde OPUS-MT mediante `ct2-opus-mt-converter`; también se mencionan modelos convertidos de Transformers con `config.json` para llamadores nativos.
- Latencia y throughput: p50 de 378 ms por frase en ru→en con beam 1, un hilo, Apple M1 Max (1012 filas FLORES+ devtest).

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Calidad ru→en (chrF++ / BLEU) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| este (`ru-en`, int8) | OPUS-MT tc-big convertido a CTranslate2 | no disponible | 60,40 / 35,50 | CC BY 4.0 | Hugging Face |
| bergamot student (realtime tier) | estudiante destilado | no disponible | 56,79 / 29,55 | no disponible | incluido en la app Murmur |
| OPUS-MT tc-big original (float32) | Marian transformer | no disponible | ligeramente superior (-0,06 chrF++ respecto a int8) | CC BY 4.0 | Helsinki-NLP / Tatoeba-Challenge |

## Limitaciones y advertencias

- El repositorio mezcla checkpoints OPUS-MT `tc-big` y OPUS-MT estándar; no todas las direcciones tienen la misma precisión.
- `en-ru` es un checkpoint de grupo (`eng->zle`): sin la etiqueta de destino antepuesta, el modelo adivina el idioma, lo que acierta en ruso pero falla en ucraniano y bielorruso.
- Debe preservarse `target_tag.txt` cuando esté presente; su omisión degrada la selección de idioma.
- La cuantización int8 introduce una pérdida pequeña de calidad (-0,06 chrF++ en la medición disponible).
- No se documentan sesgos, tasas de alucinación ni límites de longitud de contexto.
- La licencia CC BY 4.0 permite uso comercial con atribución a Helsinki-NLP / OPUS-MT y al autor de la conversión.
- El soporte de traducción es independiente del soporte de reconocimiento de voz; este repositorio solo contiene modelos de traducción.
- El tamaño del repositorio (11,3 GB) refleja el catálogo completo; las descargas son bajo demanda por modelo.

## Enlaces

- Hugging Face: https://huggingface.co/beshkenadze/murmur-translation-ct2
- Aplicación Murmur: https://github.com/beshkenadze/murmur
- Proyecto Tatoeba-Challenge (Helsinki-NLP): https://github.com/Helsinki-NLP/Tatoeba-Challenge
