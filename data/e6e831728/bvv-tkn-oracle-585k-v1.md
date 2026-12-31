# E6E831728/BVV-TKN-Oracle-585K-v1

## Resumen

BVV-TKN-Oracle-585K-v1 es un tokenizador independiente basado en diccionario, publicado por el usuario E6E831728, que implementa segmentación exacta en el mínimo número de tokens mediante emparejamiento Aho-Corasick y programación dinámica sobre un vocabulario fijo de 585.741 entradas a nivel de byte. No es un modelo neuronal: el repositorio contiene únicamente el artefacto del tokenizador, sin pesos preentrenados ni necesidad de GPU.

Su relevancia radica en que sirve como referencia exacta de segmentación para experimentos de investigación y evaluación intrínseca de tokenizadores multilingües: fija el óptimo alcanzable con un vocabulario dado y permite comparar algoritmos (óptimo, greedy y reverse) sobre la misma tabla de identificadores. El vocabulario proviene de tokenizadores publicados previamente, sin entrenamiento adicional de frecuencias de pares.

Se publica como artefacto educativo y de investigación, con mediciones reproducidas sobre corpus de Wikipedia (ruso, inglés, chino y 40 idiomas adicionales) y reconstrucción exacta verificada en 9.919 documentos sin fallos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador de diccionario a nivel de byte con Aho-Corasick + programación dinámica de camino más corto |
| Parametros totales | No aplica (artefacto de tokenizador, sin pesos neuronales) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (tokenizador sin ventana de contexto) |
| Tipos de cuantizacion | No aplica (vocabulario y configuración, sin pesos) |
| Idiomas soportados | Multilingüe; evaluación en 40 idiomas (latino, cirílico, árabe, índicos, asiáticos orientales y otros sistemas de escritura) |
| Licencia | No disponible |
| Formato de pesos | No disponible; vocabulario y configuración descargables, con implementación de referencia `bvv_oracle.py` (no es un `tokenizer.json` convencional) |

## Arquitectura y entrenamiento

El tokenizador opera sobre bytes UTF-8 con un alfabeto inicial de 256 identificadores que corresponden directamente a bytes individuales, más un vocabulario ordinario de 585.741 entradas. No utiliza merges BPE binarios, no aplica normalización (normalización identidad), no tiene pre-tokenización por regex y no registra tokens especiales (0 tokens especiales registrados). El modo `optimal` enumera coincidencias del diccionario mediante Aho-Corasick y resuelve un programa dinámico de camino más corto para obtener la segmentación con el mínimo número de entradas del vocabulario. Los modos `greedy` (coincidencia más larga hacia delante) y `reverse` (coincidencia más larga hacia atrás) comparten exactamente las mismas entradas e identificadores.

No se realizó entrenamiento adicional de frecuencias de pares sobre corpus nuevo: las vocabularios fuente proceden de tokenizadores publicados previamente y las mediciones de validación guiaron el desarrollo y la selección de configuración. La verificación del vocabulario reporta 256/256 bytes individuales completos, 581.112 entradas UTF-8 válidas de forma autónoma y 4.629 entradas UTF-8 incompletas de forma autónoma. La segmentación óptima puede revisar fronteras de tokens anteriores cuando se añade texto, por lo que la implementación de referencia está pensada para análisis offline y experimentos controlados.

## Capacidades

- Codificación y decodificación de texto a nivel de byte con reconstrucción exacta (0 fallos en 9.919 documentos verificados).
- Segmentación óptima exacta en mínimo número de tokens bajo el vocabulario fijo, además de los modos greedy y reverse para comparación.
- Cobertura multilingüe mediante alfabeto de bytes UTF-8 completo, evaluada en 40 idiomas.
- Sin tokens especiales registrados y sin normalización ni pre-tokenización por regex.
- No incluye generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni modo de razonamiento: es exclusivamente un tokenizador.
- Ejecución independiente en CPU con dependencias `pyahocorasick` y `huggingface_hub`.

## Casos de uso

- Evaluación intrínseca de tokenizadores multilingües: usar el modo `optimal` como cota de referencia de tokens mínimos por documento y comparar tokenizadores candidatos frente a esa cota con las métricas de bytes por token (BPT).
- Investigación de composición de vocabulario: analizar qué entradas del diccionario de 585.741 elementos se seleccionan y con qué frecuencia en corpus controlados para estudiar cobertura y redundancia.
- Experimentos de segmentación byte-level y Unicode: comparar sistemáticamente los modos `optimal`, `greedy` y `reverse` sobre el mismo vocabulario e identificadores para cuantificar la ganancia de la programación dinámica.
- Docencia y demostraciones: ilustrar en un curso cómo funcionan Aho-Corasick, la programación dinámica de camino más corto y el compromiso entre segmentación óptima y heurísticas voraces.
- Entrenamiento controlado de modelos de lenguaje neuronales: inicializar o adaptar explícitamente matrices de embeddings para un vocabulario nuevo y medir el efecto de la segmentación en el entrenamiento.
- Análisis offline de corpus: preprocesar grandes colecciones de documentos para obtener estadísticas de segmentación reproducibles con una revisión exacta del repositorio, dado que el método no ejecuta código remoto automáticamente.

## Benchmarks y rendimiento

Evaluación primaria (Wikipedia, instantánea de noviembre de 2023; ruso, inglés y chino):

| Idioma | Bytes por token |
|---|---:|
| Ruso | 6,823268 |
| Inglés | 4,842842 |
| Chino | 4,748309 |
| Macro BPT | 5,322462 |

| Métrica | Valor |
|---|---:|
| Documentos | 1.437 |
| Bytes UTF-8 de entrada | 6.299.068 |
| Tokens | 1.183.649 |
| Fallos de reconstrucción exacta | 0 |

Evaluación multilingüe adicional:

| Métrica | Valor |
|---|---:|
| Idiomas | 40 |
| Documentos | 8.482 |
| Bytes UTF-8 de entrada | 43.201.608 |
| Tokens | 8.118.770 |
| Macro BPT | 5,281052 |
| Mediana de BPT por idioma | 5,118440 |
| Percentil 10 de BPT | 4,014890 |
| Fallos de reconstrucción exacta | 0 |

Comparación de algoritmos de segmentación:

| Algoritmo | Tokens TRI | Macro BPT TRI | Tokens XL40 | Macro BPT XL40 |
|---|---:|---:|---:|---:|
| optimal | 1.183.649 | 5,322462 | 8.118.770 | 5,281052 |
| greedy | 1.187.209 | 5,306508 | 8.190.857 | 5,234674 |
| reverse | 1.188.757 | 5,299576 | 8.199.406 | 5,229286 |

No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K u otros) en la información disponible; las métricas anteriores son de eficiencia intrínseca de representación y no establecen calidad downstream ni rendimiento de inferencia.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; no requiere GPU.
- GPU recomendadas: no aplica; el tokenizador se ejecuta en CPU.
- Cabe en cualquier equipo consumer, incluidos portátiles sin GPU dedicada, dado que el trabajo es de emparejamiento sobre diccionario y programación dinámica.
- Opciones de despliegue: ejecución directa en Python con `pyahocorasick` y `huggingface_hub`; no es compatible con vLLM, llama.cpp, Ollama o TGI, ni con carga directa como `tokenizer.json` de Hugging Face.
- Latencia y throughput estimados: no disponibles; no se reportan mediciones de tiempo en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Vocabulario | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| BVV-TKN-Oracle-585K-v1 | Tokenizador de diccionario byte-level (Aho-Corasick + DP) | 585.741 | No aplica | Macro BPT 5,322462 (TRI) y 5,281052 (XL40) | No disponible | Hugging Face, 0 descargas, 0 likes |
| Tokenizadores BPE convencionales de Hugging Face | BPE con merges binarios | Variable | No aplica | No disponible en esta información | Variable | Estándar en `tokenizer.json` |
| No disponible | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa cuantitativa con alternativas concretas no está disponible en la información proporcionada; el propio autor señala que este tokenizador no es un BPE convencional y no puede cargarse como `tokenizer.json` estándar.

## Limitaciones y advertencias

- Es un artefacto de tokenizador: no contiene pesos neuronales ni capacidad de generación, razonamiento o visión.
- La segmentación óptima es exacta respecto al vocabulario fijo y a una segmentación de bytes sin restricciones, pero no constituye un límite matemático universal de compresión de lenguaje.
- La segmentación óptima global puede modificar fronteras de tokens previas al añadir texto, lo que la hace poco adecuada para streaming; está pensada para análisis offline y experimentos controlados.
- No tiene tokens especiales registrados, no aplica normalización y desactiva la pre-tokenización por regex, lo que puede no encajar con pipelines que esperan esas funcionalidades.
- Contiene 4.629 entradas UTF-8 incompletas de forma autónoma; los tokens de byte individual no tienen por qué ser cadenas Unicode completas.
- Las mediciones de BPT son de eficiencia intrínseca de representación y no demuestran calidad downstream ni rendimiento de inferencia.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- El método `from_pretrained()` no ejecuta código Python remoto automáticamente; para reproducibilidad debe indicarse la revisión exacta del repositorio y revisar `bvv_oracle.py` antes de usarlo.
- Repositorio con 0 descargas y 0 likes y tamaño de 0,0 GB: disponibilidad y mantenimiento limitados.
- Riesgo de sesgo y de alucinación: no aplica en el sentido habitual al no ser un modelo generativo, pero el vocabulario hereda las características de los tokenizadores fuente.

## Enlaces

- Hugging Face: https://huggingface.co/E6E831728/BVV-TKN-Oracle-585K-v1
- Dataset de evaluación (Wikimedia Wikipedia, instantánea de noviembre de 2023): https://huggingface.co/datasets/wikimedia/wikipedia
