# infosave/Aion-1.0-Instruct-2.3B-cmf

## Resumen

Aion-1.0-Instruct-2.3B-cmf es una distribucion cuantizada del modelo Aion-1.0-Instruct-2.3B de Microsoft, un modelo de 2.300 millones de parametros disenado para ejecucion en dispositivo (on-device) con tareas de resumen, reescritura y chat en ocho idiomas y una ventana de contexto de 32.768 tokens. Esta version la publica el usuario infosave en formato CMF (Cortiq Model Format), un contenedor de pesos pensado para el motor de inferencia `cortiq`, escrito en Rust y sin dependencias de Python ni de frameworks de machine learning.

La relevancia de esta ficha radica en que demuestra que un modelo de 2.3B puede servirse con perdida de calidad minima respecto al original en bf16, con ficheros de 1,41 GB (4 bits) y 2,31 GB (8 bits), y con soporte para CUDA, Vulkan/DX12 y Metal. El autor reporta perplejidad WikiText-2 de 14,25 (8 bits) y 14,61 (4 bits) frente a 14,24 del modelo en bf16, y respuestas greedy identicas palabra por palabra con Transformers para el fichero de 8 bits.

El modelo base es propiedad de Microsoft; esta publicacion es una redistribucion cuantizada bajo licencia MIT, con el modelo original como referencia. La ficha se centra en la version CMF, pero incluye datos del modelo base cuando estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Microsoft Aion-1.0-Instruct-2.3B); distribucion en formato CMF para el motor cortiq |
| Parametros totales | 2.300 millones (2.3B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | 8 bits (q8_2f, por defecto) y 4 bits GPTQ con embeddings en 8 bits (q4tp) |
| Idiomas soportados | en, de, es, pt, it, fr, zh, ja |
| Licencia | MIT |
| Formato de pesos | CMF (contenedor propio de cortiq); ficheros `Aion-1.0-Instruct-2.3B-q8_2f.cmf` (2,31 GB) y `Aion-1.0-Instruct-2.3B-q4tp.cmf` (1,41 GB) |
| Tamano del repositorio | 3,7 GB |
| Modelo base | microsoft/Aion-1.0-Instruct-2.3B |
| Libreria de inferencia | cortiq (Rust), version 0.9.9 o superior |
| Backends | CUDA, Vulkan, DX12, Metal, CPU |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo base mas alla de su naturaleza transformer y su tamano de 2.3B parametros. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Lo que si se documenta es el proceso de cuantizacion de esta distribucion: los pesos de 4 bits se redondearon con GPTQ sobre 4.096 tokens de WikiText-2, codigo y respuestas del propio modelo en su plantilla de chat, aplicando escalas por canal y un refinamiento especifico para codigo. El fichero de 8 bits se genera con la variante q8_2f del formato CMF.

La innovacion tecnica principal de esta publicacion no esta en el modelo sino en el empaquetado y el motor: CMF agrupa los pesos en un unico fichero que `cortiq` carga directamente sin conversion previa, y el motor implementa la plantilla de chat y el parseo de tool calls del modelo. El autor reporta que las respuestas greedy del fichero de 8 bits coinciden palabra por palabra con Transformers en CUDA, Vulkan y CPU. La perplejidad sobre ventanas de 4.096 tokens (mas alla de la ventana deslizante de 2.048) es de 9,47 para q8_2f, 9,46 para bf16 y 9,70 para q4tp.

## Capacidades

- Generacion de texto y chat multi-turno en ocho idiomas (ingles, aleman, espanol, portugues, italiano, frances, chino y japones).
- Resumen de documentos y reescritura de texto, que son las tareas para las que Microsoft posiciona el modelo.
- Soporte de tool calling / function calling: el motor `cortiq` renderiza la plantilla de chat y parsea las llamadas a herramientas del modelo.
- Razonamiento de varios pasos y uso como agente, segun la orientacion "Instruct" del modelo base.
- Matematicas y resolucion de problemas aritmeticos (GSM8K 71,57 en 5-shot con el fichero de 8 bits).
- Seguimiento de instrucciones (IFEval 81,36 en 0-shot con el fichero de 8 bits).
- Conocimiento general y respuesta a preguntas (MMLU 55,14 en 0-shot con el fichero de 8 bits).
- Ejecucion en dispositivo con contexto largo de hasta 32.768 tokens, con memoria de tarjeta contenida (hasta 3,5 GB en el caso de 4 bits sobre una L4 con prompts de 30.000 tokens).

## Casos de uso

- Resumen de documentos largos en local: con 32.768 tokens de contexto y un consumo de memoria de 2,2 a 3,5 GB en una GPU de 24 GB, el modelo puede resumir informes, actas o articulos completos sin enviar datos a la nube, lo que encaja en entornos con requisitos de privacidad.
- Reescritura y edicion de texto: el modelo esta orientado a tareas de rewriting; se puede integrar en un editor o CMS para reformular parrafos, ajustar tono o simplificar lenguaje tecnico manteniendo el significado.
- Chat de atencion al cliente en ocho idiomas: la ventana de contexto permite conversaciones multi-turno con historial extenso, y el soporte multilingue cubre los mercados habituales de Europa y Asia sin modelos separados por idioma.
- Asistente integrado en aplicaciones de escritorio: al ejecutarse sobre Metal (MacBook Air M4 a 59,6 tok/s con 4 bits) y sobre CPU (40,2 tok/s), puede embeberse en apps nativas sin GPU dedicada, con latencia interactiva.
- Clasificacion y extraccion de informacion en pipelines por lotes: el throughput de 129 tok/s (4 bits, CUDA, L4) y la lectura de prompts de 2.048 tokens en 0,32 s permiten procesar volumenes moderados de documentos en una sola GPU de gama media.
- Agente con tool calling en flujos de automatizacion: el parseo de llamadas a herramientas en `cortiq` permite conectar el modelo a APIs internas para consultar bases de datos, crear tickets o lanzar tareas, con razonamiento de varios pasos.
- Despliegue en hardware heterogeneo: los backends CUDA, Vulkan/DX12 y Metal permiten reutilizar el mismo fichero en estaciones con GPU NVIDIA, AMD o Intel y en equipos Apple, lo que simplifica la distribucion en flotas mixtas.
- Prototipado y evaluacion de modelos pequenos: al ser un modelo de 2.3B con licencia MIT y ficheros de 1,41 GB, es util para experimentar con tecnicas de cuantizacion y motores de inferencia en una sola maquina.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos con lm-evaluation-harness 0.4.13, plantilla de chat del modelo con fecha fija y decodificacion greedy, sobre NVIDIA L4 (24 GB) en Google Colab. La columna bf16 es Transformers 5.22.1 como referencia.

| Benchmark | Setting | Tarjeta de Microsoft | Transformers bf16 | q8_2f | q4tp |
|---|---|---:|---:|---:|---:|
| MMLU | 0-shot | 55,15 | 54,87 | 55,14 | 54,55 |
| MMLU-Pro | 5-shot | 33,35 | 32,27 | 32,46 | 31,24 |
| GSM8K | 5-shot, hasta 1024 tokens, flexible match | 74,91 | 71,95 | 71,57 | 68,99 |
| IFEval | 0-shot, chat | 83,90 | 81,73 | 81,36 | 79,50 |

Perplejidad WikiText-2:

| Fichero | Cuantizacion | Tamano | WikiText-2 ppl | Rust ppl | Python ppl |
|---|---|---:|---:|---:|---:|
| q8_2f | 8 bits | 2,31 GB | 14,25 | 7,66 | 7,26 |
| q4tp | 4 bits GPTQ, embeddings 8 bits | 1,41 GB | 14,61 | 7,83 | 7,43 |
| Transformers bf16 | — | 4,58 GB | 14,24 | 7,66 | 7,26 |

Rendimiento en NVIDIA L4 (24 GB), `cortiq bench --core`, una sola secuencia, 64 tokens de decodificacion:

| Backend | Prompt (tokens) | Primer token q4tp (s) | Primer token q8_2f (s) | Decode q4tp (tok/s) | Decode q8_2f (tok/s) | Memoria pico q4tp (GB) | Memoria pico q8_2f (GB) |
|---|---:|---:|---:|---:|---:|---:|---:|
| CUDA | 2.048 | 0,32 | 0,34 | 116,9 | 80,4 | 2,2 | 3,3 |
| CUDA | 8.192 | 1,72 | 1,79 | 106,3 | 75,2 | 2,5 | 3,6 |
| CUDA | 16.384 | 4,15 | 4,31 | 95,7 | 69,8 | 2,9 | 4,0 |
| CUDA | 30.000 | 9,92 | 10,1 | 79,7 | 61,0 | 3,5 | 4,7 |
| Vulkan | 2.048 | 0,62 | 1,21 | 82,8 | 64,0 | 3,1 | 3,7 |
| Vulkan | 8.192 | 3,83 | 6,20 | 73,7 | 57,8 | 3,4 | 4,2 |
| Vulkan | 16.384 | 10,3 | 15,0 (truncado en la fuente) | no disponible | no disponible | no disponible | no disponible |

Sin prompt, la decodificacion es de 129,1 tok/s (q4tp) y 86,3 tok/s (q8_2f) en CUDA, y de 110,0 y 78,6 tok/s en Vulkan. En MacBook Air M4 (24 GB): 59,6 tok/s (q4tp) y 38,6 tok/s (q8_2f) por Metal; 40,2 y 28,2 tok/s en CPU sola.

## Requisitos de hardware

- VRAM estimada: 2,2 GB (q4tp) y 3,3 GB (q8_2f) con prompts de 2.048 tokens en CUDA; hasta 3,5 GB y 4,7 GB respectivamente con prompts de 30.000 tokens.
- GPU recomendadas: NVIDIA L4 (24 GB) es el banco de pruebas publicado; cualquier GPU NVIDIA con al menos 4-5 GB libres es suficiente. La MMLU-Pro de q4tp se midio tambien en una RTX 3060.
- GPU consumer: si, cabe en tarjetas de 6-8 GB o mas (RTX 3060, RTX 4060, RTX 4090) y en Apple silicon con Metal. En MacBook Air M4 (24 GB) alcanza 59,6 tok/s con el fichero de 4 bits.
- Backends de despliegue: `cortiq` (motor Rust, CLI `cortiq run` y servidor `cortiq serve`) con CUDA, Vulkan, DX12, Metal y CPU. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible; el formato CMF es especifico de cortiq.
- Instalacion: `cargo install cortiq-cli` (anadir `--features cuda` para CUDA; variable `CMF_GPU=cuda`), version 0.9.9 o superior. Binarios precompilados para Linux, macOS y Windows en la pagina de releases del proyecto.
- Latencia y throughput: primer token en 0,32 s (2.048 tokens, q4tp, CUDA) y 9,92 s (30.000 tokens); decodificacion entre 61 y 129 tok/s segun fichero y backend. En Vulkan el primer token es aproximadamente el doble de lento que en CUDA para prompts largos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / motor | Notas |
|---|---|---:|---|---|---|
| Aion-1.0-Instruct-2.3B-cmf (q8_2f) | 2,3B | 32.768 | MIT | CMF / cortiq | MMLU 55,14; GSM8K 71,57; IFEval 81,36; 2,31 GB |
| Aion-1.0-Instruct-2.3B-cmf (q4tp) | 2,3B | 32.768 | MIT | CMF / cortiq | MMLU 54,55; GSM8K 68,99; IFEval 79,50; 1,41 GB |
| Aion-1.0-Instruct-2.3B (bf16, Microsoft) | 2,3B | 32.768 | MIT | safetensors / Transformers | Referencia sin cuantizar; 4,58 GB; MMLU 54,87 |
| Aion-1.0-Instruct-2.3B Turbo-cmf | 2,3B | 32.768 | MIT | CMF / cortiq | Variante del mismo autor orientada a prompts largos con memoria de tarjeta contenida |

No se dispone en la informacion proporcionada de datos de otros modelos de la misma categoria (por ejemplo, alternativas de 2-3B de otros fabricantes) para una comparacion cuantitativa. Los unicos puntos de referencia publicados son el modelo base en bf16 y la variante Turbo del mismo autor.

## Limitaciones y advertencias

- El modelo tiene 2,3B parametros: su conocimiento factual y su capacidad de razonamiento son limitados en comparacion con modelos de decenas de miles de millones de parametros. MMLU de 55,14 y MMLU-Pro de 32,46 reflejan ese techo.
- Riesgo de alucinacion inherente a los modelos de lenguaje; en tareas de resumen y reescritura conviene verificar los hechos contra la fuente.
- La cuantizacion de 4 bits introduce una degradacion medible: hasta 3 puntos en los benchmarks de Microsoft respecto a bf16, con GSM8K cayendo de 71,57 a 68,99. Para produccion con requisitos de exactitud, el fichero de 8 bits es la opcion recomendada por el propio autor.
- La ventana de contexto es de 32.768 tokens, pero el autor documenta una ventana deslizante de 2.048 tokens en el modelo base; el rendimiento en perplejidad empeora ligeramente mas alla de ese limite (9,47 frente a 9,46 en bf16 sobre ventanas de 4.096).
- El soporte de idiomas se limita a los ocho declarados (en, de, es, pt, it, fr, zh, ja); no hay datos publicados sobre calidad por idioma.
- El formato CMF solo es compatible con el motor `cortiq`; no se puede cargar directamente en vLLM, llama.cpp, Ollama, TGI ni Transformers sin conversion, y no se documenta una herramienta de conversion en la informacion disponible.
- Licencia MIT: permite uso comercial y modificacion, pero el modelo base es de Microsoft y el autor de esta distribucion es un tercero (infosave); conviene revisar los terminos del modelo original antes de un despliegue comercial.
- El repositorio tiene 737 descargas y 1 like en el momento de la consulta, lo que indica una adopcion muy baja y poca validacion independiente de los resultados reportados.
- La tabla de rendimiento en Vulkan para prompts de 16.384 tokens aparece truncada en la fuente; no se dispone de los valores completos de ese escenario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infosave/Aion-1.0-Instruct-2.3B-cmf
- Modelo base en Hugging Face: https://huggingface.co/microsoft/Aion-1.0-Instruct-2.3B
- Repositorio del formato CMF y del motor cortiq: https://github.com/infosave2007/cmf
- Binarios precompilados de cortiq: https://github.com/infosave2007/cmf/releases
- Scripts de evaluacion: https://github.com/infosave2007/cmf/pull/220
- Variante Turbo para prompts largos: https://huggingface.co/infosave/Aion-1.0-Instruct-2.3B-Turbo-cmf
