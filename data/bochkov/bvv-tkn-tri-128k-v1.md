# Bochkov/BVV-TKN-Tri-128K-v1

## Resumen

BVV-TKN-Tri-128K-v1 es un tokenizador multilingue ByteLevel BPE desarrollado por el usuario Bochkov, disenado de forma equilibrada por sistemas de escritura para ruso, ingles y chino. No es un modelo neuronal: el repositorio contiene unicamente el artefacto del tokenizador, sin pesos de red neuronal, y no requiere GPU ni PyTorch para su uso. Su construccion combina agregacion de rangos entre tokenizadores publicados, planificacion de dependencias basada en eventos y normalizacion de rangos condicionada por escritura.

El vocabulario ordinario tiene 130.816 entradas, con 130.560 merges BPE binarios y un alfabeto inicial de 256 bytes. El tokenizador no aplica normalizacion (identidad) ni pre-tokenizacion por regex, y no registra tokens especiales como BOS, EOS, PAD o simbolos de chat. Su propuesta es la eficiencia intrinseca de representacion en un corpus concreto (Wikipedia) y la reproducibilidad byte a byte: en 9.919 documentos verificados no se produjo ningun fallo de reconstruccion exacta.

Es relevante ahora porque propone un metodo de sintesis de vocabulario sin corpus directo ("corpus-free synthesis") para experimentos de investigacion sobre composicion de vocabularios, segmentacion a nivel de byte y entrenamiento controlado de modelos de lenguaje con embeddings inicializados desde cero o adaptados explicitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador ByteLevel BPE (script-balanced) |
| Parametros totales | no disponible (no es un modelo neuronal) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | Ruso, ingles y chino (evaluacion adicional en 40 idiomas) |
| Licencia | no disponible |
| Formato de pesos | tokenizer.json (runtime de `tokenizers`) |

Datos adicionales del artefacto: vocabulario ordinario de 130.816 entradas, 130.560 merges BPE binarios, alfabeto inicial de 256 bytes, 0 tokens especiales registrados, normalizacion identidad, pre-tokenizacion regex desactivada y sin entrenamiento adicional de frecuencias.

## Arquitectura y entrenamiento

El tokenizador se construye con un pipeline de investigacion denominado BVV-TKN (Aggregate, Schedule, Merge). Incluye extraccion canonica de vocabulario de bytes, analisis de soporte cruzado entre tokenizadores, recuperacion de prerequisitos UTF-8 y construccion de vocabulario con presupuesto fijo. Las variantes BPE ejecutables incorporan evidencia de rangos normalizados de los tokenizadores fuente y construccion de merges con conciencia de dependencias ordenadas.

Los vocabularios fuente provienen de tokenizadores ya publicados (Kimi-K3.1-Pro, DeepSeek-V4-Pro, LongCat-2.5 y Amazon-FMR/Ergo). Segun la model card, no se uso ningun corpus de texto adicional para el entrenamiento directo de frecuencias de pares durante la construccion; las mediciones de validacion sirvieron para el desarrollo y la seleccion de configuracion. La eficiencia se evaluo sobre el snapshot de noviembre de 2023 de Wikimedia Wikipedia. El checkpoint registra 256/256 tokens de byte individuales validos, 128.065 entradas UTF-8 validas de forma autonoma y 2.751 entradas UTF-8 incompletas de forma autonoma.

## Capacidades

- Tokenizacion ByteLevel BPE multilingue para ruso, ingles y chino, con reconstruccion exacta byte a byte verificada en 9.919 documentos.
- Segmentacion a nivel de byte sin normalizacion (identidad) ni pre-tokenizacion por regex.
- Vocabulario de 130.816 entradas con 130.560 merges binarios y alfabeto completo de 256 bytes.
- Evaluacion adicional en 40 idiomas que cubren sistemas de escritura latino, cirilico, arabigo, indico y de Asia oriental.
- Uso autonomo con la libreria `tokenizers` y `huggingface_hub`, sin PyTorch, GPU ni checkpoint remoto.
- No dispone de tokens especiales registrados (BOS, EOS, PAD, chat), ni plantilla de conversacion, ni soporte de tool calling o agentes (es un tokenizador, no un modelo de lenguaje).

## Casos de uso

- Investigacion sobre composicion de vocabularios: comparar la distribucion de entradas entre vocabularios fuente y un vocabulario agregado de presupuesto fijo, apoyandose en `evaluation.json` para las metricas por idioma.
- Evaluacion intrinseca de tokenizadores multilingues: medir bytes por token (BPT) sobre Wikipedia y contrastar con otros tokenizadores disponibles para ruso, ingles y chino.
- Experimentos de segmentacion Unicode y byte-level: emplear el alfabeto completo de 256 bytes y las entradas UTF-8 parciales para estudiar la recuperacion de secuencias UTF-8 incompletas.
- Entrenamiento controlado de modelos de lenguaje: usarlo como base para entrenar modelos desde cero con embeddings inicializados explicitamente o adaptados, al no depender de matrices de embedding existentes.
- Demostraciones educativas de BPE: explicar el algoritmo de merges, el ahorro de tokens y la relacion entre BPT y longitud de secuencia con un artefacto pequeno y sin dependencias pesadas.
- Integracion en pipelines de preprocesado sin GPU: tokenizar y detokenizar con `tokenizers` en entornos CPU-only, comprobando la reconstruccion exacta con una asercion como la del ejemplo de la model card.
- Tests de regresion de tokenizacion: usar los 9.919 documentos verificados como referencia para detectar cambios en el comportamiento de reconstruccion byte a byte.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---:|
| BPT ruso | 5,973506 |
| BPT ingles | 4,315553 |
| BPT chino | 4,122364 |
| Macro BPT (ru/en/zh) | 4,675044 |
| Documentos (evaluacion primaria) | 1.437 |
| Bytes UTF-8 de entrada (primaria) | 6.299.068 |
| Tokens (primaria) | 1.347.580 |
| Fallos de reconstruccion exacta (primaria) | 0 |
| Idiomas (evaluacion adicional) | 40 |
| Documentos (adicional) | 8.482 |
| Bytes UTF-8 de entrada (adicional) | 43.201.608 |
| Tokens (adicional) | 11.469.598 |
| Macro BPT (adicional) | 3,743704 |
| Mediana de BPT por idioma | 3,617354 |
| Percentil 10 de BPT | 2,709927 |
| Fallos de reconstruccion exacta (total 9.919 documentos) | 0 |

Macro BPT se define como el reciproco de la media aritmetica de los recuentos de tokens por idioma divididos por sus bytes UTF-8 de entrada correspondientes. Un BPT mas alto indica secuencias de tokens mas cortas para una cantidad fija de bytes. No se han publicado comparativas con otros tokenizadores ni resultados de benchmarks de modelos de lenguaje en la informacion disponible.

## Requisitos de hardware

- No requiere GPU: el tokenizador opera en CPU con la libreria `tokenizers`.
- No requiere pesos de red neuronal ni checkpoint.
- Instalacion minima: `python -m pip install tokenizers huggingface_hub`.
- Carga del artefacto mediante `hf_hub_download` con el archivo `tokenizer.json` y `Tokenizer.from_file`, con compilacion opcional del runtime.
- No se han publicado estimaciones de latencia ni throughput en la informacion disponible.

## Comparativa con modelos similares

| Criterio | BVV-TKN-Tri-128K-v1 | Tokenizador de Kimi-K3.1-Pro | Tokenizador de DeepSeek-V4-Pro | Tokenizador de LongCat-2.5 |
|---|---|---|---|---|
| Tipo | Tokenizador BPE | no disponible | no disponible | no disponible |
| Tamano de vocabulario | 130.816 | no disponible | no disponible | no disponible |
| Idiomas | ru, en, zh (40 en evaluacion) | no disponible | no disponible | no disponible |
| BPT publicado | 4,675044 (macro ru/en/zh) | no disponible | no disponible | no disponible |
| Licencia | no disponible | no disponible | no disponible | no disponible |
| Pesos neuronales | No (solo tokenizador) | no disponible | no disponible | no disponible |

Los tokenizadores fuente citados en la model card se utilizan como origen del vocabulario, pero no se han publicado datos comparativos de sus propios BPT o de sus caracteristicas en la informacion disponible.

## Limitaciones y advertencias

- No se suministra ningun modelo neuronal preentrenado; el repositorio contiene solo el tokenizador.
- Los IDs de token no son directamente compatibles con las matrices de embedding de los modelos fuente.
- No hay registrados simbolos BOS, EOS, PAD ni de control de chat, y no se proporciona plantilla de conversacion.
- El rendimiento se evaluo sobre articulos de Wikipedia; los resultados en otros dominios requieren evaluacion independiente.
- No se reclama calidad de modelo de lenguaje aguas abajo; una mejor compresion intrinseca no implica necesariamente mejores resultados del modelo.
- Las reevaluaciones adicionales reutilizan los documentos originales y no constituyen conjuntos de prueba independientes nuevos.
- La licencia no esta declarada en la informacion disponible, lo que impide confirmar condiciones de uso comercial.
- No hay datos sobre sesgos conocidos, tasa de alucinacion ni idiomas fuera de los evaluados.
- Algunas entradas del vocabulario (2.751) son secuencias UTF-8 incompletas de forma autonoma; deben tratarse como tokens de byte y no como cadenas Unicode validas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Bochkov/BVV-TKN-Tri-128K-v1
- Dataset de evaluacion (Wikimedia Wikipedia, snapshot de noviembre de 2023): https://huggingface.co/datasets/wikimedia/wikipedia
- Tokenizador fuente Kimi-K3.1-Pro: https://huggingface.co/moonshotai/Kimi-K3.1-Pro/tree/c51ef0766d2cef8b78c972f97710245f9866c939
- Tokenizador fuente DeepSeek-V4-Pro: https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro/tree/b5968e9190ef611bbf34a7229255be88a0e937c1
- Tokenizador fuente LongCat-2.5: https://huggingface.co/meituan-longcat/LongCat-2.5/tree/60032d966e6369b822f0e61d2eff01368d38b111
- Tokenizador fuente Amazon-FMR/Ergo: https://huggingface.co/Amazon-FMR/Ergo/tree/6c3135eb42c8ef2ae46eb693e1a503f57432ff26
- Referencia arXiv citada en las etiquetas: arXiv:2612.48750
