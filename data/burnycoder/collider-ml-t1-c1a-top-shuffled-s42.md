# BurnyCoder/collider-ml-t1-c1a-top-shuffled-s42

## Resumen

C1a es un control negativo de etiquetas ("label control") desarrollado por Libor "Burny" Burian (Hypercurious Lab) dentro de un estudio de simulación de aprendizaje automático para física de colisiones. Se trata de un modelo de etiquetado de jets ("jet tagging") Lorentz-equivariante construido sobre la arquitectura extendida del autor, entrenado con los objetivos de entrenamiento permutados de forma aleatoria (semilla 1337) mientras se mantienen intactas las etiquetas de validación y test.

El propósito del modelo no es la eficacia predictiva, sino servir como referencia metodológica: si una arquitectura es capaz de obtener métricas de ranking por encima del azar incluso con etiquetas aleatorias, ello indica la presencia de asociaciones espurias o posibles fugas de información. El autor advierte explícitamente que no debe usarse para etiquetado real.

El modelo es relevante ahora porque forma parte de un estudio de "hill climbing" arquitectónico sobre el conjunto Top Tagging Reference Dataset, en el que se compara con los modelos B1, B2, M2v2 y con L-GATr-slim de Petitjean et al. (arXiv:2512.17011), y porque documenta de forma transparente un fallo de control (AUC de test de 0,574311, fuera de la banda preregistrada [0,49, 0,51]).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal Lorentz-equivariante con bloques escalares-vectoriales (12 bloques, 8 cabezas, 32 canales vectoriales y 96 escalares, dropout 0) |
| Parametros totales | 2.327.284 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificacion de jets; maximo 128 particulas por jet) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de fisica, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | PyTorch (checkpoint; no se indica formato adicional) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Lorentz-equivariante con 12 bloques y 8 cabezas de atencion, con 32 canales vectoriales y 96 canales escalares. La implementacion del autor anade acoplamiento escalar-vectorial y un sesgo de pares en el sistema de reposo respecto a la arquitectura de referencia. Las entradas derivan de los cuadrimomentos de las particulas constituyentes, con un maximo de 128 particulas por jet; la equivariancia se refiere a la accion conjunta prevista sobre las particulas retenidas y los vectores de referencia, limitada por la precision finita, la seleccion y los vectores de referencia fijos.

El entrenamiento se realizo en FP32 con entropia cruzada, semilla 42, optimizador SplitBlockMuon (tasa 0,0005, decaimiento 0,01) con AdamW auxiliar (tasa 0,0003, decaimiento 0,01), microbatch de 32 x 4 lotes acumulados, calentamiento lineal durante 200 actualizaciones y esquema coseno planificado para 2.000 pasos. Se validaba cada 1.000 pasos sobre los primeros 32.000 jets de validacion, seleccionando el paso 2.000 por AUC de validacion. El entrenamiento registro 473,80 s y un pico de asignacion de PyTorch de 2,229 GiB. Las etiquetas de entrenamiento se permutaron con semilla 1337 (QCD = 0, top hadronico = 1), lo que convierte al modelo en un control negativo por diseno.

## Capacidades

- Clasificacion binaria de jets en dos clases: QCD (0) y top hadronico (1), sobre el Top Tagging Reference Dataset.
- Procesamiento de jets de hasta 128 particulas a partir de sus cuadrimomentos constituyentes.
- Equivariancia Lorentz en la accion conjunta sobre particulas y vectores de referencia (dentro de los limites de precision y seleccion indicados).
- Salida de probabilidad calibrada mediante temperatura ajustada en validacion (T = 0,032590) y metricas de calibracion (ECE, Brier, NLL).
- No dispone de generacion de texto, codigo, vision, tool calling, capacidades agenticas ni soporte multilingue.
- Uso previsto exclusivamente como control metodologico; el autor indica explicitamente que no debe emplearse para etiquetado.

## Casos de uso

- Auditoria de fugas de informacion en pipelines de ML: usar C1a como linea base de etiquetas permutadas para detectar si una arquitectura o un conjunto de datos contienen asociaciones espurias que inflan el AUC por encima de 0,5.
- Validacion de protocolos de evaluacion: el informe asociado documenta duplicaciones entre particiones de Top (4.727 de 404.000 jets de test coinciden con entradas de entrenamiento) y compara metricas con y sin filtrado ("Exclude train" y "Filtered"), lo que sirve para revisar la metodologia de benchmarks propios.
- Reproduccion de experimentos de equivariancia Lorentz: su configuracion (12 bloques, 8 cabezas, 32/96 canales) y su registro de entrenamiento permiten reproducir el control con las mismas semillas y comparar frente a B1, B2 y M2v2.
- Estudio de calibracion y ranking con probabilidades casi constantes: el modelo ejemplifica como variaciones minanas en probabilidades pueden transportar informacion de ranking, util para probar metricas de calibracion (ECE, Brier, temperatura).
- Docencia e investigacion en fisica de altas energias: ejemplo publicado de experimento completo con preregistro, registro de procedencia y revision independiente, replicable con el codigo del repositorio.
- Evaluacion de robustez ante emparejamiento de entradas: junto a C1b (control de entradas, AUC 0,498575), permite contrastar controles de etiqueta frente a controles de entrada sobre el mismo conjunto de datos.

## Benchmarks y rendimiento

| Top test | AUC | En [0,49, 0,51]? | Raw log loss | Accuracy |
|---|---:|---|---:|---:|
| C1a (label control) | 0,574311 | No | 0,692786 | 54,350 % |
| C1b (input control) | 0,498575 | Si | 3,192615 | 49,889 % |
| M2v2 (ours, earlier) | 0,986742 | — | 0,146988 | 94,197 % |

Resultados detallados de C1a en test (404.000 jets):

| Metrica | Full | IC 95 % | Exclude train | Filtered |
|---|---:|---|---:|---:|
| Accuracy | 0,543500 | [0,542416, 0,544660] | 0,543543 | 0,543470 |
| AUC | 0,574311 | [0,572659, 0,576131] | 0,574352 | 0,574308 |
| NLL | 0,692786 | [0,692776, 0,692794] | 0,692785 | 0,692786 |
| NLL(T) | 0,687486 | [0,687195, 0,687731] | 0,687476 | 0,687488 |
| R50 | 2,48 | [2,47, 2,50] | 2,49 | 2,49 |
| R30 | 4,54 | [4,48, 4,59] | 4,53 | 4,53 |
| Brier | 0,249819 | — | 0,249819 | 0,249819 |
| ECE | 0,042179 | — | 0,042222 | 0,042148 |
| T | 0,032590 | — | 0,032590 | 0,032450 |
| ECE(T) | 0,004837 | — | 0,004872 | 0,004684 |

AUC de validacion completa del checkpoint seleccionado: 0,573368. El modelo fallo la banda de AUC preregistrada [0,49, 0,51]. "Filtered" excluye coincidencias con validacion y copias posteriores de test, dejando 396.909 jets.

## Requisitos de hardware

- Memoria: el pico de asignacion de PyTorch registrado durante el entrenamiento fue de 2,229 GiB, con 2.327.284 parametros (2.310.900 entrenables) en FP32; la inferencia requiere considerablemente menos y cabe en cualquier GPU consumer con mas de 4 GB.
- GPU: entrenable en GPUs de gama media (por ejemplo RTX 3060 o superior) dado el tamano del modelo; tambien es viable en CPU para evaluar sobre el conjunto de test, segun el autor (existen comprobaciones de metricas en CPU).
- Despliegue: PyTorch (checkpoint y codigo en el repositorio del autor); no se documentan opciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo consta el tiempo de entrenamiento (473,80 s para 2.000 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | AUC test Top | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| C1a (label control) | 2.327.284 | Hasta 128 particulas/jet | 0,574311 | MIT | Hugging Face / GitHub |
| C1b (input control) | no disponible | Hasta 128 particulas/jet | 0,498575 | no disponible | GitHub del autor |
| M2v2 (ours, earlier) | no disponible | Hasta 128 particulas/jet | 0,986742 | no disponible | GitHub del autor |
| L-GATr-slim (Petitjean et al.) | no disponible | no disponible | no disponible | no disponible | arXiv:2512.17011 |

C1a y C1b son controles, no lineas base de eficacia. Frente a M2v2, la diferencia de AUC (0,574 frente a 0,987) ilustra que la permutacion de etiquetas elimina la capacidad predictiva real. Los modelos B1 y B2 mencionados en la model card se describen como variantes de arquitectura previa y ensanchada, respectivamente, pero sin metricas publicadas en la informacion disponible.

## Limitaciones y advertencias

- El autor advierte explicitamente: "Do not use this control for tagging". El modelo no debe emplearse para clasificacion real de jets.
- Fallo el control preregistrado: el AUC de test (0,574311) queda fuera de la banda [0,49, 0,51]. El autor indica que la causa no esta identificada de forma unica y que los datos no establecen ausencia de fuga.
- Existe una seleccion sesgada por validacion: el checkpoint se eligio por AUC de validacion, lo que puede favorecer un signo positivo con variaciones minanas en probabilidades casi constantes.
- Se detectaron duplicados entre particiones: 4.727 de 404.000 jets de test coinciden con entradas de entrenamiento; el filtrado no puede revertir el entrenamiento ni la seleccion del checkpoint original.
- Los resultados son exploratorios y corresponden a un unico checkpoint; no se establece generalizacion a otras semillas de entrenamiento, efectos arquitectonicos confirmados ni sensibilidad a detectores reales.
- La equivariancia es aproximada: la precision finita, la seleccion de particulas, los vectores de referencia fijos y el limite de 128 particulas por jet restringen la simetria.
- Sin soporte multilingue ni capacidades generativas; no es un modelo de lenguaje pese a su catalogacion en Hugging Face.
- Licencia MIT: permite uso comercial, pero el uso previsto por el autor es unicamente de investigacion y control metodologico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/collider-ml-t1-c1a-top-shuffled-s42
- Repositorio (Track 1): https://github.com/BurnyCoder/collider-physics-machine-learning
- Paper: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/paper.pdf
- Coleccion: https://huggingface.co/collections/BurnyCoder/collider-physics-ml-hillclimbing-6b25bf1f4b1e9e2b626037fb
- Resultados interactivos: https://burnycoder.github.io/collider-physics-machine-learning/
- Top Tagging Reference Dataset: https://zenodo.org/records/2603256
- Arquitectura: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/docs/architecture.md
- Datasets y particiones: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/docs/datasets.md
- Registro de la ejecucion: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/results/t1_c1a_top_shuffled_s42.json
- Logs y checkpoints: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/results/_provenance.json
- Preregistro: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/preregistration.md
- Investigacion de controles: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/validation-controls.md
- Revision independiente: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/independent-review.md
- Comprobaciones de metricas en CPU: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/cpu-metrics.md
- Articulo de referencia: https://arxiv.org/abs/2512.17011
