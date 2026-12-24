# AmaLS367/SenseNova-Loop-9B-AmaFloat

## Resumen

SenseNova-Loop-9B-AmaFloat es un checkpoint de 9.000 millones de parametros publicado por el usuario AmaLS367 en Hugging Face, que reempaqueta el modelo base SenseNova-Loop-9B de OpenSenseNova en el formato propietario .amaf del runtime AmaFloat. No es un finetune ni una cuantizacion: los pesos son identicos bit a bit a los BF16 originales (872 de 872 tensores verificables), pero ocupan 12,915 GB en disco frente a 19,319 GB, un 66,9 % del tamano original. La tesis del proyecto es que, gracias a la compresion sin perdidas del byte alto de cada BF16 mediante codificacion Huffman canonica, el modelo completo sin cuantizar cabe en una GPU consumer de 16 GB, como una Tesla T4.

El modelo base es un transformer con bucles: 32 capas, de las cuales las capas 4 a 27 se ejecutan dos veces por token, lo que da 56 pasadas de capa. Combina Gated DeltaNet con atencion con compuerta, dos flujos residuales mezclados mediante hyper-connections (mHC, 20 iteraciones de Sinkhorn) y RoPE con YaRN. La ficha es relevante ahora porque demuestra una via intermedia entre la cuantizacion con perdida —que degrada la calidad— y el despliegue en servidores: comprimir la representacion sin tocar ni un bit de los pesos.

Las limitaciones son importantes y deben tenerse en cuenta antes de evaluarlo: solo dos idiomas (ingles y chino), el checkpoint contiene el tower de vision pero el motor AmaFloat solo procesa texto, el contexto del motor se limita a 8192 tokens y ni transformers, ni vLLM, ni llama.cpp pueden leer los ficheros .amaf. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer), 32 capas, 4-27 ejecutadas dos veces (56 pasadas); Gated DeltaNet + atencion con compuerta; hyper-connections mHC (20 iteraciones de Sinkhorn); RoPE con YaRN |
| Parametros totales | 9.000 millones (segun nombre del modelo; el repo ocupa 12,9 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 8192 tokens en el motor AmaFloat; el modelo base soporta mas, pero el valor exacto no esta disponible |
| Tipos de cuantizacion | Sin cuantizacion: pesos BF16 bit-exactos, codificados en el formato propietario .amaf (Huffman canonico con longitud limitada en el byte alto + byte bajo crudo); opcional --kvz para KV cache sin perdidas y --mtp para decodificacion especulativa |
| Idiomas soportados | Ingles y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | .amaf (formato propio de AmaFloat); recuperable a safetensors originales mediante decompresion |

## Arquitectura y entrenamiento

El modelo base SenseNova-Loop-9B tiene una arquitectura poco convencional: un transformer recurrente donde el bloque intermedio (capas 4 a 27) se aplica dos veces por token, manteniendo 56 pasadas de capa para una profundidad nominal de 32. Las capas repetidas comparten una unica copia de los pesos en VRAM, pero cada pasada dispone de su propia KV cache y su propio estado de DeltaNet. El mecanismo de atencion mezcla Gated DeltaNet —un modelo de estado lineal recurrente— con atencion con compuerta, y los dos flujos residuales se combinan mediante hyper-connections con 20 iteraciones de Sinkhorn. La codificacion posicional usa RoPE escalado con YaRN, lo que suele emplearse para extender la ventana de contexto.

El proyecto AmaFloat no modifica los pesos: explota que en redes entrenadas el byte alto de un valor BF16 (signo, exponente y bit mas alto de la mantisa) tiene una entropia baja, en torno a 2,6 bits, mientras el byte bajo se distribuye de forma casi uniforme. El byte alto se codifica con un codigo Huffman canonico de longitud limitada con decodificacion por tabla, y el byte bajo se guarda en crudo. La decodificacion se hace dentro de registros en el propio GEMV, con el mismo orden de evaluacion FMA que el kernel BF16 plano, de ahi que el resultado sea identico bit a bit. El motor ejecuta todo el decoder de texto en un megakernel CUDA persistente.

No hay informacion proporcionada sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF, DPO u otro tipo de alineacion en el modelo base. Tampoco hay datos sobre innovaciones de entrenamiento adicionales. Lo unico verificable respecto a la transformacion AmaFloat es que `amafloat verify` decodifica los 872 tensores de los 12 ficheros de vuelta a los bytes originales.

## Capacidades

- Generacion de texto conversacional y continuacion de codigo en el pipeline de text-generation.
- Razonamiento multi-paso mediante la arquitectura recurrente: las capas 4-27 se ejecutan dos veces por token, ampliando la profundidad efectiva del calculo.
- Prefill y decodificacion con contexto de hasta 8192 tokens en el motor AmaFloat (el modelo base soporta mas, sin dato concreto).
- Decodificacion especulativa mediante el propio MTP head del modelo (`--mtp`), que produce el mismo texto.
- KV cache sin perdidas con `--kvz`, que reduce el uso a 347 MiB para 8192 tokens frente a 448 MiB en BF16, con logits identicos en 100 tokens.
- Servidor compatible con OpenAI para conectar clientes como Open WebUI o SillyTavern.
- Recuperacion de los pesos originales bit a bit para su uso en cualquier runtime compatible.
- El checkpoint incluye el tower de vision original, pero el motor AmaFloat solo procesa texto.

## Casos de uso

- Despliegue de un 9B sin cuantizar en GPU consumer: el modelo completo cabe en una Tesla T4 de 16 GB (12754 MiB en total) gracias a la compresion de 11549 MiB de matrices del decoder, frente a 17076 MiB en BF16, un escenario imposible sin recortar precision.
- Prototipado en Colab gratuito: con 12,9 GB en disco y 12754 MiB de VRAM, el checkpoint puede cargarse y ejecutarse en la capa gratuita de Colab, lo que sirve para evaluar el comportamiento del modelo base antes de invertir en servidores.
- Servicio de chat autoalojado con interfaz tipo OpenAI: `amafloat-serve` expone un endpoint compatible con Open WebUI o SillyTavern, adecuado para entornos con GPUs de 16 GB y requisitos de privacidad.
- Recuperacion de pesos para integrar con transformers: tras `amafloat decompress`, el checkpoint safetensors resultante se carga en transformers 5.18.0 con modeling_sensenova_loop.py, lo que permite usarlo en pipelines existentes o en aplicaciones con vision.
- Evaluacion de fidelidad de pesos en investigacion: la comparacion greedy, con el mismo token en 64 de 64 pasos frente al modelo original, permite usar este checkpoint como referencia para medir cuantizaciones alternativas sin introducir error de representacion.
- Investigacion sobre arquitecturas recurrentes: el modelo permite estudiar en una GPU de 16 GB el efecto de compartir pesos entre pasadas, la mezcla de hyper-connections y la extension de contexto con YaRN.
- Ahorro de almacenamiento en un registro o CDN: la reduccion de 19,319 GB a 12,915 GB, un 34 % menos, resulta util para distribuir el checkpoint en entornos con cuota de disco o de ancho de banda limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos medidos son de caracter operativo y se muestran a continuacion.

| Metrica | BF16 safetensors | AmaFloat con --hz |
|---|---|---|
| Tamano en disco | 19,319 GB | 12,915 GB (66,9 %) |
| Matrices del decoder en VRAM | 17076 MiB | 11549 MiB |
| Cabe en Tesla T4 de 16 GB | No | Si, 12754 MiB totales |
| Velocidad de decodificacion | No disponible | 8,3 tok/s |
| KV cache para 8192 tokens | 448 MiB | 347 MiB con --kvz |
| Tiempo de carga (2 cores de CPU) | No disponible | ~130 s |

La medicion se realizo en una Tesla T4 de 16 GB (15360 MiB), capa gratuita de Colab, driver 580.82, batch 1, generacion greedy y una pasada de 250 tokens. La comprobacion de correccion consistio en verificar el mismo token greedy en 64 de 64 pasos frente a modeling_sensenova_loop.py con transformers 5.18.0 en BF16. La velocidad puede variar entre ejecuciones en las maquinas compartidas de Colab.

## Requisitos de hardware

- VRAM estimada para inferencia: 12754 MiB en total con el megakernel y `--hz` (11.549 MiB para las matrices del decoder). Con `--mtp` activado sube a 13556 MiB.
- GPU recomendadas: Tesla T4 de 16 GB (configuracion de referencia), cualquier GPU CUDA con capacidad de computo 7.5 o superior y al menos 13 GB de VRAM; A100, H100 o RTX 4090 disponen de margen suficiente, aunque el autor no publica mediciones en ellas.
- Cabe en GPU consumer: si, en modelos de 16 GB como la T4; en una RTX 4090 de 24 GB o una RTX 3090 de 24 GB tambien cabe sobradamente. No entraria en GPUs de 8 GB o 12 GB.
- Tarjetas y sistema: una sola GPU; el motor exige CUDA sm_75+, lo que descarta Apple Silicon y otras aceleraciones no NVIDIA.
- Opciones de despliegue: el runtime propio AmaFloat (CLI `amafloat-run` y servidor `amafloat-serve` compatible con OpenAI), compilado desde el codigo fuente en Rust con Cargo. No hay soporte en vLLM, llama.cpp, Ollama ni TGI, y transformers no puede cargar los ficheros .amaf directamente; solo tras decompresion a safetensors.
- Latencia y throughput: 8,3 tok/s en T4 en el escenario descrito; el tiempo de carga es de unos 130 s con 2 cores de CPU.
- Contexto maximo en el motor: 8192 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Despliegue en 16 GB sin cuantizar |
|---|---|---|---|---|---|
| SenseNova-Loop-9B-AmaFloat | 9B | 8192 tokens (motor) | .amaf (bit-exacto BF16) | Apache 2.0 | Si (12754 MiB) |
| SenseNova-Loop-9B original | 9B | No disponible (superior a 8192) | safetensors BF16 | Apache 2.0 | No (17076 MiB solo en matrices) |
| Qwen3-8B (referencia de categoria) | 8B | No disponible en la busqueda | safetensors, GGUF, etc. | Apache 2.0 o similar segun variante | No en BF16; si en cuantizacion 4 bits con perdida |
| Llama-3.1-8B (referencia de categoria) | 8B | 128000 tokens | safetensors, GGUF | Llama 3.1 Community License | No en BF16; si con cuantizacion |

La comparativa con Qwen3-8B y Llama-3.1-8B es orientativa: sus especificaciones no proceden de la informacion suministrada y deben verificarse en sus propias fichas. La diferencia relevante de AmaFloat frente a modelos de 7B-9B en safetensors es el formato y la ausencia de perdida, junto con una integracion escasa: AmaFloat solo funciona con su propio runtime, mientras los otros tienen soporte amplio en vLLM, llama.cpp, Ollama y TGI.

## Limitaciones y advertencias

- Sesgos conocidos: no hay informacion proporcionada sobre sesgos del modelo base. Al solo soportar ingles y chino, el rendimiento en castellano sera inferior y no esta evaluado.
- Riesgo de alucinacion: como cualquier modelo de 9B, no hay datos de evaluacion de veracidad; la ausencia de benchmarks academicos impide cuantificar este riesgo.
- Idioma: solo ingles y chino; usar el modelo en castellano no esta respaldado por la informacion disponible.
- Contexto: el motor AmaFloat limita a 8192 tokens, aunque el modelo base admite mas. El contexto no se puede ampliar por configuracion en el runtime actual.
- Modalidad: el checkpoint contiene el tower de vision original, pero el motor solo procesa texto; para usar imagenes es obligatorio decompress y cambiar de runtime.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; para el modelo base la licencia se enlaza al repositorio OpenSenseNova/SenseNova-Loop.
- Compatibilidad: transformers, vLLM y llama.cpp no pueden leer .amaf. El soporte de SenseNova-Loop es posterior a AmaFloat 0.2.0, por lo que hay que compilar desde master hasta la siguiente version.
- Hardware: requiere CUDA sm_75+ y una sola GPU; no funciona en Apple Silicon, AMD ni entornos solo CPU.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el mismo dia, lo que indica un proyecto muy reciente con poca validacion externa.
- Rendimiento: 8,3 tok/s en T4 es lento para cargas interactivas de produccion de alta concurrencia; se midio con batch 1.
- Reproducibilidad: las velocidades pueden variar en Colab por el uso compartido de las maquinas.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/AmaLS367/SenseNova-Loop-9B-AmaFloat)
- [Modelo base SenseNova-Loop-9B](https://huggingface.co/sensenova/SenseNova-Loop-9B)
- [Repositorio GitHub AmaFloat](https://github.com/AmaLS367/AmaFloat)
- [Documentacion de benchmarks del proyecto](https://github.com/AmaLS367/AmaFloat/blob/master/docs/model-benchmarks.md)
- [Documentacion de servidor y clientes](https://github.com/AmaLS367/AmaFloat/blob/master/docs/serving.md)
- [Licencia del modelo base en OpenSenseNova](https://github.com/OpenSenseNova/SenseNova-Loop/blob/main/LICENSE)
- [Avatar del proyecto](https://huggingface.co/AmaLS367/SenseNova-Loop-9B-AmaFloat/resolve/main/assets/amafloat-avatar.png)
