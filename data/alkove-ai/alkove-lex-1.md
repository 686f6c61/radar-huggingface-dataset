# alkove-ai/alkove-lex-1

## Resumen

alkove-lex-1 es un modelo de conversión de grafemas a fonemas (grapheme-to-phoneme, G2P) desarrollado por alkove-ai, diseñado para obtener las pronunciaciones más probables de una palabra escrita junto con sus probabilidades. Se distribuye como un conjunto de modelos pequeños, uno por idioma, que cubren 11 lenguas: francés, inglés, español, portugués, italiano, catalán, rumano, alemán, neerlandés, polaco y sueco. Cada modelo ocupa entre 0,37 y 1,5 MB con pesos cuantizados a 4 bits, lo que lo hace apto para ejecución en dispositivo (on-device), en navegador mediante WebAssembly o en teléfono.

El modelo forma parte del SDK de voz Alkove, orientado a aislamiento de voz, detección de palabra de activación (wake word), huella de voz, actividad de voz y pronunciación, sin enviar datos a un servidor. Su relevancia radica en que resuelve la fonemización de nombres propios, marcas y palabras inventadas con un coste computacional mínimo (aproximadamente 0,9-1,1 ms por palabra en una sola hebra de CPU) y con una precisión media del 89,0 % en la primera pronunciación sobre palabras no vistas en entrenamiento.

La arquitectura es un transformer encoder-decoder con búsqueda por haces (beam search) de 3 haces, que produce secuencias de fonemas sobre un inventario de 65 fonemas compartido con alkove-spot-1. El modelo está publicado bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder con beam search (3 haces) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 33 puntos de código Unicode por palabra (entrada); hasta 39 posiciones de fonemas en decodificación |
| Tipos de cuantizacion | 4 bits (pesos cuantizados) |
| Idiomas soportados | fr, en, es, pt, it, ca, ro, de, nl, pl, sv (11 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.alk` (formato propio de Alkove, documentado en el repositorio del motor) |

## Arquitectura y entrenamiento

El modelo se compone de dos planes ejecutados sobre los mismos pesos: un plan `encoder` que lee la palabra una sola vez y produce las claves y valores de atención cruzada (`cross`) junto con una máscara de relleno (`pad`), y un plan `decoder` que, invocación a invocación, devuelve las log-probabilidades del siguiente fonema para cada uno de los 3 haces, manteniendo en su estado las claves y valores de cada haz entre llamadas. La entrada del encoder es la palabra como puntos de código Unicode tras normalización NFC y conversión a minúsculas, con relleno de ceros hasta 33 posiciones, más un token de región (índice dentro de la lista de regiones del archivo, con hasta 14 regiones por idioma) y un indicador `caps` que señala si la palabra se escribió en mayúsculas (acrónimo). La salida del decoder es un vector de log-probabilidades de 68 dimensiones (0 relleno, 1-65 fonemas, 66 `bos`, 67 `eos`).

La decodificación se realiza mediante búsqueda por haces: se parte de un haz `[bos]`, se extiende cada haz con sus mejores fonemas siguientes en cada posición y se conservan los 3 mejores globales, propagando la fila correspondiente en `parent` en la llamada siguiente; un haz que alcanza `eos` se da por terminado y el proceso se detiene cuando los 3 mejores han terminado o tras 39 posiciones. El SDK de Alkove gestiona además la lista de excepciones por región, el corte de palabras de más de 33 letras por el punto donde ambas mitades son más probables, y los cambios de sonido entre palabras (liaison en francés, asimilaciones en español y catalán, sonorización en neerlandés y polaco). Cada archivo `.alk` incluye datos auxiliares: regiones, lista de excepciones por región, palabras del diccionario con guion o apóstrofo y géneros de sustantivos para números escritos en palabras. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Conversión de grafemas a fonemas (G2P) en 11 idiomas, con un modelo pequeño independiente por idioma.
- Devuelve las 3 pronunciaciones más probables con sus probabilidades (log-probabilidades por fonema).
- Manejo de nombres propios, marcas y palabras inventadas, no solo palabras de diccionario.
- Soporte de regiones dialectales: inglés americano y británico, español de España y Latinoamérica, portugués de Brasil y Portugal; español solo con `es-ES` y `es-419`, rumano solo con `ro`, polaco solo con `pl`.
- Detección de acrónimos mediante el indicador `caps` (palabra escrita en mayúsculas).
- Gestión de excepciones por región y de palabras con guion o apóstrofo.
- Ajuste de sonidos entre palabras (liaison, asimilaciones, sonorización) a nivel de SDK.
- Ejecución nativa o en WebAssembly en una sola hebra de CPU.
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento.

## Casos de uso

- Detección de palabra de activación personalizada: el modelo genera las pronunciaciones probables de una wake word definida por el usuario (incluidos nombres propios o inventados) para alimentar alkove-spot y ajustar el detector a esa pronunciación.
- Alineación de texto con voz (text alignment): dado un texto y su lectura grabada, el modelo proporciona las pronunciaciones candidatas de cada palabra para alinear el texto con la señal de audio, con demo pública disponible.
- Búsqueda de pronunciación en dispositivo: consulta de pronunciación de nombres, marcas o términos técnicos sin conexión a servidor, apta para aplicaciones de accesibilidad o diccionarios offline.
- Síntesis de voz en el navegador: integración vía el SDK de Alkove (paquete npm) para obtener fonemas de entrada en pipelines de TTS ligeros que se ejecutan en WebAssembly.
- Aplicaciones móviles nativas: uso del paquete Python, el SDK de Android o el paquete Swift para fonemización local en iOS y Android con latencias de aproximadamente 0,9 ms por palabra en un Galaxy Z Fold8.
- Normalización de léxico para pipelines de reconocimiento de voz: generación de variantes de pronunciación de entidades (nombres de personas, topónimos, marcas) para ampliar el vocabulario de un ASR.
- Procesamiento multilingüe de textos: fonemización de palabras en 11 lenguas europeas con un único formato de archivo y un inventario común de 65 fonemas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre palabras retenidas de cada idioma, nunca vistas en entrenamiento, con el modelo solo y sin la lista de excepciones. La métrica es el porcentaje de palabras cuya primera pronunciación coincide con la del diccionario.

| Idioma | Primera pronunciación correcta (%) | Palabras retenidas |
|---|---|---|
| fr | 87,1 | 2.112 |
| en | 75,1 | 2.296 |
| es | 97,3 | 2.850 |
| pt | 82,4 | 2.646 |
| it | 92,7 | 1.745 |
| ca | 94,0 | 955 |
| ro | 93,9 | 425 |
| de | 85,5 | 2.786 |
| nl | 88,7 | 943 |
| pl | 98,4 | 3.171 |
| sv | 83,5 | 1.082 |
| **Media** | **89,0** | **21.011** |

El inglés se mide sobre inglés americano y británico, el español sobre España y Latinoamérica, y el portugués sobre Brasil y Portugal. El autor no publica comparativas con otros sistemas G2P.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está pensado para CPU y ocupa entre 0,37 y 1,5 MB por idioma con pesos de 4 bits.
- GPU recomendadas: no requiere GPU.
- Cabe en cualquier CPU consumer y en dispositivos móviles; se ejecuta en una sola hebra.
- Opciones de despliegue: motor Alkove (Rust, Apache-2.0) de forma nativa o en WebAssembly; SDK de Alkove para navegador (npm), paquete `alkove` de Python, SDK de Android y paquete Swift para iOS.
- Latencia y throughput: aproximadamente 0,9 ms por palabra en CPU nativa, una hebra, Galaxy Z Fold8 (Android 17); aproximadamente 1,1 ms por palabra en Apple M1 Max (macOS, una hebra).

## Comparativa con modelos similares

No se dispone de comparativas publicadas por el autor frente a otros sistemas G2P (por ejemplo, eSpeak NG, Phonemizer o modelos G2P neuronales como G2P-plus o DeepPhonemizer). Los datos disponibles no permiten establecer una comparación cuantitativa fiable; se indica "no disponible".

## Limitaciones y advertencias

- La precisión en inglés es la más baja del conjunto (75,1 % en la primera pronunciación sin lista de excepciones), por lo que en producción conviene apoyarse en la lista de excepciones y en las 3 pronunciaciones candidatas.
- El modelo está diseñado para palabras individuales; está fuera de alcance la fonemización de frases completas para síntesis de voz, según indica el propio autor.
- Las palabras de más de 33 letras se cortan por el punto donde ambas mitades son más probables, lo que puede introducir errores en términos muy largos.
- Cobertura regional limitada en algunos idiomas: español solo con `es-ES` y `es-419`, rumano solo con `ro`, polaco solo con `pl`.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente.
- Riesgo de alucinación en el sentido de pronunciaciones plausibles pero incorrectas para nombres propios o palabras inventadas poco frecuentes; el modelo devuelve probabilidades, pero no una garantía de corrección.
- Licencia Apache-2.0: permite uso comercial con atribución y sin restricciones copyleft; debe conservarse el archivo `NOTICE`.
- El formato de pesos `.alk` es propio de Alkove y requiere su motor o SDK; no es compatible con ecosistemas como llama.cpp, vLLM o TGI.
- No se dispone de información sobre sesgos lingüísticos ni sobre el dataset de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alkove-ai/alkove-lex-1
- Modelo relacionado (inventario de fonemas): https://huggingface.co/alkove-ai/alkove-spot-1
- Sitio de Alkove: https://alkove.ai
- Documentación de alineación de texto: https://alkove.ai/docs/guides/alignment/
- Demo de alineación de texto: https://huggingface.co/spaces/alkove-ai/text-alignment-whisper-detection
- Motor Alkove (Rust): https://github.com/alkove-ai/alkove/tree/main/crates/engine
- Formato `.alk`: https://github.com/alkove-ai/alkove/blob/main/crates/engine/FORMAT.md
- SDK de Android: https://github.com/alkove-ai/alkove/tree/main/android
- Paquete Swift (iOS): https://github.com/alkove-ai/alkove/tree/main/ios
- SDK para navegador (npm): https://www.npmjs.com/package/alkove
- Paquete Python: https://pypi.org/project/alkove/
