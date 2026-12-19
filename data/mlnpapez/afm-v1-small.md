# mlnpapez/afm-v1-small

## Resumen

Arrow Flow Matching v1 (small) es un modelo generativo de 11,1 millones de parametros desarrollado por Milan Papez (usuario `mlnpapez` en Hugging Face) que predice un paso elemental de un mecanismo de reaccion quimica y devuelve las flechas curvas (curly arrows) que lo justifican, es decir, la cadena de movimientos de pares de electrones que un quimico dibujaria. A diferencia de los modelos de lenguaje aplicados a quimica, no genera texto libre: opera sobre una representacion de matriz de enlaces y electrones y redistribuye electrones entre los atomos proporcionados.

Su relevancia reside en que la conservacion de electrones de valencia, atomos pesados y protones, asi como la validez quimica de cada candidato, se cumplen por construccion y no se aprenden. El modelo fue entrenado durante 30 epocas sobre el conjunto de datos mecanisticos de FlowER (1.933.750 pasos de entrenamiento) y se evalua sobre 218.997 pasos de test, con una precision top-1 de 0,8723 y una tasa de validez y conservacion del 100 %.

Se distribuye bajo licencia MIT en formato safetensors, con una libreria propia (`arrow-flow-matching`) y forma parte de una familia de cinco anchos que van de 1,3 M a 19,7 M de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Arrow Flow Matching (v1), modelo generativo de flujo sobre matrices de enlaces y electrones; detalles internos de capas no disponibles |
| Parametros totales | 11.151.048 (11,1 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (opera sobre moleculas, no sobre secuencias de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; entrada en SMILES con mapeo atomico) |
| Licencia | MIT |
| Formato de pesos | safetensors (incluye la tabla de validez dentro del propio archivo) |

## Arquitectura y entrenamiento

El modelo implementa el metodo Arrow Flow Matching, presentado en el articulo "Arrow Flow Matching for Reaction Mechanisms" (ICLR 2027). Predice un paso elemental como una cadena corta de movimientos de pares de electrones; cada movimiento modifica tres entradas de la matriz de enlaces y electrones y sus incrementos se cancelan en numero de electrones, de modo que la conservacion de electrones de valencia, atomos pesados y protones se garantiza por construccion. Ademas, la cadena solo puede detenerse cuando todos los atomos se encuentran en una tabla enumerada de estados locales validos, lo que asegura que todo candidato se analiza como una molecula valida. Ninguna de estas dos propiedades se aprende.

El entrenamiento se realizo durante 30 epocas sobre el conjunto de datos mecanisticos publicado con FlowER (Joung et al., *Nature* 645:115-123, 2025), que contiene 1.933.750 pasos de entrenamiento. El modelo se construyo con `arrow-flow-matching` 1.0.0, PyTorch 2.10.0 y RDKit 2024.03.5. La tabla de validez viaja dentro de `model.safetensors`, por lo que la regla de parada no depende de la version de RDKit instalada. La version de arquitectura (`v1`) queda registrada en `config.json` y la libreria conserva todas las versiones publicadas para mantener la compatibilidad de carga.

## Capacidades

- Prediccion de un paso elemental de mecanismo de reaccion a partir de un reactivo en SMILES con mapeo atomico e hidrogenos explicitos.
- Generacion de flechas curvas (curly arrows) que describen los movimientos de pares de electrones, devueltas con los numeros de mapa de los atomos de entrada.
- Prediccion de productos ordenados por probabilidad (`predict_smiles`).
- Prediccion de productos acompanados de sus flechas (`predict_arrows`).
- Prediccion de rutas mecanisticas paso a paso (`predict_pathway`), encadenando pasos elementales.
- Puntuacion de verosimilitud de un paso dado (`log_likelihood`), util para evaluar propuestas existentes.
- Decodificacion determinista mediante busqueda por haces (`decode="beam"`) o estocastica mediante muestreo (`decode="sample"`).
- Garantia por construccion de conservacion de electrones de valencia, atomos pesados y protones, y de validez quimica de todos los candidatos.
- Procesamiento por lotes: una llamada con 64 reactivos cuesta mucho menos que 64 llamadas individuales.
- No dispone de capacidades de generacion de texto, razonamiento general, codigo, matematicas, vision ni audio.

## Casos de uso

- Proposicion de mecanismos en sintesis organica: dado un reactivo con mapeo atomico, el modelo devuelve un paso elemental candidato con sus flechas curvas, que el quimico revisa antes de aceptarlo. Es adecuado porque las flechas explicitan el razonamiento y la validez quimica esta garantizada por construccion.
- Prediccion de productos de reaccion para cribado virtual: `predict_smiles` devuelve productos ordenados por probabilidad, lo que permite priorizar experimentos o alimentar bases de datos de reacciones sin necesidad de validacion estructural posterior, ya que todos los candidatos son moleculas validas.
- Analisis de rutas mecanisticas completas: `predict_pathway` encadena pasos elementales para construir un mecanismo multi-paso, util en estudios de selectividad o en la ensenanza de mecanismos.
- Evaluacion de mecanismos propuestos: `log_likelihood` puntua un paso (reactivo, producto) ya conocido, lo que sirve para comparar hipotesis mecanisticas o filtrar anotaciones en bases de datos.
- Generacion de datos sinteticos de mecanismos: el muestreo estocastico (`decode="sample"`) produce candidatos diversos para un mismo reactivo, aprovechable para aumentar conjuntos de datos de entrenamiento en quimica computacional.
- Integracion en flujos de quimica computacional: el modelo se carga en CPU y puede moverse a GPU con `model.to("cuda")`, lo que permite incorporarlo a pipelines de RDKit para analisis automatizado de reacciones en lotes.
- Docencia y divulgacion de mecanismos: la salida de `predict_arrows` muestra explicitamente que par de electrones se mueve y entre que atomos, lo que facilita ilustrar pasos como una E2 concertada con base voluminosa.

## Benchmarks y rendimiento

Resultados medidos sobre los 218.997 pasos de test del conjunto de datos de FlowER:

| Protocolo | top-1 | top-5 | path@1 | Validez | Conservacion |
|---|---|---|---|---|---|
| Beam search, ordenado por probabilidad sumada de trayectoria | 0,8723 | 0,9911 | 0,9443 | 1,0000 | 1,0000 |
| Beam search, ordenado por la mejor trayectoria | 0,8703 | 0,9911 | 0,9347 | 1,0000 | 1,0000 |
| Muestreo, ordenado por frecuencia de alcanzar un producto | 0,8715 | 0,9869 | 0,9370 | 1,0000 | 1,0000 |
| Muestreo, ordenado por la mejor trayectoria | 0,8704 | 0,9871 | 0,9347 | 1,0000 | 1,0000 |

`top-1` es la precision del paso, `path@1` es el despliegue recursivo sobre 3000 rutas de test, y `valid.` y `cons.` son la proporcion de candidatos que se analizan como moleculas validas y que conservan electrones, atomos pesados y protones. El autor senala que los datos registran productos distintos para un mismo reactivo con suficiente frecuencia como para que ningun modelo determinista pueda superar 0,8840 en k = 1.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 11,1 M de parametros en precision completa (fp32) los pesos ocupan aproximadamente 45 MB, y en fp16 aproximadamente 22 MB, a lo que hay que sumar el estado intermedio del proceso de decodificacion.
- GPU recomendadas: no se especifican; el modelo esta pensado para cargarse en CPU y moverse a GPU con `model.to("cuda")` cuando se procesan mas de un punado de moleculas.
- Cabe en cualquier GPU de consumo con memoria disponible, dado el reducido tamano de los pesos; no se indican modelos concretos.
- Opciones de despliegue: libreria propia `arrow-flow-matching` (instalable con `pip install git+https://github.com/mlnpapez/ArrowFlowMatching`), con soporte de PyTorch y RDKit 2024.03.5. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles; el autor indica que procesar una lista completa en una sola llamada es mucho mas eficiente que llamadas individuales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| afm-v1-nano | 1,3 M | no disponible | no disponible | MIT | Hugging Face |
| afm-v1-micro | 2,9 M | no disponible | no disponible | MIT | Hugging Face |
| afm-v1-mini | 5,0 M | no disponible | no disponible | MIT | Hugging Face |
| afm-v1-small (este) | 11,1 M | no disponible | top-1 0,8723; top-5 0,9911; path@1 0,9443 | MIT | Hugging Face |
| afm-v1-base | 19,7 M | no disponible | no disponible | MIT | Hugging Face |

No se dispone de resultados de benchmarks de los demas anchos de la familia ni de modelos comparables de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrena en un unico conjunto de datos mecanisticos de quimica organica y organometalica (FlowER), por lo que su cobertura se limita a ese dominio.
- Riesgo de alucinacion: el modelo propone un paso que puede no ser el que ocurriria en un matraz; el autor recomienda tratar la salida como una propuesta para que un quimico la verifique.
- Limitaciones de contexto o de entrada: el modelo no puede anadir ni eliminar atomos, por lo que toda especie participante (fuente de proton, contraion, disolvente reactivo) debe incluirse en el reactivo. Los atomos deben llevar numeros de mapa 1..N con todos los hidrogenos explicitos, tal como produce `remap_smiles`.
- Limitacion elemental: las moleculas deben construirse con los 64 elementos de `arrow_flow_matching.chem.ELEM_LIST`; un elemento fuera de ese conjunto detiene el proceso en la fase de featurizacion.
- Restricciones de licencia: licencia MIT, que permite uso comercial sin restricciones relevantes mas alla de la atribucion y el aviso de licencia.
- Caveats para produccion: el muestreo (`decode="sample"`) es no determinista salvo que se fije la semilla de `torch`; para resultados reproducibles debe usarse `decode="beam"`. El modelo no es un modelo de lenguaje y no acepta prompts en texto libre. La precision maxima alcanzable en k = 1 esta acotada por la ambiguedad del propio conjunto de datos (0,8840 segun el autor).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlnpapez/afm-v1-small
- Modelo nano: https://huggingface.co/mlnpapez/afm-v1-nano
- Modelo micro: https://huggingface.co/mlnpapez/afm-v1-micro
- Modelo mini: https://huggingface.co/mlnpapez/afm-v1-mini
- Modelo base: https://huggingface.co/mlnpapez/afm-v1-base
- Codigo y resultados completos: https://github.com/mlnpapez/ArrowFlowMatching
- Articulo (OpenReview, ICLR 2027): https://openreview.net/forum?id=4JKZDLeJC2
- Dataset de referencia: FlowER (Joung et al., *Nature* 645:115-123, 2025)
