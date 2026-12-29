# HadrianLabs/Muse-Glimmer-1.5-30B-Hadrian-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Hadrian-GGUF es una cuantizacion en formato GGUF del modelo multimodal Muse-Glimmer-1.5-30B de Meta, publicada por HadrianLabs el 23 de diciembre de 2026. El modelo base tiene 27.854.794.240 parametros (etiquetado comercialmente como 30B) y un pipeline de tipo image-text-to-text, con soporte de vision mediante un proyector multimodal (mmproj) separado. HadrianLabs ofrece dos cuantizaciones principales: Compact-IQ3_S de 11,80 GB (10,99 GiB) y IQ4_XS de 13,50 GB (12,57 GiB), mas un archivo de vision Q8_0 de 2,06 GB.

Su relevancia radica en la eficiencia: segun el autor, el archivo de 11,8 GB obtiene una puntuacion agregada del 88,2 % frente al 88,6 % de la version de 8 bits de 29,6 GB. Esto permite ejecutar un modelo de ~28B parametros con capacidades de razonamiento, codigo, matematicas y vision en una GPU consumer de 16 GB de VRAM, dejando aproximadamente 4 GB libres. Es compatible con llama.cpp desde la build b13649 y con endpoints de la plataforma de Hugging Face.

El modelo soporta un modo de razonamiento configurable mediante `reasoning_effort` (low, medium, high, xhigh; el valor por defecto es xhigh) y puede acelerar la inferencia con un drafter opcional DFlash 2 de 1,57 GB, que el autor reporta entre 1,7 y 1,9 veces mas rapido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; cuantizacion GGUF para llama.cpp) |
| Parametros totales | 27.854.794.240 (~27,9B en metadatos del Hub; etiquetado como 30B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_S (Compact, 11,80 GB / 10,99 GiB) e IQ4_XS (13,50 GB / 12,57 GiB); proyector de vision mmproj Q8_0 (2,06 GB / 1,91 GiB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se han publicado en la informacion disponible detalles sobre la arquitectura interna del modelo base Muse-Glimmer-1.5-30B, su proceso de entrenamiento, el volumen de tokens utilizados, la composicion del dataset o si se aplicaron tecnicas de alineacion como RLHF o DPO. Los metadatos unicamente confirman el tamano de pesos (27.854.794.240 parametros) y que se trata de un modelo multimodal que procesa imagenes y texto.

El repositorio incluye innovaciones de inferencia destacables: un archivo proyector de vision (`mmproj`) para habilitar capacidades visuales y un modo de razonamiento configurable mediante `reasoning_effort` con cuatro niveles (low, medium, high, xhigh). El autor menciona que las pruebas de benchmark se realizaron con esfuerzo `low` y temperatura 0, mientras que la configuracion recomendada de generacion es temperatura 1,0, top-p 0,95 y top-k 64. Tambien se ofrece un drafter opcional DFlash 2 de 1,57 GB para acelerar la generacion.

## Capacidades

- Generacion de texto multimodal (image-text-to-text): responde a consultas con imagenes si se carga el archivo mmproj; sin el, el modelo funciona solo con texto.
- Razonamiento cientifico y de conocimiento amplio, con resultados destacados en GPQA Diamond (80,61–82,65 %) y MMLU-Pro (81,57–81,86 %).
- Razonamiento matematico: 96,00–97,00 % en MATH-500.
- Generacion de codigo: 97,56 % pass@1 en HumanEval y 81,48–95,12 % en HumanEval+/MBPP+.
- Seguimiento de instrucciones: 90,94–91,68 % de precision estricta a nivel de prompt en IFEval.
- Modo de pensamiento configurable a traves de `reasoning_effort` (low, medium, high, xhigh). En llama.cpp, el valor `none` no desactiva el razonamiento: el modelo piensa a plena intensidad.
- Conversacional: el tag `conversational` y el pipeline image-text-to-text lo orientan a dialogos multi-turno.
- Aceleracion opcional con drafter DFlash 2 (1,7–1,9x en las pruebas del autor).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente en la informacion disponible.
- Capacidades de audio: no disponible.
- Video: el autor indica explicitamente que no fue probado.

## Casos de uso

- Asistente multimodal en GPU de 16 GB: cargando el archivo IQ3_S (11,8 GB) junto con el proyector mmproj Q8_0 (2,06 GB), el modelo puede responder preguntas sobre imagenes en una GPU consumer, dejando aproximadamente 4 GB de VRAM libre para el contexto y los buffers de ejecucion.
- Razonamiento cientifico asistido: con 82,65 % en GPQA Diamond (IQ3_S) y 80,61 % (IQ4_XS), es adecuado para tareas de preguntas y respuestas de nivel experto en fisica, quimica o biologia en entornos locales con requisitos de privacidad.
- Generacion y revision de codigo offline: con 97,56 % pass@1 en HumanEval y 92,68 % en HumanEval+, puede integrarse en flujos de desarrollo locales, por ejemplo como asistente en editores o generacion de pruebas unitarias sin enviar codigo a la nube.
- Resolucion de problemas matematicos paso a paso: con 96–97 % en MATH-500 y modo de razonamiento configurable, resulta apropiado para tutoria automatica o verificacion de derivaciones matematicas con mayor profundidad de pensamiento (effort medium/high/xhigh).
- Procesamiento de documentos con imagenes: gracias al soporte image-text-to-text, permite extraer informacion de graficos, diagramas o capturas de pantalla en pipelines de automatizacion documental ejecutados con llama.cpp.
- Servicio conversacional autoalojado: con 90,94–91,68 % en IFEval y configuracion recomendada (temperatura 1,0, top-p 0,95, top-k 64), puede desplegarse como chatbot local compatible con endpoints de Hugging Face para atencion interna o prototipos.
- Evaluacion comparativa de cuantizaciones: permite a investigadores estudiar el efecto de la cuantizacion (IQ3_S frente a IQ4_XS) sobre el rendimiento en razonamiento, codigo y matematicas, con la referencia de la version 8-bit de 29,6 GB del autor.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados). Las puntuaciones corresponden al esfuerzo `low` y temperatura 0. La tabla incluye comparativa entre las dos cuantizaciones publicadas:

| Benchmark | IQ3_S Compact (11,8 GB) | IQ4_XS (13,5 GB) |
|---|---|---|
| GPQA Diamond (n=196) | 82,65 | 80,61 |
| MATH-500 | 96,00 | 97,00 |
| MMLU-Pro (estratificado n=700, seed=42) | 81,57 | 81,86 |
| IFEval (prompt-level strict accuracy) | 90,94 | 91,68 |
| HumanEval (pass@1) | 97,56 | 97,56 |
| HumanEval+ (pass@1) | 92,68 | 95,12 |
| MBPP+ (pass@1) | 82,01 | 81,48 |

El autor indica ademas que el archivo IQ3_S (11,8 GB) obtiene un 88,2 % en su agregado de pruebas, frente al 88,6 % de la version de 8 bits de 29,6 GB.

## Requisitos de hardware

- VRAM estimada: IQ3_S 11,80 GB (10,99 GiB) y IQ4_XS 13,50 GB (12,57 GiB) de pesos; para vision hay que sumar el proyector mmproj Q8_0 de 2,06 GB (1,91 GiB). Hay que anadir espacio para contexto y buffers de ejecucion.
- GPU recomendadas: el autor destaca que la cuantizacion IQ3_S esta disenada para "ejecutarse enteramente en una tarjeta grafica de 16 GB", dejando unos 4 GB libres para el contexto. Se probo en Windows con CUDA; no se especifican modelos de GPU concretos (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en GPU consumer: si, segun el autor, en GPU de 16 GB de VRAM con el archivo IQ3_S (sin contar el proyector de vision); IQ4_XS queda mas justo en 16 GB.
- Opciones de despliegue: llama.cpp (build b13649 o posterior, la build oficial probada por el autor); el tag `endpoints_compatible` indica compatibilidad con los endpoints de la plataforma de Hugging Face.
- Aceleracion opcional: drafter DFlash 2 de 1,57 GB, con 1,7–1,9x de velocidad en las pruebas del autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B original (8-bit) | ~27,9B | no disponible | 88,6 % agregado (autor) | no disponible en la informacion | referenciado como version de 29,6 GB |
| HadrianLabs Muse-Glimmer-1.5-30B Compact-IQ3_S | ~27,9B | no disponible | 88,2 % agregado; GPQA 82,65; MATH-500 96,00; HumanEval 97,56 | Apache 2.0 | Hugging Face (GGUF, 11,8 GB) |
| HadrianLabs Muse-Glimmer-1.5-30B IQ4_XS | ~27,9B | no disponible | GPQA 80,61; MATH-500 97,00; HumanEval 97,56 | Apache 2.0 | Hugging Face (GGUF, 13,5 GB) |

No se han proporcionado datos de modelos comparables externos de la misma categoria (mismo tamano o misma tarea) en la informacion disponible.

## Limitaciones y advertencias

- El soporte de vision requiere descargar y cargar el archivo mmproj Q8_0 (2,06 GB) por separado; sin el, el modelo solo procesa texto. El video no ha sido probado.
- El modelo "piensa antes de responder" por defecto a intensidad `xhigh`, lo que produce respuestas mas lentas; en llama.cpp, el valor `none` no desactiva el razonamiento. Hay que fijar `reasoning_effort` de forma explicita si se busca la configuracion mas rapida.
- Requiere llama.cpp b13649 o posterior; versiones anteriores pueden no reconocer Muse 1.5.
- Los benchmarks son datos declarados por el autor y no estan verificados (`verified: false`), ademas de medirse a temperatura 0 y esfuerzo `low`, que difieren de los ajustes recomendados de generacion (temperatura 1,0).
- Licencia Apache 2.0: permite uso comercial, pero el modelo base (meta-models/Muse-Glimmer-1.5-30B) es de Meta y los terminos del modelo original no se detallan en la informacion disponible; conviene revisarlos antes de un despliegue en produccion.
- Idiomas soportados: no disponibles; no se puede confirmar el multilingue.
- Sesgos conocidos y riesgo de alucinacion: no documentados en la informacion disponible, si bien las tasas de error de los benchmarks (por ejemplo, 82,01 % en MBPP+ y 80,61 % en GPQA en IQ4_XS) indican margen de error no trivial.
- Contexto maximo: no disponible, lo que limita la planificacion de despliegues con documentos largos.
- La cuantizacion introduce degradacion: IQ3_S obtiene 82,65 en GPQA frente a 80,61 de IQ4_XS; las diferencias entre cuantizaciones varian segun la tarea, por lo que conviene evaluar sobre el caso de uso propio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/HadrianLabs/Muse-Glimmer-1.5-30B-Hadrian-GGUF
- Modelo base: meta-models/Muse-Glimmer-1.5-30B (referenciado en los metadatos, sin URL proporcionada)
- Repositorio de evaluacion citado por el autor: https://github.com/hadrian-labs/evals (contexto de los benchmarks, segun la model card)
