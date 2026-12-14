# dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-ln0-ro-kb14c4-5-ke0p025

## Resumen

Este repositorio contiene el brazo KB-KE (kinetic-energy) de la familia SemSimula, un estudio de ablación de mecanismos sobre un modelo de lenguaje "conservativo" no transformer, libre de atención, desarrollado por dimitarpg13. El modelo parte del checkpoint completo de SR2-NP-L8-LN0 en el paso 22.500 y continúa el entrenamiento hasta el paso 32.500 sobre los mismos lotes de OpenWebText, añadiendo a la pérdida de la caminata fina una penalización de energía cinética (λ = 0,025). El objetivo del experimento es comprobar si dicha penalización "afila" el knob de profundidad variable: la capacidad de recorrer las capas 1 a 7 en N pasos en lugar de 7.

El resultado pre-registrado es que la penalización actúa como predice la teoría (reduce la energía cinética un tercio en todos los conteos y acerca las caminatas gruesas a la fina entre un 15 y un 21 %), pero no mejora el knob: todos los conteos salvo N = 7 son entre 0,002 y 0,004 nats peores que el brazo KB. Por ello el autor recomienda usar el brazo KB para producción y publica este modelo únicamente como registro del experimento. La arquitectura es de 384 dimensiones y 8 capas, con contexto no especificado y licencia CC-BY-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo no transformer, libre de atención, con potencial escalar y espacio de Fock; caminata de profundidad variable sobre capas 1-7 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (checkpoint; tamaño del repo 0,3 GB) |

## Arquitectura y entrenamiento

El modelo pertenece a la generación 3 de SemSimula y se describe como un "conservative language model" con potencial escalar, formulado mediante mecánica lagrangiana y geometría riemanniana (geodésicas riemannianas, métrica de Jacobi). No utiliza atención ni arquitectura transformer: la propagación por capas se interpreta como una caminata integrada exactamente (integrador BAOAB, potencial gaussiano anisotrópico, "cfc", espacio de Fock). La capa 0 mantiene un único paso entrenado y las capas 1 a 7 se recorren en N pasos configurables mediante el atributo `depth_walk`, con N = 7 como caminata base del modelo padre SR2-NP-L8-LN0.

El entrenamiento continúa desde el paso 22.500 del modelo SR2-NP-L8-LN0 hasta el paso 32.500 sobre los mismos lotes de Skylion007/openwebtext. Cada paso del optimizador recorre cada lote dos veces: una caminata fina de 14 pasos con la pérdida de lenguaje más λE (donde E = Σ‖Δh‖² / (d τ), promediado sobre tokens, con λ = 0,025) y una caminata gruesa de 4 o 5 pasos con 0,3 veces su propia pérdida de lenguaje más la divergencia KL respecto a la caminata fina. El mejor checkpoint evaluado es el paso 31.000. No se mencionan RLHF ni DPO.

## Capacidades

- Generación de texto en inglés (pipeline `text-generation`).
- Profundidad variable ajustable en inferencia mediante `model.depth_walk` (N pasos sobre capas 1-7), con `model.reencode_velocity = True` por defecto.
- Modelado de lenguaje medido por perplejidad sobre OpenWebText.
- Sin soporte documentado de tool calling, function calling, agentes, visión, audio ni modo de razonamiento.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo sirve como referencia reproducible para estudiar modelos conservativos libres de atención y comparar su perplejidad con la de transformers de presupuesto de tokens equivalente.
- Estudio de ablaciones de mecanismos: permite replicar el experimento de penalización de energía cinética sobre el knob de profundidad y verificar los resultados pre-registrados del autor.
- Análisis de integradores y geometría riemanniana en modelos de lenguaje: útil para validar formulaciones lagrangianas (BAOAB, métrica de Jacobi) en propagación por capas.
- Evaluación de profundidad adaptativa: con `depth_walk` configurable se puede medir el compromiso entre número de pasos y perplejidad (de 4 a 28 pasos) en tareas de modelado de lenguaje.
- Docencia e investigación académica: ejemplo didáctico de modelo de energía con potencial escalar y espacio de Fock aplicado a generación de texto.
- Reproducción de resultados: los scripts y cuadernos del autor permiten regenerar las tablas de perplejidad y energía cinética del checkpoint del paso 31.000.

## Benchmarks y rendimiento

Perplejidad en validación (12 lotes de 4 × 512 tokens, checkpoint del paso 31.000), según la model card:

| Pasos N sobre capas 1-7 | 4 | 5 | 7 | 10 | 14 | 21 | 28 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Este modelo, perplejidad | 49,48 | 49,09 | 49,64 | 48,84 | 48,84 | 48,93 | 48,98 |
| Brazo KB, perplejidad | 49,37 | 48,96 | 49,63 | 48,68 | 48,67 | 48,75 | 48,81 |
| Este modelo por encima de KB (nats) | 0,0022 | 0,0026 | 0,0004 | 0,0033 | 0,0034 | 0,0036 | 0,0035 |
| Este modelo por encima de SR2-NP-L8-LN0 a 7 pasos (nats) | 0,018 | 0,010 | 0,022 | 0,005 | 0,005 | 0,007 | 0,008 |
| Este modelo, energía cinética | 0,441 | 0,452 | 0,425 | 0,468 | 0,463 | 0,439 | 0,432 |
| Brazo KB, energía cinética | 0,610 | 0,627 | 0,617 | 0,712 | 0,716 | 0,677 | 0,660 |

Brecha respecto a la propia caminata de 14 pasos (nats):

| Pasos | 6 | 7 | 8 | 9 | 10 | 12 |
|---|---:|---:|---:|---:|---:|---:|
| Este modelo | 0,0082 | 0,0164 | 0,0028 | 0,0010 | 0,0001 | 0,0002 |
| Brazo KB | 0,0110 | 0,0194 | 0,0035 | 0,0016 | 0,0002 | 0,0003 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,3 GB, lo que sugiere que cabe en GPU de consumo, aunque no se especifica.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: probable por el tamaño del checkpoint, pero no confirmado en la información disponible.
- Opciones de despliegue: PyTorch (librería declarada); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la evaluación del autor se realizó en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad (N=14) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (KB-KE) | no disponible | no disponible | 48,84 | CC-BY-4.0 | Hugging Face |
| Brazo KB (modelo recomendado por el autor) | no disponible | no disponible | 48,67 | CC-BY-4.0 | Hugging Face |
| SR2-NP-L8-LN0 (modelo padre) | no disponible | no disponible | no disponible (referencia a 7 pasos) | CC-BY-4.0 | Hugging Face |

No se dispone de comparativas con transformers de tamaño equivalente en la información proporcionada.

## Limitaciones y advertencias

- El autor recomienda explícitamente usar el brazo KB en lugar de este modelo: todos los conteos salvo N = 7 son entre 0,002 y 0,004 nats peores.
- El modelo está publicado como registro de un experimento de ablación, no como modelo de producción.
- Solo soporta inglés.
- No hay datos de sesgos, alucinación ni robustez publicados.
- El atributo `depth_walk` no se guarda con los pesos: si se deja en `None`, el modelo ejecuta la caminata entrenada de 7 pasos, que es precisamente el conteo donde el knob falla.
- `reencode_velocity` debe permanecer en `True`; en caso contrario la caminata es incorrecta.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero no se documentan garantías de calidad para tal fin.
- No se han publicado benchmarks estándar ni requisitos de hardware.

## Enlaces

- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-ln0-ro-kb14c4-5-ke0p025
- Brazo KB: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-ln0-ro-kb14c4-5
- Modelo padre SR2-NP-L8-LN0: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-ln0-ro
- Colección variable-depth: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-variable-depth-6b19a6d3d629280183be7439
- Cuadernos de diagnóstico: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Ladder_Notebook_Diagnostic_Cells.md
- Dataset: https://huggingface.co/datasets/Skylion007/openwebtext
- Paper LayerDrop: https://arxiv.org/abs/1909.11556
- Paper LayerSkip: https://arxiv.org/abs/2404.16710
