# aefadfecx/rmomoe-prototype

## Resumen

RMoMoE (recurrent mixture of mixture-of-experts) es un prototipo de investigacion publicado por el usuario aefadfecx en Hugging Face. Propone una alternativa al enrutamiento clasico de los modelos MoE: en lugar de que una unica compuerta seleccione los top-k expertos por token, cada token recorre un arbol de routers que puede bajar a un hijo, moverse lateralmente a un hermano, volver al padre, invocar un experto o detenerse. El objetivo es que el coste de enrutamiento crezca con la profundidad del arbol (del orden de log N) y no con el numero de expertos N, permitiendo ademas que el arbol crezca durante el entrenamiento.

El repositorio contiene codigo PyTorch para todas las variantes, experimentos pequenos en CPU contra lineas base, un piloto sobre FineWeb-Edu en una H100 y scripts de Slurm para una ejecucion mayor. No se publican pesos entrenados y todos los resultados son de semilla unica y a pequena escala.

Es relevante ahora como material de investigacion reproducible sobre enrutamiento condicional y computo adaptativo en MoE, aunque los resultados actuales muestran que el arbol de routers aun queda por detras de un MoE top-2 estandar a igual computo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con capas de enrutamiento por arbol de routers (mixture of mixture-of-experts) |
| Parametros totales | No disponible como modelo publicado; la ejecucion grande en curso parte de ~0,47B y crece hasta ~2,0B |
| Parametros activos | ~0,3B mas embeddings en la ejecucion grande (~2.560 neuronas de experto por capa) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | No se publican pesos; el codigo es PyTorch (`library_name: pytorch`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only pequeno (`LM`) con capas de enrutamiento de tipo arbol: `RouterGraphMoE`, `CapRouterMoE`, arboles con pooling (`pool`), arbol tipo beam (estilo PEER), `TopKMoE` y `DenseFFN` como lineas base. En cada salto, el router que tiene el token puede descender a un hijo, moverse en lateral a un hermano, volver al padre con el historial acumulado, llamar a uno de sus expertos o detenerse. Los routers solo ven resumenes de las capacidades de los subarboles, de modo que el coste de enrutamiento crece con la profundidad del arbol y no con el numero total de expertos. El arbol puede crecer durante el entrenamiento: los expertos con mas carga se ensanchan, los anchos se dividen en dos, los routers saturados se dividen y los expertos inactivos se podan, manteniendo fijo el computo por token. Se emplean etiquetas think de detencion (ponderacion) para controlar el numero de llamadas.

El entrenamiento utiliza el dataset HuggingFaceFW/fineweb-edu, con experimentos previos en Tiny Shakespeare a nivel de caracter (~2,6M parametros, 1.500 pasos) y un piloto sobre FineWeb-Edu de ~60M parametros y 1B tokens. La ejecucion grande en curso parte de ~0,47B parametros (24 capas, anchura 1024, 8 expertos de 512 neuronas por capa) con un presupuesto que se amplio a 24.832 neuronas por capa (~2,0B parametros) y un objetivo de 25B tokens; cada token usa 2.560 neuronas de experto por capa. No se detalla el uso de RLHF o DPO.

Los hallazgos reportados son: el arbol queda por detras de un MoE top-2 a igual computo (perdida de validacion 3,858 frente a 3,792 en FineWeb-Edu; 1,693-1,842 frente a 1,572 en Tiny Shakespeare); los movimientos laterales y ascendentes apenas se usan; el pooling (agregar varios hilos de decision ponderados por probabilidad de ruta) es lo que mas ayuda; el crecimiento del arbol funciona sin degradar la funcion (en FineWeb supera a arboles fijos de tamano inicial y final); el entrenamiento conjunto supera al de entrenar por separado y fusionar (98% frente a 70% en una tarea de lookup); y ningun modelo, incluidos los densos, compone pares no vistos (6%, cerca del azar).

## Capacidades

- Generacion de texto a nivel de caracter y de token BPE en el codigo de entrenamiento.
- Enrutamiento condicional con arbol de routers, con movimientos abajo, lateral, arriba, llamada y parada.
- Crecimiento dinamico del arbol: ensanchado, division y poda de expertos y routers.
- Variantes de enrutamiento: top-k MoE, pooling, arbol de capacidades, beam (estilo PEER), grafo y arbol creciente.
- Entrenamiento con FineWeb-Edu y Tiny Shakespeare, con acumulacion de gradientes, reanudacion y checkpoints.
- No hay capacidades de tool calling, agentes, vision, audio ni multilingues documentadas.

## Casos de uso

- Investigacion sobre enrutamiento condicional: usar el repositorio como banco de pruebas para comparar arboles de routers frente a top-k MoE con scripts reproducibles en CPU.
- Estudio de computo adaptativo: analizar la ponderacion (numero de llamadas por token) y su efecto en la perdida de validacion.
- Experimentos de crecimiento dinamico de arquitecturas: validar politicas de ensanchado, division y poda de expertos sobre FineWeb-Edu.
- Docencia en arquitecturas MoE: los tests de CPU (`test_rgmoe.py`, `test_accum.py`, `test_resize.py`) sirven para ilustrar presupuestos de enrutamiento y gradientes.
- Reproduccion de resultados: `code/run_all.sh` y los scripts `run_*.sh` permiten repetir las rondas experimentales y comparar perdida por llamada a experto.
- Base para futuras implementaciones con kernel fusionado (estilo MegaBlocks) dado que el prototipo actual recorre saltos y expertos en Python.

## Benchmarks y rendimiento

Tiny Shakespeare, nivel de caracter, ~2,6M parametros, 1.500 pasos (perdida de validacion, menor es mejor):

| Variante | Perdida de validacion |
|---|---|
| FFN densa del tamano de todos los expertos (4x computo) | 1,542 |
| MoE top-2 estandar (8 expertos) | 1,572 |
| FFN densa al computo de top-2 | 1,585 |
| Arbol con router pooled ancho (mejor arbol) | 1,693 |
| Arbol con enrutamiento por capacidades, solo bajada | 1,727 |
| MoE top-1 estandar | 1,755 |
| Primer arbol de routers (straight-through Gumbel, todos los movimientos) | 1,842 |

FineWeb-Edu, ~60M parametros, 1B tokens: MoE top-2 obtiene 3,792 y el arbol creciente 3,858. En la misma configuracion, el arbol creciente supera a los arboles fijos de tamano inicial (3,902) y final (3,887). Los resultados son de semilla unica y escala reducida.

## Requisitos de hardware

- Los experimentos de CPU se ejecutan en unos minutos en 4 nucleos (Tiny Shakespeare con top-2 y variantes de arbol).
- El piloto de FineWeb-Edu se ejecuto en una H100; la ejecucion grande de ~2,0B parametros esta disenada para una sola H100 (`cluster/grow_1b.sh`).
- No se reportan requisitos de VRAM, GPU recomendadas ni rendimiento de inferencia; el prototipo recorre saltos y expertos en Python, por lo que la comparacion justa es por perdida por llamada a experto y no por tiempo de reloj.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; solo codigo PyTorch y scripts de entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| RMoMoE (prototipo) | ~2,0B en ejecucion en curso | No disponible | Apache-2.0 | Codigo y scripts, sin pesos |
| MoE top-2 estandar (linea base en el repo) | Variable (8 expertos, ~60M en piloto) | No disponible | No disponible | Implementado en el repo |
| FFN densa de computo comparable | Variable | No disponible | No disponible | Implementado en el repo |
| PEER (beam, referenciado) | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos publicados con modelos externos de la misma categoria.

## Limitaciones y advertencias

- No se publican pesos entrenados: el repositorio es solo codigo y resultados experimentales.
- Todos los resultados son de una unica semilla y a pequena escala; no hay garantia de generalizacion.
- El arbol de routers queda por detras de un MoE top-2 a igual computo en todos los experimentos realizados.
- Los movimientos lateral y ascendente apenas se seleccionan y las mejoras por bids, reserva y atajos quedan por debajo del ruido (~0,02).
- Ningun modelo, denso incluido, compone pares no vistos en tareas de composicion (6%, cerca del azar).
- La implementacion recorre saltos y expertos en Python: no hay kernel fusionado y no sirve para comparaciones de velocidad justas.
- Solo se documenta entrenamiento en ingles; no hay soporte multilingue declarado.
- Licencia Apache-2.0 sin restricciones comerciales explicitas, pero sin artefactos entregables para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/aefadfecx/rmomoe-prototype
- Dataset: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Referencias arXiv citadas: 1701.06538, 2006.16668, 2101.03961, 2407.04153, 2604.14419, 2605.08292, 2605.13247, 2506.18945
