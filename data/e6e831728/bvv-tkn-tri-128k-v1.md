# E6E831728/BVV-TKN-Tri-128K-v1

## Resumen

BVV-TKN-Tri-128K-v1 es un tokenizador ByteLevel BPE multilingue de 128.000 entradas aproximadas disenado de forma especifica para texto en ruso, ingles y chino. Lo publica el autor E6E831728 bajo el paraguas del proyecto BVV-TKN, cuyo flujo de construccion combina agregacion de rankings entre tokenizadores existentes, planificacion de dependencias orientada a eventos y normalizacion de rankings condicionada por sistema de escritura. El repositorio contiene unicamente el artefacto del tokenizador: no incluye pesos de ningun modelo neuronal ni requiere GPU para funcionar.

El problema que aborda es la ineficiencia de los tokenizadores genericos en idiomas con alfabetos no latinos, donde el numero de bytes por token (BPT) se degrada. Segun las mediciones del autor sobre el snapshot de Wikipedia de noviembre de 2023, el tokenizador alcanza 5,97 BPT en ruso, 4,32 en ingles y 4,12 en chino, con un BPT macro de 4,68 en el conjunto principal y de 3,74 sobre 40 idiomas adicionales, sin fallos de reconstruccion exacta en 9.919 documentos.

Es relevante ahora por su enfoque de sintesis de vocabulario sin corpus: el vocabulario se deriva de tokenizadores ya publicados en lugar de reentrenarse sobre texto nuevo, lo que evita dependencias de datos y permite reproducir el artefacto con la libreria `tokenizers` de Hugging Face. Su uso natural es la evaluacion intrinseca de tokenizadores y la experimentacion academica, no el despliegue directo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ByteLevel BPE con equilibrio por sistema de escritura (script-balanced) |
| Parametros totales | no aplica (tokenizador sin pesos neuronales) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (el nombre incluye "128K", que corresponde al tamano de vocabulario, no a ventana de contexto) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | ruso, ingles y chino como idiomas objetivo; evaluacion adicional sobre 40 idiomas |
| Licencia | no disponible |
| Formato de pesos | `tokenizer.json` (libreria `tokenizers`) |

Datos adicionales del artefacto: vocabulario ordinario de 130.816 entradas, 130.560 merges BPE binarios, alfabeto inicial de 256 bytes, 0 tokens especiales registrados, normalizacion identidad y pre-tokenizacion por regex desactivada.

## Arquitectura y entrenamiento

El tokenizador es un ByteLevel BPE con alfabeto inicial completo de 256 bytes individuales. A diferencia de un BPE clasico entrenado sobre frecuencias de pares de un corpus, aqui los merges se construyen mediante un pipeline de investigacion propio denominado BVV-TKN (Aggregate, Schedule, Merge): extraccion canonica de vocabulario byte, analisis de soporte entre tokenizadores, recuperacion de prerequisitos UTF-8 y construccion de vocabulario con presupuesto fijo. Las variantes ejecutables anaden evidencia de ranking normalizado de las fuentes y construccion de merges con conciencia de dependencias ordenadas.

La procedencia del vocabulario son tokenizadores publicados de terceros (entre ellos los asociados a Kimi-K3.1-Pro, DeepSeek-V4-Pro, LongCat-2.5 y Ergo), sin entrenamiento adicional por frecuencias de pares sobre texto nuevo. La validacion se realizo sobre articulos completos de Wikipedia y sirvio para elegir la configuracion, no para entrenar el vocabulario. No hay RLHF, DPO ni ninguna fase de ajuste, al no tratarse de un modelo de lenguaje.

## Capacidades

- Codificacion y decodificacion byte-level de texto en ruso, ingles y chino con reconstruccion exacta verificada en 9.919 documentos.
- Soporte de cualquier cadena UTF-8 gracias al alfabeto completo de 256 bytes, incluidos emojis y secuencias combinadas.
- Vocabulario equilibrado por sistema de escritura, con 128.065 entradas UTF-8 validas de forma autonoma y 2.751 entradas que representan bytes incompletos.
- Ejecucion sin PyTorch, sin GPU y sin checkpoint: solo requiere `tokenizers` y `huggingface_hub`.
- Sin tokens especiales (BOS, EOS, PAD) ni plantilla de conversacion en esta release.
- No dispone de tool calling, agentes, vision, audio ni modo de razonamiento: no es un modelo generativo.

## Casos de uso

- Evaluacion intrinseca de tokenizadores multilingues: calcular BPT sobre corpus propios en ruso, ingles y chino para comparar con otros tokenizadores antes de elegir uno para un entrenamiento.
- Investigacion de composicion de vocabulario: analizar que proporciones de vocabulario dedica el tokenizador a cirilico, latino y CJK y como afecta al numero de tokens por documento.
- Experimentos de segmentacion Unicode y byte-level: probar el comportamiento ante caracteres raros, emojis y secuencias UTF-8 incompletas gracias al alfabeto de 256 bytes.
- Entrenamiento controlado de modelos de lenguaje desde cero: usar el tokenizador con embeddings inicializados o adaptados explicitamente, sabiendo que los IDs no son compatibles con matrices de embeddings de modelos existentes.
- Demostraciones educativas: ilustrar el funcionamiento de BPE, merges y reconstruccion byte-level sin necesidad de infraestructura GPU.
- Analisis de coste de tokenizacion en pipelines multilingues: estimar el numero de tokens que consumiria un texto antes de enviarlo a un modelo, para presupuestar ventana de contexto y coste por llamada.
- Verificacion de integridad de datos: comprobar round-trip encode/decode sobre corpus de prueba como test de regresion en un pipeline de datos.

## Benchmarks y rendimiento

Evaluacion principal sobre Wikipedia en ruso, ingles y chino (1.437 documentos, 6.299.068 bytes UTF-8, 1.347.580 tokens):

| Idioma | Bytes por token |
|---|---:|
| Ruso | 5,973506 |
| Ingles | 4,315553 |
| Chino | 4,122364 |
| Macro BPT | 4,675044 |

Evaluacion multilingue adicional sobre 40 idiomas (8.482 documentos, 43.201.608 bytes UTF-8, 11.469.598 tokens):

| Metrica | Valor |
|---|---:|
| Macro BPT | 3,743704 |
| BPT mediano por idioma | 3,617354 |
| Percentil 10 de BPT | 2,709927 |
| Fallos de reconstruccion exacta | 0 |

Verificacion del artefacto: alfabeto completo de 256/256 bytes, 128.065 entradas UTF-8 validas autonomas, 2.751 entradas UTF-8 incompletas, 9.919 documentos comprobados con 0 fallos. El autor advierte de que estas cifras miden eficiencia de representacion intrinseca y no calidad de modelos de lenguaje posteriores; no se publican comparativas frente a otros tokenizadores en la informacion disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; el artefacto es un `tokenizer.json` que se carga en CPU y memoria RAM del orden de decenas de megabytes.
- GPU recomendadas: ninguna.
- Cabe en cualquier equipo, incluidos portatiles sin GPU y entornos de CI.
- Despliegue: libreria `tokenizers` de Hugging Face, con `Tokenizer.from_file` y, si esta disponible, `tokenizer.compile()`. No aplica vLLM, llama.cpp, Ollama ni TGI porque no hay pesos de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser un BPE byte-level con 130.560 merges, el coste por token es el habitual de un BPE de ese tamano ejecutado en CPU.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Idiomas objetivo | Contexto / tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BVV-TKN-Tri-128K-v1 | 130.816 ordinarias, 130.560 merges | ru, en, zh (+40 en evaluacion) | Tokenizacion byte-level | no disponible | Hugging Face, 0 descargas |
| tiktoken (OpenAI) | 100.256 (cl100k) | Multilingue general | Tokenizacion byte-level BPE | MIT | Publico |
| SentencePiece / Llama-family BPE | 128.000 | Multilingue general | Tokenizacion BPE | segun modelo | Ampliamente disponible |
| Tokenizadores de origen (Kimi-K3.1-Pro, DeepSeek-V4-Pro, LongCat-2.5, Ergo) | no disponible | no disponible | Tokenizacion | segun cada modelo | Hugging Face |

No hay datos publicados de BPT comparativos con estos tokenizadores en la informacion disponible; las cifras del autor solo se miden contra su propio corpus de validacion.

## Limitaciones y advertencias

- No incluye pesos de ningun modelo neuronal: es un tokenizador aislado y no puede generar texto por si mismo.
- Los IDs de token no son directamente compatibles con las matrices de embeddings de los modelos de origen; usarlo con ellos requeriria remapeo o reentrenamiento de embeddings.
- No registra tokens especiales (BOS, EOS, PAD) ni plantilla de conversacion, por lo que no es utilizable tal cual en pipelines de chat.
- Los datos de evaluacion provienen exclusivamente de articulos de Wikipedia y de los mismos documentos reutilizados en los retests adicionales, no de conjuntos independientes; el rendimiento en dominios como codigo, legal o tecnico no esta medido.
- Mejor compresion intrinseca (mayor BPT) no implica mejor rendimiento del modelo de lenguaje aguas abajo; el autor lo advierte explicitamente.
- Licencia no disponible: no se puede confirmar el permiso de uso comercial ni las obligaciones de atribucion.
- Repositorio con 0 descargas y 0 likes; no hay evidencia de adopcion ni de mantenimiento posterior.
- El flujo de construccion depende de tokenizadores de terceros; conviene revisar las licencias de las fuentes citadas antes de redistribuir derivados.
- No hay datos de latencia, throughput ni memoria medidos de forma independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/E6E831728/BVV-TKN-Tri-128K-v1
- Dataset de evaluacion (Wikipedia, snapshot noviembre 2023): https://huggingface.co/datasets/wikimedia/wikipedia
- Tokenizador fuente Kimi-K3.1-Pro: https://huggingface.co/moonshotai/Kimi-K3.1-Pro/tree/c51ef0766d2cef8b78c972f97710245f9866c939
- Tokenizador fuente DeepSeek-V4-Pro: https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro/tree/b5968e9190ef611bbf34a7229255be88a0e937c1
- Tokenizador fuente LongCat-2.5: https://huggingface.co/meituan-longcat/LongCat-2.5/tree/60032d966e6369b822f0e61d2eff01368d38b111
- Tokenizador fuente Ergo: https://huggingface.co/Amazon-FMR/Ergo/tree/6c3135eb42c8ef2ae46eb693e1a503f57432ff26
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
