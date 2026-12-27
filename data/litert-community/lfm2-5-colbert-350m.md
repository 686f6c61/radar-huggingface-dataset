# litert-community/LFM2.5-ColBERT-350M

## Resumen

LFM2.5-ColBERT-350M es un modelo retriever de interaccion tardia (late interaction) basado en ColBERT, desarrollado originalmente por LiquidAI y aqui convertido por la comunidad litert-community al formato LiteRT (`.tflite`) para ejecucion en dispositivo (on-device). A diferencia de un bi-encoder denso clasico, emite un vector L2-normalizado de 128 dimensiones por cada token de la entrada, y la relevancia documento-consulta se calcula con MaxSim sobre todos los vectores en lugar de con una unica similitud coseno.

El modelo resuelve el problema de la busqueda semantica en entornos con poca memoria y sin GPU: la variante cuantizada int8 ocupa 370 MB y el repo completo 4.1 GB, con un backbone de 350M de parametros derivado de la familia LFM2.5 (arquitectura "liquid" de LiquidAI, con convoluciones cortas que en esta exportacion tienen kernel 3). Soporta once idiomas: ingles, espanol, aleman, frances, italiano, portugues, arabe, sueco, noruego, japones y coreano.

Su relevancia ahora es doble. Por un lado, lleva un retriever multilingue de calidad superior a un bi-encoder a un telefono movil con 1,2 GiB de pico de memoria y salida bit-exacta frente al escritorio. Por otro, la ficha documenta un contrato de host muy estricto (padding con EOS id 7, insercion de `[Q]` id 64400 en la posicion 1, skiplist de 32 signos de puntuacion en documentos), lo que lo convierte en una referencia tecnica precisa para quien necesite entender como se exporta ColBERT a LiteRT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone LFM2.5 "liquid" con convoluciones cortas (kernel 3) y head ColBERT de interaccion tardia que produce un vector de 128 d por token |
| Parametros totales | 350M (aproximado, segun el ID del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (las firmas disponibles llegan a 512 tokens: `encode_32`, `encode_128`, `encode_256`, `encode_512`) |
| Tipos de cuantizacion | int8 dynamic-range (`wi8fc`: linears + embedding int8, convoluciones en float) y fp16 |
| Idiomas soportados | Ingles, espanol, aleman, frances, italiano, portugues, arabe, sueco, noruego, japones, coreano |
| Licencia | LFM1.0 (etiqueta `other`, `license_name: lfm1.0`) |
| Formato de pesos | TFLite (`.tflite`): `LFM2.5-ColBERT-350M_wi8fc.tflite` (370 MB) y `LFM2.5-ColBERT-350M_fp16.tflite` (710 MB) |

Tabla de variantes exportadas:

| Archivo | Receta | Tamano | Destino |
|---|---|---|---|
| `LFM2.5-ColBERT-350M_wi8fc.tflite` | int8 dynamic-range | 370 MB | movil y escritorio (verificado bit-exacto en iPhone, 1,2 GiB pico) |
| `LFM2.5-ColBERT-350M_fp16.tflite` | pesos fp16, computo float | 710 MB | escritorio; carga en iPhone de 12 GB pero requiere 5,8 GiB de pico |

## Arquitectura y entrenamiento

La arquitectura de la red neuronal subyacente es la de un retriever de interaccion tardia: una torre bi-encoder (LFM2.5, backbone de 350M con convoluciones cortas de kernel 3 en lugar de atencion pura) que, en lugar de colapsar la secuencia a un vector, devuelve `output_0` de forma `[1, S, 128]` en float32, con un vector unitario por posicion. La firma de la grafica LiteRT es identica para consultas y documentos; toda la distincion ColBERT (prefijo `[Q]` o `[D]`, padding y seleccion de posiciones) reside en el codigo del host. Las cuatro firmas disponibles (`encode_32`, `encode_128`, `encode_256`, `encode_512`) son batch-1 con formas estaticas y padding a la derecha; una misma frase procesada por cualquiera de ellas devuelve, conforme a la model card, vectores identicos bit a bit en las posiciones conservadas.

El contrato del host definido por `pylate` 1.6.0 y el `config_sentence_transformers.json` del repo exige cuatro pasos para la consulta: tokenizar a 31 tokens con `padding="max_length"` usando el token EOS (id 7) como relleno; insertar `[Q]` (id 64400) en la posicion 1, justo tras el BOS, anadiendo un 1 en la mascara de atencion; dejar la mascara a 0 en las posiciones rellenas; y conservar los 32 vectores para el scoring, incluidos los de expansion. Para los documentos, se tokeniza a 511 tokens, se inserta `[D]` (id 64401) en la posicion 1 (hasta 512) y se conservan las posiciones con `attention_mask == 1` cuyo id no este en la skiplist de 32 signos de puntuacion. El scoring es MaxSim: maximo producto escalar por vector de consulta contra los vectores del documento, sumado sobre todas las posiciones de consulta. El token de relleno forma parte critica del contrato: el modelo no pone a cero los estados de padding deliberadamente, de modo que rellenar con 0 en lugar de 7 altera la salida (0,34 de diferencia maxima absoluta medida). La model card advierte que `config.json` declara `pad_token_id: 0`, pero ni `pylate` ni el usuario deben usar ese valor.

No hay informacion disponible en las fuentes proporcionadas sobre datos de entrenamiento (numero de tokens, composicion del corpus, uso de RLHF o DPO) ni sobre innovaciones de decodificacion especulativa o atencion lineal. La unica medicion de calidad publicada muestra la conversion a fp16 es lossless (coseno 1,000000 frente a PyTorch fp32) y la int8 conserva coseno 0,9986 por token, con 0,8626 de nDCG@10 frente a 0,8625 del referencia. La model card senala un caveat explicito: el padding fijo de las firmas .tflite desplaza los vectores de documento respecto a una ejecucion PyTorch sin padding (coseno 0,9957 por token; nDCG@10 de 0,8777 sin padding frente a 0,8625 con padding en un conjunto de 50 consultas, diferencia que cae dentro del error estandar), por lo que comparar un indice on-device con uno servidor construido con `pylate` requiere precaucion.

## Capacidades

- Recuperacion semantica de documentos con interaccion tardia (MaxSim sobre vectores de 128 d por token).
- Generacion de embeddings multilingues en once idiomas: en, es, de, fr, it, pt, ar, sv, no, ja, ko.
- Salida multi-vector con un embedding por token, que la model card presenta como mas precisa y con mejor generalizacion que un bi-encoder denso a cambio de mayor tamano de indice.
- Inferencia en dispositivo en LiteRT/TFLite, con firmas de 32, 128, 256 y 512 tokens.
- Quantizacion int8 dynamic-range con calidad medida practicamente identica a fp32 (+0,0001 de nDCG@10).
- Reproducibilidad bit-exacta entre escritorio y iPhone para la variante int8.
- No soporta tool calling, llamada a funciones ni razonamiento multi-paso: es un modelo de extraccion de caracteristicas, no un generador.
- No dispone de modo de razonamiento (thinking) ni de capacidad de vision o audio.

## Casos de uso

- Busqueda semantica local en aplicaciones moviles: el modelo permite indexar y consultar documentos en el propio dispositivo con la variante int8 (370 MB, 1,2 GiB de pico y 30 ms por consulta de 32 tokens en un iPhone 17 Pro), sin enviar el texto del usuario a un servidor.
- RAG en dispositivo para asistentes de campo: un tecnico consulta manuales tecnicos en espanol, ingles o aleman sin conectividad; el pipeline usa `encode_128` o `encode_256` para los documentos y `encode_32` para la consulta, y ordena con MaxSim.
- Busqueda documental en kioscos o equipos de bajo recursos: con la variante fp16 (710 MB) en un portatil con CPU, el coste por documento de 512 tokens es de 181 ms en un Mac con Apple silicon y 16 hilos, suficiente para cargas interactivas.
- Filtrado y deduplicacion de contenidos multilingues: el vector por token permite calcular puntuaciones MaxSim entre pares de textos en once idiomas, util para clasificar duplicados o alertas en arabes, japones o coreano sin un modelo distinto por idioma.
- Verificacion de relevancia en pipelines de moderacion o cumplimiento normativo: la interaccion tardia puntua mejor que un bi-encoder en discriminacion fina de matices, algo que la model card atribuye a su superior generalizacion.
- Prototipado de motores de busqueda ColBERT sin servidor GPU: los repositorios de LiteRT permiten construir un indice on-device con `pylate` en el host y desplegar la inferencia en telefono o escritorio con la misma logica de scoring.
- Analisis de reclamaciones o expedientes en movilidad: el modelo procesa articulos legales o formularios en espanol, frances o italiano y devuelve los fragmentos mas similares con relevancia por token en lugar de por documento.
- Comparacion de vectores entre dispositivo y servidor: el contrato documentado y la medicion del efecto de padding lo hacen util para auditar si un indice local reproduce la calidad de uno remoto.

## Benchmarks y rendimiento

Calidad medida frente a la referencia PyTorch en la misma forma con padding (NanoSciFact: 600 documentos, 50 consultas, 165 778 vectores de documento, 276 por documento):

| Variante | Coseno por token frente a PyTorch | nDCG@10 NanoSciFact | recall@5 | hit@1 |
|---|---|---|---|---|
| PyTorch fp32 (referencia con padding) | No aplica | 0,8625 | 0,900 | 0,760 |
| fp16 | 1,000000 | 0,8625 | 0,900 | 0,760 |
| int8 (wi8fc) | 0,9986 | 0,8626 | 0,920 | 0,760 |

Latencia en Mac con Apple silicon, XNNPACK, 16 hilos, 20 iteraciones tras calentamiento:

| Variante | encode_32 | encode_128 | encode_256 | encode_512 |
|---|---|---|---|---|
| int8 (wi8fc) | 24,8 ms | 44,1 ms | 68,0 ms | 118,8 ms |
| fp16 | 30,2 ms | 66,3 ms | 101,9 ms | 181,2 ms |
| fp32 | 24,5 ms | 53,1 ms | 88,9 ms | 178,2 ms |

Latencia en iPhone 17 Pro, XNNPACK, 6 hilos:

| Variante | Carga y delegado | Pico de memoria | encode_32 | encode_128 | encode_512 | Frente a Mac |
|---|---|---|---|---|---|---|
| int8 (wi8fc) | 0,77 s | 1254 MiB | 30 ms | 40-64 ms | 180 ms | coseno 1,000000, diferencia maxima 0,0 |
| fp16 | 1,42 s | 5786 MiB | 136 ms | 87-248 ms | 447 ms | coseno 1,000000, diferencia maxima 3e-07 |

La model card apunta dos observaciones sobre el rendimiento: fp16 es mas lento que fp32 en CPU porque XNNPACK desempaqueta los pesos fp16 a fp32 en tiempo de ejecucion, y fp16 deberia considerarse artefacto de escritorio dado su pico de 5,8 GiB. No se publican resultados de benchmarks en la informacion disponible aparte del conjunto NanoSciFact y las mediciones de latencia anteriores.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 1,25 GiB de pico para la variante int8 (wi8fc) en movil; 5,8 GiB de pico para fp16. La variante fp16 es el artefacto recomendado para escritorio.
- GPU recomendadas: no disponibles en la informacion proporcionada. La model card solo documenta aceleracion por CPU (XNNPACK) en Apple silicon y en iPhone; hay una seccion GPU mencionada ("re-export" del 2026-08-13) cuyo contenido queda truncado.
- Cabe en GPU de consumo: no hay datos publicados sobre ejecucion en GPU de consumo. En CPU cabe holgadamente en portatiles y telefonos de gama alta.
- Opciones de despliegue: LiteRT (libreria `litert`, formato `.tflite`) en Android, iOS y escritorio. Se puede construir el indice en servidor con `pylate` 1.6.0. No hay informacion sobre vLLM, llama.cpp, Ollama o TGI, que en todo caso no aplican a un modelo de extraccion de caracteristicas.
- Latencia y throughput: consultas de 32 tokens en 25-30 ms y documentos de 512 tokens en 119 ms (int8) o 181 ms (fp16) en Mac con Apple silicon; en iPhone int8, 30 ms para consulta y 180 ms para documento de 512 tokens.
- Nota de despliegue: la carga y delgacion del delegado XNNPACK cuesta 0,77 s (int8) o 1,42 s (fp16) en iPhone 17 Pro, tiempo a amortizar en arranques frios.

## Comparativa con modelos similares

La model card solo referencia explicitamente un modelo comparable dentro de la propia familia; no se dispone de datos de benchmarks frente a otros retrievers de interaccion tardia.

| Modelo | Parametros | Contexto | Vector por token | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-ColBERT-350M (LiteRT) | 350M (aprox.) | firmas de hasta 512 tokens | 128 d | LFM1.0 | Hugging Face, litert-community |
| LFM2.5-Embedding-350M | 350M (mismo backbone) | no disponible | No (un vector por texto) | No disponible | Hugging Face, litert-community |
| LiquidAI/LFM2.5-ColBERT-350M | 350M (aprox.) | no disponible | 128 d | LFM1.0 | Hugging Face, LiquidAI |
| Otros retrievers ColBERT de similar tamano | No disponible | No disponible | No disponible | No disponible | No disponible |

La diferencia practica frente a LFM2.5-Embedding-350M es el coste de indice: ColBERT guarda un vector por token (en la medicion de NanoSciFact, 276 vectores por documento, 165 778 en total) en lugar de un vector unico por texto.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado en la informacion proporcionada; el entrenamiento multilingue en once idiomas puede no estar equilibrado entre ellos, pero no hay datos que lo confirmen.
- Riesgo de alucinacion: el modelo no genera texto, por lo que el riesgo directo de alucinacion textual no aplica; si existe el riesgo de recuperar documentos irrelevantes con puntuacion alta, sujeto a los valores de hit@1 (0,760) y recall@5 (0,900-0,920) medidos en NanoSciFact.
- Limitaciones de contexto o idioma: las firmas estaticas limitan la entrada a un maximo de 512 tokens tras insertar el prefijo; documentos mas largos deben fragmentarse. La lista de idiomas son los de entrenamiento declarados, sin evaluacion publicada por idioma en las fuentes disponibles.
- Contrato del host obligatorio: usar id 0 como relleno en lugar de 7, omitir la insercion de `[Q]` (64400) o `[D]` (64401), o no aplicar la skiplist de signos de puntuacion produce resultados distintos. La model card la senala como diferencia medida de 0,34 de maximo absoluto. Es una causa probable de errores silenciosos en produccion.
- Desplazamiento por padding fijo: frente a PyTorch sin padding, los vectores de documento cambian con coseno 0,9957 por token. Si se compara un indice on-device con uno creado con `pylate` en servidor, hay que esperar puntuaciones distintas; no esta demostrado que la calidad real cambie, pero los vectores si.
- Restricciones de licencia: licencia LFM1.0 (etiqueta `other`); no se dispone del texto de la licencia en las fuentes proporcionadas, asi que debe revisarse el archivo `LICENSE` antes de un uso comercial o de redistribucion.
- Tamano de indice: la interaccion tardia multiplica el almacenamiento por el numero de tokens por documento (276 de media en el experimento citado), algo especialmente gravoso en dispositivos moviles.
- fp16 en movil: carga en un iPhone de 12 GB pero con 5,8 GiB de pico, lo que lo descarta como artefacto movil; ademas es mas lento que fp32 en CPU.
- Estado del repo: la seccion de GPU esta truncada en la model card ("The re-expo..."), sin datos publicados para ese backend.
- Metadato contradictorio: `config.json` declara `pad_token_id: 0` frente al id 7 que exige el contrato de `pylate`.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/LFM2.5-ColBERT-350M
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-ColBERT-350M
- Variante densa de la misma familia: https://huggingface.co/litert-community/LFM2.5-Embedding-350M
