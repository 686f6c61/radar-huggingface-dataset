# aidevgen/Lime-Qwen4-35B-A3B-GGUF

## Resumen

Lime es una variante de investigación intermedia del modelo Qwen4-35B-A3B, publicada por aidevgen como cuantización GGUF. Se trata de un experimento de cuantización que combina la receta de tensores densos de Mango (413 tensores siempre leídos en Q4_K, con el grupo de hyper-connection en Q5_K) con expertos enrutados rebajados a Q3_K en todas las capas MoE. El objetivo era medir hasta dónde se podía comprimir la receta "mixB" si además se bajaban dos niveles k-quant los expertos respecto a la variante publicada Cherry.

El propio autor declara que esta variante **falló su quality gate** y **no está recomendada para producción**. Se mantiene pública por transparencia investigadora, para documentar qué se probó y por qué no se convirtió en un fichero distribuible. La arquitectura base es `qwen4exp` (MoE), con 56.376.690.560 parámetros totales según los metadatos del Hub y un tamaño de repositorio de 27,8 GB repartido en dos ficheros (16,27 GB + 11,52 GB).

Es relevante ahora porque sirve como evidencia empírica de que bajar los expertos a Q3_K sobre la receta Mango produce una degradación de calidad fuera del presupuesto aprobado por el autor, lo que justifica que sus variantes con pérdida publicadas se detengan un nivel k-quant por encima en los expertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (arquitectura GGUF `qwen4exp`), con hyper-connections y MTP |
| Parametros totales | 56.376.690.560 |
| Parametros activos | no disponible |
| Longitud de contexto | 8192 tokens en la configuración de ejecución recomendada (`-c 8192`) |
| Tipos de cuantizacion | Q4_K y Q5_K en tensores densos (413 tensores siempre leídos en Q4_K; grupo hyper-connection en Q5_K); Q3_K en expertos enrutados de todas las capas MoE; matriz imatrix |
| Idiomas soportados | en (inglés) |
| Licencia | aidevgen-community-license-1.0 (etiqueta `license: other`) |
| Formato de pesos | GGUF (dos partes: 16,27 GB + 11,52 GB) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con arquitectura `qwen4exp`. Lime no es un modelo entrenado desde cero, sino una cuantización derivada del modelo base: el trabajo de aidevgen consiste en aplicar una receta de cuantización mixta por tipo de tensor. Los 413 tensores densos de lectura permanente se cuantizan en Q4_K, el grupo de hyper-connection se mantiene en Q5_K y los expertos enrutados de todas las capas MoE se rebajan a Q3_K, dos niveles k-quant por debajo de la variante Cherry publicada.

No se dispone de información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO). La innovación técnica destacable en esta variante es de cuantización, no de arquitectura: el uso de imatrix y de una receta diferenciada por familia de tensores. La ejecución recomendada por el autor incluye decodificación especulativa MTP (`--spec-type draft-mtp`, con `--spec-draft-n-max 1` y un vocabulario de borrador de 65.536 tokens) y un conjunto de variables de entorno `AIDEV_*` que activan optimizaciones de kernel (RangeKern, HC fast, fused gate, GDN state direct, skip empty, small folds, QSA hoist, mask skip, auto topology y spec gate).

## Capacidades

- Generación de texto conversacional en inglés (`pipeline_tag: text-generation`, tag `conversational`).
- Modelo de mezcla de expertos con enrutamiento por token, lo que reduce el cómputo activo por token frente a un denso del mismo tamaño.
- Decodificación especulativa MTP integrada en el flujo de ejecución recomendado por el autor.
- Compatible con endpoints (`endpoints_compatible`) y con `llama-server` con plantilla Jinja (`--jinja`).
- Capacidad multilingüe: limitada a inglés según la model card.
- No se documentan capacidades de visión, audio, tool calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- **Investigación en cuantización de MoE**: el caso de uso principal declarado por el autor. Sirve para reproducir y auditar el efecto de bajar los expertos enrutados a Q3_K sobre una receta densa ya aceptada, comparando KLD y same-top-token frente al fichero original.
- **Calibración de quality gates**: útil como caso negativo de referencia para validar que un pipeline de evaluación detecta degradaciones que métricas agregadas poco sensibles (como una comparativa de 300 preguntas) no capturan.
- **Pruebas de carga en CPU con llama.cpp**: con `-ngl 0` y `-dev none` se puede ejecutar íntegramente en CPU, lo que permite validar el stack de flags `AIDEV_*` y la decodificación especulativa MTP en entornos sin GPU.
- **Validación de compatibilidad de motores**: al ser GGUF estándar de arquitectura `qwen4exp`, sirve para comprobar que llama.cpp (b12969 o superior), ik_llama.cpp o el motor de aidevgen cargan correctamente los dos shards.
- **Benchmarking de memoria en equipos de gama media**: con unos 28 GB de descarga y la recomendación de añadir `--cache-ram 0` en máquinas con menos de 40 GB de RAM, es un banco de pruebas para medir el impacto de la caché de prompt en la RAM disponible.
- **Estudios de reproducibilidad**: al estar etiquetado como `failed-quality-gate` y conservar públicamente los resultados (KLD 0,1516 ± 0,0064; same-top 84,98% ± 0,71%; ratio de PPL 1,0147 ± 0,0149), permite replicar la evaluación y contrastar metodologías.

## Benchmarks y rendimiento

| Metrica | Lime (Q3_K en expertos) | Referencia / gate |
|---|---|---|
| KLD medio vs. fichero original | 0,1516 ± 0,0064 | Gate estricto: KLD ≤ 0,024 (falla ~6x) |
| Same-top-token | 84,98% ± 0,71% | Gate estricto: ≥ 93% |
| Ratio de PPL | 1,0147 ± 0,0149 | — |
| Precisión en comparativa de 300 preguntas | 96,33% ("mitad Q3_K") vs. 95,33% para Mango | No estadísticamente significativa; el autor la considera poco sensible |
| Velocidad | No medida | Evaluado solo como sonda de quality gate |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- **VRAM/RAM estimada**: el modelo ocupa unos 28 GB en disco (16,27 GB + 11,52 GB). En ejecución CPU se recomienda al menos ~40 GB de RAM; por debajo de esa cifra el autor indica añadir `--cache-ram 0` para evitar que la caché de prompt por defecto (8 GB) compita con el modelo.
- **GPU recomendadas**: no disponible. El autor no publica una tabla de GPUs recomendadas para esta variante; la ejecución documentada es en CPU (`-dev none`, `-ngl 0`).
- **Consumer GPU**: no disponible de forma explícita. El paquete incluye backends CUDA y Vulkan seleccionables con `-dev CUDA0` / `-dev Vulkan0`, pero no se indica qué tarjetas concretas soportan el modelo completo.
- **Opciones de despliegue**: llama.cpp b12969 o superior, ik_llama.cpp, el motor de aidevgen (`aidevgen-engine`) y `llama-server` con `--jinja`. El launcher de aidevgen no selecciona Lime automáticamente (elige Mango, Cherry o Kiwi); hay que lanzarlo con el comando avanzado.
- **Latencia y throughput**: no se realizó medición de velocidad para este fichero; se evaluó únicamente como sonda de quality gate.

## Comparativa con modelos similares

| Modelo | Relación | Cuantización de expertos | Estado de calidad | Uso recomendado por el autor |
|---|---|---|---|---|
| Lime-Qwen4-35B-A3B-GGUF | Variante de investigación | Q3_K (dos niveles por debajo de Cherry) | Falla el quality gate (KLD 0,1516) | No recomendado para producción |
| Mango-Qwen4-35B-A3B-GGUF | Misma receta densa, sin bajar expertos | Receta mixB base | Aceptado | Uso diario en CPU |
| Cherry-Qwen4-35B-A3B-GPU-GGUF | Un nivel k-quant por debajo en expertos | Un nivel por debajo de Mango | Aceptado | Uso en GPU |
| Durian-Qwen4-35B-A3B-Uncensored-GGUF | Variante sin censura | No disponible | No disponible | Variante uncensored |

Los cuatro comparten modelo base Qwen/Qwen4-35B-A3B y formato GGUF. La diferencia clave de Lime frente a Cherry es el nivel de cuantización de los expertos (Q3_K frente a un nivel superior), y el resultado documentado es que ese salto adicional de dos niveles k-quant queda fuera del presupuesto de calidad aprobado.

## Limitaciones y advertencias

- **No apto para producción**: el autor declara explícitamente que esta variante falló su quality gate y no está recomendada para uso productivo.
- **Degradación de calidad medida**: KLD de 0,1516 ± 0,0064 frente a un gate de ≤ 0,024, y same-top-token de 84,98% frente a un gate de ≥ 93%. También supera en torno a un 50% el presupuesto más laxo de ~0,10 que el autor aprobó para variantes con pérdida.
- **Métrica engañosa**: la comparativa de 300 preguntas (96,33% vs. 95,33%) no es estadísticamente significativa y el propio autor advierte que no es lo bastante sensible para detectar el daño que captura el gate de KL; no debe tratarse como autoritativa cuando contradice el resultado de KL.
- **Idioma**: solo inglés según la model card; no hay evidencia de rendimiento en castellano.
- **Contexto**: la configuración recomendada usa 8192 tokens; no se documenta soporte de contextos mayores para esta variante.
- **Licencia**: aidevgen-community-license-1.0 (etiqueta `license: other`); conviene revisar el fichero LICENSE antes de cualquier uso comercial, ya que las condiciones no están detalladas en la información disponible.
- **Riesgo de alucinación**: no cuantificado para esta variante; dado el nivel de degradación medido en KL, cabe esperar mayor deriva respecto al modelo base que en las variantes aceptadas.
- **Sin medición de velocidad**: no hay datos de latencia ni throughput, por lo que no se puede estimar el coste de despliegue.
- **Dependencia de versión**: requiere llama.cpp b12969 o superior; versiones anteriores pueden no cargar la arquitectura `qwen4exp`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aidevgen/Lime-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante Mango (CPU): https://huggingface.co/aidevgen/Mango-Qwen4-35B-A3B-GGUF
- Variante Cherry (GPU): https://huggingface.co/aidevgen/Cherry-Qwen4-35B-A3B-GPU-GGUF
- Variante Durian (uncensored): https://huggingface.co/aidevgen/Durian-Qwen4-35B-A3B-Uncensored-GGUF
- Motor aidevgen: https://github.com/aiddevgen-dev/aidevgen-engine
- Releases del motor: https://github.com/aiddevgen-dev/aidevgen-engine/releases/latest
- Guía de uso: https://github.com/aiddevgen-dev/aidevgen-engine/blob/main/docs/usage.md#2-the-fastest-way-to-run-llama-server-yourself
- Sitio del autor: https://aidevgen.org
