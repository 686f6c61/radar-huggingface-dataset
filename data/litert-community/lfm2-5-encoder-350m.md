# litert-community/LFM2.5-Encoder-350M

## Resumen

LFM2.5-Encoder-350M es un codificador bidireccional multilingue de 350 millones de parametros desarrollado por LiquidAI sobre la espina dorsal hibrida LFM2 (convoluciones cortas con compuerta mas atencion de consultas agrupadas). Esta ficha corresponde a la conversion a LiteRT (`.tflite`) publicada por la comunidad litert-community, pensada para inferencia totalmente offline en CPU de dispositivos moviles y de escritorio.

El modelo resuelve la necesidad de generar representaciones densas (embeddings) de frases y documentos, clasificacion con cabezales propios y prediccion de tokens enmascarados en 15 idiomas, sin depender de la nube. Su relevancia actual es que traslada a LiteRT una arquitectura encoder moderna con las mismas firmas de entrada y salida que la version original, con dos recetas de cuantizacion: int8 de rango dinamico (376 MB) y fp16 (713 MB).

El repositorio ocupa 3,7 GB e incluye el tokenizador estandar de Hugging Face (`tokenizer.json`). Las firmas de `encode` producen estados ocultos de dimension 1024 y la firma `mlm_128` devuelve logits de vocabulario de 65 536 clases. La licencia es lfm1.0, con categoria de proposito general en LiquidAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder bidireccional sobre backbone hibrido LFM2 (convoluciones cortas con compuerta + grouped-query attention) |
| Parametros totales | 350M (segun el nombre del modelo; no se detalla el recuento exacto) |
| Parametros activos | No procede (no es MoE) |
| Longitud de contexto | 64, 128, 256 y 512 tokens en las firmas `encode`; 128 en `mlm_128` |
| Tipos de cuantizacion | int8 de rango dinamico (lineales y embedding en int8, convoluciones en float) y fp16 con computo en float |
| Idiomas soportados | en, de, es, fr, it, nl, pl, pt, ar, hi, ja, ru, tr, vi, zh (15 idiomas) |
| Licencia | lfm1.0 (categoria `other`) |
| Formato de pesos | LiteRT `.tflite` (ficheros `_wi8fc.tflite` y `_fp16.tflite`) mas `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo es un encoder bidireccional construido sobre el backbone hibrido LFM2, que combina convoluciones cortas con compuerta y atencion de consultas agrupadas. La conversion a LiteRT mantiene formas estaticas con batch 1 y relleno a la derecha: `input_ids` y `attention_mask` en int32 de forma `[1, S]`, donde 1 indica token real y 0 relleno. Las posiciones de relleno se enmascaran por completo dentro del grafo, tanto en el camino convolucional como en la atencion, de modo que las salidas en posiciones validas no dependen del relleno posterior y coinciden bit a bit entre `encode_64`, `encode_128` y `encode_256` con la referencia PyTorch sin relleno.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la model card. Las firmas disponibles son `encode_64`, `encode_128`, `encode_256` y `encode_512`, que devuelven `last_hidden_state` en float32 de forma `[1, S, 1024]` con ceros en las posiciones de relleno, y `mlm_128`, que devuelve logits de LM enmascarado en float32 de forma `[1, 128, 65536]`.

## Capacidades

- Generacion de embeddings de frases con pooling de media sobre los estados del encoder en posiciones reales; el ejemplo oficial normaliza el vector resultante.
- Extraccion de caracteristicas (`feature-extraction`) para busqueda semantica, recuperacion y ranking por similitud coseno.
- Prediccion de tokens enmascarados (fill-mask) mediante la firma `mlm_128`, leyendo los logits en la posicion `[MASK]`.
- Clasificacion mediante cabezales propios entrenados sobre los estados ocultos de 1024 dimensiones.
- Capacidad multilingue en 15 idiomas (ingles, aleman, espanol, frances, italiano, neerlandes, polaco, portugues, arabe, hindi, japones, ruso, turco, vietnamita y chino).
- Inferencia completamente offline en CPU con el runtime de LiteRT y XNNPACK.
- Integracion en Android e iOS mediante las APIs `SignatureRunner` con los mismos nombres de firma; el tokenizador es el `tokenizer.json` estandar legible por los bindings de Rust, Swift y Kotlin.

## Casos de uso

- Busqueda semantica en aplicaciones moviles: el modelo genera embeddings normalizados de consultas y documentos con `encode_128` o `encode_256` en decenas de milisegundos en un iPhone 17 Pro (42 ms y 145 ms respectivamente en el ejemplo medido), lo que permite puntuar candidatos en local sin enviar texto a un servidor.
- Atencion al cliente sin conexion: el ejemplo oficial puntua preguntas contra respuestas candidatas por similitud coseno ("What is your refund policy?" frente a "Our refund policy allows 30 days"), escenario adecuado para ordenar articulos de ayuda en kioskos o aplicaciones de campo sin red.
- Deduplicacion y agrupacion de documentos: la coherencia bit a bit entre `encode_64`, `encode_128` y `encode_256` y la referencia PyTorch permite calcular hashes de similitud estables y comparar representaciones generadas en dispositivos distintos.
- Clasificacion de texto con cabezales ligeros: sobre los estados de 1024 dimensiones se puede entrenar un cabezal de clasificacion para moderacion, enrutado de tickets o etiquetado de idioma dentro de apps con restricciones de memoria.
- Autocompletado o correccion de texto: la firma `mlm_128` devuelve logits sobre 65 536 tokens en 44,7 ms en Apple M4 Max y 73 ms en iPhone 17 Pro, suficiente para sugerencias de token enmascarado en interfaces de escritura.
- Recuperacion documental en el borde en 15 idiomas: la cobertura multilingue permite indexar y consultar documentacion en ingles, aleman, espanol, frances, arabe, hindi, japones o chino con un unico modelo de 376 MB en int8.
- Canalizacion de procesamiento previo en escritorio: la version fp16 (713 MB) con computo en float sirve para reproducir resultados intermedios en PostgreSQL/ETL o en servidores de escritorio antes de comprimir a int8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, MTEB u otros) en la informacion disponible. La model card solo reporta latencias de inferencia en CPU con el fichero int8 (`wi8fc`):

| Dispositivo | Hilos | `encode_128` | `encode_512` | `mlm_128` |
|---|---|---|---|---|
| Apple M4 Max (macOS) | 8 | 36,5 ms | 111,2 ms | 44,7 ms |
| iPhone 17 Pro | 6 | 42 ms | 145 ms | 73 ms |

Las cifras de Mac son la mediana de 20 ejecuciones en caliente (`ai-edge-litert` 2.1.6, XNNPACK, maquina en reposo). Las de iPhone proceden de la comprobacion en dispositivo (API C de TFLite + SignatureRunner + XNNPACK) y son la ultima de tres mediciones consecutivas, no una mediana.

## Requisitos de hardware

- VRAM y memoria: el fichero int8 ocupa 376 MB y el fp16 713 MB; se solicita inferencia solo en CPU. En iPhone la carga del modelo tardo 1,48 s con un pico de huella de unos 1,65 GiB.
- GPUs o aceleradores probados: la model card solo reporta pruebas en CPU (Apple M4 Max con 8 hilos y iPhone 17 Pro con 6 hilos); no se publican datos de GPU.
- GPUs de consumo: no se proporcionan mediciones con tarjetas como RTX 4090; el modelo esta pensado para ejecutarse en CPU de moviles y escritorio.
- Opciones de despliegue: runtime de LiteRT (`ai-edge-litert` en Python, APIs `SignatureRunner` en Android e iOS) con XNNPACK; requisitos de instalacion `ai-edge-litert`, `numpy`, `tokenizers<1` y `huggingface_hub`.
- Latencia y throughput: 36,5 ms por llamada `encode_128` y 111,2 ms por `encode_512` en Apple M4 Max; 42 ms y 145 ms en iPhone 17 Pro. La primera inferencia tras la carga paga una preparacion de grafo de un solo uso (908 ms en Mac frente a 36,5 ms en regimen estable; en iPhone las tres mediciones consecutivas de `encode_128` fueron 102, 51 y 42 ms).
- Nota sobre fp16: la model card advierte de que el desempaquetado fp32 por firma de XNNPACK excede los limites de memoria de los iPhone, por lo que el fichero fp16 se recomienda solo para escritorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| litert-community/LFM2.5-Encoder-350M | 350M | 64-512 (firmas `encode`), 128 (`mlm_128`) | 15 | lfm1.0 | LiteRT `.tflite` (int8 y fp16) |
| litert-community/LFM2.5-Encoder-230M | 230M (segun el nombre) | no disponible | no disponible | no disponible | LiteRT `.tflite` |
| LiquidAI/LFM2.5-Encoder-350M | 350M | no disponible | 15 (segun esta model card) | lfm1.0 | no disponible (modelo base sin convertir) |

El modelo base LiquidAI/LFM2.5-Encoder-350M es la referencia sin cuantizar de la que deriva esta conversion, y el hermano menor litert-community/LFM2.5-Encoder-230M es la alternativa reducida para presupuestos de memoria mas ajustados. No hay datos de rendimiento comparativo publicados en la informacion disponible.

## Limitaciones y advertencias

- Riesgo de alucinacion: al ser un encoder con cabezal de LM enmascarado, la firma `mlm_128` solo predice tokens enmascarados; los logits no deben interpretarse como generacion libre de texto.
- Calidad de recuperacion: la model card advierte de que el pooling de media sobre los estados crudos es la representacion mas simple y que, para recuperacion con calidad, lo normal es entrenar un cabezal de pooling o ajustar el modelo con pares propios.
- Formas estaticas: todas las firmas aceptan batch 1 y formas estaticas rellenas a la derecha; no hay soporte documentado de lotes mayores ni de longitudes distintas de 64, 128, 256 y 512.
- Largo secuencia en `mlm_128`: la prediccion enmascarada esta limitada a 128 tokens.
- Memoria en moviles con fp16: la receta fp16 supera los limites de memoria de iPhone por el desempaquetado fp32 por firma de XNNPACK.
- Latencia de arranque: la primera inferencia tras cargar el modelo puede ser aproximadamente 25 veces mas lenta que el regimen estable (908 ms frente a 36,5 ms en Mac).
- Licencia: lfm1.0 (categoria `other`), por lo que conviene revisar las condiciones y restricciones comerciales del texto de `LICENSE` antes de uso en produccion.
- Sesgos: no se documentan sesgos conocidos ni analisis de seguridad en la informacion disponible.

## Enlaces

- Repositorio LiteRT en Hugging Face: https://huggingface.co/litert-community/LFM2.5-Encoder-350M
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-Encoder-350M
- Hermano menor (230M): https://huggingface.co/litert-community/LFM2.5-Encoder-230M
- Licencia en el repositorio: https://huggingface.co/litert-community/LFM2.5-Encoder-350M/blob/main/LICENSE
