# kumanomy/Muse-Glimmer-1.5-30B-Akeome-DFlash-STQ

## Resumen
Muse-Glimmer-1.5-30B-Akeome-DFlash-STQ es una variante comunitaria no oficial del modelo base meta-models/Muse-Glimmer-1.5-30B, publicada por kumanomy y orientada al japones. Su objetivo explicito es ejecutar un modelo de 30.000 millones de parametros en una GPU de 12 GB (validado en Windows con una RTX 5070), manteniendo las 52 capas del modelo original mediante cuantizacion selectiva por matriz (STQ) y decodificacion especulativa con un drafter DFlash 2. Sobre esa base se aplica un adaptador LoRA de rango 8 (104,90 MB) para ajustar estilo, seguimiento de instrucciones y matices del japones conversacional.

El paquete se distribuye en formato propietario `.basalt` (12,77 GB) junto con un runtime de Windows x64 y archivos de arranque con presets de 16K y 256K de contexto. No es compatible con GGUF, Ollama ni carga directa en Transformers: requiere el build especifico de Basalt incluido. La relevancia practica radica en que demuestra tecnicas de compresion agresiva y speculation sin reducir el numero de capas, lo que permite inferencia local de un 30B en hardware de consumo con una ventana efectiva de hasta 259.108 tokens medida en pruebas.

La fecha de publicacion es el 1 de enero de 2027, con licencia Apache-2.0 y soporte declarado para japones e ingles en tareas de generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Muse-Glimmer 1.5 30B) con adaptador LoRA rank 8 y decodificacion especulativa DFlash 2 |
| Parametros totales | 30.000 millones (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens (preset 16K) y hasta 259.108 tokens medidos en el preset 256K con KV en RAM del sistema |
| Tipos de cuantizacion | STQ (cuantizacion selectiva por matriz con tasas variables), KV cache INT8 |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache-2.0 (modelo); MIT para el codigo de Basalt |
| Formato de pesos | `.basalt` (12,77 GB) y `adapter_model.safetensors` (104,90 MB) para el LoRA; sin soporte GGUF |

## Arquitectura y entrenamiento
El modelo conserva las 52 capas del Muse-Glimmer-1.5-30B original y no realiza neuronas pruning ni reduccion de profundidad. La compresion se aplica mediante STQ, una cuantizacion selectiva que asigna tasas distintas a cada matriz de pesos, y se combina con un drafter DFlash 2 que propone tokens candidatos y el modelo principal los verifica. El autor verifico que la SHA-256 de los 1.288 tensores del cuerpo principal coincide antes y despues de anadir el drafter, es decir, la decodificacion especulativa no altera los pesos del modelo base.

El adaptador se construyo fusionando los deltas de dos LoRA y comprimiendo cada matriz mediante descomposicion en valores singulares, con rangos expresados como porcentaje del delta original. Los deltas provienen de la diferencia entre CHiPS Abliterated V2 y Unsloth BF16, lo que implica que el comportamiento de rechazo puede diferir del modelo original. No se ha realizado preentrenamiento adicional en japones: el ajuste es de estilo, tono y seguimiento de instrucciones. No hay informacion sobre numero de tokens de entrenamiento ni sobre uso de RLHF o DPO en esta variante.

## Capacidades
- Generacion de texto en japones e ingles, con enfasis en prosa japonesa: reescritura de mensajes, tono敬体 (keigo), creacion con voz de personaje y respuestas con formato restringido.
- Comprension de matices japoneses: homonimos, eufemismos, elipsis de sujeto, ambiguedad de dependencias sintacticas y expresiones de cantidad.
- Extraccion de informacion de documentos largos (32.000 tokens por pasada en las pruebas publicadas) mediante ventana extendida en el preset 256K.
- Generacion y asistencia de codigo, con la advertencia explicita de que la correccion del codigo debe revisarse antes de ejecutarlo.
- Modo de razonamiento configurable (reasoning effort low usado en las pruebas).
- Decodificacion especulativa activada por defecto con DFlash 2, con reutilizacion de KV cache en peticiones consecutivas.
- Soporte de API compatible con OpenAI en la direccion `http://127.0.0.1:8097/v1` con identificador de modelo `Akeome`.
- No se evaluaron capacidades de vision, audio ni multiusuario.

## Casos de uso
- Redaccion y pulido de mensajes tecnicos en japones: el ajuste fue entrenado en estilo y el ejemplo publicado convierte una nota informal en un aviso de proyecto formal; adecuado para equipos que comunican internamente en japones.
- Extraccion de registros en documentos largos: en las pruebas el modelo recupero numeros concretos en un registro japones de 32.385 tokens a 1.710 tok/s de prefill, caso aplicable a conciliacion de libros y procesado de logs.
- Analisis de codigo en repositorios extensos: con el preset 256K y 259.108 tokens medidos, el modelo identifico el nombre del archivo `prompt.cpp` dentro de multiples fuentes; util como asistente de exploracion de codigo.
- Asistencia conversacional en japones para desarrolladores: la ventana de 16K con KV en VRAM (9,52 GiB de pesos) permite dialogos multi-turno locales con latencia controlada (~68,6 tok/s de generacion en 256K y 32K de entrada).
- Reescritura creativa con restricciones formales: el autor valida tareas como tanka y haiku, aunque fallo en el conteo de las cinco frases; apto con revision humana.
- Procesado batch en local para estaciones Windows con GPU de 12 GB: el runtime `.cmd` con `uv sync --frozen` permite levantar el servidor sin cloud y con verificacion SHA-256 antes de ejecutar.
- Ejecucion de agentes simples con reutilizacion de KV: al reutilizarse 259.106 tokens entre peticiones, la respuesta siguiente hacia la misma ventana tardo 0,94 s, lo que favorece flujos iterativos sobre el mismo documento.

## Benchmarks y rendimiento
El autor publica una evaluacion propia de 150 preguntas (no benchmarks estandar) de la que se extraen 35:

| Prueba | Resultado | Contexto |
|---|---|---|
| Preguntas compuestas en japones | 18/20 | Keigo, creacion con restricciones, refranes, calculos e implementacion en japones |
| Comprension japonesa adicional | 11/15 | Cambios de perspectiva, homonimos, eufemismos, dependencias, expresiones de cantidad |
| Total (35) | 29/35 | Primera respuesta, temperature 0, reasoning effort low |
| Total (150) | 131/150 | Tiempo total 469,5 s (RTX 5070 12 GB) |
| Prefill 32.385 tokens | 1.710 tok/s | 19,42 s hasta respuesta completa |
| Prefill 32.076 tokens (codigo) | 1.712 tok/s | 19,85 s hasta respuesta completa |
| Prefill 259.108 tokens | ~1.032 tok/s | 252,8 s primera respuesta; 0,94 s en reutilizacion |
| Generacion en 256K | ~68,6 tok/s | Medido con 259.108 tokens de contexto |

Errores documentados: tanka mal segmentado en cinco frases, 3/6 refranes correctos (fallo en “役不足”, “確信犯”, “気が置けない”), ambiguedad en “写真を撮った学生の友人”, sustitucion de kanji similares (“顕す”/“収めた”/“治める” en lugar de “表す”/“納めた”/“修める”), insercion de particula en una lectura de “ここではきものをぬいでください”, y error en el conteo de “三日おき” (4 dias en vez de 5). No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K).

## Requisitos de hardware
- GPU validada: RTX 5070 de 12 GB en Windows x64; el autor no garantiza otras GPUs.
- Huella de pesos en memoria: aproximadamente 9,52 GiB en GPU (incluidos ~0,87 GiB del drafter) y ~0,70 GiB en RAM del sistema para el preset 256K; el KV cache, los buffers de calculo y el uso del SO son adicionales.
- KV cache en INT8; el preset 256K usa memoria del sistema para almacenar contexto antiguo.
- Preset 16K recomendado para equipos jugar-on de 12 GB; el preset 256K requiere cerrar otras aplicaciones que consuman VRAM y usa 32 MiB de VRAM reservada (ajustado desde 96 MiB).
- No hay soporte para vLLM, llama.cpp, Ollama, TGI ni carga en Transformers; solo runtime propietario de Basalt 0.12.0 con parche `compact.patch`.
- Requisitos de software: Windows x64, Python 3.12–3.14, `uv` y CLI de Hugging Face.
- Latencia medida: prefill ~1.032–1.712 tok/s y generacion ~68,6 tok/s con 259.108 tokens de contexto; primera peticion de 256K completa en 252,8 s y peticiones secuenciales en 0,94 s.
- No hay datos publicados de throughput multi-request; el modelo esta probado con un solo request concurrente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Akeome-DFlash-STQ | 30B | 16K / 256K | 131/150 en evaluacion interna; 68,6 tok/s en 256K | Apache-2.0 (modelo), MIT (codigo) | Hugging Face, runtime Windows |
| meta-models/Muse-Glimmer-1.5-30B (base) | 30B | no disponible | no disponible | no disponible | Hugging Face |
| florian862-art/Muse-Glimmer-1.5-30B-STQ-Basalt | 30B | no disponible | no disponible | no disponible | Hugging Face |
| Kujirachan/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V2-GGUF | 30B | no disponible | no disponible | no disponible | Hugging Face (GGUF) |
| unsloth/Muse-Glimmer-1.5-30B-GGUF | 30B | no disponible | no disponible | no disponible | Hugging Face (GGUF) |

Las variantes STQ, GGUF de CHiPS Abliterated y BF16 de Unsloth no publican cifras de contexto ni evaluaciones en la informacion disponible.

## Limitaciones y advertencias
- No es un modelo oficial de Meta: es una derivacion comunitaria no soportada por el fabricante del modelo base.
- Los deltas LoRA proceden de una fusion con CHiPS Abliterated V2, por lo que el comportamiento de rechazo y las respuestas ante contenido sensible puede haber cambiado respecto al modelo original.
- No se ha realizado preentrenamiento adicional en japones: el ajuste es de estilo, no de conocimiento.
- Los datos de la evaluacion de 35 preguntas provienen de un conjunto elaborado por el autor y usado tambien para seleccionar la configuracion, por lo que no equivalen a念念 accuracy en prompts independientes.
- Errores documentados: conteo de silabas en tanka, tarjetas de trivia japonesa como “役不足” y “気が置けない”, ambiguedad sintactica en frases con dobles lecturas, confusion de kanji homofonos y conteo de dias, ademas de perdida de adverbios temporales (“今日”) al reescribir.
- Preset 256K con KV en RAM del sistema: la latencia de la primera peticion ronda los 4 minutos para 259K tokens; el modelo no ha sido evaluado en precision dentro del rango completo de ventana.
- Un solo request concurrente en las pruebas; multiusuario no evaluado.
- Docencia del runtime: no hay soporte GGUF, Ollama ni Transformers; usar el build de Basalt 0.12.0 con el parche `compact.patch`. La carga de un `.basalt` de 12,77 GB requiere 12 GB de VRAM libres, algo que puede fallar si otras aplicaciones consumen memoria.
- Licencia Apache-2.0 en el modelo, pero el uso debe respetar tambien la politica de uso de Meta para el modelo base.
- No hay informacion sobre sesgos, alucinacion, datos de entrenamiento ni restricciones adicionales mas alla de las declaradas.
- Casos de uso de vision, audio y razonamiento agentico complejo no han sido evaluados.

## Enlaces
- Repo principal: https://huggingface.co/kumanomy/Muse-Glimmer-1.5-30B-Akeome-DFlash-STQ
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Base STQ: https://huggingface.co/florian862-art/Muse-Glimmer-1.5-30B-STQ-Basalt
- CHiPS Abliterated V2: https://huggingface.co/Kujirachan/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V2-GGUF
- Unsloth BF16: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- DFlash 2 STQ Preview: https://huggingface.co/florian862-art/Muse-Glimmer-1.5-30B-DFlash2-STQ-Preview/tree/77ae93c0a26adb5dbb6906b7d8502742310a2ef3
- Build de Basalt: https://github.com/jesdga95/basalt/commit/9a0108db3c70a382ac7987485efa0919d548adde
- Archivo de checksums (incluido en el repo): ./SHA256SUMS.txt
- Politica de uso del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/USE_POLICY.md
