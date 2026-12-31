# Bochkov/BVV-TKN-Alliance-128K-v1

## Resumen

BVV-TKN-Alliance-128K-v1 es un tokenizador ByteLevel BPE publicado por el autor Bochkov, no un modelo neuronal: el repositorio contiene únicamente un artefacto `tokenizer.json` y no incluye pesos entrenados. Se construye sintetizando el vocabulario mayoritariamente soportado por tres tokenizadores publicados (Amazon Ergo, Qwen4 y Gemma 4) y añadiendo los requisitos previos de construccion a nivel de byte (alfabeto inicial completo de 256 bytes).

El vocabulario ordinario tiene 130.816 entradas y 130.560 merges BPE binarios, con normalizacion identidad, pre-tokenizacion por regex desactivada y cero tokens especiales registrados. La motivacion es investigadora y educativa: permite estudiar composicion de vocabularios multilingues, segmentacion byte-level y entrenamiento controlado de modelos linguisticos con embeddings inicializados desde cero.

Su relevancia actual es metodologica: propone un enfoque de sintesis de vocabulario sin corpus adicional de entrenamiento por frecuencias de pares ("corpus-free synthesis"), con evaluacion intrinseca sobre Wikipedia en 40 idiomas y reconstruccion exacta verificada en 9.919 documentos. No hay resultados de calidad downstream asociados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador ByteLevel BPE (sin modelo neuronal asociado) |
| Parametros totales | No aplica (no contiene pesos neuronales) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (el nombre comercial "128K" hace referencia al tamano del vocabulario, no a contexto) |
| Tipos de cuantizacion | No disponible (no aplica) |
| Idiomas soportados | Evaluado en 40 idiomas; evaluacion primaria en ruso, ingles y chino |
| Licencia | No disponible |
| Formato de pesos | `tokenizer.json` (libreria `tokenizers`); sin safetensors ni GGUF |

Datos adicionales del artefacto:

| Propiedad | Valor |
|---|---|
| Version | 1.0 |
| Algoritmo | dynamic-rank |
| Vocabulario ordinario | 130.816 |
| Merges BPE binarios | 130.560 |
| Alfabeto inicial de bytes | 256 |
| Tokens especiales registrados | 0 |
| Normalizacion | Identity |
| Pre-tokenizacion por regex | Desactivada |
| Entrenamiento adicional por frecuencias | Ninguno |
| Pesos neuronales necesarios | No |
| GPU necesaria | No |

## Arquitectura y entrenamiento

El artefacto implementa un tokenizador ByteLevel BPE con un alfabeto inicial completo de 256 bytes y 130.560 merges binarios construidos mediante un algoritmo de rango dinamico ("dynamic-rank"). El pipeline de investigacion BVV-TKN incluye extraccion canonica de vocabulario de bytes, analisis de soporte cruzado entre tokenizadores, recuperacion de prerequisitos UTF-8 y construccion de vocabulario con presupuesto fijo; las variantes ejecutables de BPE usan evidencia de rangos normalizados de las fuentes y construccion ordenada de merges con conciencia de dependencias.

No se utilizo corpus de texto adicional para entrenamiento directo por frecuencias de pares. El vocabulario se sintetiza a partir de los tokenizadores publicados de Amazon Ergo (`6c3135eb42c8`), Qwen4-35B-A3B (`c93e56b88723`) y Gemma 4-31B-it (`842da3794eaa`), tomando las entradas mayoritariamente soportadas y anadiendo los bytes necesarios para la construccion byte-level. Las mediciones de validacion se usaron para informar el desarrollo y la seleccion de configuracion, no como entrenamiento.

Verificacion del artefacto: alfabeto individual de bytes 256/256; 130.050 entradas UTF-8 validas de forma independiente y 766 entradas UTF-8 incompletas de forma independiente; 9.919 documentos comprobados con 0 fallos de reconstruccion exacta.

## Capacidades

- Codificacion y decodificacion de texto multilingue a nivel de byte con reconstruccion exacta verificada.
- Segmentacion sobre alfabetos latino, cirilico, arabe, indic, de Asia oriental y otros sistemas de escritura.
- Manejo de texto arbitrario a nivel de byte sin perdida por caracteres fuera de vocabulario.
- Funcionamiento sin PyTorch, sin GPU, sin checkpoint y sin implementacion remota del tokenizador.
- Uso como componente de investigacion para experimentos de segmentacion y composicion de vocabulario.
- No incluye soporte de tool calling, agentes, vision, audio, modo de razonamiento ni plantillas de conversacion.
- No registra simbolos BOS, EOS, PAD ni de control de chat.

## Casos de uso

- Evaluacion intrinseca de tokenizadores multilingues: permite medir bytes por token (BPT) en distintos idiomas y comparar la eficiencia de representacion frente a otros vocabularios, gracias a las 130.816 entradas y a la evaluacion de referencia en 40 idiomas.
- Investigacion de composicion de vocabularios: sirve para estudiar como se combinan vocabularios de tokenizadores publicados y que entradas sobreviven a un criterio de soporte mayoritario, usando los metadatos de `provenance.json`.
- Experimentos de segmentacion byte-level y Unicode: el alfabeto completo de 256 bytes con pre-tokenizacion por regex desactivada permite aislar el efecto de la segmentacion pura BPE sobre texto UTF-8.
- Demostraciones educativas: el fragmento de inicio rapido muestra codificacion y decodificacion en Python sin GPU ni descarga de pesos, adecuado para docencia sobre tokenizacion.
- Entrenamiento controlado de modelos linguisticos: se puede usar para entrenar modelos nuevos desde cero con embeddings inicializados explicitamente para este vocabulario (requiere adaptacion, ya que los IDs no son compatibles con las matrices de embeddings de los modelos fuente).
- Analisis de eficiencia por idioma: la evaluacion adicional sobre 40 idiomas con 43.201.608 bytes de entrada permite identificar idiomas con peor BPT y justificar ajustes de vocabulario.
- Pruebas de robustez de pipelines de tokenizacion: la verificacion de 9.919 documentos con 0 fallos de reconstruccion exacta lo hace util como referencia de correccion en pruebas de integracion de tokenizadores.

## Benchmarks y rendimiento

Evaluacion primaria (Wikipedia, noviembre de 2023):

| Idioma | Bytes por token |
|---|---:|
| Ruso | 5,063211 |
| Ingles | 4,136314 |
| Chino | 3,448908 |
| Macro BPT | 4,114035 |

| Metrica | Valor |
|---|---:|
| Documentos | 1.437 |
| Bytes UTF-8 de entrada | 6.299.068 |
| Tokens | 1.531.414 |
| Fallos de reconstruccion exacta | 0 |

Evaluacion multilingue adicional:

| Metrica | Valor |
|---|---:|
| Idiomas | 40 |
| Documentos | 8.482 |
| Bytes UTF-8 de entrada | 43.201.608 |
| Tokens | 11.407.641 |
| Macro BPT | 3,766159 |
| BPT mediano por idioma | 3,757881 |
| Percentil 10 de BPT | 2,965682 |
| Fallos de reconstruccion exacta | 0 |

El macro BPT se define como el reciproco de la media aritmetica de los recuentos de tokens por idioma divididos por sus bytes UTF-8 de entrada; un BPT mayor indica secuencias mas cortas para una misma cantidad de bytes. Estas cifras miden eficiencia intrinseca de representacion y no establecen calidad de modelo linguistico ni rendimiento de inferencia. No se han publicado resultados de benchmarks de modelos comparables en la informacion disponible.

## Requisitos de hardware

- VRAM: 0 GB; el tokenizador no requiere GPU, PyTorch ni checkpoint.
- GPU recomendadas: ninguna; ejecucion en CPU.
- Acoplamiento a GPU de consumo: no aplica.
- Despliegue: libreria `tokenizers` de Hugging Face (instalacion con `pip install tokenizers huggingface_hub`); descarga del archivo `tokenizer.json` mediante `hf_hub_download`. No se mencionan integraciones con vLLM, llama.cpp, Ollama, TGI u otros servidores de inferencia.
- Latencia y throughput: no disponibles; no se han publicado mediciones de rendimiento de codificacion.
- Almacenamiento: un unico archivo `tokenizer.json` (tamano no disponible en la informacion proporcionada).

## Comparativa con modelos similares

| Aspecto | BVV-TKN-Alliance-128K-v1 | Amazon Ergo (tokenizador fuente) | Qwen4-35B-A3B (tokenizador fuente) | Gemma 4-31B-it (tokenizador fuente) |
|---|---|---|---|---|
| Tipo de artefacto | Tokenizador byte-level BPE | Tokenizador de modelo publicado | Tokenizador de modelo publicado | Tokenizador de modelo publicado |
| Vocabulario | 130.816 entradas ordinarias | No disponible | No disponible | No disponible |
| Contexto | No aplica | No disponible | No disponible | No disponible |
| Licencia | No disponible | No disponible | No disponible | No disponible |
| Pesos neuronales incluidos | No | Si (modelo) | Si (modelo) | Si (modelo) |
| Tokens especiales registrados | 0 | No disponible | No disponible | No disponible |

La comparativa con otros tokenizadores independientes de tamano similar no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No se suministra ningun modelo neuronal preentrenado; el repositorio solo contiene el tokenizador.
- Los IDs de token no son directamente compatibles con las matrices de embeddings de los modelos fuente; un modelo nuevo debe inicializar o adaptar embeddings explicitamente.
- No hay simbolos BOS, EOS, PAD ni de chat registrados en esta version de tokens ordinarios, y no se proporciona plantilla de conversacion.
- La evaluacion se realizo solo sobre articulos de Wikipedia; el rendimiento en otros dominios requiere evaluacion independiente.
- No se afirma calidad de modelo linguistico downstream; una mejor compresion intrinseca no implica necesariamente mejores resultados de modelo.
- Las repeticiones multilingues reutilizan los documentos de evaluacion originales y no constituyen conjuntos de prueba independientes nuevos.
- Las entradas individuales de bytes no tienen por que ser cadenas Unicode completas de forma autonoma (766 entradas UTF-8 incompletas de forma independiente).
- La licencia no esta declarada en la informacion disponible, por lo que el uso comercial debe verificarse antes de adoptarlo.
- El proyecto es independiente de los desarrolladores de los modelos fuente; sus nombres identifican entradas de investigacion y no implican afiliacion ni respaldo.
- Sesgos conocidos y riesgo de alucinacion: no aplican directamente al artefacto, pero no se ha caracterizado la cobertura por idioma ni el sesgo del vocabulario en dominios fuera de Wikipedia.
- El autor lo etiqueta como investigacion y uso educativo, sin garantias de produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Bochkov/BVV-TKN-Alliance-128K-v1
- Tokenizador fuente Amazon-FMR/Ergo (revision `6c3135eb42c8`): https://huggingface.co/Amazon-FMR/Ergo/tree/6c3135eb42c8ef2ae46eb693e1a503f57432ff26
- Tokenizador fuente Qwen/Qwen4-35B-A3B (revision `c93e56b88723`): https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
- Tokenizador fuente google/gemma-4-31B-it (revision `842da3794eaa`): https://huggingface.co/google/gemma-4-31B-it/tree/842da3794eaa0b77d5f08bae87a17459d91ff475
- Corpus de evaluacion (Wikimedia Wikipedia, noviembre de 2023): https://huggingface.co/datasets/wikimedia/wikipedia
- Referencia arXiv declarada en las etiquetas del repositorio: arXiv:2612.48750
