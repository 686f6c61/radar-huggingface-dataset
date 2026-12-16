# hungitk46/stt-vi-punct

## Resumen

`hungitk46/stt-vi-punct` es un paquete ONNX derivado de `Horizon-Labs/multilingual-punctuation-truecase-small` (Apache-2.0) que realiza **restauración de puntuación y truecasing en vietnamita**, pensado para integrarse en el pipeline de reconocimiento de voz en dispositivo de sherpa-onnx 2.0.1. El modelo toma texto en minúsculas sin signos generado por un ASR y añade `,`, `.` y `?` tras las palabras, además de restaurar mayúsculas iniciales y palabras en mayúsculas completas. No es un modelo generativo: es un etiquetador de tokens (token-classification) que produce una etiqueta conjunta de caja (keep / UPPER / Capitalized) y puntuación (ninguna / `,` / `.` / `?`) por token.

El paquete está adaptado específicamente al API `OnlinePunctuation` (CNN-BiLSTM) de sherpa-onnx, con pesos cuantizados a 8 bits, vocabulario recortado a vietnamita y ASCII y tokenizador BPE binario propio. El repo ocupa 0,2 GB y los cuatro ficheros que descarga la app suman 100.244.791 bytes. Su relevancia práctica es que permite añadir puntuación y mayúsculas a transcripciones ASR vietnamitas de forma totalmente offline en Android, sin depender de servicios en la nube.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN-BiLSTM (token-classification, API `OnlinePunctuation` de sherpa-onnx) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explícita; el procedimiento recomendado usa ventanas de 198 tokens con solapamiento de 50 |
| Tipos de cuantización | int8 (pesos 8 bits asimétricos, bloques de 32, `accuracy_level` 1 = cómputo float32; activaciones en float) |
| Idiomas soportados | vietnamita (`vi`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`punct-vi.int8.onnx` + `punct-vi.int8.onnx.data` externo), vocabulario `punct-vi.vocab` y tokenizador binario `punct-vi.tok` |

## Arquitectura y entrenamiento

El modelo base es `Horizon-Labs/multilingual-punctuation-truecase-small` en el commit `a527b62e5a3e16de7e316f03234c99422b1c8814`, empaquetado como CNN-BiLSTM para sherpa-onnx. Sobre ese modelo **no se ha realizado reentrenamiento ni fine-tuning**: los cambios son de empaquetado y cuantización. El vocabulario se recortó de 256.000 a 113.571 piezas (ids 0-4, las 255 piezas de byte-fallback y toda pieza formada solo por letras vietnamitas minúsculas y ASCII imprimible sin mayúsculas), conservando 321.872 merges y las filas correspondientes de la tabla de embeddings uint8; para entrada en minúsculas vietnamita/ASCII la tokenización y las etiquetas son idénticas al modelo sin recortar (verificado en frases de FLEURS, salida de reconocedor y texto generado).

Todos los MatMul con pesos constantes se convierten en nodos `MatMulNBits` (8 bits, asimétrico, bloques de 32, `MatMulNBitsQuantizer` de onnxruntime 1.32.0); las activaciones no se cuantizan, de modo que las etiquetas no dependen de qué kernels int8 tenga la CPU (la cuantización dinámica de activaciones daba etiquetas distintas en CPUs con y sin KleidiAI). El grafo se envuelve para el API `OnlinePunctuation` de sherpa-onnx: entradas `token_ids`, `valid_ids` y `label_lens` (int32); las 18 etiquetas conjuntas se reducen a caja (keep / UPPER / Capitalized) y puntuación (ninguna / `,` / `.` / `?`); la marca `-` propia del modelo se descarta y su marca `:` se escribe como `,`. Metadatos: `COMMA=1 PERIOD=2 QUESTION=3 UPPER=1 CAP=2 MIX_CASE=3`. Los tensores de 64 KiB o más se almacenan en `punct-vi.int8.onnx.data` con offsets alineados a 16 KiB.

## Capacidades

- Restauración de puntuación en vietnamita: inserta `,`, `.` y `?` después de las palabras.
- Truecasing: restaura mayúscula inicial (Capitalized) y palabras en mayúsculas completas (UPPER) en texto en minúsculas.
- Etiquetado conjunto de caja y puntuación por token (18 etiquetas originales reducidas a las salidas de sherpa).
- Inferencia totalmente offline en CPU mediante sherpa-onnx 2.0.1 (por ejemplo, en Android).
- Procesamiento por ventanas de 198 tokens con solapamiento de 50 para entradas largas.
- Tokenizador BPE propio en formato binario "HZTK" v1 (`punct-vi.tok`) con byte fallback y fusión de caracteres desconocidos en `<unk>` (id 3).
- No soporta tool calling, agentes, visión, audio ni razonamiento multi-paso: es un etiquetador de tokens.

## Casos de uso

- Subtitulado offline de vídeo o audio en vietnamita: se ejecuta el ASR y a continuación este modelo sobre la transcripción para añadir puntuación y mayúsculas antes de mostrar los subtítulos, sin conexión y en CPU.
- Dictado por voz en aplicaciones Android: la app descarga los cuatro ficheros (100.244.791 bytes) tras el consentimiento del usuario y restaura puntuación y caja de la transcripción en el dispositivo.
- Postprocesado de actas y notas de reuniones: se aplica a la salida de un ASR vietnamita para obtener texto legible con frases delimitadas antes de almacenarlo o indexarlo.
- Normalización de transcripciones para búsqueda y análisis: el truecasing y la puntuación mejoran la legibilidad y la segmentación en frases de corpus ASR antes de pasar a un pipeline de NLP.
- Limpieza de datos de entrenamiento ASR: se usa para reinsertar puntuación en transcripciones en minúsculas y construir pares texto-sin-puntuar/texto-puntuado.
- Integración en pipelines sherpa-onnx existentes: se carga por ruta con `OnlinePunctuation` y `num_threads=2`, `provider="cpu"`, como paso adicional tras el reconocedor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: el paquete está pensado para sherpa-onnx con `provider="cpu"` y `num_threads=2`; el modelo es un CNN-BiLSTM cuantizado a int8 con activaciones float32.
- Tamaño en disco: 5.045.476 bytes (`punct-vi.int8.onnx`) + 88.457.216 bytes (`punct-vi.int8.onnx.data`) + 1.589.967 bytes (`punct-vi.vocab`) + 5.152.132 bytes (`punct-vi.tok`) = 100.244.791 bytes.
- VRAM estimada: no disponible; el despliegue documentado es en CPU (Android).
- GPU recomendadas: no disponible; no se documenta despliegue en GPU.
- Cabe en dispositivos móviles y consumer: sí, el diseño apunta a Android offline.
- Opciones de despliegue: sherpa-onnx 2.0.1 (`OnlinePunctuation`), cargando el modelo **por ruta de fichero** (el `.data` debe estar en la misma carpeta; no se puede cargar desde buffer en memoria ni desde un asset de Android).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| `hungitk46/stt-vi-punct` | no disponible | ventanas de 198 tokens | vietnamita | Apache-2.0 | ONNX int8 + `.data`, vocab y tok |
| `Horizon-Labs/multilingual-punctuation-truecase-small` | no disponible | no disponible | multilingüe | Apache-2.0 | modelo original sin recortar ni cuantizar |
| Otras alternativas de restauración de puntuación | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo base multilingüe es la referencia directa: este paquete conserva su comportamiento en entrada vietnamita/ASCII en minúsculas, pero reduce el vocabulario a 113.571 piezas y cuantiza a int8 para sherpa-onnx.

## Limitaciones y advertencias

- Solo vietnamita: el vocabulario se recortó a letras vietnamitas minúsculas y ASCII imprimible sin mayúsculas; el comportamiento fuera de ese conjunto no está garantizado.
- No es el modelo original: los autores de `Horizon-Labs/multilingual-punctuation-truecase-small` no son responsables de estos ficheros; los cambios están en `MODIFICATIONS.txt`.
- Requiere tokenización externa: el tokenizador de sherpa-onnx no reproduce el BPE del modelo, por lo que el llamante debe tokenizar y pasar una "palabra falsa" por token (`xq` + id a 6 dígitos) usando `punct-vi.vocab`.
- Carga obligatoria por ruta: `punct-vi.int8.onnx` referencia `punct-vi.int8.onnx.data` en la misma carpeta; no funciona desde buffer en memoria ni desde assets de Android.
- Normalización de entrada obligatoria: NFC, eliminación de espacios, caracteres de control (Cc), formato (Cf, como U+200B, U+200D, U+00AD, U+FEFF) y `▁ < > [ ]`; se eliminan `. , ; : ! ?` salvo `.` `,` `:` entre dígitos decimales; minúsculas por code point. Las palabras que quedan vacías no se envían.
- Etiqueta por palabra: la etiqueta de una palabra es la de su **último** token.
- Marcas descartadas o reescritas: la marca `-` del modelo no se escribe y `:` se escribe como `,`.
- Sin datos publicados de benchmarks, latencia ni throughput; riesgo de alucinación no aplicable (no genera texto), pero sí de etiquetado erróneo en entradas ruidosas o fuera de dominio.
- Licencia Apache-2.0: uso comercial permitido con las obligaciones de atribución y aviso correspondientes (incluidos `LICENSE` y `NOTICE`).

## Enlaces

- Hugging Face: https://huggingface.co/hungitk46/stt-vi-punct
- Modelo base: https://huggingface.co/Horizon-Labs/multilingual-punctuation-truecase-small
- Commit del modelo base: https://huggingface.co/Horizon-Labs/multilingual-punctuation-truecase-small/tree/a527b62e5a3e16de7e316f03234c99422b1c8814
- sherpa-onnx: no disponible en la información proporcionada
- Paper, blog o demo: no disponible en la información proporcionada
