# mrzzmrzz/SoupFold-Community

## Resumen

SoupFold-Community es un paquete de adaptadores y scripts de inferencia/entrenamiento publicado por el usuario mrzzmrzz que extiende el método SoupFold (arXiv:2609.15552) a cuatro modelos de co-folding de estructura proteica de código abierto: OpenDDE-v2, OpenDDE-v2-co, Mol-1 y Protenix-v2. El paquete no incluye pesos de los modelos base: estos permanecen congelados y se cargan por separado, mientras que SoupFold-Community aporta los adaptadores que transfieren representaciones entre ellos y los routers que mezclan sus predicciones.

El componente principal son 12 adaptadores dirigidos de tipo PairMap (42,67 MB en total) y tres routers `PureConsensusInterfaceRouter` (176.375 parámetros y aproximadamente 704 KB cada uno, 2,11 MB en total), uno por cada modelo ancla (OpenDDE-v2, Mol-1 y Protenix-v2). Los routers son ciegos a la identidad del modelo y a la secuencia: operan dentro del espacio de pares normalizado del ancla usando su `DistogramHead` congelado y generalizan a pools de 2, 3 o 4 modelos con un único checkpoint.

La relevancia del paquete es que convierte el desacuerdo entre modelos de co-folding en una señal aprovechable mediante enrutamiento latente a nivel de interfaz, sin requerir pesos de AlphaFold3 ni reentrenar los modelos base. Los resultados publicados en la model card muestran mejoras consistentes frente a la mezcla estática en los conjuntos OpenBench-v2-AbAg y 2026ARK-AB bajo presupuestos de inferencia iguales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores MLP por entrada (Linear -> LayerNorm -> SiLU -> Linear) sobre representaciones de pares; routers con `PureConsensusInterfaceRouter` y `DistogramHead` congelado del ancla |
| Parametros totales | 42,67 MB de adaptadores PairMap (12 direcciones) + 2,11 MB de routers (3 x 176.375 parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de estructura proteica, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (dominio biológico, no lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | Checkpoints PyTorch (`.pt`), `weights_only=True` seguro, con `SHA256SUMS.txt` |

Modelos base soportados (congelados, no incluidos en el repositorio):

| Modelo base | Identificador | Dimensión de pares | Recycles | Parámetros |
|---|---|---:|---:|---:|
| OpenDDE-v2 | `opendde_v2` | 512 | 10 | 1.021M |
| OpenDDE-v2-co | `opendde_v2_co` | 512 | 10 | 1.021M |
| Mol-1 | `mol1` | 448 | 20 | 577M |
| Protenix-v2 | `protenix_v2` | 256 | 10 | 464M |

## Arquitectura y entrenamiento

El paquete se compone de dos bloques. El primero son los adaptadores PairMap: para cada dirección par-a-ancla (12 en total), un MLP de una capa oculta con estructura `Linear(c_in, 1024) -> LayerNorm(1024) -> SiLU -> Linear(1024, c_out)` que transfiere representaciones de pares entre espacios de distinta dimensión (por ejemplo, de 448 a 512). Se entrenaron durante 5 épocas con pérdida MSE sobre representaciones de pares con normalización Z por canal, extraídas de 3.000 complejos multiméricos de PDB solo de proteínas anteriores al 30 de septiembre de 2021, deduplicados al 40% de identidad de secuencia, con 100 clústeres reservados para validación. Las estadísticas exactas de media y desviación típica por canal en float64 se publican en `weights/chan_stats.json`.

El segundo bloque es DynamicSoupFold: el router `PureConsensusInterfaceRouter` calcula nitidez de contactos geométricos, entropía y consenso entre modelos dentro del espacio de pares normalizado del ancla, usando el `DistogramHead` congelado ya cargado, más un sesgo aprendible `intra_anchor_bias` sobre bloques monoméricos diagonales. Cada router tiene 176.375 parámetros y sirve para pools de 2, 3 o 4 modelos. La mezcla se realiza a nivel de interfaz, lo que evita la dilución que sufre la mezcla estática cuando se combinan más modelos. El paquete incluye scripts de inferencia (`infer_opendde.py`, `infer_mol1.py`, `infer_protenix.py`), cálculo de estadísticas (`compute_stats.py`) y entrenamiento de adaptadores (`train_pairmap.py`).

## Capacidades

- Predicción de estructura proteica y co-folding multimérico mediante la combinación de cuatro modelos base congelados.
- Predicción de complejos anticuerpo-antígeno, evaluada en OpenBench-v2-AbAg y 2026ARK-AB.
- Transferencia de representaciones de pares entre modelos de distinta dimensión (512, 448 y 256).
- Mezcla estática (`soup()`) y mezcla dinámica a nivel de interfaz (`dynamic_soup()`).
- Enrutamiento consciente del consenso: nitidez de contactos, entropía y consenso entre modelos.
- Generalización a pools de tamaño 2, 3 y 4 con un único checkpoint por ancla.
- Ejecución en cuatro modos por modelo base: trunk, standalone, soupfold y dynamic.
- Condicionamiento latente zero-shot y guiado de la difusión (descrito en el tercer artículo de la serie de blog).
- No es un modelo de lenguaje: no dispone de generación de texto, tool calling ni capacidades multilingües.

## Casos de uso

- Predicción de estructura de complejos proteína-proteína: usar SoupFold con OpenDDE-v2 como ancla y Mol-1, Protenix-v2 y OpenDDE-v2-co como pares para obtener predicciones consensuadas sin reentrenar ninguno de los modelos base.
- Modelado de complejos anticuerpo-antígeno: emplear el router dinámico con los cuatro modelos; en OpenBench-v2-AbAg la configuración Dynamic 4M alcanza 79,7 de accuracy y 32,1% de High, frente a 72,7 y 27,3% del modelo único.
- Selección de modelo en entornos con restricciones de cómputo: con un presupuesto de ~20 inferencias repartidas entre 4 modelos (4x5 muestras), Dynamic 4M obtiene mejor precisión que una única pasada de 20 muestras del mejor modelo individual.
- Integración en pipelines de biología estructural existentes: los scripts `infer_opendde.py`, `infer_mol1.py` e `infer_protenix.py` aceptan un esquema JSON común (`examples/example_job.json`) y permiten ejecutar los cuatro modos sin modificar los modelos base.
- Auditoría y reproducibilidad de predicciones: los checksums SHA-256 de todos los adaptadores, routers y estadísticas están en `weights/SHA256SUMS.txt`, lo que permite verificar los artefactos en producción.
- Investigación sobre fusión de representaciones: los adaptadores PairMap y el código de `soupfold_community.py` y `dynamic_soupfold.py` sirven como base para experimentar con nuevas direcciones de transferencia o con otros modelos de co-folding.
- Condicionamiento latente zero-shot: usar el router para guiar la etapa de difusión de un modelo ancla con la información de otro modelo sin reentrenar, según el tercer artículo de la serie.

## Benchmarks y rendimiento

Resultados de DynamicSoupFold con ancla OpenDDE-v2, 20 semillas (101-120, 5 muestras por semilla) y presupuesto de inferencia igualado (~20 inferencias de modelo):

| Esquema | Presupuesto (muestras) | OpenBench Acc / Med / High / DQ | 2026ARK-AB Acc / Med / High / DQ |
|---|---:|---:|---:|
| Single (OpenDDE-v2) | 1x20 (100) | 72,7 / 68,0 / 27,3% · 0,552 | 67,9 / 61,2 / 38,6% · 0,534 |
| Static 2M (v2 + Mol-1) | 2x10 (50) | 78,8 / 74,7 / 26,2% · 0,585 | 70,7 / 65,6 / 42,0% · 0,572 |
| Static 3M (v2 + Mol-1 + Px2) | 3x6 (30) | 76,4 / 70,2 / 25,4% · 0,564 | 71,7 / 66,8 / 42,5% · 0,577 |
| Static 4M (todos) | 4x5 (25) | 77,5 / 71,2 / 25,6% · 0,574 | 72,5 / 67,4 / 43,4% · 0,579 |
| Dynamic 2M | 2x10 (50) | 79,1 / 75,3 / 29,7% · 0,593 | 72,3 / 66,9 / 44,1% · 0,582 |
| Dynamic 3M | 3x6 (30) | 79,1 / 72,3 / 27,7% · 0,583 | 73,5 / 68,3 / 44,0% · 0,588 |
| Dynamic 4M (unificado) | 4x5 (25) | 79,7 / 77,5 / 32,1% · 0,612 | 74,6 / 70,6 / 44,8% · 0,602 |

Resumen entre anclas con 5 semillas (Static 4M frente a Dynamic 4M):

| Ancla | OpenBench Static 4M -> Dynamic 4M (Acc / Med / DQ) | 2026ARK-AB Static 4M -> Dynamic 4M (Acc / Med / DQ) |
|---|---|---|
| OpenDDE-v2 | 77,9 / 70,4% (0,575) -> 80,2 / 78,5% (0,619) | 73,2 / 67,6% (0,580) -> 76,3 / 71,8% (0,613) |
| Mol-1 | 69,2 / 59,9% (0,499) -> 79,1 / 73,3% (0,575) | 72,1 / 66,5% (0,561) -> 73,7 / 69,0% (0,587) |
| Protenix-v2 | 69,8 / 60,5% (0,476) -> 76,2 / 66,9% (0,519) | 69,6 / 64,2% (0,539) -> 70,4 / 66,5% (0,563) |

## Requisitos de hardware

- El repositorio no incluye los modelos base: la VRAM depende enteramente de qué modelo base se cargue. Los parámetros de los adaptadores y routers son despreciables (menos de 50 MB en total).
- Los modelos base van de 464M parámetros (Protenix-v2) a 1.021M parámetros (OpenDDE-v2 y OpenDDE-v2-co), por lo que un pool de cuatro modelos requiere cargar los cuatro en memoria.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño de los modelos base (entre 464M y 1.021M parámetros), caben previsiblemente en GPU de consumo como RTX 4090, pero no se especifica la VRAM exacta en la model card.
- Opciones de despliegue: los scripts standalone en PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponible; los resultados se expresan en presupuesto de muestras (por ejemplo, 4x5 = 25 inferencias por predicción), no en tiempos.

## Comparativa con modelos similares

| Aspecto | SoupFold-Community | Static SoupFold | Modelo individual (OpenDDE-v2) |
|---|---|---|---|
| Tipo | Paquete de adaptadores y routers | Método de mezcla estática de 4 modelos | Modelo base de co-folding |
| Parámetros del paquete | ~44,8 MB (adaptadores + routers) | No disponible | 1.021M |
| Modelos combinados | 4 (congelados) | 4 (congelados) | 1 |
| OpenBench-v2-AbAg Acc | 79,7 (Dynamic 4M) | 77,5 (Static 4M) | 72,7 (Single) |
| 2026ARK-AB Acc | 74,6 (Dynamic 4M) | 72,5 (Static 4M) | 67,9 (Single) |
| Licencia | Apache-2.0 | No disponible | No disponible en esta información |
| Pesos base incluidos | No | No | Sí (fuera del repositorio) |

No se dispone de información sobre otros paquetes comparables fuera de la familia SoupFold descrita en la model card.

## Limitaciones y advertencias

- El repositorio no contiene los pesos de los cuatro modelos base: el usuario debe obtenerlos por separado, y la disponibilidad y licencia de cada uno no se detalla en la información proporcionada.
- El repositorio tiene un tamaño de 0,0 GB en Hugging Face y apenas 37 descargas y 2 likes en el momento de la ficha, lo que indica una adopción muy temprana y poca validación externa.
- La card no reporta información sobre sesgos, idiomas ni cuantizaciones; no es aplicable un análisis de sesgo lingüístico.
- El método se ha evaluado únicamente en los conjuntos OpenBench-v2-AbAg (95 complejos / 172 interfaces) y 2026ARK-AB (146 complejos / 358 interfaces), ambos centrados en complejos anticuerpo-antígeno y multiméricos; el rendimiento fuera de esos dominios no está documentado.
- Los benchmarks corresponden a un presupuesto de inferencia dado (de 25 a 100 muestras por predicción): los resultados no son directamente comparables con configuraciones de mayor o menor número de muestras.
- El artículo de referencia (`arxiv:2609.15552`) y los tres artículos de blog citados no se han verificado en esta ficha.
- Los routers asumen `weights_only=True` en la carga de checkpoints; cualquier uso en producción debe verificar los checksums de `SHA256SUMS.txt`.
- Aunque la licencia es Apache-2.0, los modelos base tienen licencias propias que deben revisarse antes de un uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/mrzzmrzz/SoupFold-Community
- Artículo de referencia SoupFold: https://arxiv.org/abs/2609.15552
- Serie de blog técnica de SoupFold-Community (3 artículos, enlaces no disponibles en la card)
- Repositorio de scripts, pesos y ejemplos incluidos en el propio repositorio de Hugging Face
