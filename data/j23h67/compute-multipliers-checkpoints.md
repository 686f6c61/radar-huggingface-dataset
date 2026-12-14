# j23h67/compute-multipliers-checkpoints

## Resumen

`j23h67/compute-multipliers-checkpoints` no es un modelo único pensado para uso en producción, sino una colección de 267 ejecuciones de entrenamiento (259 con pesos) que respaldan el estudio *Pretraining progress is mostly coming from data* de Dwarkesh Patel y Jerry Han (2026). El objetivo del trabajo es cuantificar cuánto de la mejora en eficiencia de cómputo en preentrenamiento entre 2019 y 2025 proviene de las mejoras en los datos frente a las mejoras en los modelos. Para ello se entrenan desde cero combinaciones de siete recetas de modelo representativas de cada año (de GPT-2 a OLMo-2) y siete corpus de datos (de OpenWebText a Ultra FineWeb), con presupuestos de cómputo de hasta 1e19 FLOPs.

La conclusión principal es que, a un presupuesto de 1e19 FLOPs, las mejoras en datos aportan un multiplicador de eficiencia de cómputo de 12,0x [10,4, 13,7], frente a 5,0x [4,1, 5,9] de las mejoras en modelos; combinando ambas se alcanza 21,1x [16,4, 26,7]. Es decir, los datos explican aproximadamente 2,4 veces más ganancia que los modelos. Las mejoras resultan en gran medida aditivas e independientes: el 89 % de la varianza en la puntuación OLMES se explica por efectos aditivos de modelo y datos.

El repositorio es relevante para investigadores que estudien leyes de escalado, calidad de datos y reproducibilidad de recetas de preentrenamiento, ya que publica pesos en float32, registros de ejecución y código para recalcular todos los resultados. No obstante, los modelos son pequeños (hasta 530M parámetros) y están entrenados con presupuestos de cómputo muy limitados, por lo que no están pensados como asistentes de uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only; recetas GPT-2, GPT-3, GPT-J, GPT NeoX, LLaMA, LLaMA 3 y OLMo-2 |
| Parametros totales | Desde 16M hasta 530M (tamanos s2-s9 compartidos y 16M-530M de OLMo-2); no disponible el desglose por receta |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; los pesos se publican en float32 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float32), mas `run.json` por ejecucion |

## Arquitectura y entrenamiento

Se entrenan desde cero siete recetas de modelo que codifican los ajustes algorítmicos públicamente conocidos de cada año: GPT-2 (2019), GPT-3 (2020), GPT-J (2021), GPT NeoX (2022), LLaMA (2023), LLaMA 3 (2024) y OLMo-2 (2025). Cada receta se combina con el corpus de datos representativo de su año: OpenWebText (2019), C4 English (2020), The Pile (2021), OLM CC 2022 Snapshot (2022), Falcon RefinedWeb (2023), FineWeb Edu (2024) y Ultra FineWeb (2025). Los presupuestos de cómputo van de 1e17 a 1e19 FLOPs, y la rejilla completa (todas las recetas sobre todos los corpus) se ejecuta a 3,16e18 FLOPs.

El conjunto incluye 267 ejecuciones organizadas en cuatro grupos: pila 2019-2025 (65 ejecuciones), recetas de modelo (105), corpus de datos (109) y rejilla (79); 82 ejecuciones pertenecen a más de un grupo. Ocho ejecuciones no conservan pesos (comprobaciones de tasa de aprendizaje de GPT-J, GPT NeoX, LLaMA y LLaMA 3 a 1e18), aunque sí sus registros y puntuaciones. La evaluación se realiza con OLMES, que agrega diez benchmarks relativamente fáciles, en su mayoría de preguntas de opción múltiple. El conteo de parámetros se estandariza excluyendo la capa de salida en todas las recetas, incluida OLMo-2, lo que eleva la mejora atribuida a modelos de 3,7x a 5,0x respecto a la publicación original. Los intervalos de error se obtienen por remuestreo de las semillas de entrenamiento.

## Capacidades

- Generación de texto en inglés con modelos pequeños (16M a 530M parámetros) entrenados desde cero.
- Evaluación de capacidades finales mediante OLMES (diez benchmarks, principalmente opción múltiple).
- Reproducción de leyes de escalado y comparación de recetas de preentrenamiento.
- Análisis de calidad de datos y su efecto sobre la eficiencia de cómputo.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés.
- No se documenta modo thinking, visión ni audio.

## Casos de uso

- Investigación en leyes de escalado: entrenar y comparar recetas sobre distintos corpus para estimar multiplicadores de eficiencia de cómputo, usando los scripts de `reproduce/findings.py`.
- Estudio de calidad de datos: evaluar cómo OpenWebText, C4, The Pile, RefinedWeb, FineWeb Edu o Ultra FineWeb afectan a la puntuación OLMES con una receta fija (OLMo-2).
- Reproducibilidad de recetas históricas: partir de los pesos publicados de GPT-2, GPT-3, GPT-J, GPT NeoX, LLaMA, LLaMA 3 u OLMo-2 a distintas escalas para replicar experimentos.
- Análisis de interacción modelo-datos: usar la rejilla a 3,16e18 FLOPs para comprobar si las ganancias de modelo y datos son aditivas o interactúan.
- Docencia y formación: emplear modelos de 16M a 530M parámetros para ilustrar el efecto de la escala y de los datos en un entorno de cómputo asequible.
- Auditoría metodológica: revisar `checkpoints.csv` y los `run.json` para verificar tasas de aprendizaje, tokens vistos y curvas de pérdida de cada ejecución.
- Punto de partida para fine-tuning experimental: los checkpoints pequeños en float32 permiten ajustes rápidos en una sola GPU para tareas de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card reporta multiplicadores de eficiencia de cómputo derivados de OLMES, no puntuaciones absolutas por benchmark:

| Metrica | Valor | Intervalo 68 % |
|---|---|---|
| Multiplicador por mejoras de datos (1e19 FLOPs) | 12,0x | [10,4, 13,7] |
| Multiplicador por mejoras de modelo (1e19 FLOPs) | 5,0x | [4,1, 5,9] |
| Multiplicador combinado (1e19 FLOPs) | 21,1x | [16,4, 26,7] |
| Ratio datos/modelo | 2,4x | [2,3, 2,5] |
| Ganancia interanual de modelo | 1,31x | [1,27, 1,34] |
| Ganancia interanual de datos | 1,51x | [1,48, 1,55] |
| Ganancia interanual conjunta | 1,66x | [1,59, 1,73] |
| Varianza OLMES explicada por modelo aditivo | 89 % | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamaño (16M a 530M parámetros en float32), los modelos más pequeños caben en GPUs de consumo con pocos GB, mientras que los de 530M en float32 requieren del orden de 2 GB solo para pesos, más memoria para activaciones.
- GPU recomendadas: no especificadas por el autor; para entrenamiento a 1e19 FLOPs se requiere hardware de centro de datos (A100, H100), mientras que la inferencia de los checkpoints pequeños es viable en RTX 4090 y GPUs similares.
- Cabe en GPU de consumo: sí para los tamaños pequeños y medios; no disponible la confirmación para el tamaño máximo de 530M en todos los escenarios.
- Opciones de despliegue: no documentadas; los pesos están en safetensors float32 y la librería es PyTorch, por lo que se puede usar PyTorch nativo o convertir a GGUF para llama.cpp/Ollama, aunque no se proporcionan recetas oficiales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| j23h67/compute-multipliers-checkpoints | 16M-530M | no disponible | Checkpoints de investigacion sobre escalado y datos | Apache 2.0 | Hugging Face |
| Pythia (EleutherAI) | 70M-12B | 2048 | Suite de investigacion sobre escalado y entrenamiento | Apache 2.0 | Hugging Face |
| OLMo-2 (AI2) | 7B y otras escalas | no disponible | Modelo abierto con receta y datos publicados | Apache 2.0 | Hugging Face |
| GPT-2 (OpenAI) | 124M-1.5B | 1024 | Generacion de texto de referencia | MIT | Hugging Face |

La comparación con Pythia y OLMo-2 es la más pertinente por su carácter de suites de investigación reproducibles; no se dispone de datos de rendimiento comparables en la información proporcionada.

## Limitaciones y advertencias

- Los modelos son pequeños (hasta 530M parámetros) y están entrenados con presupuestos de cómputo limitados (hasta 1e19 FLOPs); su calidad como generadores de texto es muy inferior a la de modelos de producción.
- Solo admiten inglés; no hay soporte multilingüe documentado.
- No se documentan sesgos específicos, pero los corpus de origen (OpenWebText, C4, The Pile, RefinedWeb, FineWeb Edu, Ultra FineWeb) arrastran los sesgos habituales de datos web rastreados.
- Riesgo de alucinación alto en tareas generativas, propio de modelos pequeños sin ajuste por RLHF ni DPO documentado.
- La licencia Apache 2.0 permite uso comercial, pero los pesos no están pensados ni validados para producción.
- El repositorio ocupa 192,8 GB; la descarga completa es costosa y conviene seleccionar ejecuciones concretas.
- Ocho ejecuciones no incluyen pesos, solo registros y puntuaciones.
- Los resultados del estudio se basan en OLMES, que agrega diez benchmarks relativamente fáciles de opción múltiple; no miden capacidades complejas de razonamiento o código.
- El conteo de parámetros y los multiplicadores fueron corregidos respecto a la publicación original; deben citarse con la metodología corregida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/j23h67/compute-multipliers-checkpoints
- Artículo: https://www.dwarkesh.com/p/pretraining-progress-is-mostly-data
- Repositorio de datos de entrenamiento (OpenWebText): https://huggingface.co/datasets/Skylion007/openwebtext
- Repositorio de datos de entrenamiento (C4): https://huggingface.co/datasets/allenai/c4
- Repositorio de datos de entrenamiento (Pythia Pile idxmaps): https://huggingface.co/datasets/EleutherAI/pythia_pile_idxmaps
- Repositorio de datos de entrenamiento (OLM CC 2022): https://huggingface.co/datasets/olm/olm-CC-MAIN-2022-40-sampling-ratio-0.15894621295
- Repositorio de datos de entrenamiento (Falcon RefinedWeb): https://huggingface.co/datasets/tiiuae/falcon-refinedweb
- Repositorio de datos de entrenamiento (FineWeb Edu): https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Repositorio de datos de entrenamiento (Ultra FineWeb): https://huggingface.co/datasets/openbmb/Ultra-FineWeb
