# ishiki-emo/mojicast-fugumt-en-ja-onnx

## Resumen

Mojicast fugumt-en-ja-onnx es una conversión a ONNX del modelo de traducción automática inglés-japonés FuguMT (staka/fugumt-en-ja), publicada por el usuario ishiki-emo. No se trata de un modelo nuevo entrenado desde cero, sino de una reempaquetadura orientada a inferencia en navegador: el modelo original en formato MarianMT (fp16) se revierte a fp32, se exporta a dos grafos ONNX (encoder y decoder) y se cuantiza dinámicamente a int8 con QUInt8 mediante `onnxruntime.quantize_dynamic`.

El objetivo es ejecutar traducción en tiempo real dentro de un navegador con onnxruntime-web (backend WASM), como parte del proyecto Mojicast, una aplicación de subtitulado en directo. El repositorio completo ocupa unos 0,1 GB (encoder int8 de ~37 MB y decoder int8 de ~53 MB), un tamaño compatible con la carga en cliente sin backend dedicado.

Es relevante para desarrolladores que necesiten traducción EN→JA de baja latencia y despliegue puramente cliente, y como ejemplo práctico de exportación y cuantización de un modelo MarianMT con un esquema de entrada/salida personalizado que evita duplicar pesos entre el primer paso de decodificación y los siguientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder tipo MarianMT (base: staka/fugumt-en-ja) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende de la longitud de la secuencia de entrada S; no se especifica maximo) |
| Tipos de cuantizacion | int8 dinamica (QUInt8) sobre ONNX; el original fp16 se revierte a fp32 antes de exportar |
| Idiomas soportados | ingles (en) y japones (ja); direccion EN→JA |
| Licencia | CC BY-SA 4.0 (heredada del modelo base) |
| Formato de pesos | ONNX (encoder.int8.onnx, decoder.int8.onnx); tokenizador SentencePiece (source.spm, target.spm) y vocab.json |

## Arquitectura y entrenamiento

El modelo subyacente es FuguMT de staka, un transformer encoder-decoder en formato MarianMT (la familia de modelos de traduccion de Helsinki-NLP) entrenado para traduccion ingles-japones. Esta version no introduce reentrenamiento: los pesos son los del modelo original (revision `fbb91252110cf97d90291eb808629ab0b10f7928`), solo transformados de formato y precision.

La innovacion tecnica de esta conversion es el esquema de exportacion. En lugar del patron habitual (encoder + decoder_model_merged), se generan dos grafos: el encoder calcula una unica vez las claves y valores de cross-attention del lado fuente (ck0..cv5, 12 tensores de forma [1,8,S,64], es decir, 6 capas con 8 cabezas y dimension 64), y el decoder procesa un token por paso recibiendo tanto esas K/V de cross-attention como las K/V de self-attention acumuladas (sk0..sv5). Asi se evita que el decoder mantenga dos ramas de pesos (primer paso y pasos posteriores) y se reduce el tamano del artefacto. La cuantizacion dinamica int8 se aplica con onnxruntime; segun la model card, la version fp32 exportada reproduce exactamente la secuencia greedy del `generate` original, mientras que la int8 puede producir variaciones de reformulacion por el redondeo de pesos.

## Capacidades

- Traduccion automatica de texto ingles a japones, unidireccional.
- Generacion token a token con decodificacion controlada por el consumidor (greedy o beam search; la model card describe como reordenar sk*/sv* en el eje de batch para beam search).
- Inferencia en navegador mediante onnxruntime-web (WASM), sin servidor.
- Tokenizacion SentencePiece compatible con JavaScript gracias al fichero source.spm.json incluido.
- Integracion en pipelines de subtitulado en tiempo real (proyecto Mojicast).
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada a la pareja EN→JA.

## Casos de uso

- Subtitulado en directo en navegador: el modelo traduce al japones las transcripciones en ingles dentro de la propia pagina, usando el backend WASM de onnxruntime-web, sin enviar el texto a un servidor.
- Extension o widget de traduccion cliente: cualquier aplicacion web que necesite traducir texto EN→JA de forma privada puede cargar los dos grafos ONNX (~90 MB) y ejecutar la inferencia localmente.
- Procesamiento de contenido en tiempo real de bajo coste: al no requerir GPU ni infraestructura de servidor, encaja en escenarios de alto volumen donde el coste por peticion debe ser nulo.
- Prototipado de pipelines de traduccion: el script `export_fugumt_onnx.py` incluido sirve como referencia para exportar y cuantizar otros modelos MarianMT.
- Traduccion de documentacion o interfaces en aplicaciones desktop Electron o PWA con onnxruntime.
- Evaluacion comparativa de cuantizacion: util para medir la perdida de calidad int8 frente a fp32 en una tarea de traduccion concreta antes de adoptar el modelo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que la exportacion fp32 reproduce la salida greedy del modelo original y que la int8 puede introducir reformulaciones menores; no se aportan metricas BLEU, COMET ni latencias medidas.

## Requisitos de hardware

- VRAM: no aplica en el caso previsto (inferencia WASM en CPU del navegador). El conjunto de pesos int8 ocupa ~90 MB, por lo que la memoria necesaria es del orden de cientos de MB contando activaciones y runtime.
- GPU: no requerida; el backend objetivo es WASM sobre CPU. Para despliegue servidor con onnxruntime-gpu o GPU consumer (RTX 4090, etc.) no hay datos publicados.
- Cabe en cualquier equipo capaz de ejecutar un navegador moderno con WebAssembly; tambien en moviles, aunque sin datos de latencia publicados.
- Opciones de despliegue: onnxruntime-web (WASM) es el objetivo declarado; onnxruntime nativo (CPU/GPU) es posible al ser grafos ONNX estandar, pero no esta documentado en la model card. No hay soporte GGUF ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| Mojicast fugumt-en-ja-onnx | no disponible | no disponible | CC BY-SA 4.0 | ONNX int8, onnxruntime-web | Conversion EN→JA para navegador |
| staka/fugumt-en-ja | no disponible | no disponible | no disponible en la informacion | PyTorch (MarianMT) | Modelo base original, fp16 |
| Helsinki-NLP/opus-mt-en-jap | no disponible | no disponible | no disponible en la informacion | PyTorch / ONNX | Alternativa MarianMT EN→JA de referencia de la familia OPUS |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Traduccion unidireccional EN→JA; no traduce JA→EN (existe una version separada, ishiki-emo/mojicast-fugumt-ja-en-onnx).
- La cuantizacion int8 puede alterar ligeramente la traduccion respecto al modelo original (reformulaciones por redondeo de pesos); no es identica a la salida fp32.
- No se documenta la longitud maxima de contexto soportada; secuencias muy largas pueden degradar la calidad o requerir gestion manual.
- La licencia CC BY-SA 4.0 obliga a atribucion y a compartir bajo la misma licencia cualquier redistribucion o modificacion, incluido uso comercial derivado; conviene revisar las implicaciones antes de integrarlo en productos propietarios.
- Riesgo de alucinacion y de traducciones incorrectas inherente a los modelos de traduccion neuronales; no hay evaluacion de sesgos publicada.
- El esquema de entrada/salida es personalizado y no sigue el patron estandar de exportacion ONNX de MarianMT, por lo que requiere implementar el bucle de decodificacion segun la model card.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ishiki-emo/mojicast-fugumt-en-ja-onnx
- Modelo base: https://huggingface.co/staka/fugumt-en-ja
- Version JA→EN: https://huggingface.co/ishiki-emo/mojicast-fugumt-ja-en-onnx
- Proyecto Mojicast: https://github.com/ishiki-emo/mojicast
- Proyecto Fugu-Machine Translator: https://staka.jp/wordpress/?p=413
