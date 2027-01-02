# FFD89/kokoro-82m-1.1-zh-q8-fixed-g2p

## Resumen

Kokoro-82M 1.1-zh Q8 (fixed g2p) es una conversión a GGUF del modelo de síntesis de voz texto-a-audio Kokoro-82M v1.1-zh, en su variante china, publicada por el usuario FFD89 en Hugging Face. No es un modelo entrenado desde cero: es una copia derivada del GGUF `kokoro-82m-1.1-zh-multilingual-q8_0.gguf` de leemysw/yovoice-model (a su vez basado en hexgrad/Kokoro-82M-v1.1-zh), en la que únicamente se ha reescrito el diccionario interno de grafema-a-fonema (G2P) chino para adaptarlo al motor audio.cpp.

La modificación responde a un problema concreto de compatibilidad: desde el 24 de diciembre de 2026, el `MandarinPinyinReader` de audio.cpp interpreta los valores de `chars`/`phrases` del fichero embebido `g2p/zh.json` como lecturas TONE3 y exige cadenas no vacías terminadas en dígito de tono 1-5; los pesos originales usaban el formato antiguo basado en índices IPA (`chars["你"]="@你"`), lo que provocaba errores de carga del tipo `Mandarin pinyin: empty syllable for 龟龙麟凤` y fallos en toda síntesis china. Este repositorio ofrece una versión desbloqueada para engines actualizados.

El interés práctico es acotado pero real: mantiene intactos los tensores y las 103 voces chinas integradas (incluidas `zf_001`, etc.) y la desambiguación de lecturas por palabra del 1.1-zh, con un tamaño de repositorio de 0,2 GB y licencia Apache-2.0, lo que permite integrar TTS en chino en entornos basados en audio.cpp sin esperar a un GGUF oficial compatible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de sintesis de voz de codigo abierto Kokoro (TTS), convertido a GGUF; arquitectura interna exacta de redes no disponible en la informacion proporcionada |
| Parametros totales | 82 millones (derivado de Kokoro-82M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (TTS); no disponible |
| Tipos de cuantizacion | Q8 (q8_0); el fichero publicado es `kokoro-82m-1.1-zh-multilingual-q8_0.fixed-g2p.gguf` |
| Idiomas soportados | Chino mandarin (variante china 1.1-zh); idiomas adicionales no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (246.219.360 bytes; tensores 150.910.944 bytes) |

## Arquitectura y entrenamiento

El modelo es un TTS de 82 millones de parametros basado en Kokoro, con la variante china 1.1-zh de hexgrad, que incorpora 103 voces chinas integradas y desambiguacion de lecturas a nivel de palabra. Esta copia no modifica el entrenamiento ni los pesos: los tensores son byte a byte identicos al original de leemysw/yovoice-model (SHA256 `50e7f39753bdbe77…`, tamaño 150.910.944 bytes), tal como especifica el autor. No hay informacion sobre datos de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

La unica modificacion afecta al fichero embebido `g2p/zh.json`, en concreto a los campos `chars`, `phrases` e `ipa`, dejando la tabla de jieba intacta. `chars` pasa del formato antiguo (`@字`) a cadenas de notacion fonetica nativa (por ejemplo `ㄋㄧ3`), `phrases` se reconstruye en arrays de cadenas fonicas de igual longitud mediante coincidencia mas larga sobre `ipa`, y `ipa` se convierte en un diccionario de consulta directa para la funcion `chinese_ipa`. Se conservan 319.183 de las 340.960 entradas de desambiguacion de polifonos; el resto recurre a la lectura por caracter individual. La reconstruccion es reproducible mediante el script `tools/fix_kokoro_zh_g2p.py`.

## Capacidades

- Sintesis de voz texto-a-audio en chino mandarin a 24 kHz (los WAV de ejemplo se generan a esa frecuencia, con duraciones entre 1,85 s y 5,33 s).
- Voces integradas: 103 voces chinas, entre ellas `zf_001`.
- Desambiguacion de lecturas por palabra (polifonos): 319.183 entradas conservadas de 340.960.
- Salida de audio en WAV y uso detrás de una API HTTP (`/api/voice/say` devuelve `ok:true` en chino).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio de entrada ni razonamiento multi-paso: es un TTS puro.
- Soporte multilingue: este repositorio corresponde a la variante china; no se detalla en la informacion disponible si el fichero GGUF incluye otros idiomas.
- Integracion con el motor audio.cpp a partir del commit `f25a3a3` (2026-12-26).

## Casos de uso

- Despliegue en produccion con audio.cpp: el fichero funciona directamente con el `MandarinPinyinReader` actual sin transpilacion ni parches de codigo, lo que permite sustituir el GGUF original en aplicaciones que ya usan audio.cpp y evitan el error de carga `Mandarin pinyin: empty syllable`.
- Sistemas de megafonia y avisos industriales: el autor valida frases como "张工，你好，有什么要办的" y "今天下午三点开安全交底会，请各班组长到场。", adecuadas para anuncios programados en plantas o entornos de seguridad.
- Asistentes por voz en movil o web chinos: la API HTTP (`/api/voice/say`) responde `ok:true` con frases y devuelve WAV, lo que simplifica el despliegue en un servicio TTS REST con latencia de generacion baja para un modelo de 82 millones.
- Locucion de contenidos largos: al no depender de un contexto LLM y ser un TTS de 82 M, puede sintetizar frases moderadamente largas en tiempo real en hardware modesto, como muestran los ejemplos de 3,25 s y 5,33 s de audio a 24 kHz.
- Aplicaciones de accesibilidad y lectura de notificaciones: la prononciacion corregida de terminos con polifonos (por ejemplo, palabras cubiertas por las 319.183 entradas de desambiguacion) reduce errores de lectura en notificaciones y mensajes de sistema.
- Integracion en proyectos que necesitan una version parcheada reproducible: el script `tools/fix_kokoro_zh_g2p.py` permite regenerar el GGUF o auditar el cambio en pipelines internos antes de actualizar audio.cpp.
- Evaluacion y benchmarking interno de TTS: para equipos que comparan motores TTS en chino, este fichero sirve como linea base actualizada frente a la version sin parche, siempre que no se modifiquen los tensores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Solo hay validaciones funcionales reportadas por el autor con el commit `f25a3a3` de audio.cpp y la voz `zf_001`: las frases "张工，你好，有什么要办的", "今天下午三点开安全交底会，请各班组长到场。" y "龟龙麟凤" generan WAV a 24 kHz con duraciones de 3,25 s, 5,33 s y 1,85 s respectivamente, y la llamada a `/api/voice/say` en chino devuelve `ok:true`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el fichero GGUF ocupa 246.219.360 bytes (unos 235 MiB) y los tensores 150.910.944 bytes (unos 144 MiB), por lo que el peso en memoria es inferior a 0,3 GB, apto para GPU de gama muy baja y tambien para CPU.
- GPU recomendadas: no especificadas en la informacion disponible; dado el tamano (82 M en Q8), cualquier GPU con al menos 1 GB de memoria es suficiente en la practica, incluida una RTX 4090 o una GTX 1050 de portatil.
- Cabe en consumer GPU: si, y tambien en CPU y en Raspberry Pi-class siempre que el motor audio.cpp soporte el formato.
- Opciones de despliegue: audio.cpp version actual con el `MandarinPinyinReader` (validado con el commit `f25a3a3`); otras alternativas como llama.cpp, Ollama o TGI no estan documentadas para este fichero en la informacion disponible.
- Latencia y throughput estimados: no disponibles. Las duraciones de audio de los ejemplos (1,85 s, 3,25 s, 5,33 s) no se acompanan de tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FFD89/kokoro-82m-1.1-zh-q8-fixed-g2p | 82 M | No aplica | Chino mandarin | Apache-2.0 | Hugging Face (0,2 GB) |
| leemysw/yovoice-model (`kokoro-82m-1.1-zh-multilingual-q8_0.gguf`) | 82 M | No aplica | Variante china/multilingue | Apache-2.0 | Hugging Face |
| hexgrad/Kokoro-82M-v1.1-zh | 82 M | No aplica | Chino mandarin | Apache-2.0 | Hugging Face |

La diferencia clave entre los tres es de compatibilidad de G2P, no de calidad de sintesis: los tensores son identicos y el rendimiento esperado es equivalente, salvo por el fallo de carga del formato antiguo en el `MandarinPinyinReader` actual. No se dispone de comparativa frente a otros modelos TTS (VITS, XTTS, etc.) en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo oficial: es un derivado modificado por FFD89, sin respaldo del autor original; la licencia Apache-2.0 exige conservar los avisos de copyright y licencia.
- La unica diferencia con el original es el fichero `g2p/zh.json`; los tensores no se han reentrenado, por lo que cualquier limitacion del Kokoro-82M 1.1-zh original (calidad tonal, prosodia, voces) se mantiene intacta.
- El 21.217 entradas de polifonos de las 340.960 originales caen al fallback de lectura por caracter individual (aproximadamente el 6,2 %), por lo que palabras ausentes pueden pronunciarse con errores.
- La compatibilidad depende del motor: el autor valida el commit `f25a3a3` de audio.cpp (2026-12-26); cambios posteriores en `MandarinPinyinReader` o en el esquema `g2p/zh.json` pueden romper la carga de nuevo.
- No hay resultados de benchmarks, evaluaciones de calidad subjetiva (MOS) ni latencia publicados en la informacion disponible.
- Riesgo de alucinacion: no aplica como tal, es un TTS; el riesgo equivalente es pronunciar mal terminos no cubiertos por el diccionario o por las 319.183 entradas de desambiguacion.
- No se documenta soporte de otros idiomas aparte del chino en este fichero, ni uso de tool calling, vision o audio de entrada.
- Restricciones de licencia para uso comercial: Apache-2.0 permite uso comercial con las obligaciones habituales de atribucion y redistribucion de la licencia; no se indican restricciones adicionales.
- El repositorio tiene 482 descargas y 0 likes en el momento de la consulta, con creacion el 2026-12-26, lo que implica poca validacion comunitaria hasta la fecha.

## Enlaces

- https://huggingface.co/FFD89/kokoro-82m-1.1-zh-q8-fixed-g2p
- https://huggingface.co/leemysw/yovoice-model
- https://huggingface.co/hexgrad/Kokoro-82M-v1.1-zh
