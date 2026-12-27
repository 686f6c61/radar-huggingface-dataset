# litert-community/LFM2.5-Encoder-230M

## Resumen

LFM2.5-Encoder-230M es un encoder bidireccional multilingue de 230 millones de parametros desarrollado por LiquidAI sobre la columna vertebral hibrida LFM2, y esta ficha describe la conversion a LiteRT (`.tflite`) publicada por la comunidad `litert-community` para inferencia en dispositivo. El modelo original esta pensado para generar representaciones vectoriales (embeddings), recuperacion de informacion, cabezas de clasificacion y prediccion de tokens enmascarados, con un vocabulario de 65.536 tokens y una dimension de estado oculto de 1024.

La version distribuida aqui es un artefacto cuantizado orientado a movil y escritorio: incluye un archivo int8 de rango dinamico (246 MB) y uno fp16 (463 MB), ambos con firmas de formas estaticas batch-1 y longitud fija de 64, 128, 256 y 512 tokens. Su relevancia actual radica en que permite ejecutar un encoder multilingue de 15 idiomas completamente offline sobre CPU, sin GPU ni conexion, con latencias de decenas de milisegundos en un iPhone 17 Pro o un Apple M4 Max.

Es el hermano ligero del LFM2.5-Encoder-350M, enfocado en presupuestos de memoria y latencia mas ajustados. El pipeline declarado es `feature-extraction` y el repo ocupa 2,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder bidireccional sobre backbone hibrido LFM2 (convoluciones cortas con compuerta + atencion grouped-query) |
| Parametros totales | 230M (aproximadamente, segun el nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (firmas estaticas `encode_64`, `encode_128`, `encode_256`, `encode_512`; `mlm_128` limitada a 128) |
| Tipos de cuantizacion | int8 de rango dinamico (`wi8fc`: lineales y embedding en int8, convoluciones en float; 246 MB) y fp16 (463 MB) |
| Idiomas soportados | en, de, es, fr, it, nl, pl, pt, ar, hi, ja, ru, tr, vi, zh (15 idiomas) |
| Licencia | other (`lfm1.0`) |
| Formato de pesos | `.tflite` (LiteRT); tokenizador en `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura hibrida LFM2 combinada con un encoder bidireccional. Incluye convoluciones cortas con compuerta y atencion grouped-query, lo que reduce coste computacional y memoria frente a un transformer puro de igual tamano. La dimension de estado oculto es 1024 y el vocabulario de 65.536 tokens, con logits de `mlm_128` de forma `[1, 128, 65536]`.

La conversion a LiteRT anade un detalle tecnico relevante: las posiciones de relleno se enmascaran de forma completa dentro del grafo, tanto en la rama de convoluciones como en la de atencion, de modo que la salida en posiciones validas no depende del padding posterior. Las firmas `encode_64`, `encode_128` y `encode_256` coinciden bit a bit para la misma frase y con la referencia de PyTorch sin padding. Todas las firmas aceptan formas estaticas batch-1 con `input_ids` int32 `[1, S]` y `attention_mask` int32 `[1, S]` (1 = token real, 0 = pad). No se han publicado en la informacion disponible datos sobre volumen de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de embeddings de frase y documento: salida `last_hidden_state` float32 `[1, S, 1024]`, con pooling de media sobre los tokens reales para obtener un vector normalizado.
- Recuperacion y ranking por similitud semantica (busqueda semantica, RAG en dispositivo).
- Prediccion de token enmascarado (masked-LM) mediante la firma `mlm_128`, leyendo los logits en la posicion `[MASK]`.
- Cabezas de clasificacion: representaciones reutilizables para clasificacion de texto, etiquetado y reranking.
- Multilingue en 15 idiomas: ingles, aleman, espanol, frances, italiano, neerlandes, polaco, portugues, arabe, hindi, japones, ruso, turco, vietnamita y chino.
- Inferencia completamente offline sobre CPU, con ejecucion en movil y escritorio.
- Soporte de tool calling / function calling: no disponible (es un encoder, no un modelo generativo).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Busqueda semantica en aplicaciones moviles sin conexion: el modelo indexa y consulta documentos localmente con la firma `encode_128` o `encode_256`, evitando enviar texto del usuario a la nube y funcionando en un iPhone 17 Pro a unos 27 ms por codificacion.
- RAG en el borde para asistentes de privacidad: los fragmentos de base de conocimiento se codifican con `encode_512` (93 ms en iPhone) y se recuperan por producto escalar frente a la consulta, sin GPU ni servidor.
- Enrutamiento y deteccion de intenciones en dispositivos: mediante una cabeza de clasificacion entrenada sobre los estados del encoder, se clasifica cada turno entrante en el propio telefono antes de decidir si requiere una llamada a un modelo mayor en la nube.
- Moderacion y clasificacion de contenido multilingue en el cliente: las representaciones en 15 idiomas permiten detectar spam, toxicidad o idioma en el terminal, con una latencia interior a 50 ms.
- Deduplicacion y agrupacion de tickets de soporte: se codifican las entradas de un sistema de ticketing y se agrupan por similitud coseno para detectar duplicados en entornos sin conectividad o con requisitos de residencia de datos.
- Relleno de huecos (`[MASK]`) en herramientas editoriales o de autocompletado: la firma `mlm_128` devuelve logits sobre un vocabulario de 65.536 tokens para sugerir la palabra enmascarada en una plantilla de 128 tokens como maximo.
- Filtrado de candidatos en pipelines de busqueda: como primera etapa de reranking barata, `encode_64` (28,1 ms en M4 Max con 8 hilos) reduce un conjunto de candidatos antes de pasar a un reranker de mayor coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos de rendimiento publicados son mediciones de latencia en CPU con el archivo int8 (`wi8fc`):

| Dispositivo | Hilos | `encode_128` | `encode_512` | `mlm_128` |
|---|---|---|---|---|
| Apple M4 Max (macOS) | 8 | 28,1 ms | 87,4 ms | 36,2 ms |
| iPhone 17 Pro | 6 | 27 ms | 93 ms | 47 ms |

Las cifras de Mac son la mediana de 20 ejecuciones en caliente con `ai-edge-litert` 2.1.6 y XNNPACK. Las de iPhone proceden de la comprobacion en dispositivo con la API C de TFLite, SignatureRunner y XNNPACK, y corresponden a la ultima de tres mediciones consecutivas. Se documenta una penalizacion de primera llamada: 592 ms en Mac frente a 28,1 ms en regimen estable, y en iPhone mediciones consecutivas de 43, 29 y 27 ms para `encode_128`.

## Requisitos de hardware

- VRAM/peso en disco: 246 MB para el archivo int8 de rango dinamico y 463 MB para el fp16. El repo completo ocupa 2,2 GB.
- Ejecucion en CPU: las mediciones publicadas son solo CPU (Apple M4 Max y iPhone 17 Pro con XNNPACK), por lo que no se requiere GPU.
- GPU recomendadas: no disponible; no hay datos de ejecucion en GPU en la informacion proporcionada.
- Cabe en hardware de consumo: si, incluso en moviles de gama alta (iPhone 17 Pro) y en cualquier portatil o equipo de escritorio, con 1 GB de RAM disponible de sobra para el archivo int8.
- Opciones de despliegue: LiteRT (`ai-edge-litert` en Python, runtime de LiteRT con SignatureRunner en Android e iOS), con enlaces `tokenizers` de Rust, Swift y Kotlin para leer `tokenizer.json`. No hay soporte documentado para vLLM, Ollama, llama.cpp ni TGI, ya que no es un modelo generativo en formato GGUF.
- Consideracion de memoria en movil: el archivo fp16 descomprime fp32 por firma en XNNPACK y supera los limites de memoria de iPhone, por lo que en iOS solo recomienda el archivo int8.
- Latencia: entre 27 y 93 ms por codificacion en CPU movil y de escritorio, segun la longitud de secuencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / despliegue | Rendimiento publicado |
|---|---|---|---|---|---|---|
| litert-community/LFM2.5-Encoder-230M | 230M | 512 tokens (firmas estaticas) | 15 | other (lfm1.0) | `.tflite` LiteRT, on-device CPU | 27-93 ms por encode en iPhone 17 Pro / M4 Max |
| litert-community/LFM2.5-Encoder-350M | 350M | no disponible | no disponible | no disponible | `.tflite` LiteRT | no disponible en esta ficha |
| LiquidAI/LFM2.5-Encoder-230M | 230M | no disponible | 15 (segun model card base) | lfm1.0 | pesos no especificados (base PyTorch) | no disponible en esta ficha |

La comparativa con modelos de terceros de la misma categoria (encoders multilingues de ~200-300M para embeddings) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Las firmas de LiteRT exigen batch-1 y formas estaticas: una secuencia que supere `--seq-len` provoca error y hay que truncar previamente. Las longitudes disponibles son 64, 128, 256 y 512.
- La prediccion de token enmascarado (`mlm_128`) esta limitada a 128 tokens de longitud de secuencia.
- El pooling de media sobre los estados brutos es la representacion mas simple; la propia model card advierte de que para recuperacion con calidad real conviene entrenar una cabeza de pooling o ajustar finamente el modelo con pares propios.
- No es un modelo generativo: no genera texto libre, no hace tool calling ni razonamiento multi-paso.
- Riesgo de alucinacion: no aplica como modelo generativo, pero si existe el riesgo de falsos positivos o negativos en recuperacion y clasificacion si las representaciones no se ajustan al dominio.
- La cuantizacion int8 de rango dinamico mantiene las convoluciones en float y cuantiza lineales y embedding; no hay datos publicados de la degradacion de calidad frente al modelo base.
- El archivo fp16 no es adecuado para iPhone segun la propia model card.
- Licencia `lfm1.0` bajo etiqueta `license: other`: las condiciones de uso comercial no se detallan en la informacion disponible y deben revisarse en el archivo `LICENSE` del repo antes de desplegar en produccion.
- La primera inferencia tras cargar el grafo paga una preparacion unica de unos 592 ms en Mac; hay que presupuestarlo en aplicaciones interactivas.
- Sesgos conocidos: no se han publicado analisis de sesgos en la informacion disponible.

## Enlaces

- [litert-community/LFM2.5-Encoder-230M en Hugging Face](https://huggingface.co/litert-community/LFM2.5-Encoder-230M)
- [LiquidAI/LFM2.5-Encoder-230M (modelo base)](https://huggingface.co/LiquidAI/LFM2.5-Encoder-230M)
- [litert-community/LFM2.5-Encoder-350M (hermano de mayor tamano)](https://huggingface.co/litert-community/LFM2.5-Encoder-350M)
- Licencia: archivo `LICENSE` del repositorio (licencia `lfm1.0`, enlace declarado en la model card)
