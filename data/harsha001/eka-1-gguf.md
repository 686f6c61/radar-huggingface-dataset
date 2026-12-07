# Harsha001/EKA-1-GGUF

## Resumen

EKA-1 es un modelo de lenguaje híbrido de 26.300 millones de parámetros desarrollado por Soket AI en el marco del Project EKA, con apoyo de la IndiaAI Mission. Emplea una arquitectura que combina capas Mamba-2, Multi-head Latent Attention (MLA) y una mezcla de expertos latente (MoE) de 128 expertos con 6 activos por token, lo que deja 3.600 millones de parámetros activos en cada paso de inferencia. Está orientado a matemáticas, código y razonamiento, y dispone de un vocabulario Unigram de 256.000 entradas especialmente eficaz en lenguas indias.

La ficha que nos ocupa, `Harsha001/EKA-1-GGUF`, no es el modelo original sino una cuantización GGUF del checkpoint `soketlabs/EKA-1`, empaquetada para llama.cpp y dimensionada para portátiles y equipos con memoria limitada. El único archivo publicado es una cuantización IQ4_NL de 15,5 GB que, según el autor, mantiene una divergencia KL de 0,017 frente al modelo BF16 en texto de Wikipedia en inglés y de 0,010 en texto indio, matemáticas y código, con una coincidencia del token superior del 93,4 % y el 96,0 % respectivamente.

Su relevancia actual radica en dos factores: por un lado, ofrece un modelo de razonamiento multilingüe con cobertura de diez idiomas (inglés, hindi, bengalí, tamil, telugu, maratí, canarés, malabar, guyaratí y panyabí) en un tamaño que cabe en un portátil; por otro, la arquitectura es tan reciente que ni llama.cpp estándar ni LM Studio ni Ollama la cargan todavía, lo que obliga a compilar un fork específico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Mamba-2 + Multi-head Latent Attention (MLA) + MoE latente |
| Parametros totales | 26,3 mil millones |
| Parametros activos | 3,6 mil millones por token |
| Longitud de contexto | 16384 tokens en los ejemplos de ejecución de la model card (contexto nativo del modelo base no disponible en la información proporcionada) |
| Tipos de cuantizacion | IQ4_NL (único archivo publicado); el autor indica que no hay 2-bit ni 3-bit viables por la forma de las matrices |
| Idiomas soportados | en, hi, bn, ta, te, mr, kn, ml, gu, pa |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo `EKA-1-IQ4_NL.gguf`, 15,5 GB) |

## Arquitectura y entrenamiento

EKA-1 es un transformer híbrido que intercala capas Mamba-2 (modelo de espacio de estados) con capas de Multi-head Latent Attention y una mezcla de expertos latente de 128 expertos, de los cuales 6 se activan por token. Esta combinación busca reducir el coste computacional y de memoria de la atención tradicional manteniendo capacidad de razonamiento, y explica que solo 3,6B de parámetros estén activos en cada paso. El vocabulario es un Unigram de 256.000 tokens, lo que favorece la tokenización eficiente de escrituras indias.

El checkpoint original se distribuye en BF16 y su capa de predicción multi-token no se incluye en esta conversión GGUF porque llama.cpp no la utiliza para este modelo. La cuantización se generó a partir del archivo BF16 y de una imatrix calculada sobre texto general en inglés más texto indio, matemático y de código generado por el propio modelo, de modo que los expertos relevantes para lenguas indias también quedan calibrados. No se dispone en la información proporcionada de datos sobre el volumen de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en modo "thinking" activado por defecto, con etiquetas think y niveles de esfuerzo configurables (`reasoning_effort: low` o `enable_thinking: false` para respuestas cortas).
- Razonamiento matemático y resolución de problemas, uno de los ejes declarados del modelo.
- Generación de código, con respuestas correctas verificadas en Python según las comprobaciones del autor.
- Capacidades multilingües en diez idiomas, con especial énfasis en lenguas indias (hindi, bengalí, tamil, telugu, maratí, canarés, malabar, guyaratí y panyabí).
- Soporte de plantilla de chat embebida en el GGUF, con tokens de chat y de herramientas verificados frente al tokenizador de Hugging Face.
- Compatibilidad con API OpenAI a través de `llama-server`.
- No se menciona soporte de visión, audio ni tool calling explícito más allá de los tokens de herramientas detectados en el tokenizador.

## Casos de uso

- Asistencia en hindi y otras lenguas indias: el vocabulario Unigram de 256k y la calibración de la imatrix sobre texto indio permiten conversaciones fluidas en hindi, tamil, bengalí y telugu en máquinas sin GPU dedicada, gracias a los 3,6B parámetros activos.
- Razonamiento matemático paso a paso: el modo de razonamiento con esfuerzo MAX resulta adecuado para resolver problemas de varios pasos y explicar el procedimiento, con la posibilidad de bajar el esfuerzo para respuestas breves.
- Generación y revisión de código en Python: las comprobaciones del autor confirman respuestas correctas en Python; puede integrarse en un servidor compatible con OpenAI para autocompletado o revisión en editores.
- Despliegue en portátiles y equipos de bajos recursos: con `-ngl 0` o descarga parcial de capas en llama.cpp, el modelo funciona en CPU con 15,5 GB de pesos, lo que lo hace viable en estaciones de trabajo sin GPU de gran memoria.
- Traducción y localización entre inglés y lenguas indias: la cobertura de diez idiomas y el vocabulario amplio permiten tareas de traducción y adaptación de contenido, aunque no se han publicado benchmarks de traducción.
- Prototipado de agentes conversacionales multilingües: la plantilla de chat embebida y la API compatible con OpenAI facilitan montar un endpoint local para pruebas de asistentes con contexto de hasta 16k tokens.
- Investigación sobre arquitecturas híbridas Mamba-2/MLA/MoE: al ser un fork de llama.cpp específico, sirve como banco de pruebas para estudiar el comportamiento de estas arquitecturas en cuantización de 4 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye métricas de fidelidad de la cuantización frente al modelo BF16:

| Build | Tamano | KLD wiki | KLD Indic + math/code | Coincidencia top token wiki / Indic + math/code |
|---|---|---|---|---|
| stock Q8_0 | 26,9 GB | 0,004 | 0,002 | 97,2 % / 98,4 % |
| stock Q4_K_M | 19,0 GB | 0,030 | 0,019 | 92,0 % / 94,9 % |
| EKA-1-IQ4_NL (este archivo) | 15,5 GB | 0,017 | 0,010 | 93,4 % / 96,0 % |

La KLD se midió sobre 40 fragmentos de 512 tokens de Wikipedia en inglés y de texto generado por el modelo en hindi, tamil, bengalí y telugu, además de respuestas de matemáticas y código. El autor también verificó la implementación de llama.cpp frente a la referencia en fp32: los cinco tokens siguientes coinciden y la divergencia KL es como máximo de 0,0008 en BF16.

## Requisitos de hardware

- VRAM estimada: 15,5 GB de pesos en IQ4_NL; con overhead de contexto y caché KV, se recomienda al menos 18-20 GB de memoria para GPU, o descarga parcial de capas.
- GPU recomendadas: RTX 4090 (24 GB) o superior para carga completa; A100 y H100 para despliegue en servidor; el fork soporta CUDA, Vulkan y Metal.
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB o más; en GPUs de 16 GB habrá que descargar capas a CPU o reducir contexto.
- Despliegue: exclusivamente mediante el fork ROCmFPX de llama.cpp, rama `eka-1`; llama.cpp estándar, LM Studio y Ollama no cargan esta arquitectura todavía. Se puede usar `llama-cli` o `llama-server` con API compatible con OpenAI.
- Latencia y throughput: no se han publicado cifras concretas. El autor señala que, al activar solo 3,6B parámetros por token, la generación en CPU es usable en un portátil.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| EKA-1 (este GGUF) | 26,3B | 3,6B | 16k en ejemplos | Apache-2.0 | GGUF IQ4_NL | Requiere fork de llama.cpp |
| Modelo base soketlabs/EKA-1 | 26,3B | 3,6B | no disponible | Apache-2.0 | BF16 | Referencia original, sin cuantizar |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible | No se proporcionan comparaciones con otros modelos en la información disponible |

No se dispone de datos de benchmarks que permitan comparar EKA-1 con modelos de la misma categoría en razonamiento, matemáticas o código.

## Limitaciones y advertencias

- Arquitectura no soportada por las herramientas estándar: requiere compilar el fork ROCmFPX rama `eka-1`; esto añade fricción de despliegue y riesgo de mantenimiento.
- Solo existe una cuantización publicada (IQ4_NL, 15,5 GB); el autor explica que los tamaños de matriz del modelo (2688, 1344, 1856, 3712) no son múltiplos de 256, por lo que los K-quants e IQ-quants caen silenciosamente en Q4_0/IQ4_NL y un supuesto "Q2_K" sería en realidad de unos 4,6 bits por peso.
- Riesgo de alucinación no cuantificado: no hay benchmarks de veracidad ni de razonamiento publicados en la información disponible.
- Sesgos conocidos no documentados; la cobertura de lenguas indias es amplia pero no se detalla el equilibrio del corpus.
- El contexto indicado en los ejemplos es de 16384 tokens; no se confirma en la información disponible la longitud de contexto nativa del modelo base.
- La capa de predicción multi-token del checkpoint original no está incluida en el GGUF.
- Licencia Apache-2.0, que permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datos de entrenamiento originales, no detalladas aquí.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria independiente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Harsha001/EKA-1-GGUF
- Modelo base: https://huggingface.co/soketlabs/EKA-1
- Fork de llama.cpp necesario: https://github.com/HarshaVardhan3002/ROCmFPX (rama `eka-1`)
- Página del proyecto EKA: https://soket.ai/project-eka
- Informe técnico: https://soket.ai/reports/eka-1-technical-report.pdf
