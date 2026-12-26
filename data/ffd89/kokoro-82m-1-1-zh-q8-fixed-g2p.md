# FFD89/kokoro-82m-1.1-zh-q8-fixed-g2p

## Resumen

`FFD89/kokoro-82m-1.1-zh-q8-fixed-g2p` es una copia modificada del modelo de síntesis de voz (TTS) Kokoro-82M v1.1-zh, en cuantización Q8_0 y formato GGUF, publicada por el usuario FFD89. Deriva del archivo `kokoro-82m-1.1-zh-multilingual-q8_0.gguf` de `leemysw/yovoice-model`, a su vez basado en `hexgrad/Kokoro-82M-v1.1-zh`. El modelo está orientado a la generación de voz en chino mandarín con 103 voces nativas embebidas y resolución de polifonía a nivel de palabra.

La modificación afecta exclusivamente al diccionario G2P embebido (`g2p/zh.json`), no a los tensores. El motivo es técnico y concreto: a partir del 24 de diciembre de 2026, la versión nueva de audio.cpp (`MandarinPinyinReader`) interpreta los valores de `chars` y `phrases` como lecturas TONE3 y exige cadenas no vacías terminadas en dígito de tono 1–5; el formato antiguo basado en claves de índice IPA (`"@你"`) provocaba el error `Mandarin pinyin: empty syllable for 龟龙麟凤` y fallos 500 en toda la síntesis en chino.

Es relevante porque desbloquea el uso del modelo Kokoro 1.1-zh con versiones recientes de audio.cpp mientras el autor original no publica pesos compatibles, manteniendo idénticos los pesos y las 103 voces chinas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS Kokoro; el autor no detalla la arquitectura interna en la información disponible) |
| Parametros totales | 82 M (según el nombre del modelo) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (modelo TTS; no es un modelo de contexto textual) |
| Tipos de cuantizacion | Q8_0 (GGUF) |
| Idiomas soportados | chino mandarín (el nombre indica variante multilingüe 1.1-zh; el resto de idiomas no se detalla) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un TTS Kokoro de 82 millones de parámetros en su variante 1.1-zh, distribuido en GGUF con cuantización Q8_0. La información disponible no detalla la arquitectura interna (tipo de red, bloques, etc.), ni los datos de entrenamiento, número de tokens o proceso de ajuste (RLHF/DPO), por lo que esos datos deben considerarse no disponibles. Se sabe que el modelo mantiene el vocabulario de fonemas de 1.1-zh y 103 voces chinas integradas, incluidas voces como `zf_001`.

La innovación de esta variante concreta es exclusivamente el arreglo del G2P: el autor reescribió los campos `chars`, `phrases` e `ipa` de `g2p/zh.json` (la tabla de jieba se conserva intacta). `chars[c]` pasa de `@字` a la lectura nativa en notación de sonido (por ejemplo `ㄋㄧ3`, secuencia de fonemas del vocabulario 1.1-zh); `phrases[word]` deja `["@词","",…]` y pasa a un array de lecturas de igual longitud obtenido por coincidencia más larga sobre `ipa["@"+词]`, conservando 319.183 de 340.960 entradas de resolución de polifonía por palabra y con retorno a la lectura de carácter simple en el resto; e `ipa` se convierte en un mapa `{lectura: lectura}` para la búsqueda directa de `chinese_ipa`. Los tensores son byte a byte idénticos al peso original: 150.910.944 B con SHA256 `50e7f39753bdbe77…`.

## Capacidades

- Síntesis de voz (TTS) en chino mandarín con salida WAV a 24 kHz.
- 103 voces chinas integradas, entre ellas `zf_001`.
- Resolución de polifonía a nivel de palabra para 319.183 entradas de 340.960, con retorno a lectura por carácter en el resto.
- Compatibilidad con audio.cpp reciente (`MandarinPinyinReader` y ruta `chinese_ipa`).
- Reproducibilidad del arreglo mediante el script `tools/fix_kokoro_zh_g2p.py` (proyecto RainFall).
- No se documentan capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes: es un modelo de voz.

## Casos de uso

- Atención al cliente automatizada en chino: el modelo sintetiza respuestas multi-turno con voces nativas como `zf_001` y las lecturas de polifonía por palabra reducen errores de pronunciación en nombres y términos frecuentes; la salida a 24 kHz se integra mediante `/api/voice/say`.
- Avisos y locuciones operativas: frases tipo «今天下午三点开安全交底会，请各班组长到场.» se generan como WAV (5,33 s en la validación del autor), lo que permite avisos programados en entornos industriales o de seguridad laboral.
- Integración en aplicaciones Flask o similares con audio.cpp: al solucionar el error 500 de la versión nueva del motor, el endpoint de voz devuelve `ok:true` en chino, desbloqueando despliegues que ya usaban la versión reciente de audio.cpp.
- Lectura de contenidos en chino: el diccionario reescrito con `ipa` directo permite pronunciar correctamente frases con caracteres polifónicos (la validación incluye «龟龙麟凤» con salida de 1,85 s), útil para lectores de noticias o contenidos educativos.
- Prototipado de TTS local en investigación: con 82 M de parámetros en Q8_0 y GGUF, se puede ejecutar y experimentar en hardware modesto, ideal para evaluar la calidad de las 103 voces antes de pasar a producción.
- Generación de audio para sistemas embebidos o de bajo consumo: el tamaño reducido del modelo y la cuantización Q8_0 permiten preparar locuciones sin depender de servicios en la nube, sustituyendo el diccionario G2P defectuoso por esta versión compatible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La validación del autor es funcional: con audio.cpp `f25a3a3` (26-12-2026) y la voz `zf_001` se generan WAV a 24 kHz de 3,25 s, 5,33 s y 1,85 s para las tres frases de prueba, y `/api/voice/say` devuelve `ok:true` en chino.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 82 M de parámetros en Q8_0 y un archivo GGUF de 246.219.360 bytes (repo de 0,2 GB), la huella es muy reducida y cabe en GPU de consumo, aunque no se publican cifras oficiales de VRAM.
- GPU recomendadas: no disponibles en la información proporcionada.
- GPU de consumo: cabe previsiblemente en cualquier GPU de consumo actual o incluso en CPU; el autor no especifica mínimos.
- Opciones de despliegue: audio.cpp (versión con `MandarinPinyinReader`, commit `f25a3a3` o posterior); otros runtimes no se documentan.
- Latencia y throughput: no disponibles; solo se cita la duración de los WAV generados en la validación.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Notas |
|---|---|---|---|---|
| FFD89/kokoro-82m-1.1-zh-q8-fixed-g2p | 82 M | GGUF Q8_0 | Apache-2.0 | Copia con diccionario G2P corregido para audio.cpp nuevo; 103 voces chinas |
| leemysw/yovoice-model (`kokoro-82m-1.1-zh-multilingual-q8_0.gguf`) | 82 M | GGUF Q8_0 | Apache-2.0 | Original en el que se basa; formato IPA antiguo incompatible con audio.cpp del 24-12-2026 |
| hexgrad/Kokoro-82M-v1.1-zh | 82 M | no disponible en la información | Apache-2.0 (según el autor del fork) | Modelo base de Kokoro 1.1-zh; sin arreglo de G2P documentado |

No se dispone de datos de benchmarks para comparar el rendimiento objetivo entre estos modelos.

## Limitaciones y advertencias

- Es una modificación no oficial: el archivo no cuenta con el respaldo del autor original y solo conserva sus avisos de copyright y licencia.
- La corrección cubre el G2P; 21.777 entradas de `phrases` (340.960 − 319.183) no conservan desambiguación por palabra y recurren a la lectura por carácter, por lo que pueden producirse lecturas incorrectas en esas frases.
- No se documentan sesgos, riesgo de alucinación ni calidad prosódica; al ser un TTS, el riesgo relevante es de pronunciación errónea en textos fuera del diccionario.
- No se detalla nada fuera del chino mandarín, aunque el nombre incluya «multilingual»; no asumir otros idiomas sin verificación.
- Licencia Apache-2.0: permite uso comercial manteniendo las declaraciones de copyright y licencia; al ser un archivo modificado conviene indicar que no está endosado por los autores originales.
- Dependencia estricta de la versión de audio.cpp: el modelo está pensado para versiones posteriores a la del 24-12-2026; con versiones antiguas el diccionario reescrito podría no interpretarse igual.
- Repositorio sin descargas ni likes y con pipeline no disponible: es un artefacto reciente (creado el 26-12-2026) y sin validación de la comunidad.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/FFD89/kokoro-82m-1.1-zh-q8-fixed-g2p
- Hugging Face (upstream GGUF): https://huggingface.co/leemysw/yovoice-model
- Hugging Face (modelo base): https://huggingface.co/hexgrad/Kokoro-82M-v1.1-zh
- Script de generación: `tools/fix_kokoro_zh_g2p.py` (proyecto RainFall, no enlazado en la información disponible)
- Motor de inferencia: audio.cpp, commit `f25a3a3` (26-12-2026), sin URL en la información disponible
