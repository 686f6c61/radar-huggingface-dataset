# ncls-p/Qwen4-35B-NVIDIA-NVFP4-Basalt

## Resumen

Qwen4-35B-NVIDIA-NVFP4-Basalt es una conversion comunitaria en un unico archivo del checkpoint cuantizado en NVFP4 publicado por NVIDIA (nvidia/Qwen4-35B-NVFP4), a su vez derivado del modelo base Qwen4-35B-A3B de Qwen. El autor, ncls-p, lo empaqueta en el formato Basalt para ejecutarlo en GPUs Blackwell (RTX 5090 de 32 GiB) con decodificacion especulativa DFlash 2 y gestion optimizada de memoria. El modelo es multimodal (image-text-to-text) y esta pensado para despliegue local de alta velocidad.

La relevancia de esta ficha radica en que combina una arquitectura MoE de gran tamano con cuantizacion de baja precision (NVFP4 para expertos, INT8 para proyecciones densas, FP8 para hyper-connections) y un runtime especifico (Basalt) que permite servir el modelo con contexto declarado de hasta 1.048.576 tokens. El repo ocupa 63,8 GB y el archivo principal 59,44 GiB. No hay datos publicados de benchmarks oficiales de NVIDIA para esta conversion; las mediciones locales del autor se centran en throughput y procesamiento de prompts.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Qwen4-35B-A3B) con hyper-connections y vision projector |
| Parametros totales | 35B (segun nomenclatura del modelo base) |
| Parametros activos | A3B (aproximadamente 3B activos, segun nomenclatura del modelo base) |
| Longitud de contexto | Hasta 1.048.576 tokens configurados en Basalt (techo configurable; mediciones con prompts de hasta ~10,9k tokens) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, 40 x 256), INT8 (proyecciones densas y output head), FP8 (hyper-connections), BF16 (tabla n-gram PLE), Q8_0 (tabla intermedia en variante alternativa) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (archivo unico .basalt); checkpoint base en safetensors NVFP4 |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) de 35B parametros totales con aproximadamente 3B activos, segun la nomenclatura Qwen4-35B-A3B. Incluye 40 capas de 256 expertos enrutados, hyper-connections y un proyector de vision para entrada de imagenes. La conversion repackea todos los expertos manteniendo los codigos NVFP4 originales, las escalas de bloque E4M3 y las escalas de matriz FP32; Basalt gestiona las activaciones por su cuenta e ignora las escalas de entrada del Model Optimizer de NVIDIA.

La tabla n-gram PLE en FP8 se convierte directamente de E4M3 multiplicado por su escala global a BF16 (round-to-nearest-even) y se transmite desde SSD. La tabla intermedia Q8_0 se sustituye por completo desde la fuente NVIDIA. Las proyecciones densas y el output head usan INT8, y las hyper-connections usan FP8. OneCopy elimina los tensores reemplazados. El paquete incluye el tokenizer nativo, el proyector de vision, el checkpoint MTP con vocabulario de draft y RadixArk DFlash 2. El autor advierte que estos cambios pueden alterar las salidas y que los benchmarks upstream de NVIDIA no miden esta conversion. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento (con modo de razonamiento desactivable, segun las mediciones del autor).
- Procesamiento de imagenes y texto (pipeline image-text-to-text) mediante proyector de vision.
- Generacion de codigo (medida en el benchmark local con tareas Python).
- Generacion de prosa multilingue (se evaluo prosa en frances).
- Generacion de JSON estructurado y repetitivo.
- Tool calling / function calling (se verifico una llamada de funcion meteorologica).
- Recuperacion en documentos largos (lookups en documentos largos verificados).
- Decodificacion especulativa con DFlash 2 y MTP para acelerar la generacion.
- Contexto largo configurable hasta 1.048.576 tokens con pool KV elastico.
- Capacidades multilingues: no disponibles como lista oficial; solo se documento prosa en frances en pruebas locales.

## Casos de uso

- Asistente multimodal local en estacion de trabajo: el modelo puede procesar imagenes y texto en un unico flujo (image-text-to-text) y responder con contexto largo, adecuado para analisis de documentos con figuras o capturas en equipos con RTX 5090.
- Generacion de codigo asistida en IDE: con tool calling y modo de razonamiento, puede integrarse en pipelines de desarrollo para autocompletado, refactorizacion y generacion de pruebas, aprovechando el throughput medido de ~745 tokens/s en tareas Python.
- Atencion al cliente automatizada: el contexto configurable de hasta 1.048.576 tokens permite mantener conversaciones multi-turno con historial extenso y recuperar informacion de documentos largos mediante lookups verificados.
- Extraccion estructurada de datos: la generacion de JSON repetitivo con throughput de ~1.288 tokens/s lo hace apto para pipelines de extraccion de campos en documentos, aunque el autor advierte que la salida puede incluir texto explicativo o formato adicional.
- Analisis de documentos largos con imagenes: el procesamiento de prompts de hasta ~10,9k tokens medido y el pool KV elastico permiten resumir o consultar informes extensos que combinen texto y figuras.
- Agentes multi-paso con llamadas a funciones: el soporte de tool calling y la decodificacion especulativa DFlash 2 permiten orquestar agentes con multiples llamadas a APIs en local, reduciendo latencia frente a decodificacion estandar.
- Traduccion y redaccion multilingue: con prosa en frances verificada y contexto largo, puede emplearse en redaccion asistida y traduccion de documentos, aunque la lista oficial de idiomas no esta disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks oficiales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor proporciona mediciones locales de throughput en RTX 5090 a 400 W, KV INT8, NVMe directo, temperatura 0 y razonamiento desactivado (mediana de tokens por segundo en tres generaciones de 512 tokens tras un calentamiento):

| Modelo y ajuste de draft | Python | Prosa francesa | JSON repetitivo | Procesamiento de prompt | Respuestas exactas |
|---|---:|---:|---:|---:|---:|
| Unbound v1.4 EXL3 5.05 DFlash 2 (8) | 713,6 | 340,0 | 1.116,7 | 21.032 | 5/10 |
| nvidia-bf16-dflash2-direct-5 | 712,4 | 401,2 | 1.173,0 | 34.780 | 4/10 |
| nvidia-bf16-dflash2-direct-8 | 726,1 | 401,8 | 1.288,7 | 34.211 | 4/10 |
| nvidia-bf16-mtp-direct-8 | 560,3 | 398,0 | 635,9 | 31.821 | 4/10 |
| nvidia-dflash2-direct-8 | 751,8 | 379,5 | 1.292,9 | 34.791 | 4/10 |

Mediciones repetidas (medianas agrupadas de seis mediciones por carga de trabajo):

| Modelo | Python | Prosa francesa | JSON repetitivo | Procesamiento de prompt |
|---|---:|---:|---:|---:|
| Unbound EXL3 5.05 | 712,9 | 344,4 | 1.116,7 | 20.592,2 |
| NVIDIA NVFP4 BF16 PLE | 745,4 | 402,4 | 1.288,6 | 34.573,5 |

El autor indica que estas tasas son especificas de cada carga de trabajo, que los modelos generan texto distinto y que las tasas de aceptacion especulativa varian. La carga de JSON repetitivo mide throughput sobre un prefijo truncado sin puntuacion de validez. En la reconstruccion de la tabla BF16 (primeros 65.536 valores de 128 shards, 8.388.608 valores) se obtuvo un error L2 relativo del 0,154% para BF16 y del 0,548% para Q8_0 frente a E4M3 por la escala en FP32; son errores de reconstruccion de tabla, no de precision en tareas.

## Requisitos de hardware

- VRAM estimada: el archivo principal ocupa 59,44 GiB; el autor lo ejecuta en una RTX 5090 de 32 GiB con Basalt, lo que implica gestion de memoria fuera de VRAM (streaming desde NVMe y pool KV elastico).
- GPU recomendadas: RTX 5090 (Blackwell, 32 GiB) es el objetivo declarado. No se especifican otras GPUs; el soporte NVFP4 y Basalt apunta a arquitectura Blackwell.
- Cabe en GPU consumer: si, en RTX 5090 de 32 GiB con almacenamiento NVMe local rapido para el pack de 59,44 GiB.
- Opciones de despliegue: Basalt (runtime del autor, revision 7bef9ec3416f0efc8afefed55cce26d8d8ca0963 para el conversor; build local modificado 0.7.3 en las mediciones). No se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput estimados: ~745 tokens/s en Python, ~402 tokens/s en prosa francesa, ~1.288 tokens/s en JSON repetitivo y ~34.573 tokens/s en procesamiento de prompt (RTX 5090 a 400 W, KV INT8, DFlash 2 ventana 8, temperatura 0).
- Comando de servicio documentado: `basalt serve <archivo>.basalt --drafter dflash2 --spec 8 --kv int8 --ple-io direct --max-context 1048576 --max-running 16 --vision dynamic`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento local (Python, tok/s) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Qwen4-35B-NVIDIA-NVFP4-Basalt (este) | 35B totales / ~3B activos | Hasta 1.048.576 configurado | 745,4 (mediana) | Apache 2.0 | Hugging Face, formato Basalt |
| Qwen4-35B-A3B-Unbound-EXL3-5.05-Basalt | 35B totales / ~3B activos | No disponible | 712,9 (mediana) | No disponible en la informacion | Hugging Face, formato Basalt |
| nvidia/Qwen4-35B-NVFP4 (checkpoint base) | 35B totales / ~3B activos | No disponible | No disponible | No disponible en la informacion | Hugging Face, safetensors |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / ~3B activos | No disponible | No disponible | No disponible en la informacion | Hugging Face |

La comparativa se limita a variantes de la misma familia; no se dispone de datos de modelos de otros proveedores en la informacion proporcionada.

## Limitaciones y advertencias

- La conversion puede alterar las salidas respecto al modelo original; el autor lo advierte explicitamente y senala que los benchmarks upstream de NVIDIA no miden esta conversion.
- La expansion de la tabla PLE de FP8 a BF16 no puede recuperar detalles perdidos durante la cuantizacion FP8 original.
- El contexto de 1.048.576 tokens es un techo configurable; las mediciones se hicieron con prompts de hasta ~10,9k tokens y los contextos largos comparten el pool KV elastico, lo que puede afectar la residencia de expertos.
- En las pruebas de respuestas exactas el modelo obtuvo 4/10 y a menudo anadio texto explicativo o formato adicional, lo que indica riesgo de salidas no estrictamente conformes en tareas de formato estricto.
- Las tasas de throughput son especificas de carga de trabajo y dependen de la tasa de aceptacion especulativa; no son comparables directamente entre modelos.
- No hay lista oficial de idiomas soportados ni datos de sesgos conocidos en la informacion disponible.
- Requiere hardware Blackwell (RTX 5090) y el runtime Basalt; no se documenta soporte en vLLM, llama.cpp u otros motores.
- El repo tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.
- Licencia Apache 2.0 para el modelo, pero el paquete incluye licencias adicionales del draft (LICENSE y DRAFT-LICENSE) que deben revisarse para uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/ncls-p/Qwen4-35B-NVIDIA-NVFP4-Basalt
- Checkpoint base NVIDIA: https://huggingface.co/nvidia/Qwen4-35B-NVFP4/tree/8e5a3e908c39c939720386f56dccabdcc4da79d1
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante Unbound EXL3: https://huggingface.co/ncls-p/Qwen4-35B-A3B-Unbound-EXL3-5.05bpw-Basalt
- DFlash 2 (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2/tree/162f0a55c9d0649a91eaf7d4514df15f6c5c95c8
- Runtime Basalt: https://github.com/jesdga95/basalt
