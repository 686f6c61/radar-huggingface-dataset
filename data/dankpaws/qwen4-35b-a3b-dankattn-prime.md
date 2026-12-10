# Dankpaws/Qwen4-35B-A3B-DankAttn-Prime

## Resumen

Qwen4-35B-A3B-DankAttn-Prime es un empaquetado de pesos del modelo Qwen4-35B-A3B (Alibaba Qwen Team), preparado por el usuario Dankpaws para su motor de inferencia DankAttn sobre Apple Silicon con Metal 4. No se trata de un modelo nuevo ni de un fine-tuning: es una cuantizacion mixta optimizada (denominada `pack-w8mix-cp`) que mantiene la fidelidad numerica del original mientras reduce el espacio en disco a 62,7 GB para caber en Macs de 96 GB de memoria unificada.

El modelo base es un transformer MoE con 40 capas, 256 expertos enrutados y top-8 activacion, con torre de vision (pipeline image-text-to-text). El pack combina pesos densos en FP16 con expertos en W8 (grupo 64), ademas de una tabla n-gram PLE de aproximadamente 20,5B parametros almacenada en 8-bit y leida desde SSD bajo demanda. Incluye cabezas de decodificacion especulativa (overlay Dflash2, MTP nativo y sub-draft de 32K) que no alteran la salida.

Su relevancia es practica: demuestra que un MoE de esta escala puede ejecutarse en hardware de consumo profesional (Mac Studio M5 Ultra) con 108,8 tok/s sin especulacion y 218,3 tok/s con ella, manteniendo un KL de 0,0171 frente a la referencia f32. Es el pack mas fiel de la familia DankAttn para Qwen4, a costa de un mayor tamano en disco frente a las variantes w8 y w4g64.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4_moe`), 40 capas, 256 expertos, top-8; torre de vision |
| Parametros totales | no disponible (modelo base Qwen4-35B-A3B; la tabla PLE suma ~20,5B adicionales) |
| Parametros activos | no disponible (top-8 de 256 expertos) |
| Longitud de contexto | 128K–256K segun variante; este pack medido a 32K y 128K (memoria cableada 52,5 GB y 55,1 GB) |
| Tipos de cuantizacion | Mixta: densos FP16, proyecciones `gdn.in`/`attn.in` W8, expertos W8-g64, tabla PLE 8-bit affine (grupo 32), MTP W8 denso / W4-g64 expertos, vision W8-g64 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (motor DankAttn: MIT) |
| Formato de pesos | Pack propietario DankAttn (`.bin` por grupo: `ngram-*.bin`, `pack-df2-00.bin`, `pack-mtp-00.bin`, `pack-dh-00.bin`, sub-pack `vision/`) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos con 40 capas, 256 expertos enrutados y activacion top-8, al que se anade una torre de vision para tareas image-text-to-text. Este pack no reentrena ni modifica el modelo: redistribuye los pesos del checkpoint original de Qwen en un formato optimizado para el motor DankAttn. La decision de cuantizacion es selectiva: los expertos enrutados van a W8 con grupo 64, los pesos densos en FP16, y solo las dos proyecciones de entrada grandes (`gdn.in`, `attn.in`, 0,95 GB de los 2,3 GB leidos por token) bajan a W8 porque un estudio por grupo contra la referencia f32 determino que su coste en calidad es despreciable. Los grupos pequenos (router, entrada del experto compartido, hyper-connections, `gdn.out`) permanecen en FP16 porque concentran casi todo el error del pack all-W8.

La innovacion principal del empaquetado es la tabla PLE n-gram de aproximadamente 20,5B parametros en 8-bit affine (grupos de 32, escalas junto a cada fila, 23,0 GB en 128 ficheros), que se lee desde SSD bajo demanda sin ocupar VRAM. El pack incluye tres mecanismos de decodificacion especulativa: el drafter overlay Dflash2 de RadixArk, la cabeza MTP nativa y una sub-cabeza draft de 32K. Segun el autor, la especulacion no altera la salida: 110/110 prompts identicos con especulacion on y off a T=0 y T=1.0. Las activaciones van en FP16 hacia `matmul2d` de Metal 4 con acumulacion f32.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto largo.
- Razonamiento y matemáticas (heredados del modelo base Qwen4-35B-A3B; sin benchmarks publicados en este pack).
- Generacion de codigo (capacidad del base; no verificada en la informacion disponible).
- Vision multimodal: pipeline image-text-to-text con torre de vision W8-g64 cargada automaticamente.
- Decodificacion especulativa con salida identica a la decodificacion normal (exactitud verificada en 110 prompts).
- Servidor compatible con la API de OpenAI mediante `dankattn run`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac Studio de 96 GB: el pack esta disenado para ejecutarse integramente en un M5 Ultra con 64 nucleos GPU, con 52,5 GB de memoria cableada a 32K de contexto y 55,1 GB a 128K, sin necesidad de GPU dedicada.
- Asistente conversacional de contexto largo: la ventana de 128K–256K (segun variante) permite mantener conversaciones multi-turno con documentos extensos; el prefill medido de 6.929 tok/s a 100K hace viable cargar corpus grandes.
- Procesamiento de imagenes y texto: la torre de vision integrada permite tareas image-text-to-text (descripcion, extraccion de informacion de capturas o documentos escaneados) en el mismo motor.
- Generacion de codigo en local con baja latencia: a 218,3 tok/s con especulacion, resulta adecuado para autocompletado o generacion interactiva en un entorno de desarrollo sobre macOS.
- Prototipado de agentes y pipelines: el servidor compatible con OpenAI permite conectar frameworks existentes sin adaptadores, aunque el soporte de tool calling no esta documentado en este pack.
- Evaluacion de cuantizaciones: con metricas KL y top-1 publicadas frente a la referencia f32, sirve como referencia para comparar los packs w8 y w4g64 en terminos de calidad frente a velocidad y tamano.
- Despliegue de investigacion en Apple Silicon: util para reproducir experimentos con un MoE de 40 capas y 256 expertos sin infraestructura CUDA.

## Benchmarks y rendimiento

Protocolo v0.3, Mac Studio M5 Ultra (GPU de 64 nucleos, 96 GB), 2026-12-10:

| Metrica | Este pack | w8 | w4g64 |
|---|---:|---:|---:|
| Decode sin especulacion | 108,8 tok/s | 119,3 tok/s | 126,3 tok/s |
| Decode con especulacion | 218,3 tok/s | 208,7 tok/s | 245,4 tok/s |
| KL vs f32 (wikitext-2, pos. 256–511) | 0,0171 | 0,0283 | 0,0863 |
| Top-1 vs f32 | 95,2% | 93,2% | 88,9% |
| Tamano en disco | 62,7 GB | 48,5 GB | ~35 GB |

Datos adicionales del pack: prefill de 7.489 tok/s a 8K y 6.929 tok/s a 100K; exactitud de 110/110 prompts identicos con especulacion on y off a T=0 y T=1.0, 0 errores. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada: 96 GB recomendados (Mac Studio M5 Ultra); memoria cableada de 52,5 GB a 32K de contexto y 55,1 GB a 128K.
- GPU: Apple Silicon con Metal 4; medido en M5 Ultra de 64 nucleos GPU. No compatible con CUDA ni con GPUs dedicadas segun la informacion disponible.
- Alternativas para equipos menores: `DankAttn-w4g64` cabe en 32 GB; `DankAttn-w8` permite 128K–256K de contexto en 64 GB.
- Almacenamiento: 62,7 GB en disco para el pack; la tabla PLE (23,0 GB) se lee desde SSD bajo demanda, por lo que se recomienda SSD rapido.
- Software: DankAttn v2026.12.10 o superior (versiones anteriores rechazan el pack al cargar). Motor MIT-licensed.
- Despliegue: `dankattn pull` + `dankattn run`, con servidor compatible con la API de OpenAI. No se documentan opciones vLLM, llama.cpp, Ollama ni TGI para este formato.
- Rendimiento: 108,8 tok/s sin especulacion y 218,3 tok/s con especulacion en decode; prefill 7.489 tok/s a 8K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KL / top-1) | Tamano en disco | Hardware | Licencia |
|---|---|---|---|---|---|---|
| DankAttn-Prime (este) | MoE 40 capas, 256 expertos, top-8 + PLE ~20,5B | 32K–128K medido | 0,0171 / 95,2% | 62,7 GB | Mac 96 GB | Apache 2.0 |
| DankAttn-w8 | mismo base | 128K–256K | 0,0283 / 93,2% | 48,5 GB | Mac 64 GB | Apache 2.0 |
| DankAttn-w4g64 | mismo base | no disponible | 0,0863 / 88,9% | ~35 GB | Mac 32 GB | Apache 2.0 |

No se dispone de comparativas con modelos de otros ecosistemas (CUDA, llama.cpp) en la informacion proporcionada, ya que este pack solo es ejecutable con el motor DankAttn.

## Limitaciones y advertencias

- Dependencia total del motor DankAttn: el pack no carga en versiones anteriores a v2026.12.10 ni en otros runtimes; no hay conversion documentada a GGUF, safetensors ni vLLM.
- Exclusivo de Apple Silicon con Metal 4: no es desplegable en GPUs NVIDIA, AMD ni en CPU x86 segun la informacion disponible.
- Requiere 96 GB de memoria unificada para el contexto completo; en equipos de 64 GB o 32 GB hay que usar los packs w8 o w4g64, con mayor perdida de calidad.
- La tabla PLE se lee desde SSD bajo demanda: el rendimiento depende de la velocidad del almacenamiento y no se documenta el impacto en latencia.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion proporcionada; se heredan del modelo base Qwen4-35B-A3B.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingue.
- Soporte de tool calling, agentes y modo thinking no documentado en este pack.
- Licencia Apache 2.0 permite uso comercial, pero el motor DankAttn es MIT y el modelo base tiene su propia atribucion a Alibaba Qwen Team y RadixArk (drafter Dflash2).
- Creado el 2026-12-10 con 0 descargas y 0 likes: sin validacion independiente de la comunidad.
- La cuantizacion W8 en expertos introduce un KL de 0,0171 frente a f32; para aplicaciones sensibles a la fidelidad numerica conviene validar con el checkpoint original.

## Enlaces

- Hugging Face: https://huggingface.co/Dankpaws/Qwen4-35B-A3B-DankAttn-Prime
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter Dflash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Variante w4g64: https://huggingface.co/Dankpaws/Qwen4-35B-A3B-DankAttn-w4g64
- Variante w8: https://huggingface.co/Dankpaws/Qwen4-35B-A3B-DankAttn-w8
- Repositorio del motor: https://github.com/Dankpaws/DankAttn
- Benchmarks: https://bench.dankpaws.com/
