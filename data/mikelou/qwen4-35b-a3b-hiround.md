# mikelou/Qwen4-35B-A3B-HiRound

## Resumen

Qwen4-35B-A3B-HiRound es una cuantización jerárquica del modelo MoE Qwen/Qwen4-35B-A3B publicada por el usuario mikelou, pensada para ejecutar el modelo en un Mac con Apple Silicon usando solo entre 4 y 8 GB de memoria para los pesos. Emplea un esquema propio denominado HiRound (hierarchical rounding), construido sobre SignRound, que almacena cada experto en cuatro partes jerárquicas y permite descartar o leer desde SSD los fragmentos menos relevantes según el presupuesto de memoria.

El punto crítico es que los ficheros solo funcionan con el programa `pes`, que no estaba disponible al público en el momento de publicar la model card: hasta su liberación se pueden descargar los pesos, pero no ejecutarlos con llama.cpp, MLX ni Transformers. Es un formato de investigación orientado a inferencia on-device en macOS, con cifras declaradas de 47,5 tokens/s con 4 GB y 55,6 tokens/s con 8 GB en un Mac mini M4 de 16 GB, manteniendo entre el 85,5 % y el 89,9 % de coincidencia del siguiente token respecto al modelo original en BF16.

El repositorio ocupa 36,7 GB, declara licencia Apache 2.0 y acumula 578 descargas y 2 likes desde su creación el 28 de diciembre de 2026. No hay información sobre idiomas soportados ni resultados de benchmarks académicos en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (modelo base Qwen/Qwen4-35B-A3B), con cuantización jerárquica HiRound de cuatro niveles |
| Parámetros totales | 35B (según el identificador del modelo base); no disponible el desglose exacto |
| Parámetros activos | 3B (según el identificador del modelo base); no disponible el desglose exacto |
| Longitud de contexto | No disponible |
| Tipos de cuantización | HiRound (hierarchical rounding), cuantización jerárquica por experto en cuatro partes; tabla PLE en 4,5 bpw; presupuestos de memoria de 4 a 8 GB |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propio de `pes` (no compatible con GGUF, safetensors, MLX ni Transformers); incluye fichero de tabla PLE (n-gram) en SSD |

## Arquitectura y entrenamiento

El modelo no ha sido entrenado desde cero: es una cuantización del modelo base Qwen4-35B-A3B, de arquitectura Mixture-of-Experts con 35B parámetros totales y 3B activos, con relación `base_model_relation: quantized`. La innovación es el esquema HiRound, descrito en la model card como una extensión de SignRound en la que cada experto se almacena en cuatro partes que subdividen en granularidades cada vez más finas los tamaños de la parte anterior. El runtime `pes` mantiene en memoria las partes más útiles, lee otras desde el SSD cuando la latencia compensa y omite las de impacto despreciable.

El funcionamiento depende de dos mecanismos adicionales: por un lado, `pes` desactiva la caché de ficheros de macOS para los expertos ausentes, de modo que los datos realmente provienen del SSD y no se retienen en RAM fuera del límite declarado; por otro, todos los programas comparados emplean predicción de múltiples tokens (MTP), lo que hace comparables las cifras de velocidad. La model card menciona además una tabla PLE (n-gram) almacenada en SSD a 4,5 bpw, con una versión redondeada por Unsloth y otra propia del autor; con la propia y 6 GB se alcanza un 90,2 % de coincidencia del siguiente token frente al 90,3 % del original en BF16, a igual velocidad y con caché fp16.

No se han publicado detalles sobre los datos de entrenamiento, composición del dataset ni etapas de RLHF o DPO del modelo base en la información disponible.

## Capacidades

- Generación de texto autoregresiva en el pipeline `text-generation`, con la calidad del modelo base Qwen4-35B-A3B medida como coincidencia del siguiente token (85,5 % a 89,9 %).
- Mejor comportamiento relativo en código que en texto: sobre preguntas de código, `pes` es entre un 17 % y un 39 % más rápido que sobre texto (por ejemplo, 61,3 frente a 47,5 tokens/s con 4 GB).
- Inferencia on-device en macOS sobre Apple Silicon con presupuesto de memoria para los pesos de 4 a 8 GB.
- Presupuesto de calidad configurable mediante el parámetro `--quality` de `pes`, con objetivo nominal del 90 % de coincidencia y del 86 % en el modo de 4 GB.
- Ejecución con expertos en SSD: intercambio automático entre memoria y almacenamiento sin caché de ficheros del sistema.
- No hay información disponible sobre tool calling, function calling, agentes, capacidades multilingües, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Inferencia local en portátiles y equipos de escritorio Apple Silicon: usar el modelo con 4 a 8 GB de memoria para los pesos permite ejecutar un MoE de 35B en máquinas de 16 GB, algo inviable con cuantizaciones convencionales del mismo modelo.
- Prototipado de asistentes de código en local: la ventaja medida en preguntas de código (17 % a 39 % más de velocidad) encaja con la ejecución de autocompletado y generación de fragmentos cortos sin enviar código a servicios externos.
- Evaluación de esquemas de compresión extrema para investigación: HiRound y la comparativa frente a Unsloth Dynamic, llama-quantize, Strata, llama.cpp y oMLX sirven como banco de pruebas para medir el compromiso entre bpw, memoria y fidelidad de salida.
- Reproducción de experimentos sobre streaming de pesos desde SSD: el caso de uso técnico de leer expertos del almacenamiento y desactivar la caché del sistema permite estudiar args de almacenamiento en inferencia de modelos MoE.
- Demostraciones de despliegue offline: en entornos sin conexión, ejecutar un modelo de 35B en hardware de consumo es posible si se dispone del runtime `pes` y de al menos 4 GB de RAM libres para los pesos.
- Validación de infraestructura de almacenamiento: como los expertos se leen del SSD, medir throughput y latencia del disco (la referencia usó un SSD de unos 2 GB/s) informa sobre la viabilidad de servir modelos grandes desde disco en aplicaciones de escritorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no hay MMLU, HumanEval, GSM8K ni similares). La model card solo aporta métricas de inferencia y de fidelidad de token:

| Configuración | Memoria para el modelo | Tokens/s (promedio) | Tokens/s (solo código) | Coincidencia del siguiente token | GB realmente usados |
|---|---|---|---|---|---|
| pes | 4 GB | 47,5 | 61,3 | 85,5 % | 3,7 |
| pes, `--quality 90` | 4 GB | 24,5 | 29,7 | 89,0 % | 3,7 |
| pes | 5 GB | 39,6 | 50,8 | 89,0 % | 4,7 |
| pes | 6 GB | 46,4 | 57,0 | 89,7 % | 5,7 |
| pes | 7 GB | 52,3 | 59,3 | 89,9 % | 6,7 |
| pes | 8 GB | 55,6 | 62,9 | 89,6 % | 7,7 |
| Strata 0.2.44 | 6 GB | 7,9 | no disponible | 89,8 % | 6,0 |
| Strata 0.2.44 | 7 GB | 10,2 | no disponible | 89,8 % | 7,0 |
| Strata 0.2.44 | 8 GB | 11,8 | no disponible | 89,8 % | 8,1 |
| llama.cpp b13759 | 6 GB | 6,6 | no disponible | 89,6 % | 6,4 |
| llama.cpp b13759 | 7 GB | 7,5 | no disponible | 89,6 % | 7,1 |
| llama.cpp b13759 | 8 GB | 8,5 | no disponible | 89,6 % | 8,8 |
| oMLX 0.8.9 | 6 GB | 8,1 | no disponible | 86,4 % | 6,1 |
| oMLX 0.8.9 | 7 GB | 8,8 | no disponible | 86,4 % | 7,1 |
| oMLX 0.8.9 | 8 GB | 10,0 | no disponible | 86,4 % | 8,1 |

Condiciones: Mac mini M4 de 16 GB, macOS 15.3.1, SSD interno de unos 2 GB/s; 8 preguntas (6 de texto y 2 de código) con respuestas de 256 tokens; velocidades promedio, no pico (con 6 GB, las respuestas individuales oscilaron entre 36 y 66 tokens/s). La coincidencia es la proporción de siguientes tokens idénticos al modelo original en BF16, medida sobre 16 textos web de 1 024 tokens para el ajuste por defecto y sobre 4 textos para el resto, con corrección de 0,3 a 0,9 puntos por la menor dificultad de esos cuatro.

Para contextualizar la coincidencia, la model card compara cuantizaciones convencionales: receta dinámica de Unsloth con 71,5 % a 2,10 bpw (IQ1_S), 78,8 % a 2,59 (IQ2_XXS), 84,8 % a 3,32 (IQ2_M), 89,2 % a 4,30 (Q3_K_XL), 91,9 % a 5,25 (Q4_K_M) y 92,0 % a 5,50 (Q4_K_XL); llama-quantize con 62,6 % a 2,95 bpw (Q2_K), 72,7 % a 3,84 (Q3_K_M), 88,2 % a 4,86 (Q4_K_M) y 91,1 % a 5,69 (Q5_K_M).

## Requisitos de hardware

- VRAM/RAM para los pesos: 3,7 GB con el ajuste de 4 GB, 4,7 GB con 5 GB, 5,7 GB con 6 GB, 6,7 GB con 7 GB y 7,7 GB con 8 GB.
- Hardware de referencia: Mac mini M4 con 16 GB y macOS 15.3.1; macOS retenía además entre 4 y 5,5 GB de los ficheros de oMLX en RAM libre no contabilizada.
- Almacenamiento: SSD de alta velocidad imprescindible, porque los expertos ausentes se leen desde disco; la referencia usó un SSD de unos 2 GB/s.
- GPU recomendadas: no se especifican GPU dedicadas; el flujo soportado es Apple Silicon con el runtime `pes`.
- Compatibilidad en GPU de consumo: no disponible (no hay datos para RTX 4090 ni similares, y el formato no es compatible con llama.cpp, MLX ni Transformers).
- Opciones de despliegue: exclusivamente `pes`, que no estaba abierto al público en la fecha de la model card; no funciona con vLLM, llama.cpp, Ollama, TGI, MLX ni Transformers.
- Latencia y throughput: de 39,6 a 55,6 tokens/s según el presupuesto de 5 a 8 GB, y 47,5 tokens/s con 4 GB; en código, de 50,8 a 62,9 tokens/s con 5 a 8 GB. Se trata de medias, no de picos.

## Comparativa con modelos similares

| Modelo / runtime | Presupuesto | Tokens/s | Coincidencia | Formato / compatibilidad | Licencia |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-HiRound + pes | 4-8 GB | 39,6-55,6 (47,5 con 4 GB) | 85,5-89,9 % | Propio de `pes`; runtime no público | Apache 2.0 |
| Qwen4-35B-A3B en Strata 0.2.44 | 6-8 GB | 7,9-11,8 | 89,8 % | GSQ-RCO Q3_K_XL | No disponible en la ficha |
| Qwen4-35B-A3B en llama.cpp b13759 | 6-8 GB | 6,6-8,5 | 89,6 % | GGUF (Q3_K_XL) | No disponible en la ficha |
| Qwen4-35B-A3B en oMLX 0.8.9 | 6-8 GB | 8,1-10,0 | 86,4 % | Fichero propio oQ3e-mtp | No disponible en la ficha |
| Cuantizaciones GGUF estándar (Unsloth Dynamic, Q3_K_XL) | No expresado como presupuesto | No disponible | 89,2 % a 4,30 bpw | GGUF | Depende del modelo base |

No hay comparación disponible frente a otros modelos de 35B en términos de calidad de tarea, solo frente a cuantizaciones y runtimes del mismo Qwen4-35B-A3B.

## Limitaciones y advertencias

- El formato solo funciona con `pes`, que no estaba abierto al público al publicar la model card: el repositorio se puede descargar pero no ejecutar hasta su liberación.
- Los pesos no son compatibles con llama.cpp, MLX, Transformers, vLLM, Ollama ni TGI, por lo que no se pueden integrar en los pipelines habituales.
- La evaluaci\u00f3n de calidad se limita a la coincidencia del siguiente token sobre 16 textos web de 1 024 tokens (y sobre 4 para la mayor parte de los ajustes); no sustituye a una evaluaci\u00f3n de tarea y suena a una m\u00e9trica con sesgo hacia el estilo de los textos usados.
- Con 4 GB el presupuesto de memoria baja la coincidencia al 85,5 %, frente al 89-90 % con 5-8 GB; elegir `--quality 90` con 4 GB reduce la velocidad a 24,5 tokens/s.
- El rendimiento depende del SSD: leer expertos desde disco es una necesidad del diseño, así que un almacenamiento lento o saturado degrada directamente la velocidad.
- La model card advierte que las cifras son medias sobre respuestas de 256 tokens; con 6 GB, las respuestas individuales variaron entre 36 y 66 tokens/s.
- El repositorio ocupa 36,7 GB, lo que exige espacio en disco considerable aunque la RAM en uso sea menor.
- No hay información sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto, por lo que no se pueden evaluar en producción.
- La licencia de los pesos es Apache 2.0, pero el runtime necesario no es de código abierto abierto: la capacidad de uso comercial efectiva está supeditada a su disponibilidad.
- Los datos de la model card corresponden a un único equipo (Mac mini M4 de 16 GB, macOS 15.3.1); no consta replicación en otros chips como M1, M2, M3 Pro o Max.

## Enlaces

- Hugging Face: https://huggingface.co/mikelou/Qwen4-35B-A3B-HiRound
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper de SignRound (referencia citada): https://aclanthology.org/2024.findings-emnlp.662/
- Repositorio Strata: https://github.com/Niko1221/Strata
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio oMLX: https://github.com/jundot/omlx
- Gráfica de resultados: https://huggingface.co/mikelou/Qwen4-35B-A3B-HiRound/resolve/main/results.png
- Gráfica comparativa de cuantizaciones: https://huggingface.co/mikelou/Qwen4-35B-A3B-HiRound/resolve/main/quants.png
