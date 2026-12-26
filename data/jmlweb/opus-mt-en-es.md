# jmlweb/opus-mt-en-es

## Resumen

`jmlweb/opus-mt-en-es` es una conversión a ONNX de 8 bits del modelo de traducción automática `Helsinki-NLP/opus-mt-en-es`, desarrollado por el Language Technology Research Group de la Universidad de Helsinki dentro del proyecto OPUS-MT y del desafío Tatoeba. El modelo traduce texto de inglés a español con la arquitectura MarianMT, un transformer encoder-decoder publicado originalmente en 2020 (Tiedemann y Thottingal, EAMT).

El propósito de esta variante es el de servir en entornos WASM y JavaScript mediante Transformers.js, sin necesidad de servidor. La aportación concreta del autor no es el modelo en sí, sino una corrección del `tokenizer.json` publicado por `Xenova/opus-mt-en-es`: se restauran las puntuaciones del idioma origen desde `source.spm` y se corrige `unk_id` de 2 a 1, lo que vuelve a alinear la tokenización con la que el modelo vio en entrenamiento.

Es relevante porque las conversiones a Transformers.js de este modelo arrastraban un error de tokenización silencioso: el fichero publicado produce segmentaciones distintas de las originales entre 97 y 135 de 500 frases de WMT 2013, frente a 0-4 del fichero corregido. El repositorio pesa 0,1 GB y solo incluye la build de 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (MarianMT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX 8 bits (q8) |
| Idiomas soportados | inglés (en) y español (es) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (encoder_model_quantized.onnx, decoder_model_merged_quantized.onnx) |

## Arquitectura y entrenamiento

Se trata de un modelo MarianMT, el transformer encoder-decoder de traducción neuronal de Helsinki-NLP, descendiente de la línea OpenNMT. El modelo base `Helsinki-NLP/opus-mt-en-es` se entrenó con datos de OPUS y del Tatoeba translation challenge, y su ficha original no detalla en la información disponible el número de tokens ni la composición exacta del corpus.

La variante aquí publicada no modifica pesos: conserva los ONNX de `Xenova/opus-mt-en-es` en la revisión `4b002a4c7edd54a7ced58877258b87f7efd3f892` y solo cambia `tokenizer.json`, regenerado por `fix_tokenizer.py` a partir de `source.spm` del modelo original (revisión `5bc4493d463cf000c1f0b50f8d56886a392ed4ab`). Los cambios son: restaurar las puntuaciones del idioma origen, asignar -1000 a los segmentos ausentes en origen y fijar `unk_id` a 1, manteniendo el orden y los identificadores de los segmentos. Con esta corrección, en 500 frases de WMT 2013 la build fp32 reproduce el texto del modelo original con un haz en al menos el 99 % de las frases.

## Capacidades

- Traducción de texto de inglés a español, frase a frase.
- Generación con decodificación por haz (`num_beams`), configurable en la generación.
- Ejecución en navegador mediante Transformers.js con backend WASM.
- No soporta tool calling ni function calling.
- No está orientado a agentes ni a razonamiento multi-paso.
- Solo bilingüe en/es; no hay capacidades multilingües adicionales.

## Casos de uso

- Traducción en el navegador sin backend: integrado con Transformers.js y `device: 'wasm'`, se puede cargar el modelo desde Hugging Face y traducir texto directamente en el cliente, evitando enviar contenido a un servidor.
- Subtitulado o localización de contenido en aplicaciones web: el tamaño de 0,1 GB y la cuantización de 8 bits permiten traducir frases de una interfaz o de un vídeo en la propia página.
- Extensión de navegador o widget de traducción: al ejecutarse en WASM, se puede empaquetar en una extensión o en una app Electron sin servidores de inferencia.
- Procesamiento por lotes offline en Node.js: el repositorio incluye un ejemplo de uso con Transformers.js que se puede adaptar a un script para traducir ficheros de forma local.
- Traducción de documentación técnica en pipelines CI: con un script que recorra ficheros Markdown, sirve para pre-traducir documentación antes de una revisión humana.
- Prototipado de sistemas de traducción automática: al ser una conversión fiel del modelo Helsinki-NLP, es útil para evaluar el efecto de la tokenización corregida frente a la versión de Xenova en pruebas de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos medidos que aparecen en la model card son de tokenización y fidelidad, no de BLEU. Con Transformers.js 4.3.2 sobre 500 frases de WMT 2013 news test en cada dirección:

| Version | Frases tokenizadas de forma distinta al original |
|---|---|
| `tokenizer.json` publicado (Xenova) | 97 a 135 de 500 |
| `tokenizer.json` corregido (este repo) | 0 a 4 de 500 |

Además, con la build fp32 de este repo, la salida coincide con el modelo original con un haz en al menos el 99 % de las frases.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo de weights ocupa 0,1 GB y es un ONNX de 8 bits, por lo que el consumo de memoria debe ser del orden de unos cientos de MB.
- GPU: no disponible; el modelo está pensado para WASM, sin requisitos de GPU.
- Cabe en CPU y en GPU consumer con margen amplio, aunque no se han publicado mediciones concretas.
- Opciones de despliegue: Transformers.js (`MarianMTModel` y `MarianTokenizer`) con `dtype: 'q8'` y `device: 'wasm'`; también se puede usar el modelo original `Helsinki-NLP/opus-mt-en-es` en Hugging Face Transformers si no se necesita el formato ONNX.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jmlweb/opus-mt-en-es` | no disponible | no disponible | CC BY 4.0 | Transformers.js / ONNX q8, tokenizer corregido |
| `Xenova/opus-mt-en-es` | no disponible | no disponible | CC BY 4.0 | Transformers.js / ONNX, tokenizer con fallos conocidos |
| `Helsinki-NLP/opus-mt-en-es` | no disponible | no disponible | CC BY 4.0 | PyTorch original, sin conversión ONNX |

El principal diferencial de la variante `jmlweb` frente a `Xenova` es el tokenizer corregido; frente al original de Helsinki-NLP, es la disponibilidad en ONNX de 8 bits y para WASM.

## Limitaciones y advertencias

- Traduce cada frase de forma independiente, por lo que el género y las formas de tratamiento pueden ser incorrectos en contextos con dependencias entre frases.
- Puede omitir parte de una frase, y puede elegir una palabra errónea u ofensiva.
- En llamadas con varias frases, Transformers.js 4.3.2 solo comprueba el último token de cada una: una frase que ha terminado puede volver a arrancar. Conviene usar un criterio de parada que recuerde qué frases han terminado y cortar cada texto en su primer token de fin.
- Solo se incluye la build de 8 bits, pensada para WASM; no hay fp32 ni fp16 en el repositorio.
- Licencia CC BY 4.0: permite uso comercial con atribución a los autores del modelo original (Tiedemann y Thottingal).
- El aviso de la ficha indica que la model card publicada utilizaba una tokenización defectuosa; cualquier réplica estándar de este modelo que no use la versión de este repo hereda ese problema.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jmlweb/opus-mt-en-es
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-es
- Conversión ONNX de referencia: https://huggingface.co/Xenova/opus-mt-en-es
- Documentación de Transformers.js: https://huggingface.co/docs/transformers.js
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Tatoeba translation challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Referencia de la publicación: Jörg Tiedemann y Santhosh Thottingal. 2020. OPUS-MT – Building open translation services for the World. Proceedings of the 22nd Annual Conference of the European Association for Machine Translation (EAMT).
