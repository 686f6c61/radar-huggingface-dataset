# desert-ant-labs/title

## Resumen

Title es un modelo de generacion de texto de tipo encoder-decoder? (no disponible) desarrollado por Desert Ant Labs, disenado especificamente para generar titulos y descripciones breves a partir de cualquier pasaje de texto. Su proposito principal es la generacion de metadatos on-device: dado un fragmento de texto, produce un titulo factual de 3 a 8 palabras y una descripcion de una o dos frases, en el idioma del pasaje de entrada. El modelo esta afinado sobre transcripciones de clips, aunque el autor indica que funciona tambien con prosa general como parrafos de noticias, descripciones de productos y correos electronicos.

La relevancia de Title reside en su enfoque en inferencia local y multiplataforma: se distribuye en un formato propietario (`ant/title.antk`) que contiene el modelo cuantizado a 4 bits, el tokenizador y el token de parada, y se ejecuta mediante los Ant Kernels en iOS, macOS, tvOS, visionOS, Android, Linux, Windows y navegador web (via WebAssembly). El modelo tiene una ventana de contexto de 2.048 tokens (prompt y respuesta combinados) y limita las respuestas a 96 tokens por defecto. El repositorio ocupa 1,3 GB, aunque el archivo de modelo descargable para web es de 247 MB.

La licencia es `desert-ant-labs-source-available`, una licencia propia del autor que no es de codigo abierto estandar, lo que condiciona su uso comercial. El modelo acumula 23.415 descargas y 16 likes en Hugging Face, con versiones publicadas desde la v0.4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (el recuento de parametros no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 2.048 tokens (prompt y respuesta combinados) |
| Tipos de cuantizacion | 4 bits (formato propietario `ant/title.antk`) |
| Idiomas soportados | multilingue |
| Licencia | desert-ant-labs-source-available (no es open source estandar) |
| Formato de pesos | `ant/title.antk` (formato propietario; contiene modelo 4-bit, tokenizador y token de parada) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo (tipo de transformer, numero de capas, dimensiones, mecanismo de atencion). La model card no especifica si se trata de un transformer denso, MoE o hibrido. Tampoco se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

El autor indica que Title fue afinado sobre transcripciones de clips (fine-tuned on transcript clips), y que el registro de salida es deliberadamente plano: sin emojis, sin hashtags y sin clickbait. La descripcion generada identifica el pasaje concreto y no solo su tema. El modelo se ejecuta mediante los Ant Kernels, un runtime propio que en Apple platforms usa Metal en GPU (M1, A14 y posteriores, desde macOS 15 e iOS 18) y en el resto de plataformas corre en CPU. En navegador se compila a WebAssembly con soporte de SIMD relajado y hasta 16 hilos en escritorio o 4 en movil.

## Capacidades

- Generacion de titulos factuales de 3 a 8 palabras sin puntuacion final, y descripciones de una o dos frases, en el idioma del pasaje de entrada.
- Generacion de texto y resumen (pipeline `text-generation`, tag `summarization`).
- Procesamiento multilingue (tag `multilingual`).
- Ejecucion on-device en iOS, macOS, tvOS, visionOS, Android, Linux, Windows y navegador web.
- Procesamiento por lotes de clips: `cards(for:)` devuelve tarjetas alineadas por indice con los clips de entrada.
- Control de longitud de generacion mediante `maxTokens` (96 tokens por defecto) para evitar generaciones sin fin en entradas inusuales.
- Formato de salida estructurado esperado: dos lineas etiquetadas (`TITLE:` y `DESC:`), que el SDK parsea automaticamente.
- No se menciona soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Generacion de titulos y descripciones para clips de audio o video: el modelo esta afinado especificamente sobre transcripciones de clips y produce tarjetas alineadas por indice mediante `cards(for:)`, lo que permite etiquetar automaticamente bibliotecas de contenido en aplicaciones moviles sin enviar datos a la nube.
- Resumen de parrafos de noticias en aplicaciones de lectura: el autor indica que Title genera tarjetas precisas para parrafos de noticias, util para mostrar vistas previas o indices en lectores RSS y agregadores.
- Descripciones de productos en comercio electronico: el modelo puede generar descripciones breves de una o dos frases a partir de fichas o textos de producto, aprovechando su capacidad multilingue para catalogos en varios idiomas.
- Resumen de correos electronicos en clientes de email: con una ventana de 2.048 tokens, puede condensar el cuerpo de un correo en un titulo y una descripcion para listas de bandeja de entrada.
- Procesamiento local en Android e iOS sin conectividad: al ejecutarse on-device con los Ant Kernels (GPU Metal en Apple, CPU en Android), es adecuado para aplicaciones que requieren privacidad de datos o funcionamiento offline.
- Generacion de metadatos en el navegador: mediante `@desert-ant-labs/ant-web` en un Web Worker con WebAssembly, permite etiquetar contenido en aplicaciones web sin backend, con un rendimiento medido de 0,54 s por tarjeta en un M3 Ultra con SIMD relajado (6,09 s en el fallback de SIMD plano).
- Enriquecimiento de pipelines de accesibilidad o archivo: generacion automatica de titulos y descripciones para grandes volumenes de texto almacenado, ejecutandose secuencialmente porque las generaciones paralelas no aceleran el proceso y en movil anaden calentamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento proporcionado por el autor es la latencia en navegador sobre 19 pasajes publicos en un M3 Ultra: 0,54 s de mediana por tarjeta con SIMD relajado (Chrome y Safari actuales) frente a 6,09 s con SIMD plano (11 veces mas lento). No se ofrecen metricas de calidad (MMLU, HumanEval, GSM8K ni similares).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo se distribuye cuantizado a 4 bits en un archivo de 247 MB (`ant/title.antk`), lo que sugiere un consumo de memoria del orden de cientos de MB, pero el autor no publica cifras de VRAM.
- GPU recomendadas: en Apple platforms, GPU Metal en chips M1, A14 y posteriores (macOS 15 e iOS 18 en adelante). En Android, Linux y Windows (x86_64) la ejecucion es en CPU.
- Cabe en GPU de consumo: si, en Apple Silicon (M1 y posteriores) y en dispositivos moviles Apple desde A14; en el resto de plataformas corre en CPU.
- Requisito de CPU: en x86_64 se requiere AVX2; sin el, el SDK devuelve `TitleError.unsupported`.
- Opciones de despliegue: SDK Swift (`desert-ant-core` desde 7.0.0, producto `Title`), SDK Kotlin (`ai.desertant:title` con BOM 7.0.0), y paquete web `@desert-ant-labs/ant-web/title` en Web Worker con WebAssembly. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,54 s de mediana por tarjeta en M3 Ultra en navegador con SIMD relajado; 6,09 s con SIMD plano. Las generaciones paralelas no son mas rapidas porque una sola generacion ya satura la GPU o todos los nucleos de CPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de arquitectura de Title que permitan una comparativa cuantitativa rigurosa con alternativas de la misma categoria (modelos de generacion de titulos y resumen on-device). La informacion proporcionada no incluye modelos comparables ni sus metricas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Title (desert-ant-labs) | no disponible | 2.048 tokens | desert-ant-labs-source-available | Hugging Face, SDK Swift/Kotlin/web |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia `desert-ant-labs-source-available`: no es una licencia de codigo abierto estandar; el uso comercial esta sujeto a los terminos del autor en https://license.desertant.com/, que deben revisarse antes de integrar el modelo en produccion.
- Formato propietario `ant/title.antk` y dependencia de los Ant Kernels: no es compatible con los runtimes habituales (vLLM, llama.cpp, Ollama, TGI); la integracion requiere los SDK oficiales.
- Contexto limitado a 2.048 tokens (prompt y respuesta combinados); los pasajes mas largos se recortan automaticamente, lo que puede perder informacion relevante.
- Limite de generacion de 96 tokens por defecto; en entradas inusuales el modelo puede generar sin fin si no se aplica `maxTokens`.
- El modelo puede desviarse del formato esperado de dos lineas (`TITLE:` / `DESC:`), por lo que el parseo de la respuesta debe ser tolerante a fallos.
- Afinado sobre transcripciones de clips: el autor advierte que en prosa general el modelo puede equivocarse en detalles.
- En iOS, el sistema rechaza trabajo en GPU en segundo plano; es necesario llamar a `suspend()` y `resume()`, y entre ambas el modelo escribe en CPU.
- En navegador, sin las cabeceras `Cross-Origin-Opener-Policy: same-origin` y `Cross-Origin-Embedder-Policy: require-corp`, la ejecucion se limita a un solo hilo.
- Requiere AVX2 en CPU x86_64; sin el, el modelo no es ejecutable (`TitleError.unsupported`).
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Riesgo de sesgos y alucinaciones: no se documenta informacion especifica sobre sesgos conocidos en la model card; como modelo generativo, existe riesgo de alucinacion en detalles del pasaje, especialmente en prosa general.
- Idiomas: el tag es `multilingual` pero no se enumeran los idiomas concretos soportados ni su nivel de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/desert-ant-labs/title
- Pesos v0.4.0: https://huggingface.co/desert-ant-labs/title/tree/v0.4.0
- Licencia: https://license.desertant.com/
- Repositorio desert-ant-core: https://github.com/Desert-Ant-Labs/desert-ant-core
- Requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Requisitos Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- Documentacion fuente de la model card: https://github.com/Desert-Ant-Labs/desert-ant-core (archivo `docs/models/title.md`)
