# E6E831728/BVV-TKN-Tri-96K-v1

## Resumen

BVV-TKN-Tri-96K-v1 es un tokenizador BPE de nivel de byte publicado por el usuario E6E831728 dentro de la familia BVV-TKN (Aggregate · Schedule · Merge). Se trata de un prefijo ejecutable compacto del tokenizador BVV-TKN Balanced, con un vocabulario ordinario de 98.304 entradas pensado para experimentos con presupuestos restringidos de matriz de embeddings y capa de salida en modelos de lenguaje.

El artefacto no incluye pesos neuronales: es exclusivamente un tokenizador para la libreria `tokenizers` de Hugging Face, de ejecucion puramente local y sin dependencia de PyTorch, GPU ni checkpoint. Su construccion es "corpus-free synthesis": el vocabulario se deriva de tokenizadores ya publicados (Kimi-K3.1-Pro, DeepSeek-V4-Pro, LongCat-2.5, Ergo, entre otros) en lugar de entrenarse por frecuencias de pares sobre un corpus de texto nuevo.

Es relevante ahora como herramienta de investigacion para evaluar eficiencia intrinseca de representacion multilingue (ru, en, zh y 40 idiomas adicionales) y para experimentos controlados de composicion de vocabulario. No es un modelo generativo ni un tokenizador listo para produccion en un LLM existente sin reinicializar o adaptar embeddings.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador BPE de nivel de byte (script-balanced / merge-prefix extraction) |
| Parametros totales | No disponible (no es un modelo neuronal; artefacto solo de tokenizador) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (el tokenizador no define ventana de contexto) |
| Tipos de cuantizacion | No aplica (sin pesos neuronales) |
| Idiomas soportados | ru, en, zh; evaluado ademas en 40 idiomas |
| Licencia | No disponible |
| Formato de pesos | `tokenizer.json` (libreria `tokenizers`) |

Specs adicionales declaradas en la model card:

| Parametro | Valor |
|---|---|
| Release | 1.0 |
| Vocabulario ordinario | 98.304 |
| Merges BPE binarios | 98.048 |
| Alfabeto inicial de bytes | 256 |
| Tokens especiales registrados | 0 |
| Normalizacion | Identity |
| Pre-tokenizacion por regex | Desactivada |
| Entrenamiento adicional por frecuencias | Ninguno |
| Requiere pesos de modelo neuronal | No |
| Requiere GPU | No |

## Arquitectura y entrenamiento

El tokenizador aplica un esquema BPE a nivel de byte con un alfabeto base completo de 256 bytes. La construccion se apoya en el pipeline de investigacion BVV-TKN: extraccion canonica del vocabulario de bytes, analisis de soporte entre tokenizadores, recuperacion de prerrequisitos UTF-8 y construccion de vocabulario con presupuesto fijo. Las variantes BPE ejecutables anaden evidencia de rangos normalizados procedentes de los tokenizadores fuente y una construccion de merges ordenada y consciente de dependencias.

No se uso ningun corpus de texto para entrenamiento directo por frecuencias de pares: el vocabulario proviene de tokenizadores publicados (Kimi-K3.1-Pro, DeepSeek-V4-Pro, LongCat-2.5, Ergo y otros). La normalizacion es identidad, no hay pre-tokenizacion por regex y no se registran tokens especiales (BOS, EOS, PAD ni controles de chat). De los 98.304 tokens ordinarios, 96.209 son entradas UTF-8 validas e independientes y 2.095 son entradas UTF-8 incompletas, lo cual es esperable en un vocabulario de nivel de byte. La verificacion reporta 0 fallos de reconstruccion exacta sobre 9.919 documentos.

## Capacidades

- Segmentacion y reconstruccion exacta de texto UTF-8 a nivel de byte, con 0 fallos de reconstruccion en las pruebas publicadas.
- Cobertura multilingue evaluada en 40 idiomas, incluyendo sistemas de escritura latino, cirilico, arabe, indic y de Asia oriental.
- Cobertura especifica y destacada para ruso, ingles y chino.
- Sin tokens especiales registrados: no gestiona BOS, EOS, PAD ni plantillas de conversacion.
- Ejecucion sin GPU, sin PyTorch y sin implementacion remota del tokenizador.
- API compatible con la libreria `tokenizers` (`encode`, `decode`, `from_file`, y `compile` si esta disponible).
- No dispone de capacidad de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni agentes, dado que no incluye pesos neuronales.

## Casos de uso

- Evaluacion intrinseca de tokenizadores multilingues: calcular bytes por token (BPT) sobre corpus de prueba congelados para comparar configuraciones de vocabulario sin entrenar ningun modelo.
- Investigacion de composicion de vocabulario: experimentar con presupuestos fijos de 96K-98K entradas y medir el impacto en la cobertura UTF-8 y la eficiencia de segmentacion.
- Entrenamiento controlado de modelos de lenguaje pequenos: usar el tokenizador como base para modelos con embeddings inicializados desde cero o adaptados explicitamente, dado que sus IDs no son compatibles con matrices de embeddings existentes.
- Experimentos de segmentacion byte-level y Unicode: analizar como se fragmentan caracteres multibyte, emojis y secuencias combinadas con un esquema sin pre-tokenizacion por regex.
- Docencia y demostraciones: ilustrar el funcionamiento de BPE byte-level, reconstruccion exacta y dependencias de merges en asignaturas de procesamiento de lenguaje natural.
- Auditoria de eficiencia de tokenizadores de terceros: usar las metricas de BPT por idioma como referencia para evaluar tokenizadores propietarios en ruso, ingles y chino.
- Pruebas de pipelines de tokenizacion en entornos sin GPU: validar flujos de preprocesado en CI con un artefacto ligero y determinista.

## Benchmarks y rendimiento

Evaluacion primaria sobre corpus de prueba de Wikipedia en ruso, ingles y chino (snapshot de noviembre de 2023):

| Idioma | Bytes por token |
|---|---:|
| Ruso | 5,749910 |
| Ingles | 4,185308 |
| Chino | 3,962594 |
| Macro BPT | 4,509876 |

| Metrica | Valor |
|---|---:|
| Documentos | 1.437 |
| Bytes UTF-8 de entrada | 6.299.068 |
| Tokens | 1.396.938 |
| Fallos de reconstruccion exacta | 0 |

Evaluacion multilingue adicional (40 idiomas):

| Metrica | Valor |
|---|---:|
| Idiomas | 40 |
| Documentos | 8.482 |
| Bytes UTF-8 de entrada | 43.201.608 |
| Tokens | 12.208.825 |
| Macro BPT | 3,517523 |
| BPT mediano por idioma | 3,428916 |
| BPT percentil 10 | 2,588033 |
| Fallos de reconstruccion exacta | 0 |

El macro BPT se define como el reciproco de la media aritmetica de los recuentos de tokens por idioma divididos entre sus bytes UTF-8 de entrada; un BPT mayor indica secuencias de tokens mas cortas para una misma cantidad de bytes. Estas cifras miden eficiencia intrinseca de representacion y no establecen calidad de modelo de lenguaje ni rendimiento de inferencia. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

Verificacion del vocabulario:

| Comprobacion | Resultado |
|---|---:|
| Alfabeto individual de bytes completo | 256/256 |
| Entradas UTF-8 validas independientes | 96.209 |
| Entradas UTF-8 incompletas independientes | 2.095 |
| Documentos primarios comprobados | 1.437 |
| Documentos adicionales comprobados | 8.482 |
| Documentos totales comprobados | 9.919 |
| Fallos de reconstruccion exacta | 0 |

## Requisitos de hardware

- VRAM para inferencia: 0 GB; el artefacto no requiere GPU ni pesos neuronales.
- GPU recomendadas: ninguna; la ejecucion es en CPU.
- Cabe en cualquier equipo consumer, incluidos portatiles sin GPU dedicada.
- Opciones de despliegue: libreria `tokenizers` de Hugging Face, descargando `tokenizer.json` con `huggingface_hub`, y uso local mediante `Tokenizer.from_file`. No aplica despliegue con vLLM, llama.cpp, Ollama ni TGI, porque no hay modelo generativo.
- Latencia y throughput: no disponible; no se publican mediciones de rendimiento en tiempo de ejecucion.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Nivel | Idiomas evaluados | Licencia | Formato | Pesos neuronales |
|---|---:|---|---|---|---|---|
| BVV-TKN-Tri-96K-v1 | 98.304 | Byte-level BPE | ru, en, zh + 40 | No disponible | `tokenizer.json` | No |
| Tokenizadores de Kimi-K3.1-Pro (fuente declarada) | No disponible | No disponible | No disponible | No disponible | No disponible | Si (modelo completo) |
| Tokenizador de DeepSeek-V4-Pro (fuente declarada) | No disponible | No disponible | No disponible | No disponible | No disponible | Si (modelo completo) |
| Tokenizador de LongCat-2.5 (fuente declarada) | No disponible | No disponible | No disponible | No disponible | No disponible | Si (modelo completo) |

No se dispone de datos detallados de los tokenizadores de los modelos fuente en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. La diferencia clave es que BVV-TKN-Tri-96K-v1 es un artefacto aislado de tokenizacion, sin pesos ni plantilla de conversacion, mientras que los tokenizadores fuente forman parte de modelos neuronales completos.

## Limitaciones y advertencias

- No se suministra ningun modelo neuronal preentrenado: el repositorio contiene unicamente el tokenizador.
- Los IDs de token no son directamente compatibles con las matrices de embeddings de los modelos fuente; usarlos con un modelo existente exige reinicializar o adaptar explicitamente los embeddings.
- No hay tokens especiales registrados (BOS, EOS, PAD ni controles de chat) y no se aporta plantilla de conversacion.
- Licencia no disponible: no se puede asumir uso comercial libre sin consultar al autor.
- El rendimiento se evaluo solo sobre articulos de Wikipedia; se requiere evaluacion independiente en otros dominios.
- No se reclama calidad de modelo de lenguaje derivada; un mejor BPT intrinseco no implica necesariamente mejor rendimiento en tareas de lenguaje.
- Las pruebas multilingues adicionales reutilizan los documentos de evaluacion originales y no constituyen conjuntos de prueba independientes nuevos.
- Existe riesgo de sesgo en la composicion del vocabulario, ya que proviene de tokenizadores de terceros y no de un corpus controlado.
- 2.095 entradas no son cadenas Unicode validas de forma independiente, lo cual puede afectar a herramientas que asuman tokens autocontenidos.
- Zero descargas y zero likes en el momento de la consulta: no hay evidencia de comunidad ni de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/E6E831728/BVV-TKN-Tri-96K-v1
- Dataset de evaluacion Wikimedia Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Tokenizador fuente Kimi-K3.1-Pro: https://huggingface.co/moonshotai/Kimi-K3.1-Pro/tree/c51ef0766d2cef8b78c972f97710245f9866c939
- Tokenizador fuente DeepSeek-V4-Pro: https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro/tree/b5968e9190ef611bbf34a7229255be88a0e937c1
- Tokenizador fuente LongCat-2.5: https://huggingface.co/meituan-longcat/LongCat-2.5/tree/60032d966e6369b822f0e61d2eff01368d38b111
- Tokenizador fuente Ergo: https://huggingface.co/Amazon-FMR/Ergo/tree/6c3135eb42c8ef2ae46eb693e1a503f57432ff26
