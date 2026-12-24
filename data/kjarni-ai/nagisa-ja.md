# kjarni-ai/nagisa-ja

## Resumen

`kjarni-ai/nagisa-ja` es un segmentador de palabras para japones (word segmentation) publicado por kjarni-ai, que empaqueta los pesos del modelo `nagisa_v001` de la libreria nagisa 0.3.2 (obra de taishi-i) en formato safetensors para su uso dentro del ecosistema Kjarni sin dependencias de Python ni de DyNet. El japones se escribe sin espacios entre palabras, por lo que este modelo identifica los limites de cada palabra exactamente igual que `nagisa.wakati`.

El modelo tiene 2.461.962 parametros en float32 y se distribuye bajo licencia MIT con un tamano de descarga de aproximadamente 13 MB. Su proposito principal en Kjarni es alinear temporalmente palabras japonesas en transcripciones de Qwen3-ASR: como `Qwen3-ForcedAligner` asigna tiempos a los fragmentos que recibe y `Qwen3ASRProcessor` de transformers le entrega las palabras de nagisa, segmentar de la misma forma produce los mismos tiempos.

Es relevante porque permite obtener marcas de tiempo por palabra en subtitulos SRT a partir de audio japones, y porque ofrece una implementacion en Rust (crate `kjarni-models`) del segmentador, verificada contra la salida original de nagisa en 923 de 923 lineas de prueba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiLSTM con capas de embeddings (unigrama, bigrama, tipo de caracter y palabra) y capa de salida con transiciones de etiquetas; segmentacion de palabras, sin modelo de POS |
| Parametros totales | 2.461.962 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en float32 safetensors) |
| Idiomas soportados | japones (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors (float32); diccionarios en `vocab.json` |

## Arquitectura y entrenamiento

El modelo es la parte de segmentacion de palabras de nagisa 0.3.2 (`nagisa_v001`), convertida a safetensors. Incluye los embeddings de unigramas, bigramas, tipos de caracter y palabras, una BiLSTM y la capa de salida con transiciones de etiquetas. El modelo de etiquetado morfologico (part-of-speech) de nagisa queda excluido de esta conversion.

Un detalle tecnico relevante es que los sesgos de la LSTM se conservan tal como los almacena DyNet: DyNet suma 1.0 al sesgo de la puerta de olvido durante la ejecucion, comportamiento controlado por el campo `forget_bias` en `config.json`. El archivo `vocab.json` contiene los diccionarios de unigramas, bigramas y palabras de nagisa. No se dispone de informacion sobre el corpus de entrenamiento original, el numero de tokens utilizados ni si hubo tecnicas de ajuste como RLHF o DPO.

## Capacidades

- Segmentacion de palabras en texto japones sin espacios, con salida equivalente a `nagisa.wakati`.
- Normalizacion del texto: las letras y digitos de ancho completo se devuelven en ancho medio, y el katakana de ancho medio en ancho completo.
- Obtencion de rangos de bytes (`word_spans`) para cada palabra, lo que permite mapear cada palabra al texto original.
- Integracion con el pipeline de transcripcion de Qwen3-ASR para generar marcas de tiempo por palabra y subtitulos SRT.
- Uso desde Rust mediante el crate `kjarni-models` (tipo `JapaneseSegmenter`).
- No dispone de generacion de texto, razonamiento, codigo, tool calling, capacidades de agente ni vision.

## Casos de uso

- Subtitulos SRT con tiempos por palabra: al transcribir audio japones con `kjarni transcribe -m qwen3-asr-0.6b -l ja --format srt`, el segmentador divide la transcripcion en palabras para que `Qwen3-ForcedAligner` asigne un tiempo a cada una, produciendo subtitulos alineados a nivel de palabra.
- Preprocesamiento para analisis de texto japones: dividir frases sin espacios en unidades de palabra antes de tareas como indexacion, busqueda o conteo de terminos, sin necesidad de un entorno Python.
- Integracion en aplicaciones Rust: el crate `kjarni-models` expone `JapaneseSegmenter`, por lo que un servicio escrito en Rust puede segmentar texto japones en linea sin dependencias de Python ni DyNet.
- Normalizacion de texto japones mixto: al devolver el texto normalizado (ancho medio para letras y digitos, ancho completo para katakana de ancho medio), sirve como paso previo a comparaciones o coincidencias de cadenas.
- Alineacion de transcripciones con el texto fuente: los rangos de bytes de `word_spans` permiten reconstruir la correspondencia entre cada palabra segmentada y su posicion en el texto original, util para resaltar palabras en interfaces de lectura o edicion.
- Evaluacion de consistencia con nagisa: al reproducir exactamente la salida de `nagisa.tagging(text).words` (923 de 923 lineas en las pruebas realizadas), puede emplearse como referencia para validar otras implementaciones de segmentacion japonesa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica verificacion reportada es de equivalencia funcional: sobre 916 transcripciones de desarrollo y test de FLEURS `ja_jp` y unas pocas lineas de escritura mixta, tanto en texto escrito como normalizado, la salida de `words` coincide exactamente con `nagisa.tagging(text).words` en 923 de 923 lineas.

## Requisitos de hardware

- VRAM estimada para inferencia: minima; los pesos ocupan 2,46 millones de parametros en float32 (aproximadamente 10 MB), y la descarga total es de 13 MB.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU sin problemas.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU.
- Opciones de despliegue: integracion nativa en Kjarni (CLI `kjarni transcribe` y crate `kjarni-models` en Rust); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kjarni-ai/nagisa-ja | 2.461.962 | no disponible | Equivalencia exacta con nagisa.wakati en 923/923 lineas | MIT | Hugging Face, formato safetensors, uso en Rust via kjarni-models |
| nagisa 0.3.2 (original) | no disponible | no disponible | Referencia de comparacion | MIT | Python, requiere DyNet |
| Otros segmentadores japoneses (MeCab, Sudachi, Juman++) | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada solo permite comparar con nagisa 0.3.2, del que este modelo es una conversion directa de los pesos de segmentacion. No se dispone de datos de otros segmentadores japoneses en la informacion disponible.

## Limitaciones y advertencias

- Solo cubre japones; no admite otros idiomas.
- Excluye el modelo de etiquetado morfologico (part-of-speech) de nagisa, por lo que no asigna categorias gramaticales.
- La salida de palabras corresponde al texto normalizado, no al texto original; para recuperar la posicion en el texto fuente hay que usar `word_spans`.
- Depende del campo `forget_bias` en `config.json` para reproducir el comportamiento de DyNet; omitirlo alteraria los resultados.
- Licencia MIT: permite uso comercial, pero exige conservar el aviso de copyright y la licencia; Kjarni y el alojamiento no estan afiliados ni respaldados por el autor de nagisa.
- No se han publicado datos sobre sesgos, tasas de alucinacion (no aplica a una tarea de segmentacion) ni limitaciones de longitud de entrada.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, por lo que su adopcion y soporte comunitario son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/kjarni-ai/nagisa-ja
- Repositorio de nagisa: https://github.com/taishi-i/nagisa
- Sitio de Kjarni: https://kjarni.ai
