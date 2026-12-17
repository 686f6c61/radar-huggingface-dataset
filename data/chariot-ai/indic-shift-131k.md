# chariot-ai/indic-shift-131k

## Resumen

Indic Shift 131K es un tokenizador byte-level BPE desarrollado por Chariot AI, diseñado específicamente para las lenguas programadas de la India, el inglés y código. No es un modelo de pesos: el repositorio contiene únicamente la configuración de tokenizador y un cargador que utiliza el paquete `indic-shift` distribuido en PyPI. Su vocabulario tiene 131.072 identificadores y está pensado para modelos pequeños o con restricciones de latencia.

La innovación principal es una transformación reversible de texto que se aplica antes del BPE y se deshace al decodificar: todas las escrituras bráhmícas comparten un mismo conjunto de símbolos de letra y un marcador registra la escritura activa. Así, caracteres como `क`, `ক`, `ਕ`, `ક`, `କ`, `க`, `అ` y `ക` se convierten en el mismo símbolo, y BPE aprende piezas de palabra una sola vez para varias escrituras. Los dígitos decimales de cada escritura comparten diez símbolos de dígito del mismo modo. La decodificación restaura el texto original exacto para cualquier cadena Unicode y no existen tokens desconocidos.

El tokenizador cubre 24 idiomas (inglés, hindi, bengalí, tamil, telugu, maratí, guyaratí, canarés, malabar, urdu, nepalí, oriya, panyabí, asamés, sánscrito, maithili, gondi, sindi, santali, manipurí, bodo, dogri y cachemir) y se publica bajo licencia Apache 2.0. Es relevante porque reduce el coste de vocabulario en modelos multilingües indios sin sacrificar la reversibilidad exacta de la codificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level BPE con transformación reversible de escrituras bráhmícas |
| Parametros totales | No aplica (no es un modelo de pesos) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (depende del modelo que lo use) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | 24: en, hi, bn, ta, te, mr, gu, kn, ml, ur, ne, or, pa, as, sa, mai, gom, sd, sat, mni, brx, doi, ks |
| Licencia | Apache 2.0 (tablas de transformación también bajo Unicode License V3) |
| Formato de pesos | Configuración de tokenizador para `transformers` más cargador que usa el paquete `indic-shift` |
| Tamano de vocabulario | 131.072 ids |
| Tokens especiales | Ninguno por defecto (sin BOS/EOS); los añadidos con `add_special_tokens` reciben ids posteriores al vocabulario |
| Soporte de offsets | No (`return_offsets_mapping` no soportado) |
| Decodificación en streaming | Sí, mediante `StreamDecoder` (`tok.stream_decoder()`) |

## Arquitectura y entrenamiento

El tokenizador aplica una transformación reversible sobre el texto antes de la tokenización BPE y la invierte tras la decodificación. Las escrituras bráhmícas comparten un conjunto común de símbolos de letra y un marcador indica la escritura activa; los dígitos decimales de cada escritura comparten diez símbolos de dígito. Esta transformación permite que BPE aprenda piezas de palabra una sola vez para varias escrituras, reduciendo el vocabulario necesario sin perder información: la decodificación restaura el texto original exacto para cualquier cadena Unicode y no hay tokens desconocidos.

El vocabulario de 131.072 ids es la primera parte del tokenizador `indic-shift-262k`: los 131.072 ids son los mismos tokens en ambos, sus merges son los primeros merges del 262K y ambos usan la misma transformación. Cualquier secuencia de ids del 131K decodifica al mismo texto con cualquiera de los dos tokenizadores. No se dispone de información sobre el corpus de entrenamiento, el número de tokens utilizados ni el proceso de construcción de merges más allá de lo indicado.

## Capacidades

- Tokenización byte-level BPE con vocabulario de 131.072 ids.
- Transformación reversible de escrituras bráhmícas: `क`, `ক`, `ਕ`, `ક`, `କ`, `க`, `అ` y `ക` comparten símbolo, con marcador de escritura activa.
- Compartición de dígitos decimales entre escrituras (diez símbolos de dígito comunes).
- Decodificación exacta y reversible para cualquier cadena Unicode, sin tokens desconocidos.
- Soporte de 24 idiomas, incluidas las lenguas programadas de la India, inglés y código.
- Sin tokens especiales por defecto; los añadidos con `add_special_tokens` se codifican y decodifican por tramos.
- Decodificación con estado mediante `StreamDecoder` para salida token a token.
- Regla de espacio inicial: cada llamada a `encode` es un tramo de texto y el tokenizador añade un espacio delante de un tramo que empieza por espacio o por una letra de una escritura que separa palabras con espacios.
- Carga con `transformers` mediante `AutoTokenizer` con `trust_remote_code=True`, o sin ejecutar código del repositorio usando `indic_shift.hf.IndicShiftTokenizer.from_pretrained`.

## Casos de uso

- Modelos de lenguaje para lenguas indias: el tokenizador permite entrenar modelos pequeños o con restricciones de latencia con un vocabulario de 131.072 ids que cubre 24 idiomas sin duplicar piezas de palabra entre escrituras bráhmícas.
- Sistemas multilingües de atención al cliente: al compartir símbolos entre escrituras, un mismo modelo puede atender consultas en hindi, bengalí, tamil o guyaratí con un vocabulario reducido y sin tokens desconocidos.
- Procesamiento de documentos oficiales indios: la reversibilidad exacta garantiza que la decodificación devuelva el texto original carácter a carácter, requisito habitual en flujos administrativos y legales.
- Generación de código en entornos multilingües: el tokenizador está construido también para código, por lo que puede usarse en asistentes de programación que alternan inglés, código y lenguas indias.
- Servidores de inferencia con detokenización en streaming: `StreamDecoder` permite emitir texto token a token manteniendo el estado de escritura activa y el espacio inicial, necesario en stacks de serving con detokenizador por ventanas.
- Integración en pipelines de `transformers`: la carga con `AutoTokenizer` y `trust_remote_code=True` permite sustituir el tokenizador de un modelo existente por este sin cambiar el resto del pipeline.
- Evaluación comparativa de vocabularios: al ser la primera parte del tokenizador de 262K, sirve para medir el impacto del tamaño de vocabulario en modelos pequeños frente a modelos grandes con el mismo esquema de transformación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- No aplica VRAM para inferencia: el repositorio contiene un tokenizador, no pesos de modelo.
- El coste de memoria es el del vocabulario (131.072 ids) y las tablas de transformación, del orden de unos pocos megabytes.
- No requiere GPU; funciona en CPU.
- Opciones de despliegue: `transformers` con `AutoTokenizer` y `trust_remote_code=True`, o el paquete `indic-shift` directamente (`indic_shift.load("131k")`).
- Latencia y throughput: no disponibles.
- En producción se recomienda fijar la revisión con `revision="v1.0.0"` para anclar el código del cargador a esta release.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Idiomas | Transformación de escrituras | Licencia |
|---|---|---|---|---|
| Indic Shift 131K | 131.072 ids | 24 (lenguas programadas de India, inglés, código) | Reversible, comparte símbolos entre escrituras bráhmícas y dígitos | Apache 2.0 |
| Indic Shift 262K | 262.144 ids | 24 (mismos) | La misma; el 131K es su primera parte | Apache 2.0 |
| Tokenizadores BPE multilingües genéricos | Variable | Variable | No disponible | Variable |

No se dispone de datos de benchmarks ni de comparativas publicadas frente a otros tokenizadores en la información proporcionada.

## Limitaciones y advertencias

- Es un tokenizador, no un modelo: no genera texto ni tiene pesos; debe cargarse con `AutoTokenizer` o con el paquete `indic-shift`, no con `AutoModel`.
- `trust_remote_code=True` es obligatorio al cargar con `transformers`; sin él la carga falla en lugar de devolver un tokenizador con ids incorrectos.
- No soporta `return_offsets_mapping`.
- No añade tokens BOS, EOS ni otros tokens especiales por defecto.
- La decodificación es con estado: la escritura activa y el espacio inicial se arrastran desde el inicio del tramo, por lo que slices de ids decodificados por separado no se unen correctamente. Para salida token a token debe usarse `StreamDecoder`.
- La regla de espacio inicial implica que cada llamada a `encode` es un tramo de texto; un documento debe codificarse entero y cada pieza entre tokens de control del modelo debe codificarse por separado.
- Los stacks de serving con detokenizador por ventanas deben implementar la semántica de decodificación en streaming descrita en `SPEC.md`.
- Las tablas de transformación derivan de la Unicode Character Database y están cubiertas también por la Unicode License V3, además de la Apache 2.0.
- No hay información sobre sesgos, tasas de alucinación ni cobertura de idiomas más allá de los 24 listados.

## Enlaces

- Hugging Face: https://huggingface.co/chariot-ai/indic-shift-131k
- Hugging Face (versión 262K): https://huggingface.co/chariot-ai/indic-shift-262k
- Blog: https://chariot.in/news/indic-shift/
- Web: https://chariot.in/
- GitHub: https://github.com/Chariot-AI/indic-shift
- Especificación: https://github.com/Chariot-AI/indic-shift/blob/main/SPEC.md
- PyPI: https://pypi.org/project/indic-shift/
