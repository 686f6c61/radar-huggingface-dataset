# Lemonbuds/LemonGlimmer-Hebrew-30B-GGUF

## Resumen

LemonGlimmer Hebrew 30B GGUF es una cuantización en precisión mixta, orientada al hebreo y optimizada para inferencia en CPU, del modelo de texto Meta Muse Glimmer 1.5 30B (BF16 original). Lo publica Lemonbuds como primera versión experimental de su línea LemonGlimmer y está pensado para ejecutarse con llama.cpp en equipos sin GPU dedicada. Los pesos se cuantizaron directamente desde el modelo original, sin entrenamiento adicional, e incluyen el modelo de texto completo y el tokenizador; quedan excluidos la visión y el asistente especulativo del modelo base.

El modelo base tiene 27.855.049.536 parámetros (etiquetado comercialmente como 30B) y la conversión se distribuye en dos archivos GGUF de unos 10,7 GB (Standard) y 10,5 GB (Split). La propuesta es relevante ahora porque permite ejecutar un modelo de casi 28.000 millones de parámetros en un servidor CPU modesto (el autor lo probó con 4 núcleos y 16 GiB de RAM) manteniendo un acuerdo de next-token con el original BF16 de 183/224 en su test corto. La licencia Apache 2.0 del repositorio es permisiva, aunque el modelo base tiene su propia política de uso de Meta.

La orientación al hebreo es limitada y declarada como tal: tres de diez fragmentos cortos de calibración estaban en hebreo y el autor advierte explícitamente de que sus mediciones no demuestran una mejora general en competencia en hebreo. Es, por tanto, una release para evaluar y experimentar, no una versión con garantías de calidad multilingüe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo de texto derivado de Meta Muse Glimmer 1.5 30B; detalles internos del base no disponibles) |
| Parametros totales | 27.855.049.536 (rotulado como 30B) |
| Parametros activos | No disponible (no se indica que el base sea MoE) |
| Longitud de contexto | No especificada en la ficha; el ejemplo de ejecución usa `-c 2048` y el autor indica que no hay cualificación de contexto largo |
| Tipos de cuantizacion | GGUF de precisión mixta: embeddings Q3_K, proyecciones key/value Q6_K, cuerpo con mezcla Q2_K y Q3_K, proyección de salida Q4_0 (Standard) o salida mixta Q4_0/Q2_K (Split) |
| Idiomas soportados | Hebreo (he) e inglés (en); calibración minoritariamente en hebreo |
| Licencia | Apache 2.0 (repositorio GGUF); el modelo base tiene política de uso propia de Meta |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La ficha no describe la arquitectura interna del modelo base: solo se indica que es un modelo de texto de 27.855.049.536 parámetros en BF16 del que se ha cuantizado el cuerpo de texto. El proceso de cuantización parte de las estadísticas de activaciones del modelo original para ponderar el error de redondeo de los bloques Q2_K, y selecciona precisiones más altas (Q6_K) en las proyecciones key y value, con Q3_K en los embeddings. El archivo Standard emplea Q4_0 en la proyección de salida. El archivo Split guarda 20.195 filas del vocabulario en Q4_0 y 181.853 en Q2_K, restaurando después el orden original de tokens antes del muestreo; ahorra 282.857.024 bytes pero requiere un parche propio de llama.cpp y presentó un pico de memoria mayor en el servidor de pruebas.

No hubo entrenamiento ni ajuste posterior: la cuantización se hizo directamente sobre los pesos BF16 originales. La calibración usó diez extractos cortos, tres de ellos en hebreo, más inglés, código, aritmética y datos estructurados. El selector de filas de salida en precisión alta del variante Split se basó en probabilidad de token sobre un conjunto multilingüe; en un experimento aparte, forzar 776 filas del vocabulario hebreo al grupo de mayor precisión redujo el error de distribución en hebreo un 88 % respecto a un selector solo en inglés, pero ambos selectores acertaron 30 de 57 tokens siguientes en hebreo, y la variante publicada no usa esa lista forzada. No se documenta RLHF, DPO ni ninguna innovación de decodificación especulativa (de hecho, el asistente especulativo del modelo base se excluye).

## Capacidades

- Generación de texto conversacional en hebreo e inglés, con modo de razonamiento activable (`--reasoning-format deepseek` en llama.cpp, con `reasoning_effort` configurable).
- Razonamiento de varios pasos: en las pruebas del autor, ambos archivos resolvieron problemas de lógica, matemáticas y JSON.
- Aritmética básica y cálculo de márgenes/inventarios en hebreo, con capacidad de mostrar el razonamiento antes de la respuesta.
- Generación y comprensión de datos estructurados (JSON) en los tests de desarrollo.
- Escritura en hebreo con contexto aritmético; en la prueba de redacción, el modelo calculó bien los márgenes pero asignó parte del inventario dos veces.
- Capacidades multilingües: limitadas a hebreo e inglés según los metadatos; la calibración y las pruebas publicadas no cubren otros idiomas.
- Sin visión: el modelo de visión del base está excluido de la conversión.
- Compatible con la API de chat de llama.cpp (`--jinja`) y con el formato de respuesta de razonamiento deepseek.

## Casos de uso

- Ejecución en servidores sin GPU: despliegue de un modelo de casi 28.000 millones de parámetros en CPU con llama.cpp en un host de 4 núcleos y 16 GiB de RAM, como en las pruebas del autor (2,53–2,59 tokens/s de decodificación). Adecuado para prototipos y uso interno con baja concurrencia.
- Procesamiento por lotes offline en hebreo: generación de borradores o resúmenes en un servidor de CPU sin restricciones de latencia, aprovechando la ventana de trabajo de 2048 tokens del ejemplo.
- Asistente de razonamiento aritmético en hebreo para entornos controlados: preguntas de cálculo con desglose de pasos (por ejemplo, faltantes de un pedido), donde el modo de razonamiento compensa la baja velocidad.
- Traducción y generación de contenido bilingüe inglés-hebreo en pipelines internos: el tokenizador y los pesos de salida en precisión mixta permiten generar texto en ambos idiomas, con verificación humana obligatoria.
- Generación de JSON y salidas estructuradas: los tests confirman que el modelo produce JSON válido, útil para extraer campos de formularios o registros en hebreo antes de validarlos con esquemas.
- Investigación y cuantización reproducible: base para experimentos de cuantización multilingüe (el propio autor documenta comparativas de selectores de precisión), con verificación de integridad mediante SHA256SUMS y builds fijados de llama.cpp.
- Evaluación comparativa de cuantizaciones: los dos archivos (Standard y Split) permiten medir el efecto de la proyección de salida en memoria y calidad, con los datos aportados de acuerdo de next-token (183/224 en ambos) y pico de RSS (12,68 GiB frente a 13,96 GiB).

## Benchmarks y rendimiento

El autor publica mediciones de desarrollo, no benchmarks estandarizados (MMLU, HumanEval, GSM8K) ni comparativas con otros modelos. Los datos disponibles son los siguientes:

| Metric | Standard | Split |
|---|---|---|
| Respuestas correctas (4 peticiones cortas) | 3/4 | 3/4 |
| Tokens de decodificación por segundo | 2,53 | 2,59 |
| Pico de RSS del chat | 12,68 GiB | 13,96 GiB |
| Acuerdo de next-token con BF16 | 183/224 | 183/224 |

Condiciones de la medición: host Linux con AMD EPYC 9V74, cuota de cuatro núcleos, límite de 16 GiB de memoria, una petición a la vez, `reasoning_effort` bajo, muestreo greedy, sin draft, 190–242 tokens de entrada y límite de 256 tokens de salida. Ambos archivos llegaron al límite antes de producir la respuesta visible en hebreo; Standard resolvió correctamente el problema aritmético en hebreo con 261 tokens y más presupuesto. El autor advierte que la diferencia de velocidad es demasiado pequeña para declarar ganador.

No se han publicado resultados de benchmarks estandarizados en la información disponible.

## Requisitos de hardware

- VRAM/VRAM en GPU: no aplica como requisito principal; el autor indica `-ngl 0` en el ejemplo de ejecución para forzar CPU. El pico de RSS medido es de 12,68 GiB (Standard) y 13,96 GiB (Split) en un límite de 16 GiB de memoria del host.
- GPU recomendadas: no disponibles; no se documenta ejecución en GPU ni rendimiento con A100, H100 o RTX 4090.
- Cabe en consumer GPU: no está documentado. Los archivos de ~10,5–10,7 GB podrían caber en GPU de 16 GB o más según el runtime, pero el autor no ha validado esa ruta.
- Opciones de despliegue: llama.cpp (build fijado `5090ef2882aa8c665218b633b840ef48afd186c0`, objetivo `llama-server`), compilado con CMake, Git y compilador de C++; el variante Split exige aplicar `llama.patch` en un build dedicado. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 2,53 tokens/s (Standard) y 2,59 tokens/s (Split) de decodificación en el host de 4 núcleos y 16 GiB descrito; el pico de memoria fue mayor para Split. No hay datos de latencia con batching ni concurrencia.
- Notas: no hay cualificación para Apple M3 ni para contexto largo; reservar memoria para buffers del runtime, caché y sistema operativo.

## Comparativa con modelos similares

No se dispone de comparativas oficiales ni de resultados de benchmarks del modelo base en la información proporcionada. La única referencia directa es el propio Meta Muse Glimmer 1.5 30B en BF16, frente al que se mide el acuerdo de next-token (183/224). La comparativa se limita a características estructurales:

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LemonGlimmer Hebrew 30B (Standard/Split) | 27,86 mil millones | No especificada (ejemplo a 2048) | GGUF, precision mixta | Apache 2.0 | Hugging Face, llama.cpp |
| Meta Muse Glimmer 1.5 30B (BF16) | 27,86 mil millones | No disponible | BF16 | Politica de uso de Meta | Repositorio de Meta; incluye vision y asistente especulativo |
| Otros modelos de ~30B en GGUF | No disponible | No disponible | GGUF | No disponible | No disponible |

El valor diferencial de esta conversión es su foco declarado en hebreo y su ejecución en CPU; el rival natural es el modelo base sin cuantizar, que requiere mucho más memoria y no está orientado a CPU.

## Limitaciones y advertencias

- La mejora en hebreo no está demostrada: el autor indica que las pruebas son escasas y que no hay evidencia de una mejora general en el idioma. En un experimento, los dos selectores acertaron solo 30 de 57 tokens siguientes en hebreo.
- Riesgo de alucinación: el autor recomienda verificar afirmaciones factuales y código generado antes de confiar en ellos; en pruebas de redacción en hebreo el modelo duplicó parte del inventario.
- Ventana de contexto sin cualificar: no hay pruebas de contexto largo; el ejemplo usa 2048 tokens y `--no-context-shift`.
- Rendimiento muy bajo en CPU (aproximadamente 2,5 tokens/s) en el host de pruebas, y los dos archivos agotaron el límite de 256 tokens antes de responder en hebreo en cuatro peticiones cortas.
- El archivo Split exige un parche de código en llama.cpp y presentó un pico de memoria superior al Standard; el autor recomienda empezar por Standard.
- Restricciones del runtime: no se soportan adaptadores ni shared-head drafting; el modelo no usa el motor Lemon Drop; el asistente especulativo y la visión del base están excluidos.
- Licencia: aunque el repo GGUF es Apache 2.0, el modelo base tiene su propia política de uso de Meta y Meta no ha avalado esta conversión; revisar ambas antes de uso comercial.
- Sesgos: no se proporciona información sobre sesgos. La calibración es minoritariamente en hebreo (3 de 10 extractos), por lo que el comportamiento fuera de hebreo/inglés no debe asumirse.
- Advertencia de calidad del repositorio: 0 descargas y 0 likes en el momento de la ficha; es una release experimental "first" del autor, sin validación en Apple M3 ni en GPU.

## Enlaces

- Hugging Face: https://huggingface.co/Lemonbuds/LemonGlimmer-Hebrew-30B-GGUF
- Modelo base (Meta Muse Glimmer 1.5 30B): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Politica de uso del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/USAGE_POLICY.md
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Archivos de la release: `LemonGlimmer-Hebrew-30B-Standard.gguf`, `LemonGlimmer-Hebrew-30B-Split.gguf`, `SHA256SUMS`, `llama.patch`, `LICENSE`, `NOTICE`, `LICENSE-llama.cpp` (en el repositorio de Hugging Face)
