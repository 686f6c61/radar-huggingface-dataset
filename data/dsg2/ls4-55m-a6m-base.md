# Dsg2/LS4-55M-A6M-Base

## Resumen

LS4-55M-A6M-Base es un modelo de lenguaje de tipo mezcla de expertos (MoE) dispersa desarrollado por Dsg2, publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo base preentrenado con aproximadamente 15.200 millones de tokens y 55,19 millones de parámetros totales, de los cuales solo 6,28 millones están activos por token. Su diseño busca emular la forma general de un modelo mucho mayor (descrito por el autor como "Qwen4 35B") mediante una arquitectura delgada y profunda, combinando atención con compuertas, expertos MoE y una tabla de n-gramas cuantizada en Q4.

El modelo está pensado como una pieza de investigación y experimentación en el ámbito de los modelos de lenguaje de muy pequeño tamaño. Su relevancia radica en la exploración de la eficiencia paramétrica: con solo 6,28 millones de parámetros activos logra resultados moderados en tareas de razonamiento de sentido común y matemáticas básicas. Está entrenado exclusivamente en inglés y no incorpora alineación por preferencias (no se menciona RLHF ni DPO).

La ventana de contexto es de 1024 tokens y el vocabulario de 16.384 entradas. El modelo se distribuye en formato safetensors (exportación FP32 para transformers con código personalizado) y en formato binario propio para la herramienta cudalm, que incluye pesos, estado del optimizador y configuraciones de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE dispersa + n-gramas (hidden dim 96, 17 capas, 6 cabezas de atención, 1 cabeza KV, FFN 424, 16 expertos, top-k 2) |
| Parametros totales | 55.185.184 |
| Parametros activos | 6.282.592 |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | No disponible (la tabla de n-gramas interna se almacena en Q4) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP32, 220,8 MB); formato binario propietario cudalm (.bin, 141,1 MB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos dispersa con 16 expertos y enrutamiento top-2, sobre un backbone de 17 capas con dimensión oculta de 96 y 6 cabezas de atención (una sola cabeza KV, lo que sugiere atención con compartición de claves/valores). El FFN tiene tamaño 424. Además del backbone (35,18 M de parámetros), incorpora una compuerta de atención (156.672 parámetros) y una tabla de n-gramas de 19,85 M de parámetros almacenada en Q4. El entrenamiento se divide en dos fases: una fase A estable de 366.166 pasos (12.000 M de tokens) con tasa de aprendizaje 1,05e-3 y warmup de 1.000 pasos, y una fase B de enfriamiento de 97.790 pasos (3.204 M de tokens) con tasa descendente de 1,8e-3 a 3,6e-5. En total, unos 15.203 M de tokens a unas 110.000 tokens por segundo (25 h + 7 h de cómputo).

El corpus de entrenamiento combina datos web educativos (fineweb-edu, Ultra-FineWeb, cosmopedia), matemáticas (OpenMathInstruct-2, finemath) y materiales educativos de distintos niveles (ajibawa-2023), además de un conjunto autogenerado de aritmética de nivel escolar (0,9 B de tokens). La fase B incorpora los splits de entrenamiento de HellaSwag, ARC, PIQA, OpenBookQA, SciQ, CommonsenseQA y Winogrande. El optimizador es Muon 2D para matrices y AdamW para el resto, con estados adicionales de momento Muon, tabla de n-gramas y compuerta de atención. No se documenta RLHF ni DPO.

## Capacidades

- Generación de texto en inglés con contexto de hasta 1024 tokens.
- Razonamiento de sentido común básico (HellaSwag, PIQA, ARC, OpenBookQA, SIQA, SWAG).
- Aritmética de nivel escolar, reforzada por el corpus autogenerado arithb y OpenMathInstruct-2.
- Conocimiento científico elemental (SciQ, ARC).
- Comprensión de gramática inglesa (BLiMP, 72,62 % de precisión sobre 67 paradigmas).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (solo inglés).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación en eficiencia paramétrica: el modelo sirve como banco de pruebas para estudiar cómo se comportan arquitecturas MoE muy dispersas (6,28 M activos sobre 55,19 M totales) en tareas de lenguaje, comparando densidades de inteligencia frente a modelos densos de tamaño similar.
- Evaluación de técnicas de entrenamiento: al publicarse el checkpoint FP32 junto con el estado del optimizador (Adam, momento Muon, tabla de n-gramas y compuerta), permite reproducir y extender el entrenamiento con la herramienta cudalm, útil para experimentos de curricula y mezclas de datos.
- Clasificación y respuesta a preguntas de cultura general elemental: con su rendimiento en SciQ (74,20 %) y ARC-Easy (39,31 %), puede emplearse en demos educativas de preguntas cerradas de nivel escolar.
- Generación de texto corto en inglés: adecuado para prototipos de autocompletado o generación de frases en aplicaciones de demostración con recursos muy limitados (el checkpoint FP32 ocupa 220,8 MB).
- Fine-tuning ligero para dominios acotados: su tamaño reducido permite ajustarlo en una sola GPU de consumo para tareas específicas de clasificación o generación con vocabulario controlado.
- Enseñanza y divulgación: sirve como ejemplo didáctico de arquitectura MoE con n-gramas, útil en cursos sobre transformers y modelos de lenguaje de pequeño tamaño.
- Despliegue en entornos con restricciones de memoria: al caber en unos pocos cientos de MB, puede ejecutarse en CPU o en GPUs de gama baja para pruebas de integración de pipelines de generación.

## Benchmarks y rendimiento

Resultados publicados en la model card (precisión normalizada, excepto LAMBADA):

| Modelo | HellaSwag | ARC-E | ARC-C | PIQA | LAMBADA | ArithMark | II | Densidad de inteligencia |
|---|---|---|---|---|---|---|---|---|
| LS4-55M-A6M-Base (55,19M A6,28M) | 27,29 | 39,31 | 21,84 | 57,18 | 9,04 | 35,50 | 9,30 | 0,499 |
| LS4-200M-A50M-Base (200M A50M) | 30,38 | 46,93 | 23,89 | 60,66 | 18,55 | 35,40 | 14,08 | 0,141 |
| LS3-300M-A18M-Base (298M A18M) | 30,31 | 44,28 | 23,98 | 60,39 | 17,56 | 38,80 | 14,53 | 0,198 |
| LS2.5-108M-A17M-Base | 28,24 | 36,66 | 23,21 | 57,40 | 17,89 | 37,00 | 9,89 | 0,231 |
| LS3-Micro-Dense-Base (9,89M) | 28,53 | 39,27 | 20,31 | 56,58 | 16,15 | 47,50 | 11,99 | 1,212 |

Tareas adicionales para LS4-55M-A6M-Base:

| Tarea | Precisión |
|---|---|
| SciQ | 74,20 |
| OpenBookQA | 24,60 |
| CSQA | 32,35 |
| SIQA | 39,61 |
| SWAG | 36,96 |
| BLiMP | 72,62 |

La densidad de inteligencia se calcula como II / sqrt(params activos × params totales). Los resultados son reproducibles con la herramienta de benchmark integrada en cudalm.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (checkpoint safetensors de 220,8 MB más overhead de activaciones y contexto); en el formato binario cudalm, 141,1 MB de pesos.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; funciona en tarjetas de gama baja (GTX 1050, RTX 3050) e incluso en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna e incluso en iGPU.
- Opciones de despliegue: transformers con `trust_remote_code=True` (exportación FP32), o la herramienta cudalm (compilable con `build.py` o `build.py --cpu`). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles para inferencia; durante el entrenamiento se alcanzaron unas 110.000 tokens por segundo en el hardware del autor (no especificado).

## Comparativa con modelos similares

| Modelo | Params totales | Params activos | Contexto | Licencia | HellaSwag | ARC-E | PIQA |
|---|---|---|---|---|---|---|---|
| LS4-55M-A6M-Base | 55,19M | 6,28M | 1024 | Apache 2.0 | 27,29 | 39,31 | 57,18 |
| LS4-200M-A50M-Base | 200M | 50M | no disponible | no disponible | 30,38 | 46,93 | 60,66 |
| LS3-300M-A18M-Base | 298M | 18M | no disponible | no disponible | 30,31 | 44,28 | 60,39 |
| LS3-Micro-Dense-Base | 9,89M | 9,89M (denso) | no disponible | no disponible | 28,53 | 39,27 | 56,58 |

Los tres modelos comparables pertenecen a la misma familia (LS2.5, LS3, LS4) y comparten metodología de evaluación. No se dispone de comparación con modelos externos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Modelo base sin alineación: no se ha aplicado RLHF ni DPO, por lo que puede generar texto incoherente, ofensivo o sesgado.
- Riesgo elevado de alucinación: con solo 55 M de parámetros totales y 15 B de tokens de entrenamiento, su conocimiento factual es muy limitado.
- Ventana de contexto reducida (1024 tokens), insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo entrenado en inglés; no soporta castellano ni otros idiomas.
- Rendimiento bajo en tareas de razonamiento complejo: LAMBADA de 9,04 y ARC-Challenge de 21,84 indican poca capacidad de comprensión profunda.
- Vocabulario pequeño (16.384 tokens) que limita la cobertura léxica.
- Requiere `trust_remote_code=True` en transformers, lo que implica ejecutar código personalizado del autor; conviene auditar el código antes de usarlo en producción.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no está pensado para aplicaciones de producción por su baja calidad y fiabilidad.
- No se documentan sesgos específicos medidos; no obstante, los datos web y educativos empleados pueden introducir sesgos de género, culturales o geográficos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dsg2/LS4-55M-A6M-Base
- Repositorio cudalm: https://github.com/Dsg2/cudalm-c
- Open SLM Leaderboard (fórmula de II): https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset Ultra-FineWeb: https://huggingface.co/datasets/openbmb/Ultra-FineWeb
- Dataset Ultra-FineWeb-L3: https://huggingface.co/datasets/openbmb/Ultra-FineWeb-L3
- Dataset cosmopedia: https://huggingface.co/datasets/HuggingFaceTB/cosmopedia
- Dataset OpenMathInstruct-2: https://huggingface.co/datasets/nvidia/OpenMathInstruct-2
- Dataset finemath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Datasets ajibawa-2023 (College, High School, Young Children): https://huggingface.co/ajibawa-2023
