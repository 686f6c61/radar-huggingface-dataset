# infosave/d1-Omni-2B-cmf

## Resumen

d1-Omni-2B-cmf es un empaquetado cuantizado del modelo LiquidAI/d1-Omni-2B, un modelo omni-modal de 2.200 millones de parametros (2,2B) desarrollado originalmente por Liquid AI sobre la arquitectura LFM3-Omni-2B. La particularidad del modelo es que no genera texto token a token: se trata de un modelo de "System One" o de decision, que responde preguntas nombradas sobre un estado (texto, JSON, imagenes o audio) en un unico forward pass, devolviendo respuestas tipadas con probabilidades calibradas. El autor del empaquetado es el usuario infosave, que lo distribuye en formato CMF (un formato de fichero unico propio) para su motor de inferencia cortiq, escrito en Rust y sin dependencias de Python ni de frameworks de ML.

El modelo resuelve un problema concreto: la clasificacion, extraccion y decision estructurada sobre entradas multimodales con latencia muy baja. En lugar de pedir a un LLM que "escriba" una respuesta y luego parsearla, d1-Omni-2B formula cada pregunta como una consulta tipada (`noul`, `choice`, `score`, `text`, `number`, `date`, `box`, `boxes`) y devuelve directamente la probabilidad o el valor extraido. Esto lo hace adecuado para pipelines de extraccion de datos, enrutamiento de tickets, moderacion o analisis de llamadas donde la latencia y la fiabilidad del formato importan mas que la generacion libre.

Es relevante ahora porque combina tres tendencias: modelos pequenos y especializados frente a LLM generalistas, inferencia sin Python (Rust puro, compatible con Vulkan, Metal, CUDA y DX12) y despliegue en hardware consumer. Con 2,63 GB en cuantizacion de 8 bits y 1,80 GB en 4 bits, cabe en un MacBook Air M4 y responde una pregunta en 80 ms en Metal o 19 ms en una A100 con CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3-Omni-2B (modelo omni-modal de decision, System One; sin generacion autorregresiva de tokens) |
| Parametros totales | 2,2B (aproximadamente 2.200 millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (q8_2f, pesos 8-bit, encoders vision/audio 16-bit) y 4 bits (q4tp, pesos 4-bit, encoders 16-bit) |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl (17 idiomas) |
| Licencia | lfm1.0 (licencia propia de Liquid AI, etiquetada como "other") |
| Formato de pesos | CMF (fichero unico del motor cortiq); modelo base en safetensors |
| Tamano de fichero | 2,63 GB (q8_2f) / 1,80 GB (q4tp) |
| Pipeline | any-to-any |
| Libreria | cortiq |
| Modelo base | LiquidAI/d1-Omni-2B |

## Arquitectura y entrenamiento

La arquitectura subyacente es LFM3-Omni-2B de Liquid AI, un modelo omni-modal que integra un codificador de vision, un codificador de audio y un tronco de lenguaje. En este empaquetado, el audio se procesa en float32 sobre CPU y el resto de capas (tronco, cabeza de vocabulario y encoder de vision) se ejecutan en GPU. El modelo no funciona como un generador autoregresivo clasico: formula cada pregunta como una consulta estructurada y la resuelve en un unico forward pass, produciendo una distribucion de probabilidad sobre las opciones o un valor extraido con su span. Esto es lo que el autor denomina "System One", en contraposicion a los modelos de razonamiento multi-paso ("System Two").

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada. El empaquetado incluye un fichero `calibration.json` embebido que se aplica a todas las respuestas para calibrar las probabilidades. La cuantizacion se ha validado contra el checkpoint bf16 original ejecutado en float32 con Transformers: en cinco peticiones de prueba (ticket de soporte, factura, registro JSON, imagen con conteos y cajas, y peticion hablada), la version q8_2f coincide en 22 de 22 respuestas con una diferencia maxima de probabilidad de 0,005, y la q4tp en 21 de 22 con una diferencia maxima de 0,13 (la respuesta discrepante, `billing` frente a `shipping`, era casi empate en el original: 0,52 frente a 0,46).

## Capacidades

- Clasificacion binaria (`noul`): responde si/no con P(yes) calibrada.
- Eleccion unica (`choice`): selecciona una de las opciones definidas en `criteria` y devuelve confianza y distribucion de probabilidades.
- Eleccion multiple (`choice` con `"multiple": true`): devuelve todas las opciones aplicables con su P(yes) individual.
- Puntuacion ordinal (`score`): asigna uno de 2 a 10 niveles ordenados, con mediana, confianza y leyenda.
- Extraccion de valores (`text`, `number`, `date`): lee un valor del estado y devuelve el valor, el span y un indicador `found`.
- Estimacion numerica con rango (`number` con `range` y `step`): devuelve la mediana y un intervalo p10-p90.
- Deteccion de objetos (`box`, `boxes`): localiza uno o varios objetos en una imagen y devuelve coordenadas normalizadas (top, bottom, left, right), confianza y conteo.
- Entrada multimodal: texto, JSON, imagenes y clips de audio (WAV; otros formatos via ffmpeg; ruta local, data URL o URL HTTP(S)).
- Multiples preguntas por peticion: hasta 16 preguntas formuladas sobre el mismo estado.
- Soporte multilingue en 17 idiomas (en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl).
- No soporta generacion libre de texto ni tool calling generativo; su salida es siempre una respuesta tipada a una pregunta estructurada.

## Casos de uso

- Enrutamiento de tickets de soporte: se formula una pregunta `choice` con categorias (`billing`, `shipping`, `technical`...) sobre el texto del ticket; el modelo devuelve la categoria con probabilidad calibrada en decenas de milisegundos, lo que permite clasificar en tiempo real sin un LLM generativo.
- Extraccion de campos de facturas y documentos: preguntas `text`, `number` y `date` sobre el texto o el JSON del documento devuelven el valor y el span exacto, con `found` para descartar campos ausentes. Adecuado para pipelines de contabilidad automatizada.
- Analisis de llamadas de atencion al cliente: con `--audio` se procesa un clip WAV y se pregunta si el cliente hace una reserva (`noul`), para cuantas personas (`number` con rango) y de que trata (`choice`). El ejemplo de la model card resuelve una frase de 3 segundos en 0,30 s en un MacBook Air M4.
- Moderacion y verificacion de contenido visual: preguntas `box` y `boxes` sobre una imagen de 640×360 localizan objetos y cuentan instancias; util para control de calidad en fabricacion o inventario.
- Clasificacion de correo entrante en un servidor sin GPU dedicada: la cuantizacion q4tp (1,80 GB) corre en CPU o en GPU integrada via Vulkan/DX12, lo que permite desplegar el modelo en un servidor modesto.
- Extraccion estructurada en tiempo real desde un flujo de audio: con latencias de 0,30-0,47 s por clip de 3,3 s en Metal o Vulkan, se puede encadenar la clasificacion de segmentos de audio en un pipeline de transcripcion en vivo.
- Validacion de formularios y registros JSON: preguntas `score` sobre la calidad de un registro o `choice` sobre su tipo, integradas en un servicio Rust con `cortiq serve`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card proporciona mediciones de latencia y fidelidad de cuantizacion:

| Metrica | q8_2f | q4tp |
|---|---|---|
| Coincidencia con original (5 peticiones) | 22 de 22 | 21 de 22 |
| Diferencia maxima de probabilidad | 0,005 | 0,13 |
| Tamano | 2,63 GB | 1,80 GB |

Latencia por peticion (una a la vez, tras warm-up; medianas de 30):

| Hardware | Peticion | q8_2f | q4tp |
|---|---|---:|---:|
| A100 40 GB, CUDA | 1 pregunta (43 tokens) | 19 ms | 19 ms |
| A100 40 GB, CUDA | 3 preguntas (123 tokens) | 32 ms | 32 ms |
| A100 40 GB, CUDA | 5 preguntas (228 tokens) | 63 ms | 65 ms |
| A100 40 GB, CUDA | imagen 640×360 + 4 preguntas (580 tokens) | 93 ms | 90 ms |
| A40 48 GB, Vulkan | 1 pregunta | 55-66 ms | 40-50 ms |
| A40 48 GB, Vulkan | 3 preguntas | 75 ms | 64 ms |
| A40 48 GB, Vulkan | 3 preguntas sobre clip de 3,3 s | 0,67 s | 0,47 s |
| MacBook Air M4, Metal | 1 pregunta | no disponible | 80 ms |
| MacBook Air M4, Metal | 3 preguntas | no disponible | 150 ms |
| MacBook Air M4, Metal | 5 preguntas | no disponible | 293 ms |
| MacBook Air M4, Metal | imagen 640×360 + 4 preguntas | no disponible | 0,87 s |
| MacBook Air M4, Metal | 3 preguntas sobre clip de 3,3 s | no disponible | 0,30 s |

Coste del encoder de vision dentro de una peticion con imagen (cortiq 0.9.41):

| Imagen | A100 CUDA | A100 Vulkan | MacBook Air M4 Metal |
|---|---:|---:|---:|
| 640×360 | 33 ms | 57 ms | 0,15 s |
| 640×480 | 45 ms | 66 ms | 0,21 s |

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,6 GB para q8_2f y 1,8 GB para q4tp (tamano del fichero de pesos; el audio se procesa en CPU en float32).
- GPU recomendadas: NVIDIA A100 40 GB y A40 48 GB con CUDA o Vulkan; cualquier GPU NVIDIA, AMD o Intel compatible con Vulkan o DX12; Apple Silicon con Metal.
- Cabe en GPU consumer: si, gracias a los 1,8-2,6 GB de pesos. Un MacBook Air M4 (10 nucleos de GPU, sin ventilador) ejecuta q4tp con latencias de 80 ms por pregunta.
- Opciones de despliegue: motor cortiq (Rust, sin Python), con `cortiq serve` para modo servidor y `cortiq system-one` para CLI. Compilacion con `cargo install cortiq-cli` (anadir `--features cuda` para CUDA). Backends: CUDA, Vulkan, DX12, Metal y CPU.
- Latencia y throughput: 19 ms por pregunta en A100 CUDA; 80 ms en MacBook Air M4 Metal; una imagen de 640×360 con cuatro preguntas en 90-93 ms en A100 CUDA y 0,87 s en M4. No se proporcionan cifras de throughput con peticiones concurrentes.
- Versiones minimas: cortiq 0.9.41 o superior; binarios precompilados para Linux, macOS y Windows en la pagina de releases del repositorio CMF.

## Comparativa con modelos similares

No se dispone de datos de benchmarks que permitan una comparativa de rendimiento con alternativas. A continuacion se comparan caracteristicas estructurales con modelos de la misma categoria (modelos pequenos multimodales o de clasificacion/extraccion):

| Modelo | Parametros | Contexto | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| d1-Omni-2B-cmf (este) | 2,2B | no disponible | texto, JSON, imagen, audio | respuestas tipadas con probabilidades | lfm1.0 | Hugging Face + cortiq |
| LiquidAI/d1-Omni-2B (base) | 2,2B | no disponible | texto, JSON, imagen, audio | respuestas tipadas | lfm1.0 | Hugging Face (safetensors, Transformers) |
| LLM generativos pequenos (p. ej. familia sub-3B) | 1-3B | variable | texto (vision en algunas variantes) | texto generado | variable | Hugging Face, llama.cpp, Ollama |
| Clasificadores dedicados (BERT-like) | 0,1-0,5B | limitado | texto | etiqueta | variable | Hugging Face |

La diferencia clave frente a LLM generativos es que d1-Omni-2B no produce texto libre: devuelve respuestas estructuradas con calibracion, lo que elimina el parseo posterior y reduce la latencia. Frente a clasificadores BERT-like, anade multimodalidad (imagen y audio) y extraccion de spans y cajas. No se dispone de datos para comparar precision.

## Limitaciones y advertencias

- No es un modelo generativo: no puede mantener conversaciones abiertas ni producir texto libre; solo responde preguntas estructuradas predefinidas.
- Riesgo de alucinacion en la extraccion: un valor o caja con `found` inferior a 0,5 se devuelve como `null`, pero valores por encima de ese umbral pueden ser incorrectos; conviene validar en produccion.
- La cuantizacion q4tp introduce diferencias: una de 22 respuestas de prueba difirio del original (aunque era un casi empate en el modelo base, 0,52 frente a 0,46). Para maxima fidelidad se recomienda q8_2f.
- El audio se procesa en CPU en float32, lo que limita el rendimiento en peticiones con audio frente a las de texto o imagen.
- El encoder de vision consume una parte significativa del tiempo de una peticion con imagen (33 ms de 93 ms en A100 CUDA para 640×360).
- Licencia lfm1.0: es una licencia propia de Liquid AI, no una licencia open source estandar; es necesario revisar sus terminos antes de un uso comercial.
- El formato CMF y el motor cortiq son especificos de este ecosistema; no se puede cargar el fichero con llama.cpp, vLLM, TGI u Ollama.
- No se dispone de informacion sobre sesgos, composicion del dataset de entrenamiento ni evaluaciones de seguridad.
- El limite maximo de preguntas por peticion es de 16; la informacion sobre el limite de contexto no esta disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infosave/d1-Omni-2B-cmf
- Modelo base: https://huggingface.co/LiquidAI/d1-Omni-2B
- Repositorio del formato CMF y motor cortiq: https://github.com/infosave2007/cmf
- Pagina de releases de cortiq (binarios Linux, macOS, Windows): https://github.com/infosave2007/cmf/releases
