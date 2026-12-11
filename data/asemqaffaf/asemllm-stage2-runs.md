# asemqaffaf/AsemLLM-stage2-runs

## Resumen

AsemLLM-stage2-runs es un repositorio de artefactos de investigación del proyecto AsemLLM, desarrollado por asemqaffaf. No es un modelo listo para usar, sino un archivo exhaustivo de checkpoints, logs de entrenamiento, sondas (probes) y resultados de evaluación de todos los experimentos del proyecto AsemLLM. El objetivo declarado es la reproducibilidad: que cada cifra publicada pueda contrastarse contra los datos crudos.

AsemLLM es un conjunto de transformers pequeños escritos desde cero en Common Lisp (SBCL), sin ningún framework de deep learning, entrenados en la CPU de un único portátil (Apple M1 Pro). El repositorio contiene modelos de entre 1,16 M y 97,64 M de parámetros, incluyendo bases preentrenadas (publicadas aparte como AsemLLM-27M y AsemLLM-97M) y variantes afinadas para tareas de QA de pasajes, parseo de sentencias a forma lógica y experimentos sobre olvido catastrófico y cabezas de inducción.

Su relevancia es fundamentalmente metodológica y educativa: documenta de forma granular el entrenamiento de modelos pequeños con protocolos congelados, hashes SHA-256 fijados, registros de gates y scorecards de verificación. Para quien quiera ejecutar un modelo, el autor remite explícitamente a asemqaffaf/AsemLLM, que contiene la release actual en `model.safetensors` y un cargador NumPy.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only escrito desde cero en Common Lisp (SBCL), sin framework de deep learning |
| Parámetros totales | Varios modelos: 1.155.392 (1,16 M), 2.901.120 (2,90 M), 10.522.880 (10,52 M), 27.584.641 (27,58 M), 97.636.225 (97,64 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (checkpoints en FP32 little-endian) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | `.ckpt` propio del entrenador (una línea de cabecera JSON seguida de tensores FP32 little-endian); conversión a safetensors mediante `tools/export_safetensors.py` |

Configuraciones por modelo según la model card:

| Modelo | Parámetros | dim | Capas | Cabezas | MLP |
|---|---|---|---|---|---|
| Stage 1 | 1.155.392 | 64 | 2 | 4 | no disponible |
| Stage 1 | 2.901.120 | 128 | 4 | 4 | no disponible |
| Stage 1 | 10.522.880 | 256 | 8 | 8 | no disponible |
| R7 (fine-tune QA) | 10.522.880 | 256 | 8 | 8 | no disponible |
| Stage 3 base | 27.584.641 | 384 | 12 | 8 | 1.536 |
| Stage 3 base | 97.636.225 | 768 | 12 | 12 | 3.072 |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only convencional implementado manualmente en Common Lisp, sin PyTorch ni similares. El repositorio cubre cuatro etapas de experimentación: Stage 1 (preentrenamiento de modelos de 1,16 M, 2,90 M y 10,52 M), Stage 2 (experimentos sobre escalado, row-gate y olvido catastrófico, bajo `exp1*`, `exp2-uscale`, `exp3-rowgate/`), Stage 3 (bases de 27,58 M y 97,64 M, experimentos de copia y QA en cadena) y Stage 4 (parseo de sentencias a forma lógica, experimentos Exp 11 y Exp 12).

El corpus de preentrenamiento es FineWeb-Edu (`HuggingFaceFW/fineweb-edu`), con shards tokenizados por etapa y, para el corpus de Exp 5, cuatro partes nuevas de `sample/100BT` con SHA-256 registrado de los ficheros descomprimidos. El entrenamiento se realizó íntegramente en CPU (Apple M1 Pro). El repositorio conserva slots de reanudación (`run/resume-a`, `run/resume-b`) con pesos, ambos vectores de momento de Adam y el estado de la ejecución (1,1 GB cada uno), lo que permite continuar el entrenamiento de forma exacta desde los pasos 42.250 y 42.000 en Exp 5b. Se documentan además innovaciones de análisis como las cabezas de inducción y las sondas de copia, así como experimentos específicos sobre olvido catastrófico. No se detalla en la información disponible el número total de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto base en inglés mediante los modelos preentrenados de Stage 1 y Stage 3 (hasta 97,64 M de parámetros).
- QA de pasajes: la variante R7 (10,52 M) está afinada para responder preguntas sobre pasajes; Exp 6 entrena copia más QA sobre la base de 97,64 M (Dev QA 297/500), aunque el propio autor advierte que ese modelo no puede modelar texto ordinario.
- Parseo de sentencia a forma lógica: Exp 11 y Exp 12 convierten oraciones en formas lógicas evaluables por un solver en Lisp (test3 149/500 en Exp 11; test4 120/500 en Exp 12 arm B y 130/500 en arm A).
- Capacidades inducidas de copia e inducción, documentadas mediante sondas específicas.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües: solo inglés según la model card.
- El repositorio incluye código fuente del motor (Lisp, nativo, HF), un agente de experimentación y un supervisor con sus propios scratchpads.

## Casos de uso

- Reproducción de resultados de investigación: descargar checkpoints concretos con `hf_hub_download` y verificar cada cifra publicada contra los logs, sondas y evaluaciones crudas del repositorio.
- Estudio del olvido catastrófico: los experimentos de Stage 2 y las variantes de fine-tune sobre bases de 97,64 M permiten analizar cómo el ajuste fino degrada capacidades previas, con informes de olvido en forma de recuentos.
- Análisis de cabezas de inducción: las sondas y checkpoints permiten inspeccionar mecanismos de copia e inducción en transformers pequeños entrenados desde cero.
- Educación en implementación de transformers: el código en Common Lisp sin framework sirve para estudiar la mecánica completa de atención, MLP y entrenamiento con Adam a bajo nivel.
- Investigación en parseo semántico: los modelos de Stage 4 convierten lenguaje natural en formas lógicas consumibles por un solver, útiles como base para pipelines de razonamiento simbólico.
- Reanudación exacta de entrenamiento: los slots de reanudación con momentos de Adam y estado de ejecución permiten experimentar con schedules de entrenamiento desde puntos intermedios sin reentrenar desde cero.
- QA extractivo sobre pasajes: la variante R7 puede emplearse como referencia de línea base para tareas de question answering en corpus pequeños.

## Benchmarks y rendimiento

Los únicos resultados numéricos disponibles en la información proporcionada son recuentos de aciertos sobre conjuntos de evaluación propios:

| Modelo / experimento | Conjunto | Resultado |
|---|---|---|
| Stage 3, 97,64 M, Exp 6 (copia + QA) | Dev QA | 297/500 |
| Stage 4, Exp 11 (parser) | test3 (con solver Lisp) | 149/500 |
| Stage 4, Exp 12 arm A (rerun Exp 11, paso 750) | test4 | 130/500 |
| Stage 4, Exp 12 arm B (Exp 11 + 151 frames, paso 750) | test4 | 120/500 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Entrenamiento original: CPU de un Apple M1 Pro, sin GPU.
- Inferencia: los modelos de 1,16 M a 27,58 M caben holgadamente en cualquier GPU de consumo e incluso en CPU; el de 97,64 M en FP32 ocupa aproximadamente 390 MB de pesos, por lo que también es apto para hardware modesto.
- GPU recomendadas: no se especifican; cualquier GPU consumer (RTX 3060 o superior) es sobrada para estos tamaños.
- Opciones de despliegue: el autor proporciona un cargador NumPy (`asemllm.py`) y un exportador a safetensors (`tools/export_safetensors.py`) en el repositorio asemqaffaf/AsemLLM. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Espacio en disco: el repositorio completo ocupa 88,9 GB, por lo que conviene descargar ficheros individuales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AsemLLM-97M (este proyecto) | 97,64 M | no disponible | apache-2.0 | Hugging Face, pesos en safetensors vía repo AsemLLM |
| GPT-2 small | 124 M | 1.024 tokens | MIT | Ampliamente disponible |
| Pythia-70M | 70 M | 2.048 tokens | apache-2.0 | Hugging Face |

La comparación es orientativa: AsemLLM prioriza la reproducibilidad y la implementación didáctica sobre el rendimiento. No se dispone de datos de benchmarks comunes que permitan una comparación cuantitativa directa con GPT-2 small o Pythia-70M.

## Limitaciones y advertencias

- Este repositorio no es un modelo ejecutable directamente: los `.ckpt` usan el formato propio del entrenador y requieren conversión con el exportador del repo AsemLLM.
- Los modelos son extremadamente pequeños (máximo 97,64 M de parámetros) y su calidad de generación de texto es muy limitada; el propio autor señala que la variante Exp 6 "no puede modelar texto ordinario".
- Solo inglés; no hay soporte multilingüe documentado.
- Riesgo elevado de alucinación y de respuestas incoherentes fuera de las tareas específicas para las que fueron afinados (QA de pasajes, parseo a forma lógica).
- El tamaño del repositorio (88,9 GB) y la presencia de artefactos de investigación sin empaquetar complican su uso en producción.
- Aunque la licencia es apache-2.0 y permite uso comercial, la ausencia de benchmarks estándar y de garantías de calidad desaconseja su despliegue en entornos productivos reales.
- Los datos de evaluación son conjuntos propios pequeños (500 ítems) sin comparación con referencias externas.
- No se documentan sesgos específicos, pero al entrenar sobre FineWeb-Edu en inglés hereda los sesgos de ese corpus.

## Enlaces

- Repositorio de artefactos: https://huggingface.co/asemqaffaf/AsemLLM-runs
- Modelo ejecutable (release actual): https://huggingface.co/asemqaffaf/AsemLLM
- Dataset de preentrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
