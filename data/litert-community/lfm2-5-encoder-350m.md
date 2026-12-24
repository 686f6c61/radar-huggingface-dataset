# litert-community/LFM2.5-Encoder-350M

## Resumen

LFM2.5-Encoder-350M es un encoder bidireccional multilingue de 350 millones de parametros desarrollado por LiquidAI sobre el backbone hibrido LFM2. En esta ficha se analiza la conversion a LiteRT (`.tflite`) realizada por la comunidad `litert-community`, orientada a inferencia on-device en CPU, sin GPU ni conexion a internet. El modelo cubre 15 idiomas y sirve para extraccion de caracteristicas (embeddings), recuperacion de informacion, cabezales de clasificacion y prediccion de tokens enmascarados.

La relevancia de esta version reside en el empaquetado: dos ficheros `.tflite` (int8 dynamic-range de 376 MB y fp16 de 713 MB) con firmas estaticas de batch 1, que permiten ejecutar un encoder multilingue de calidad en movil y escritorio. Las mediciones publicadas por el autor situan `encode_128` en 36,5 ms en un Apple M4 Max con 8 hilos y en 42 ms en un iPhone 17 Pro con 6 hilos.

El modelo base pertenece a la familia LFM2.5 de LiquidAI y se distribuye bajo licencia lfm1.0 (categorizada como `other` en Hugging Face), con lo que el uso comercial queda sujeto a los terminos de dicha licencia y no a una licencia permisiva estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder bidireccional sobre backbone hibrido LFM2 (convoluciones cortas con compuerta + atencion grouped-query) |
| Parametros totales | 350 millones (segun el nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 64, 128, 256 y 512 tokens como firmas estaticas de entrada (batch 1, padding a la derecha) |
| Tipos de cuantizacion | int8 dynamic-range (lineales y embedding en int8, convoluciones en float, 376 MB) y fp16 con computo en float (713 MB) |
| Idiomas soportados | 15: en, de, es, fr, it, nl, pl, pt, ar, hi, ja, ru, tr, vi, zh |
| Licencia | lfm1.0 (etiqueta `other` en Hugging Face) |
| Formato de pesos | TFLite (`.tflite`) con LiteRT; tokenizer en `tokenizer.json` de Hugging Face |
| Dimension del embedding | 1024 (salida `last_hidden_state` de forma `[1, S, 1024]`, en float32) |
| Tarea (pipeline) | feature-extraction (tambien fill-mask mediante la firma `mlm_128`) |
| Tamanio del repositorio | 3,7 GB |
| Firmas disponibles | `encode_64`, `encode_128`, `encode_256`, `encode_512`, `mlm_128` |

## Arquitectura y entrenamiento

El modelo es un encoder bidireccional construido sobre el backbone hibrido LFM2, que combina convoluciones cortas con compuerta (gated short-convolutions) y atencion grouped-query. La variante "Encoder" adapta ese backbone a tareas de comprension bidireccional, en lugar de la generacion autorregresiva propia de los modelos LFM2. La salida del encoder tiene 1024 dimensiones por token.

Todos los detalles de inferencia publicados en esta ficha son relativos a la conversion a LiteRT, no al entrenamiento. Las firmas de entrada son estaticas y de batch 1: `input_ids` int32 `[1, S]` y `attention_mask` int32 `[1, S]` (1 = token real, 0 = padding). Las posiciones de padding se enmascaran completamente dentro del grafo, tanto en la ruta de convolucion como en la de atencion, de modo que la salida en posiciones validas no depende de cuanto padding siga y las firmas `encode_64`, `encode_128` y `encode_256` coinciden bit a bit en la misma frase y con la referencia de PyTorch sin padding. La conversion del modelo base fue realizada por el autor (relacion `quantized` con `LiquidAI/LFM2.5-Encoder-350M`).

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre si se aplico RLHF, DPO o ajuste supervisado, porque la model card de esta conversion no los incluye.

## Capacidades

- Generacion de embeddings de frases y documentos: `last_hidden_state` de forma `[1, S, 1024]` en float32, con pooling por media sobre los tokens reales y normalizacion L2.
- Recuperacion de informacion y busqueda semantica mediante similitud coseno entre vectores.
- Clasificacion mediante cabezales entrenados sobre las representaciones del encoder.
- Prediccion de tokens enmascarados (fill-mask) a traves de la firma `mlm_128`, que devuelve logits de forma `[1, 128, 65536]` en float32.
- Multilingue en 15 idiomas (en, de, es, fr, it, nl, pl, pt, ar, hi, ja, ru, tr, vi, zh).
- Ejecucion completamente offline en CPU, sin GPU, gracias a LiteRT y XNNPACK.
- Integracion en Android e iOS mediante las APIs `SignatureRunner` del runtime LiteRT, con el tokenizer estandar `tokenizer.json` (bindings en Rust, Swift y Kotlin).

No se documentan capacidades de generacion de texto libre, tool calling, uso de agentes, vision ni audio; el pipeline declarado es feature-extraction.

## Casos de uso

- Busqueda semantica y FAQ on-device: el modelo embebe la consulta del usuario y el catalogo de preguntas frecuentes en local y los ordena por similitud coseno. El ejemplo del autor (`refund policy` frente a tres candidatos) obtiene puntuaciones de 0,604, 0,579 y 0,570, lo que permite funcionar sin conexion en una app movil.
- Deduplicacion y agrupacion de documentos: al generar un vector de 1024 dimensiones por texto, se pueden detectar duplicados o clústeres tematicos sobre cientos de miles de entradas en dispositivos de escritorio con CPU.
- Clasificacion de tickets o correos con un cabezal entrenado: se congela el encoder LiteRT y se entrena una capa lineal sobre sus representaciones para etiquetar soporte, facturacion o incidencias en aplicaciones locales.
- Reranking ligero en pipelines RAG: el modelo puede reordenar los candidatos devueltos por un retrieval previo (BM25 o un indice ANN) ejecutando `encode_128` o `encode_256` en milisegundos por llamada, sin salir del dispositivo.
- Moderation y etiquetado semantico en el borde: con la firma `mlm_128` se pueden rellenar tokens enmascarados para autocompletar plantillas, normalizar entidades o detectar anomalias textuales en dispositivos sin servidor.
- Indexacion offline en aplicaciones de notas, archivos o correo: permite construir y consultar un indice vectorial en el propio telefono, lo que evita enviar contenido sensible a la nube; con `encode_512` a 145 ms por documento en iPhone 17 Pro, el coste es asumible para lotes moderados.
- Procesamiento multilingue en el borde: una app de traduccion o asistencia puede codificar en 15 idiomas y comparar frases entre idiomas mediante vectores normalizados, sin modelos adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, MTEB u otros) en la informacion disponible. La model card unicamente publica mediciones de latencia y memoria en CPU para los ficheros int8 (`wi8fc`):

| Dispositivo | Hilos | `encode_128` | `encode_512` | `mlm_128` |
|---|---|---|---|---|
| Apple M4 Max (macOS) | 8 | 36,5 ms | 111,2 ms | 44,7 ms |
| iPhone 17 Pro | 6 | 42 ms | 145 ms | 73 ms |

Mediciones de primera llamada y memoria declaradas por el autor:

| Metrica | Valor |
|---|---|
| Primera llamada en Mac (preparacion de grafo) | 908 ms (frente a 36,5 ms en regimen estacionario) |
| Tres `encode_128` consecutivos en iPhone | 102, 51 y 42 ms |
| Tres `encode_512` consecutivos en iPhone | 229, 152 y 145 ms |
| Tiempo de carga del modelo en iPhone | 1,48 s |
| Huella maxima de memoria en iPhone | aproximadamente 1,65 GiB |

Las cifras de Mac corresponden a la mediana de 20 ejecuciones en caliente con `ai-edge-litert` 2.1.6 y XNNPACK; las de iPhone proceden de la comprobacion en dispositivo (TFLite C API + SignatureRunner + XNNPACK) y son la ultima de tres mediciones consecutivas, no una mediana.

## Requisitos de hardware

- VRAM estimada: no aplica (inferencia en CPU con LiteRT y XNNPACK); la model card no documenta ruta GPU.
- Memoria declarada por el autor: huella maxima de aproximadamente 1,65 GiB en iPhone para el fichero int8.
- Tamano de fichero: 376 MB para `LFM2.5-Encoder-350M_wi8fc.tflite` (int8 dynamic-range, objetivo movil y escritorio) y 713 MB para `LFM2.5-Encoder-350M_fp16.tflite` (objetivo escritorio; segun el autor, el desempaquetado fp32 por firma de XNNPACK supera los limites de memoria del iPhone).
- GPU recomendadas: no disponibles; el modelo esta disenado para ejecucion en CPU.
- Compatibilidad consumer: si, en CPU de movil y escritorio; el objetivo declarado incluye moviles y ordenadores de consumo.
- Opciones de despliegue: LiteRT (`ai-edge-litert` en Python y runtime LiteRT con SignatureRunner en Android e iOS). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: `encode_128` en 36,5 ms (M4 Max, 8 hilos) y 42 ms (iPhone 17 Pro, 6 hilos); `encode_512` en 111,2 ms y 145 ms respectivamente; `mlm_128` en 44,7 ms y 73 ms. No se publica throughput agregado en textos por segundo.
- Advertencia de latencia: la primera inferencia tras la carga paga una preparacion de grafo de 908 ms en Mac; conviene no medir ni servir peticiones en esa primera llamada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Formato / runtime | Licencia | Notas de rendimiento |
|---|---|---|---|---|---|---|
| litert-community/LFM2.5-Encoder-350M (esta ficha) | 350 M | 64/128/256/512 tokens (firmas estaticas) | 15 | TFLite / LiteRT (CPU) | lfm1.0 | `encode_128`: 36,5 ms en M4 Max; 42 ms en iPhone 17 Pro |
| litert-community/LFM2.5-Encoder-230M | 230 M | no disponible en esta ficha | no disponible en esta ficha | TFLite / LiteRT | lfm1.0 | Hermano menor del mismo autor; sin cifras en la informacion disponible |
| LiquidAI/LFM2.5-Encoder-350M (modelo base) | 350 M | no disponible en esta ficha | 15 | PyTorch (referencia) | lfm1.0 | Sin datos de latencia en la informacion disponible |

Otros modelos comparables de la categoria de encoders multilingues de ~300 M no aparecen en la informacion proporcionada; no disponible.

## Limitaciones y advertencias

- Uso comercial restringido: la licencia es `lfm1.0` (marcada como `other` en Hugging Face). No es una licencia permisiva estandar; antes de desplegar en produccion hay que revisar el fichero LICENSE del repositorio.
- Embeddings sin ajuste: el autor advierte de que la media de las representaciones crudas del encoder es la representacion mas sencilla y es la que produce los resultados del ejemplo (similitudes de alrededor de 0,57-0,60, poco separadas). Para recuperacion con calidad real recomienda entrenar una cabeza de pooling o ajustar con pares propios.
- Formas estaticas y batch 1: todas las firmas aceptan exactamente un texto de longitud `S` (64, 128, 256 o 512) con padding a la derecha y `attention_mask` en int32. No hay firma para lotes mayores ni para longitudes arbitrarias; procesar un lote exige invocar la firma una vez por elemento.
- Longitud maxima de 512 tokens: los documentos mas largos deben trocearse, lo que puede degradar la recuperacion de contexto largo.
- Coste de la primera llamada: 908 ms de preparacion de grafo en Mac y 1,48 s de carga en iPhone; en un servidor o en una app con arranques frecuentes esto supone una penalizacion apreciable.
- Limite de memoria en iPhone para fp16: el autor documenta que el desempaquetado fp32 por firma de XNNPACK supera los limites de memoria del iPhone, por lo que en moviles conviene usar el fichero int8.
- Riesgo de alucinacion: no aplica en el sentido generativo (el modelo no produce texto libre), pero la prediccion de tokens enmascarados (`mlm_128`) y cualquier cabezal de clasificacion entrenado encima pueden producir etiquetas o tokens incorrectos con alta confianza; han de validarse en el dominio de uso.
- Sesgos: no se documenta nada en la model card sobre sesgos por idioma, genero o dominio; al cubrir 15 idiomas con un unico modelo y sin datos de evaluacion publicados, la calidad puede variar de forma notable entre idiomas.
- Sin benchmarks academicos publicados: no hay evidencia en la informacion disponible sobre MTEB, MMLU ni tareas de recuperacion estandar, por lo que no se puede comparar el rendimiento semantico con otras alternativas.
- Idiomas: aunque se declaran 15, la model card no detalla el equilibrio del entrenamiento por idioma ni la cobertura de variantes regionales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/litert-community/LFM2.5-Encoder-350M
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-Encoder-350M
- Hermano menor: https://huggingface.co/litert-community/LFM2.5-Encoder-230M
- Licencia (fichero LICENSE del repositorio): https://huggingface.co/litert-community/LFM2.5-Encoder-350M/blob/main/LICENSE
