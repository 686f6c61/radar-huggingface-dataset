# linhuang1212/Jewelry-SLM-zh-RoBERTa-102M

## Resumen

Jewelry-SLM-zh-RoBERTa-102M es un modelo de lenguaje pequeno (SLM) de doble cabeza desarrollado por el usuario linhuang1212 y publicado en Hugging Face bajo licencia Apache-2.0. Se construye sobre el encoder chino `hfl/chinese-roberta-wwm-ext` (102,09 M de parametros) y esta disenado para actuar como guardia de entrada en CPU y etiquetador de jerga del sector de la joyeria, situandose delante de agentes basados en LLM en la nube.

El modelo resuelve dos problemas concretos de un ERP de joyeria: por un lado, enruta la intencion del usuario entre 12 clases de negocio y reduce dinamicamente el catalogo de herramientas disponibles (de 36+ a unas 4,45 de media, un ahorro del 87,65 % de tokens de esquema en el primer turno); por otro, extrae slots a nivel de caracter con 23 etiquetas BIO para jerga de joyeria en chino, incluyendo numeros y unidades sin espacios.

Su relevancia radica en la eficiencia: con cuantizacion INT8 el paquete ONNX ocupa 99,64 MB y la inferencia en CPU pura tiene una latencia mediana de 30,16 ms (p95 de 67,46 ms) con 4 hilos, sin necesidad de GPU ni de PyTorch en tiempo de ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa, WordPiece a nivel de caracter) con doble cabeza: Head A (MLP sobre CLS y mean-pooling) para enrutado de intencion y Head B (lineal por token) para etiquetado BIO |
| Parametros totales | 102.094.371 (102,09 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo se evalua con frases cortas de joyeria; no se declara ventana maxima) |
| Tipos de cuantizacion | INT8 (paquete ONNX `onnx/jewelry_slm_int8.onnx`); pesos originales en FP16 |
| Idiomas soportados | chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors, FP16, 194,75 MB) y ONNX (INT8, 99,64 MB) |

## Arquitectura y entrenamiento

El modelo parte de `hfl/chinese-roberta-wwm-ext`, un encoder RoBERTa con tokenizacion WordPiece a nivel de caracter y un vocabulario de aproximadamente 21.000 tokens. Sobre ese encoder se anaden dos cabezas: Head A combina la representacion CLS con mean-pooling mediante un MLP para clasificar 12 clases de intencion de negocio y decidir si se debe enviar cero herramientas al LLM (interceptacion de seguimientos huerfanos sin contexto); Head B es una capa lineal por token que predice 23 etiquetas BIO para extraccion de slots de joyeria. Ademas, admite un ancla de contexto firmada por el servidor (`@CTX_DOM=<dominio leido verificado>`) que permite heredar el dominio de negocio en seguimientos como "y anteayer?".

El entrenamiento se realizo integramente con datos sinteticos generados por codigo: 16.270 ejemplos de entrenamiento y 1.709 de calibracion, sin registros de produccion ni datos reales de comercios. Se aplico regularizacion de consistencia R-Drop de doble canal. El autor justifica la eleccion de WordPiece a nivel de caracter frente a alternativas con vocabularios modernos de 2026 (por ejemplo, ModernBERT) por dos motivos medidos en un control experimental con cuatro bases: el vocabulario de 152.000 tokens del Byte-BPE de LLM supone una expansion de la tabla de embeddings de 116,7 M de parametros (51,3 % del total) y un empaquetado de 217,7 MB en INT8, ademas de un 11,9 % mas de conflictos de union de fronteras entre entidades (5,93 % frente a 0,50 % con WordPiece a nivel de caracter).

## Capacidades

- Clasificacion de intencion en 12 clases de negocio para un ERP de joyeria (consulta de inventario, ventas, etc.).
- Enrutado de herramientas (tool-router): selecciona de forma dinamica un subconjunto de herramientas candidatas dentro de un catalogo de 36+, con una media de 4,45 por consulta.
- Interceptacion de seguimientos huerfanos: detecta mensajes como "y anteayer?" en una ventana sin contexto y devuelve cero herramientas para que el LLM solicite aclaracion.
- Herencia de dominio mediante ancla de contexto firmada por el servidor (`@CTX_DOM`).
- Extraccion de slots a nivel de caracter con 23 etiquetas BIO para jerga de joyeria en chino: oro solido, oro de 18K, platino Pt950, diamantes con las 4C, gemas de color, jadeita, perlas, codigos SKU sin espacios, lotes en varias lineas de WeChat y abreviaturas sin unidades.
- Inferencia en CPU pura sin PyTorch ni la libreria Rust de tokenizacion (`tokenizers`), usando solo `numpy` y `onnxruntime`.
- Reentrenamiento facil del cabezal de enrutado con `model.replace_router_head([...])` mediante `trust_remote_code=True`.
- No dispone de generacion de texto libre, vision, audio ni modo de razonamiento: es un modelo discriminativo de extraccion y clasificacion.

## Casos de uso

- Enrutado previo a un LLM en la nube: se ejecuta en CPU local antes de enviar la peticion y recorta el esquema de herramientas de 36+ a unas 5 candidatas, con una reduccion medida del 87,65 % de tokens de entrada en el primer turno.
- Proteccion contra seguimientos huerfanos: cuando un dependiente escribe "y anteayer?" en una ventana en blanco, el modelo intercepta con cero herramientas y obliga al LLM a pedir aclaracion en lugar de adivinar.
- Extraccion de slots en pedidos de joyeria en chino con numeros y unidades pegados: por ejemplo, "古法泥鳅背 53.5# 宽6.5 重31.2 3只", donde recupera cada entidad con su frontera exacta.
- Procesado de listas mayoristas multilinea de WeChat: con 23 etiquetas BIO cubre lotes de varios articulos en un mismo mensaje, con ruido de homofonos, para generar registros estructurados en el ERP.
- Normalizacion de fichas de diamante y gema de color: extrae 4C, color, claridad, corte, fluorescencia y tipo de metal de frases compactas sin prefijo de metal precioso.
- Microfijacion de cabezal de enrutado por cliente: usando `replace_router_head` el integrador conserva el encoder y el extractor de slots y ajusta en unos 30 segundos su propio cabezal de 12 clases con el catalogo de herramientas propio.
- Despliegue en entornos ERP de bajo recurso o multiinquilino: al ocupar 99,64 MB en ONNX INT8 y ejecutarse en CPU con 30,16 ms de mediana, cabe en servidores sin GPU o en contenedores de un solo hilo por inquilino.

## Benchmarks y rendimiento

Los datos proceden del banco publico de 240 elementos con 0,0 % de solapamiento con el entrenamiento, repartidos en cinco pistas.

| Metrica | Valor |
|---|---|
| Top-1 de enrutado de intencion (240 preguntas) | 99,58 % |
| Seguridad del menu de herramientas en el primer paso | 99,58 % |
| Numero medio de herramientas montadas (catalogo de 36) | 4,45 / 36 (ahorro del 87,65 %) |
| Micro-F1 exacta de fronteras en 11 clases de slots | 95,04 % |
| Recall de solapamiento sobre 838 slots | 100,00 % |
| Latencia en CPU pura (p50 / p95, 4 hilos) | 30,16 ms / 67,46 ms |

| Pista del banco publico | Elementos | Top-1 | Top-3 | Seguridad del menu |
|---|---|---|---|---|
| 1. Oro solido, jerga de Shuibei y SKU sin espacio | 48 | 100,00 % | 100,00 % | 100,00 % |
| 2. Diamante 18K/Pt950 4C, gemas, jadeita y perla | 48 | 100,00 % | 100,00 % | 100,00 % |
| 3. Cotizacion por lotes multilinea en WeChat y ruido de homofonos | 40 | 100,00 % | 100,00 % | 100,00 % |
| 4. Ancla de contexto multiturno frente a guardia de cero herramientas | 44 | 97,73 % | 97,73 % | 97,73 % |
| 5. Abreviaturas sin unidad, jadeita pura, trade-in y rechazo OOD | 60 | 100,00 % | 100,00 % | 100,00 % |

## Requisitos de hardware

- Inferencia en CPU: el paquete ONNX INT8 ocupa 99,64 MB y requiere solo `numpy` y `onnxruntime`.
- GPU dedicada: no necesaria; el modelo esta pensado para ejecucion en CPU. Requisitos de VRAM para GPU no disponibles.
- GPU de consumo: cabe en cualquier equipo con CPU comercial; no se documenta perfil de VRAM en GPU.
- Despliegue: runtime propio en el repositorio (`jewelry_slm_cpu_runtime.py`) sobre ONNX Runtime para inferencia en CPU, y Transformers con `trust_remote_code=True` para fine-tuning del cabezal de enrutado.
- Latencia: mediana de 30,16 ms y p95 de 67,46 ms con 4 hilos en CPU pura (paquete INT8).
- Throughput: no disponible.
- Alternativa de mayor rendimiento: el modelo hermano de 23,97 M (BAAI/bge-small-zh-v1.5) alcanza 5,84 ms de mediana y 11,91 ms de p95 con 23,95 MB en INT8.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Top-1 de enrutado | Micro-F1 de slots | Latencia p50 (CPU, 4 hilos) | Licencia |
|---|---|---|---|---|---|---|---|
| Jewelry-SLM-zh-RoBERTa-102M | hfl/chinese-roberta-wwm-ext | 102,09 M | no disponible | 99,58 % (240 preguntas) | 95,04 % | 30,16 ms | Apache-2.0 |
| Jewelry-SLM-zh-BGE-Small-24M | BAAI/bge-small-zh-v1.5 | 23,97 M | no disponible | 99,17 % (240 preguntas) | 88,99 % | 5,84 ms | MIT |

No se dispone de resultados publicados de otros modelos comparables de enrutado y extraccion de slots para joyeria en chino; los datos anteriores corresponden al mismo autor y al mismo banco publico.

## Limitaciones y advertencias

- El modelo solo procesa chino (zh); no cubre otros idiomas.
- Es un encoder discriminativo: no genera texto ni mantiene conversacion; las cabezas producen 12 clases de intencion y 23 etiquetas BIO.
- Los pesos se entrenaron con datos 100 % sinteticos y sin registros reales; el rendimiento sobre jerga no vista o dialectos no cubiertos por el generador no esta garantizado.
- La longitud de contexto no se declara; la evaluacion se realizo con frases cortas de joyeria, por lo que el comportamiento con entradas largas no esta documentado.
- Depende de codigo personalizado: cargar los pesos en Transformers requiere `trust_remote_code=True`, de modo que hay que revisar y fijar la revision del repositorio antes de usarlo en produccion.
- La licencia Apache-2.0 permite uso comercial con aviso de licencia, pero conviene verificar aparte la licencia del modelo base `hfl/chinese-roberta-wwm-ext`, al que el autor atribuye Apache-2.0.
- Los seguimientos huerfanos dependen de recibir un ancla de contexto firmada por el servidor; sin ella el modelo devuelve cero herramientas y el agente debe preguntar, lo que anade un turno.
- Riesgo de alucinacion bajo: el modelo no genera texto, pero una clasificacion de intencion errónea puede llevar a un LLM aguas abajo a invocar la herramienta equivocada; el paso de seguridad del menu de herramientas ronda el 99,58 % en el banco publico y no es del 100 %.
- No se han publicado datos de sesgo linguistico ni de robustez frente a entradas maliciosas o adversarias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/linhuang1212/Jewelry-SLM-zh-RoBERTa-102M
- Playground en linea (Space): https://huggingface.co/spaces/linhuang1212/Jewelry-SLM-zh-Playground
- Modelo hermano ultrarrapido de 24 M (BGE-Small): https://huggingface.co/linhuang1212/Jewelry-SLM-zh-BGE-Small-24M
- Modelo base: https://huggingface.co/hfl/chinese-roberta-wwm-ext
