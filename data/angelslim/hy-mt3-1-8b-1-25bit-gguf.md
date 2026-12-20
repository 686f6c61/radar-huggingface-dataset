# AngelSlim/Hy-MT3-1.8B-1.25bit-GGUF

## Resumen

Hy-MT3-1.8B-1.25bit-GGUF es una cuantizacion ternaria extrema (aproximadamente 1,31 bits por peso) del checkpoint de traduccion Hy-MT3-1.8B de AngelSlim, publicado en formato GGUF para su uso con llama.cpp. El modelo base pertenece a la tercera generacion de la familia Hy-MT de Tencent, dedicada especificamente a traduccion automatica multilingue, y en esta variante se ha comprimido hasta un peso de repositorio de 0,5 GB manteniendo un rendimiento cercano al modelo original en BF16.

La relevancia de esta ficha radica en que demuestra que es posible ejecutar un modelo de traduccion de 1.791 millones de parametros en hardware muy limitado (incluso CPU) con una perdida de calidad moderada: en FLORES-200 pasa de 82,15 en BF16 a 80,06 en la version de 1,25 bits, y en WMT26 de 70,39 a 67,11. El modelo soporta 102 idiomas, incluidos 64 nuevos respecto a Hy-MT2, y se distribuye con licencia Apache 2.0.

La arquitectura es `hunyuan_v1_dense` con 32 capas y tamano oculto de 2048. Esta variante GGUF requiere una compilacion de llama.cpp que incluya el kernel ternario STQ1_0 (PR #22836 de ggml-org/llama.cpp), por lo que no funciona con versiones estandar sin ese parche.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | hunyuan_v1_dense (transformer denso, 32 capas, hidden size 2048) |
| Parametros totales | 1.791.080.448 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF ternario STQ1_0 (~1,31 bpw); el modelo base ofrece bf16, Q8, Q4_K_M y 2bit |
| Idiomas soportados | 102 idiomas (33 heredados de Hy-MT2, 5 dialectos/minorias chinas, 64 nuevos en Hy-MT3) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con kernel STQ1_0); pesos BF16 pre-packing en AngelSlim/Hy-MT3-1.8B-1.25bit |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `hunyuan_v1_dense`, un transformer denso con 32 capas y dimension oculta de 2048, disenado especificamente para tareas de traduccion. La cuantizacion a 1,25 bits utiliza un esquema ternario (STQ1_0) que reduce el peso a aproximadamente 1,31 bits por parametro y comprime el repositorio a 0,5 GB, frente a los varios GB que ocuparia el modelo en BF16.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que Hy-MT3 es la tercera generacion de la familia y que amplia la cobertura de 38 a 102 idiomas respecto a Hy-MT2, pero no detalla el proceso de entrenamiento. El informe tecnico referenciado (arXiv:2611.27673) contiene la tabla de resultados GEMBA XX<=>XX de 33 idiomas y todas las parejas, que se usa como referencia comparativa.

## Capacidades

- Traduccion automatica multilingue entre 102 idiomas, incluidas parejas de bajo recursos y dialectos chinos (tibetano, mongol tradicional, cantonés, kazajo en alfabeto arabe, uigur).
- Traduccion con instrucciones especificas (IFMTBench), es decir, seguir indicaciones sobre el estilo o el formato de la traduccion.
- Generacion de texto conversacional (etiqueta `conversational` en el Hub).
- Soporte de plantilla Jinja (`--jinja` en llama.cpp), lo que permite aplicar plantillas de chat.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se documentan capacidades de codigo, matematicas, vision, audio, tool calling ni agentes en la informacion disponible.

## Casos de uso

- Traduccion de documentacion tecnica en pipelines de CI/CD: el modelo puede traducir ficheros Markdown o cadenas de recursos entre los 102 idiomas soportados; su tamano de 0,5 GB permite incluirlo como paso de build en runners sin GPU.
- Traduccion en el borde (edge) o en dispositivos con poca memoria: al ocupar 0,5 GB y ejecutarse en CPU (se midieron 269 t/s en pp512 y 110 t/s en tg128 en un Mac con Apple Silicon, 8 hilos), es viable en portatiles, Raspberry Pi o contenedores pequenos.
- Atencion al cliente multilingue en tiempo real: con un modelo de 1,8B y baja latencia en CPU, se puede desplegar como microservicio de traduccion de mensajes entrantes y salientes en 102 idiomas sin depender de APIs externas.
- Traduccion de contenido para comunidades de idiomas minoritarios: la cobertura de 64 idiomas nuevos (gales, euskera, catalan, gallego, suajili, amharico, etc.) lo hace adecuado para localizacion de contenidos comunitarios donde los modelos grandes no suelen ofrecer calidad.
- Traduccion de subtitulos o transcripciones en lote: el bajo coste de inferencia en CPU permite procesar grandes volumenes de segmentos de texto con un throughput de decenas de tokens por segundo por nucleo.
- Traduccion con instrucciones de formato (IFMTBench): se puede pedir al modelo que traduzca manteniendo terminologia, estilo formal o estructura de tablas, util en traduccion juridica o tecnica de bajo presupuesto.
- Prototipado e investigacion en cuantizacion extrema: sirve como caso de estudio para evaluar la degradacion de calidad de un modelo de traduccion al pasar de BF16 a 1,25 bits.

## Benchmarks y rendimiento

La model card incluye resultados comparativos del modelo base y de sus variantes cuantizadas (los datos de referencia GEMBA XX<=>XX proceden de la Tabla 2 del informe tecnico de Hy-MT3):

| Variante | FLORES-200 | NewLang | WMT26 | Minority | Translation | IFMTBench |
|---|---|---|---|---|---|---|
| Hy-MT3-1.8B bf16 | 82,15 | 73,21 | 70,39 | 60,88 | 71,66 | 68,34 |
| Hy-MT3-1.8B Q8 | 82,00 | 73,26 | 70,42 | 60,60 | 71,57 | 66,74 |
| Hy-MT3-1.8B Q4_K_M | 81,10 | 70,94 | 68,83 | 58,35 | 69,81 | 66,01 |
| Hy-MT3-1.8B 2bit | 80,12 | 64,08 | 67,42 | 63,68 | 68,86 | 60,96 |
| Hy-MT3-1.8B 1.25bit | 80,06 | 63,08 | 67,11 | 62,74 | 68,25 | no disponible |

Rendimiento medido en llama.cpp (Mac Apple Silicon, 8 hilos, ruta CPU, sin kernel SIMD nativo STQ1_0, codigo generico/portable):

| Test | Velocidad |
|---|---|
| pp512 | 269,35 ± 1,85 t/s |
| tg128 | 110,20 ± 1,82 t/s |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB de pesos en disco; en memoria, el modelo ternario ocupa del orden de 0,5-1 GB segun el overhead de llama.cpp. Cabe en cualquier GPU consumer con mas de 1 GB de VRAM.
- GPU recomendadas: no se requieren GPU; funciona en CPU. En GPU, cualquier RTX 3060 o superior es mas que suficiente; tambien A100, H100 o RTX 4090, aunque el modelo esta sobredimensionado para ellas.
- Cabe en consumer GPU: si, en practicamente cualquier GPU moderna, y tambien en CPU.
- Opciones de despliegue: llama.cpp (obligatorio con el parche STQ1_0 del PR #22836 de ggml-org/llama.cpp) mediante `llama-cli` o `llama-bench`; no se documenta soporte en vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: 269,35 t/s en pp512 y 110,20 t/s en tg128 en un Mac Apple Silicon con 8 hilos y ruta CPU generica (sin SIMD nativo STQ1_0).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (FLORES-200) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy-MT3-1.8B-1.25bit-GGUF (este) | 1,79B | no disponible | 80,06 | Apache 2.0 | Hugging Face (GGUF) |
| Hy-MT3-1.8B bf16 | 1,79B | no disponible | 82,15 | Apache 2.0 | Hugging Face |
| Hy-MT3-1.8B Q4_K_M | 1,79B | no disponible | 81,10 | Apache 2.0 | Hugging Face |
| Hy-MT3-1.8B 2bit | 1,79B | no disponible | 80,12 | Apache 2.0 | Hugging Face (AngelSlim) |

La familia Hy-MT3 incluye tambien variantes de 7B y 30B-A3B-MoE, pero no se proporcionan sus resultados en la informacion disponible. No se dispone de datos de modelos comparables de otras familias (por ejemplo, NLLB o M2M-100) en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 1,25 bits degrada la calidad respecto a BF16: FLORES-200 baja de 82,15 a 80,06 y NewLang de 73,21 a 63,08, una caida de mas de 10 puntos en el subconjunto de idiomas nuevos.
- Requiere una compilacion especifica de llama.cpp con el kernel STQ1_0 (PR #22836); las versiones estandar no cargaran el modelo correctamente.
- No se dispone de informacion sobre la longitud de contexto, lo que impide planificar escenarios de traduccion de documentos largos.
- No se documentan sesgos conocidos ni riesgos de alucinacion especificos en la informacion disponible.
- El modelo esta orientado a traduccion y generacion conversacional; no se documentan capacidades de codigo, matematicas, vision, tool calling ni agentes.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de Tencent y del informe tecnico asociado.
- El rendimiento medido se obtuvo sin kernel SIMD nativo STQ1_0 (ruta generica), por lo que en hardware con ese kernel los numeros podrian variar.
- El modelo tiene 487 descargas y 3 likes en el Hub, lo que indica una adopcion muy limitada y poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/AngelSlim/Hy-MT3-1.8B-1.25bit-GGUF
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Pesos BF16 pre-packing: https://huggingface.co/AngelSlim/Hy-MT3-1.8B-1.25bit
- Variante 2bit: https://huggingface.co/AngelSlim/Hy-MT3-1.8B-2bit
- Coleccion Hy-MT3 en Hugging Face: https://huggingface.co/collections/tencent/hy-mt3
- Coleccion Hy-MT3 en ModelScope: https://modelscope.cn/collections/Tencent-Hunyuan/Hy-MT3
- Web oficial: https://aistudio.tencent.com/llm/en?tabIndex=0
- GitHub: https://github.com/Tencent-Hunyuan/Hy-MT3
- AngelSlim: https://github.com/Tencent/AngelSlim/tree/main
- Informe tecnico: https://arxiv.org/abs/2611.27673
- PR de llama.cpp con kernel STQ1_0: https://github.com/ggml-org/llama.cpp/pull/22836
