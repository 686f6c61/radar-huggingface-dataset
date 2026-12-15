# jakeatx/qwen3.8-27b-Swift1.5-Uncensored-ATX-AI5

## Resumen

`qwen3.8-27b-Swift1.5-Uncensored-ATX-AI5` es una cuantización GGUF en formato AI+ de 5,79 bits por peso (19,99 GB / 18,62 GiB) del modelo base `d0xin/Swift-1.5-Qwen3.8-27B-Uncensored-BF16`, una variante abliterated y sin censura de Qwen3.8-27B. Lo publica el usuario jakeatx y está pensado para ejecutarse con el runtime llamAmpere (fork de llama.cpp), no con llama.cpp estándar. El modelo conserva la cabeza de borrador MTP (multi-token prediction) del original, lo que habilita decodificación especulativa automática.

La relevancia de esta ficha es práctica: se trata de un empaquetado orientado a dos GPU de 24 GB (por ejemplo, dos RTX 3090) con reparto tensorial uniforme, y el autor publica métricas de fidelidad frente a los pesos de 16 bits (divergencia KL y tasa de aceptación esperada de vocabulario completo). Con 27.320.697.856 parámetros totales y un repositorio de 40,0 GB, es una opción de despliegue local para generación de texto conversacional sin las restricciones de contenido del modelo original.

El contexto máximo no está documentado en la información disponible; el autor indica que en una sola tarjeta de 24 GB el contexto práctico queda limitado a unos 8K–32K tokens, y que para contexto largo se usen dos tarjetas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B), con cabeza de borrador MTP para decodificación especulativa; detalles internos no disponibles |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | No documentada en la ficha del modelo; el autor señala un rango práctico de 8K–32K tokens en una GPU de 24 GB y recomienda dos tarjetas para contexto largo |
| Tipos de cuantizacion | AI+ mixto: tipos de 5 bits, 6,5 bits y 8 bits; embeddings de tokens en Q6_K; cero tensores de 3 bits; 5,79 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | swift-open-license-1.0 (campo `license: other` en el Hub) |
| Formato de pesos | GGUF (llama.cpp / llamAmpere), archivo único de 18,62 GiB (19.993.690.944 bytes), SHA-256 `587434225634dc863ec1ef2bee2623e71143fd512b25c0b301ffac52fc638a26` |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de su origen en Qwen3.8-27B y de que se trata de una variante abliterated (eliminación de direcciones de rechazo) y sin censura, derivada de `d0xin/Swift-1.5-Qwen3.8-27B-Uncensored-BF16`, que a su vez procede de Swift 1.5 de UkisAI. No se publican datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

La innovación técnica destacable de este archivo es el proceso de cuantización: el autor compara cada archivo contra los pesos de 16 bits originales sobre el mismo texto y mide la deriva de las probabilidades del siguiente token mediante divergencia KL y tasa de aceptación esperada (EAR) de vocabulario completo. La codificación v2 reduce la KL un 27,9 % respecto a la v1 de 20,00 GB (IC bootstrap del 95 %: 15,8 % a 40,8 %), sube el Top-1 match en +0,11 puntos y la EAR en +0,105 puntos. Se mantiene la cabeza MTP del modelo original, que activa decodificación especulativa de forma automática en llamAmpere.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y tareas de agente: el autor evalúa el archivo en dominios de código, tareas de agente y preguntas sobre documentos (RAG).
- Generación de código: dominio evaluado explícitamente en las métricas de cuantización.
- Recuperación aumentada (RAG): dominio evaluado con preguntas sobre documentos.
- Decodificación especulativa mediante cabeza MTP incluida en el archivo.
- Compatibilidad con API compatible con OpenAI a través de `llama-server` de llamAmpere (endpoint local en `http://127.0.0.1:8080`).
- Modo sin censura / abliterated: el modelo base está modificado para reducir rechazos.
- Soporte de tool calling, function calling, visión, audio o modo de pensamiento: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (los idiomas no están listados).

## Casos de uso

- Asistencia de programación local: el archivo mantiene una fidelidad del 99,20 % de EAR en el dominio de código frente a los pesos de 16 bits, por lo que puede usarse como autocompletado o generación de código en un servidor `llama-server` local con API compatible con OpenAI, sin depender de servicios en la nube.
- Agentes autónomos de múltiples pasos: el modelo está evaluado en tareas de agente (EAR 99,06 %) y la cabeza MTP acelera la generación en bucles de razonamiento iterativo donde la latencia por token es crítica.
- RAG sobre documentación interna: con EAR del 99,19 % en preguntas sobre documentos, es adecuado para responder consultas sobre corpus privados, siempre que se despliegue con dos GPU para contexto largo.
- Despliegue en estación de trabajo con dos RTX 3090: el archivo está dimensionado para repartirse de forma uniforme entre dos tarjetas de 24 GB con `-sm tensor`, lo que permite servir un modelo de 27B en hardware de consumo profesional.
- Investigación sobre alineación y censura: al ser una variante abliterated, sirve para estudiar el comportamiento de modelos sin filtros de rechazo en entornos controlados y con supervisión humana.
- Evaluación de cuantizaciones: el archivo incluye métricas reproducibles (KLD, Top-1, EAR) y un SHA-256 verificable, lo que lo convierte en un caso de estudio para comparar esquemas de cuantización mixta frente a Q5_K_M, Q8_0 o UD-Q5_K_XL.
- Generación de texto creativo sin restricciones temáticas: el modelo base sin censura permite redacción de ficción o guiones con temáticas que los modelos alineados suelen rechazar, en un entorno local y privado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de fidelidad de la cuantización frente a los pesos de 16 bits, evaluadas sobre 16.200 posiciones de conversaciones reales de código, agente y preguntas sobre documentos, con caché KV comprimida de 4 bits:

| Archivo (mismos pesos Swift 1.5) | Tamano | KLD (menor es mejor) | Top-1 match | EAR vocabulario completo |
|---|---:|---:|---:|---:|
| Unsloth UD-Q8_K_XL (8 bits, 53 tensores en 16 bits) | 31,5 GB | 0,00045 | 99,5 % | 99,54 % |
| Q8_0 estándar | 28,9 GB | 0,00057 | 99,4 % | 99,49 % |
| **ATX-AI5 (este archivo, v2)** | **19,99 GB** | **0,0015** | **99,1 %** | **99,15 %** |
| ATX-AI5 (v1 anterior) | 20,00 GB | 0,0021 | 99,0 % | 99,05 % |
| Q5_K_M estándar | 19,6 GB | 0,0060 | 98,0 % | 98,25 % |
| ATX-AI4 | 14,4 GB | 0,0078 | 97,7 % | 98,00 % |

Desglose por dominio de este archivo:

| Dominio | KLD | Top-1 | EAR |
|---|---:|---:|---:|
| Código | 0,0012 | 99,4 % | 99,20 % |
| Tareas de agente | 0,0016 | 98,9 % | 99,06 % |
| Preguntas sobre documentos (RAG) | 0,0017 | 99,1 % | 99,19 % |

Comparación con archivos populares de tamaño similar (cada uno frente a su propio padre de 16 bits, por lo que no es una comparación estrictamente homogénea):

| Archivo | Tamano | KLD | Top-1 match | EAR |
|---|---:|---:|---:|---:|
| **ATX-AI5 (este archivo, vs Swift 1.5)** | **19,99 GB** | **0,0015** | **99,1 %** | **99,15 %** |
| Unsloth UD-Q5_K_XL (vs Qwen3.8-27B stock) | 20,98 GB | 0,0018 | 98,8 % | 98,98 % |
| Unsloth UD-Q4_K_XL (vs Qwen3.8-27B stock) | 17,7 GB | 0,0036 | 98,4 % | 98,54 % |

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo pesa 18,62 GiB (19,99 GB); con caché KV y overhead de runtime, se necesitan aproximadamente 20–21 GB de VRAM como mínimo.
- GPU recomendadas: dos GPU de 24 GB (el autor cita dos RTX 3090) con reparto tensorial (`-sm tensor`) para contexto largo; una sola RTX 3090 o 3090 Ti permite contexto de unos 8K–32K tokens.
- ¿Cabe en GPU de consumo? Sí, en tarjetas de 24 GB (RTX 3090, 3090 Ti, 4090) con contexto limitado; en tarjetas de 16 GB o menos no cabe sin descarga parcial a RAM.
- Opciones de despliegue: exclusivamente llamAmpere v0.9.0.2 o superior (fork de llama.cpp de JakeATX); el autor indica explícitamente que el archivo no carga en llama.cpp estándar. El servidor `llama-server` expone una API compatible con OpenAI.
- Compilación de ejemplo: `cmake -DGGML_CUDA=ON -DCMAKE_CUDA_ARCHITECTURES=86 -DLLAMA_BUILD_BORINGSSL=ON` y ejecución con `-ngl 99 -fa on -ctk sjkvarn4 -ctv sjkvarn4 -c 32768`.
- Latencia y throughput: no disponibles (no se publican cifras).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad de cuantizacion (KLD / EAR) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.8-27b-Swift1.5-Uncensored-ATX-AI5 (este) | 27,3 B | No documentado (8K–32K en 1 GPU de 24 GB) | 0,0015 / 99,15 % | swift-open-license-1.0 | GGUF en HF, solo llamAmpere |
| ATX-AI4 (mismo autor, misma base) | 27,3 B | No documentado | 0,0078 / 98,00 % | swift-open-license-1.0 | GGUF en HF, 14,4 GB |
| Unsloth UD-Q5_K_XL (Qwen3.8-27B stock) | 27,3 B | No disponible | 0,0018 / 98,98 % | Licencia de Qwen3.8 (no disponible en detalle) | GGUF en HF, 20,98 GB |
| Unsloth UD-Q4_K_XL (Qwen3.8-27B stock) | 27,3 B | No disponible | 0,0036 / 98,54 % | Licencia de Qwen3.8 (no disponible en detalle) | GGUF en HF, 17,7 GB |

La comparación con los archivos de Unsloth es aproximada, ya que sus padres de 16 bits son el Qwen3.8-27B estándar y no la variante Swift 1.5 sin censura.

## Limitaciones y advertencias

- Requiere llamAmpere v0.9.0.2 o superior; no es compatible con llama.cpp estándar, lo que limita las opciones de despliegue y el soporte de la comunidad.
- Licencia `swift-open-license-1.0` (campo `license: other` en el Hub): no se detallan en la información disponible las condiciones para uso comercial; hay que revisar el texto completo de la licencia antes de producción.
- Variante abliterated y sin censura: reduce los rechazos del modelo original, lo que implica mayor riesgo de generar contenido inapropiado, peligroso o no alineado; requiere filtros y supervisión a nivel de aplicación.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad; el modelo base es un Qwen3.8-27B sin datos de benchmarks en esta ficha.
- La cuantización no es idéntica a los pesos de 16 bits: la EAR del 99,15 % implica que aproximadamente 1 de cada 100 tokens puede diferir en la distribución respecto al modelo original.
- Contexto limitado en una sola GPU de 24 GB (8K–32K tokens); para ventanas largas se necesitan dos tarjetas.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingüe específico.
- El autor indica que los archivos de 8 bits están más cerca del modelo de 16 bits; si la fidelidad es crítica, este archivo no es la opción máxima.
- Procedencia del modelo base: la cadena de derivación incluye `ukisai/Swift-1.5-Qwen3.8` y `d0xin/Swift-1.5-Qwen3.8-27B-Uncensored-BF16`; conviene verificar las licencias de toda la cadena.
- Con 496 descargas y 0 likes, la validación comunitaria es muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jakeatx/qwen3.8-27b-Swift1.5-Uncensored-ATX-AI5
- Modelo base: https://huggingface.co/d0xin/Swift-1.5-Qwen3.8-27B-Uncensored-BF16
- Variante de menor tamano ATX-AI4: https://huggingface.co/jakeatx/qwen3.8-27b-Swift1.5-Uncensored-ATX-AI4
- Origen Swift 1.5 de UkisAI: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8
- Runtime llamAmpere (release v0.9.0.2): https://github.com/JakeATX/llamAmpere/releases/tag/v0.9.0.2
- Repositorio llamAmpere: https://github.com/JakeATX/llamAmpere
