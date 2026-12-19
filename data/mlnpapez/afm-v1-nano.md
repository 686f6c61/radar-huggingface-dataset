# mlnpapez/afm-v1-nano

## Resumen

Arrow Flow Matching v1 (nano) es un modelo generativo de 1,3 millones de parametros desarrollado por Milan Papez (y colaboradores) para predecir un paso elemental de un mecanismo de reaccion quimica, devolviendo ademas las flechas curvas (movimientos de pares de electrones) que lo justifican. A diferencia de un modelo de lenguaje quimico al uso, no genera texto: opera sobre la matriz de enlaces y electrones y garantiza por construccion la conservacion de electrones de valencia, atomos pesados y protones, asi como la validez molecular de cada candidato.

El modelo se distribuye bajo licencia MIT, con pesos en `safetensors` y la libreria `arrow-flow-matching` (PyTorch 2.10, RDKit 2024.03.5). Su relevancia radica en que propone mecanismos verificables paso a paso con una precision top-1 de 0,8709 sobre 218.997 pasos de test, con validez y conservacion del 100 %, en un tamano que cabe en CPU. Forma parte de una familia de cinco anchuras (nano, micro, mini, small, base) y se entrena sobre el dataset mecanistico de FlowER (1.933.750 pasos de entrenamiento).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Arrow Flow Matching (modelo generativo de flujo sobre matrices de enlace-electron; version `v1` en `config.json`) |
| Parametros totales | 1.284.296 (1,3 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: entrada atomo-mapeada con map numbers 1..N) |
| Tipos de cuantizacion | no disponible (pesos en precision de entrenamiento; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (incluye la tabla de validez dentro del propio fichero) |

## Arquitectura y entrenamiento

El modelo implementa Arrow Flow Matching, un esquema de flow matching que genera cadenas de movimientos de pares de electrones (flechas curvas) sobre la matriz de enlaces y electrones de la molecula reactante. Cada movimiento modifica tres entradas de dicha matriz y sus incrementos se cancelan en numero de electrones, de modo que la conservacion de electrones de valencia, atomos pesados y protones se cumple por construccion y no se aprende. La cadena solo puede detenerse cuando todos los atomos se encuentran en una tabla enumerada de estados locales validos, por lo que todo candidato parsea como molecula; ambas propiedades se mantienen en cualquier anchura del haz o de muestreo.

El entrenamiento se realizo durante 22 epocas sobre el dataset mecanistico publicado con FlowER (Joung et al., *Nature* 645:115--123, 2025), con 1.933.750 pasos de entrenamiento y 218.997 pasos de test. La entrada es SMILES con atomos mapeados (map numbers 1..N) y todos los hidrogenos explicitos; la salida son flechas numeradas en ese mismo mapeo. La decodificacion admite busqueda por haz determinista (`decode="beam"`) y muestreo (`decode="sample"`). El modelo se construyo con `arrow-flow-matching` 1.0.0, PyTorch 2.10.0 y RDKit 2024.03.5.

## Capacidades

- Prediccion de un paso elemental de mecanismo de reaccion con las flechas curvas correspondientes (`predict_arrows`).
- Prediccion de productos rankeados sin flechas (`predict_smiles`).
- Prediccion de mecanismos completos paso a paso (`predict_pathway`).
- Puntuacion de probabilidad de un paso dado (`log_likelihood`).
- Garantia por construccion de conservacion de electrones de valencia, atomos pesados y protones en todos los candidatos.
- Garantia por construccion de validez molecular: todo candidato parsea como molecula.
- Soporte de decodificacion determinista por haz y estocastica por muestreo.
- Procesamiento por lotes: una llamada sobre 64 reactantes cuesta mucho menos que 64 llamadas individuales.
- Ejecucion en CPU por defecto y traslado a GPU con `model.to("cuda")`.
- No dispone de tool calling, capacidades de agente, vision, audio ni multilingues.

## Casos de uso

- Elucidacion de mecanismos organicos: dado un reactante atomo-mapeado, `predict_pathway` devuelve la secuencia de pasos elementales con las flechas curvas, util para contrastar hipotesis mecanisticas en docencia e investigacion.
- Prediccion de selectividad en reacciones con base voluminosa: el modelo reproduce comportamientos como E2 concertado con terc-butoxido sobre bromoetano, lo que permite comparar bases y sustratos de forma sistematica.
- Generacion de propuestas para quimica organometalica: al estar entrenado tambien en quimica organometalica, sirve para proponer pasos elementales en ciclos cataliticos que un quimico revisa despues.
- Filtrado y ranking de productos en pipelines de sintesis: `predict_smiles` devuelve productos rankeados con top-5 de 0,9910, adecuado para priorizar candidatos antes de una validacion experimental o computacional mas cara.
- Puntuacion de mecanismos existentes: `log_likelihood` permite asignar probabilidad a un paso propuesto por otro metodo o por un quimico, como criterio de cribado en bases de datos de reacciones.
- Analisis de rutas sinteticas en lote: el modelo cabe en CPU y procesa listas de decenas de reactantes por llamada, por lo que puede ejecutarse sobre conjuntos grandes de reacciones sin GPU.
- Herramienta educativa interactiva: la salida de flechas numeradas en el mapeo del reactante permite visualizar el movimiento de electrones paso a paso en un entorno de aprendizaje.

## Benchmarks y rendimiento

Evaluado sobre 218.997 pasos de test del dataset mecanistico de FlowER:

| Protocolo | top-1 | top-5 | path@1 | valid. | cons. |
|---|---|---|---|---|---|
| Beam search, ranking por probabilidad sumada de trayectoria | 0,8709 | 0,9910 | 0,9423 | 1,0000 | 1,0000 |
| Beam search, ranking por mejor trayectoria | 0,8688 | 0,9909 | 0,9343 | 1,0000 | 1,0000 |
| Muestreo, ranking por frecuencia de producto alcanzado | 0,8703 | 0,9861 | 0,9350 | 1,0000 | 1,0000 |
| Muestreo, ranking por mejor trayectoria | 0,8688 | 0,9863 | 0,9337 | 1,0000 | 1,0000 |

`top-1` es la precision de paso, `path@1` el despliegue recursivo sobre 3000 rutas de test, y `valid.` y `cons.` la proporcion de candidatos que parsean y que conservan electrones, atomos pesados y protones. El autor indica que los datos registran productos distintos para un mismo reactante con la suficiente frecuencia como para que ningun modelo determinista supere 0,8840 en k = 1.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (1,3 M de parametros, unos 5 MB de pesos); el modelo carga en CPU por defecto.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (por ejemplo RTX 3060 o superior) acelera el procesamiento por lotes. Para lotes grandes, A100 o H100 no aportan ventaja significativa dado el tamano.
- Cabe en cualquier GPU consumer y en CPU sin problemas de memoria.
- Opciones de despliegue: libreria propia `arrow-flow-matching` instalable desde GitHub (`pip install git+https://github.com/mlnpapez/ArrowFlowMatching`), con PyTorch 2.10.0 y RDKit 2024.03.5. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma numerica; el autor senala que una llamada sobre 64 reactantes cuesta mucho menos que 64 llamadas individuales y recomienda `model.to("cuda")` para conjuntos mayores que un punado de moleculas.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| afm-v1-nano (este modelo) | 1,3 M | Paso elemental de mecanismo con flechas curvas | MIT | Hugging Face |
| afm-v1-micro | 2,9 M | Paso elemental de mecanismo con flechas curvas | MIT | Hugging Face |
| afm-v1-mini | 5,0 M | Paso elemental de mecanismo con flechas curvas | MIT | Hugging Face |
| afm-v1-small | 11,1 M | Paso elemental de mecanismo con flechas curvas | MIT | Hugging Face |
| afm-v1-base | 19,7 M | Paso elemental de mecanismo con flechas curvas | MIT | Hugging Face |

No se dispone de datos comparativos con otros modelos de prediccion de mecanismos (por ejemplo, FlowER) en la informacion proporcionada; las unicas alternativas documentadas son las otras anchuras de la misma familia.

## Limitaciones y advertencias

- El modelo redistribuye electrones solo sobre los atomos que se le entregan: no puede anadir ni quitar atomos, por lo que una fuente de proton, contraion o molecula de disolvente participante debe incluirse en el reactante.
- Solo admite moleculas construidas con los 64 elementos de `arrow_flow_matching.chem.ELEM_LIST`; un elemento fuera de ese conjunto detiene la featurizacion.
- La entrada debe ser SMILES atomo-mapeado con todos los hidrogenos explicitos y map numbers 1..N; `remap_smiles` realiza la conversion.
- El modelo propone un paso, no decide si es el que ocurriria en un matraz: la salida debe tratarse como propuesta a revisar por un quimico.
- Entrenado sobre un unico dataset mecanistico de quimica organica y organometalica, por lo que su cobertura fuera de ese dominio no esta garantizada.
- Con `decode="sample"` dos ejecuciones difieren salvo que se fije la semilla de `torch`; para resultados reproducibles debe usarse `decode="beam"`.
- La licencia MIT permite uso comercial, pero no se documentan evaluaciones de sesgo ni de robustez fuera del conjunto de test de FlowER.
- Riesgo de alucinacion: no aplica en el sentido de texto libre, pero si en el de proponer pasos quimicamente validos que no sean los observados experimentalmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlnpapez/afm-v1-nano
- Codigo y resultados completos: https://github.com/mlnpapez/ArrowFlowMatching
- Paper (ICLR 2027): https://openreview.net/forum?id=4JKZDLeJC2
- Familia completa: https://huggingface.co/mlnpapez/afm-v1-micro, https://huggingface.co/mlnpapez/afm-v1-mini, https://huggingface.co/mlnpapez/afm-v1-small, https://huggingface.co/mlnpapez/afm-v1-base
- Dataset de referencia (FlowER, Joung et al., *Nature* 645:115--123, 2025): no se proporciona URL directa en la informacion disponible.
