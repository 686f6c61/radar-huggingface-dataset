# mlnpapez/afm-v1-base

## Resumen

Arrow Flow Matching v1 (base) es un modelo de 19,7 millones de parametros desarrollado por Milan Papez (usuario `mlnpapez`) que predice un paso elemental de un mecanismo de reaccion quimica y lo representa como una cadena de movimientos de pares de electrones, es decir, las flechas curvas que dibujaria un quimico. El modelo se publica bajo el identificador `mlnpapez/afm-v1-base` y la libreria `arrow-flow-matching` 1.0.0.

Su relevancia radica en que la conservacion de electrones de valencia, atomos pesados y protones, asi como la validez quimica de cada candidato, no se aprenden sino que se garantizan por construccion: cada movimiento modifica tres entradas de la matriz de enlaces y electrones, y la cadena solo puede detenerse cuando todos los atomos se encuentran en una tabla enumerada de estados locales validos. El modelo se entrena sobre el conjunto de datos mecanisticos publicado con FlowER (Joung et al., *Nature* 645:115-123, 2025), con 1.933.750 pasos de entrenamiento durante 30 epocas.

La arquitectura es de tipo flow matching aplicado a flechas de reaccion, con pesos en formato `safetensors` y un tamano de repositorio de 0,1 GB. El checkpoint forma parte de una familia de cinco anchuras (nano, micro, mini, small y base) y se distribuye con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Arrow Flow Matching (v1), implementada en la libreria `arrow-flow-matching` 1.0.0 |
| Parametros totales | 19.746.248 (19,7 M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de quimica, no de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo implementa Arrow Flow Matching, un esquema de flow matching orientado a la prediccion de mecanismos de reaccion. Cada paso elemental se genera como una cadena corta de movimientos de pares de electrones (`lone_to_bond`, `bond_to_lone`), donde cada movimiento altera tres entradas de la matriz de enlaces y electrones. Los incrementos de estos movimientos se cancelan en numero de electrones, de modo que la conservacion de electrones de valencia, atomos pesados y protones se cumple por construccion en todos los candidatos y a cualquier anchura del haz de busqueda. Ademas, la cadena de movimientos solo puede terminar cuando todos los atomos ocupan estados locales presentes en una tabla enumerada de estados validos, lo que garantiza que todo candidato se analiza como una molecula valida. Ninguna de estas dos propiedades se aprende.

El entrenamiento se realizo durante 30 epocas sobre el conjunto de datos mecanisticos de FlowER (Joung et al., *Nature* 645:115-123, 2025), que contiene 1.933.750 pasos de entrenamiento. El modelo se construyo con `arrow-flow-matching` 1.0.0, PyTorch 2.10.0 y RDKit 2024.03.5. La tabla de validez viaja dentro de `model.safetensors`, por lo que la regla de parada no depende de la version de RDKit instalada. La entrada consiste en SMILES con todos los atomos mapeados (numeros 1..N) y todos los hidrogenos explicitos; la funcion `remap_smiles` convierte cualquier SMILES a ese formato. El modelo opera sobre moleculas formadas por los 64 elementos de `arrow_flow_matching.chem.ELEM_LIST`, y cualquier elemento fuera de ese conjunto detiene el proceso en la fase de featurizacion.

## Capacidades

- Prediccion de un paso elemental de mecanismo de reaccion a partir de un SMILES mapeado con hidrogenos explicitos.
- Generacion de las flechas curvas (movimientos de pares de electrones) asociadas a cada paso, con los atomos numerados segun el mapeo de entrada.
- Prediccion de productos ordenados por probabilidad (`predict_smiles`) y de productos acompanados de sus flechas (`predict_arrows`).
- Despliegue recursivo de mecanismos paso a paso (`predict_pathway`).
- Puntuacion de verosimilitud de un paso ya conocido (`log_likelihood`).
- Decodificacion determinista mediante busqueda por haz (`decode="beam"`) o estocastica mediante muestreo (`decode="sample"`).
- Conservacion garantizada de electrones de valencia, atomos pesados y protones en todos los candidatos.
- Validez quimica garantizada de todos los candidatos mediante la tabla de estados locales validos.
- Procesamiento por lotes de listas de reactivos.
- No dispone de soporte de tool calling, agentes, vision, audio ni capacidades multilingues de lenguaje natural.

## Casos de uso

- Propuesta de mecanismos en sintesis organica: dado un reactivo con todos los atomos necesarios (base, fuente de protones, contraion o disolvente participante), el modelo devuelve los productos y las flechas curvas del paso elemental, lo que permite a un quimico revisar la propuesta antes de validarla experimentalmente.
- Analisis de reacciones E2 con bases voluminosas: el checkpoint base responde con un mecanismo E2 concertado para `remap_smiles("CC(C)(C)[O-].CCBr")`, coherente con el comportamiento esperado de una base impedida, lo que resulta util para comprobar mecanismos en condiciones estericas.
- Despliegue de rutas mecanisticas completas: `predict_pathway` encadena pasos sucesivos para construir un mecanismo multi-etapa a partir de un unico reactivo, adecuado para estudiar intermedios y productos finales en rutas de varias etapas.
- Puntuacion de pasos propuestos por otros metodos: `log_likelihood` permite evaluar la probabilidad de un par reactivo-producto ya conocido, util para filtrar o priorizar candidatos generados por busquedas retrosinteticas o por otros modelos.
- Cribado de bibliotecas de reacciones: el modelo procesa listas de reactivos en una sola llamada y funciona en CPU, por lo que puede ejecutarse sobre conjuntos grandes de moleculas para generar propuestas de pasos elementales a escala de miles de reacciones.
- Docencia y formacion en quimica organica: al devolver las flechas curvas con numeros de atomo del reactivo de entrada, el modelo sirve para ilustrar el movimiento de electrones en mecanismos concertados y por etapas.
- Generacion de datos de entrenamiento para modelos quimicos: como todos los candidatos son validos y conservan electrones, atomos y protones por construccion, las salidas pueden utilizarse como propuestas etiquetadas para ampliar conjuntos de datos mecanisticos.

## Benchmarks y rendimiento

Resultados medidos sobre los 218.997 pasos de test del conjunto de datos mecanisticos de FlowER:

| Protocolo | top-1 | top-5 | path@1 | valid. | cons. |
|---|---|---|---|---|---|
| Busqueda por haz, ordenada por probabilidad de trayectoria sumada | 0,8708 | 0,9909 | 0,9390 | 1,0000 | 1,0000 |
| Busqueda por haz, ordenada por la mejor trayectoria | 0,8682 | 0,9909 | 0,9267 | 1,0000 | 1,0000 |
| Muestreo, ordenado por frecuencia de alcance del producto | 0,8694 | 0,9867 | 0,9323 | 1,0000 | 1,0000 |
| Muestreo, ordenado por la mejor trayectoria | 0,8685 | 0,9869 | 0,9280 | 1,0000 | 1,0000 |

`top-1` es la precision por paso, `path@1` es el despliegue recursivo sobre 3000 rutas de test, y `valid.` y `cons.` son la proporcion de candidatos que se analizan como moleculas validas y que conservan electrones, atomos pesados y protones. El autor indica que los datos registran productos distintos para un mismo reactivo con suficiente frecuencia como para que ningun modelo determinista pueda superar 0,8840 en k = 1. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 19,7 M de parametros en precision completa (FP32) el peso ocupa aproximadamente 79 MB, y en FP16 aproximadamente 39 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- El modelo carga en CPU por defecto; el autor recomienda moverlo con `model.to("cuda")` para cualquier uso mas alla de un punado de moleculas.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer (por ejemplo, RTX 4090 o inferiores) es suficiente, y tambien A100 o H100 si se busca mayor paralelismo por lotes.
- Cabe en GPU consumer: si, dado el tamano de 19,7 M de parametros y un repositorio de 0,1 GB.
- Opciones de despliegue: la libreria `arrow-flow-matching` 1.0.0 instalada desde GitHub (`pip install git+https://github.com/mlnpapez/ArrowFlowMatching`), con PyTorch 2.10.0 y RDKit 2024.03.5. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles; el autor indica que una sola llamada sobre 64 reactivos cuesta mucho menos que 64 llamadas sobre uno.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con otros modelos de prediccion de mecanismos de reaccion. La unica comparativa disponible es interna a la familia Arrow Flow Matching v1, que comparte arquitectura, datos de entrenamiento y licencia MIT:

| Modelo | Parametros |
|---|---|
| `mlnpapez/afm-v1-nano` | 1,3 M |
| `mlnpapez/afm-v1-micro` | 2,9 M |
| `mlnpapez/afm-v1-mini` | 5,0 M |
| `mlnpapez/afm-v1-small` | 11,1 M |
| `mlnpapez/afm-v1-base` | 19,7 M |

## Limitaciones y advertencias

- El modelo redistribuye electrones solo sobre los atomos que recibe: no puede anadir ni eliminar atomos. Si falta una fuente de protones, un contraion o una molecula de disolvente participante en el reactivo, el modelo no puede escribir el paso que los utiliza (por ejemplo, una hidrolisis sin agua).
- La entrada debe ser un SMILES con todos los atomos mapeados (numeros 1..N) y todos los hidrogenos explicitos; cualquier otro formato requiere pasar por `remap_smiles`.
- Solo admite los 64 elementos de `arrow_flow_matching.chem.ELEM_LIST`; un elemento fuera de ese conjunto detiene el proceso en la featurizacion.
- Esta entrenado sobre un unico conjunto de datos mecanisticos de quimica organica y organometalica, por lo que su dominio de aplicacion queda restringido a ese tipo de reacciones.
- Aunque la validez y la conservacion se garantizan por construccion, que un paso sea el que ocurriria en un matraz es una cuestion que debe verificar el lector: el autor recomienda tratar la salida como una propuesta para revision por un quimico.
- El muestreo (`decode="sample"`) es estocastico y dos ejecuciones difieren salvo que se fije la semilla de `torch`; la busqueda por haz (`decode="beam"`) es determinista.
- La precision maxima alcanzable en k = 1 esta limitada por la ambiguedad del conjunto de datos: el autor senala que ningun modelo determinista puede superar 0,8840.
- No se han documentado sesgos especificos ni riesgos de alucinacion en el sentido de modelos de lenguaje; el riesgo principal es proponer un mecanismo quimicamente valido pero no el que ocurriria en la practica.
- Licencia MIT: permite uso comercial sin restricciones adicionales conocidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlnpapez/afm-v1-base
- Codigo y resultados completos: https://github.com/mlnpapez/ArrowFlowMatching
- Paper (OpenReview, ICLR 2027): https://openreview.net/forum?id=4JKZDLeJC2
- Checkpoint nano: https://huggingface.co/mlnpapez/afm-v1-nano
- Checkpoint micro: https://huggingface.co/mlnpapez/afm-v1-micro
- Checkpoint mini: https://huggingface.co/mlnpapez/afm-v1-mini
- Checkpoint small: https://huggingface.co/mlnpapez/afm-v1-small
- Conjunto de datos de referencia: FlowER, Joung et al., *Nature* 645:115-123, 2025 (sin enlace directo en la informacion disponible)
