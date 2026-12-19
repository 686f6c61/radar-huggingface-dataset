# mlnpapez/afm-v1-micro

## Resumen

Arrow Flow Matching v1 (micro) es un modelo de 2,9 millones de parametros desarrollado por Milan Papez (usuario `mlnpapez` en Hugging Face) que predice un paso elemental de un mecanismo de reaccion quimica y, ademas, explicita el mecanismo mediante flechas curvas (curly arrows), es decir, movimientos de pares de electrones tal y como los dibujaria un quimico. El modelo resuelve un problema concreto de la quimica computacional: no solo proponer el producto de una transformacion, sino justificar el paso con una cadena corta de movimientos de electrones verificables.

La relevancia del modelo radica en que las restricciones de conservacion y validez no se aprenden, sino que se imponen por construccion: cada movimiento modifica tres entradas de la matriz de enlaces y electrones, de modo que los electrones de valencia, los atomos pesados y los protones se conservan siempre, y la cadena solo puede detenerse cuando todos los atomos se encuentran en una tabla enumerada de estados locales validos. Esto garantiza que todo candidato generado se puede parsear como molecula y conserva la estequiometria, independientemente del ancho de busqueda.

El checkpoint pertenece a una familia de cinco tamanos (nano, micro, mini, small y base) y se distribuye bajo licencia MIT con pesos en formato safetensors. Esta entrenado sobre el conjunto de datos mecanisticos publicado con FlowER (Joung et al., *Nature* 645:115-123, 2025).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Arrow Flow Matching (modelo generativo de flujo sobre movimientos de flechas; detalles internos de capas no disponibles) |
| Parametros totales | 2.863.304 (2,9 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (opera sobre grafos moleculares, no sobre texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de quimica, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `arrow-flow-matching`, `pytorch_model_hub_mixin`) |

## Arquitectura y entrenamiento

El modelo implementa el metodo Arrow Flow Matching, presentado en el articulo *Arrow Flow Matching for Reaction Mechanisms* (ICLR 2027). Genera un paso elemental como una cadena corta de movimientos de pares de electrones (`lone_to_bond`, `bond_to_lone`, etc.) que modifican la matriz de enlaces y electrones de la molecula de partida. La innovacion central es estructural: cada movimiento altera tres entradas cuya suma de incrementos se cancela en electrones, lo que garantiza por construccion la conservacion de electrones de valencia, atomos pesados y protones. Ademas, la cadena de movimientos solo puede terminar cuando todos los atomos ocupan estados locales presentes en una tabla enumerada de validez, de forma que todo candidato es una molecula parseable. Ninguna de estas dos propiedades se aprende; se imponen en el proceso de decodificacion.

El entrenamiento se realizo durante 22 epocas sobre el conjunto de datos mecanisticos publicado con FlowER (Joung et al., *Nature* 645:115-123, 2025), que contiene 1.933.750 pasos de entrenamiento. El modelo se construyo con la libreria `arrow-flow-matching` 1.0.0, PyTorch 2.10.0 y RDKit 2024.03.5. La tabla de validez viaja dentro de `model.safetensors`, por lo que la regla de parada no depende de la version de RDKit del usuario. La version de arquitectura (`v1`) queda registrada en `config.json`. No se dispone de informacion sobre detalles de capas, atencion o esquema de entrenamiento (RLHF/DPO no aplica en este dominio).

## Capacidades

- Prediccion de un paso elemental de mecanismo de reaccion a partir de un reactivo en SMILES con atomos mapeados e hidrogenos explicitos.
- Generacion de flechas curvas (movimientos de pares de electrones) que justifican el paso, con numeros de mapa de atomos del reactivo de entrada.
- Prediccion de productos rankeados (`predict_smiles`), productos con flechas (`predict_arrows`) y mecanismos completos paso a paso (`predict_pathway`).
- Puntuacion de verosimilitud de un paso dado (`log_likelihood`).
- Decodificacion determinista por beam search y estocastica por muestreo (`decode="sample"` vs `decode="beam"`).
- Conservacion garantizada de electrones de valencia, atomos pesados y protones en todos los candidatos.
- Validez molecular garantizada por construccion (todos los candidatos parsean como moleculas).
- Procesamiento por lotes: una llamada con 64 reactivos cuesta mucho menos que 64 llamadas individuales.
- Soporte de 64 elementos definidos en `arrow_flow_matching.chem.ELEM_LIST`; elementos fuera de ese conjunto fallan en la fase de featurizacion.
- No dispone de capacidades de lenguaje natural, vision, audio, tool calling ni agentes.

## Casos de uso

- Prediccion de mecanismos en sintesis organica: dado un reactivo con todos los atomos necesarios (incluidos contraiones, fuentes de proton o disolventes que participan), el modelo propone el paso elemental y las flechas asociadas, lo que permite a un quimico verificar rapidamente hipotesis mecanisticas.
- Analisis de reacciones E2 con bases voluminosas: el checkpoint `base` reproduce mecanismos concertados E2 coherentes con el comportamiento esperado de una base impedida, util para validar reglas mecanisticas en docencia e investigacion.
- Generacion de rutas mecanisticas completas: `predict_pathway` encadena pasos sucesivos para construir un mecanismo multi-etapa, aplicable en el estudio de cascadas de reaccion.
- Puntuacion de pasos propuestos por otros sistemas: `log_likelihood` permite evaluar si un paso mecanistico generado por un metodo externo es verosimil segun el modelo, como filtro en pipelines de descubrimiento de reacciones.
- Filtrado de candidatos en cribado computacional: gracias a la validez y conservacion garantizadas por construccion, cualquier candidato generado puede integrarse sin post-procesado quimico adicional en pipelines automatizados.
- Herramienta educativa de quimica organica: el modelo devuelve las flechas con numeros de mapa de atomos, lo que facilita explicar paso a paso el movimiento de electrones en un aula o en material didactico.
- Evaluacion de modelos de quimica: el checkpoint micro (2,9 M) sirve como referencia ligera para comparar metodos generativos de mecanismos con un coste computacional minimo.

## Benchmarks y rendimiento

Resultados medidos sobre los 218.997 pasos de test del conjunto de datos:

| Protocolo | top-1 | top-5 | path@1 | valid. | cons. |
|---|---|---|---|---|---|
| Beam search, rankeado por probabilidad de trayectoria sumada | 0.8729 | 0.9911 | 0.9487 | 1.0000 | 1.0000 |
| Beam search, rankeado por la mejor trayectoria | 0.8710 | 0.9912 | 0.9413 | 1.0000 | 1.0000 |
| Muestreo, rankeado por frecuencia de producto alcanzado | 0.8711 | 0.9872 | 0.9400 | 1.0000 | 1.0000 |
| Muestreo, rankeado por la mejor trayectoria | 0.8710 | 0.9875 | 0.9413 | 1.0000 | 1.0000 |

`top-1` es la precision del paso, `path@1` es el roll-out recursivo sobre 3000 rutas de test, y `valid.` y `cons.` son la proporcion de candidatos que parsean y que conservan electrones, atomos pesados y protones. El autor senala que los datos registran productos distintos para el mismo reactivo con suficiente frecuencia como para que ningun modelo determinista pueda superar 0,8840 en k = 1.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (2,9 M de parametros); practicamente despreciable en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; el modelo carga en CPU. Para volumentes grandes de moleculas se recomienda `model.to("cuda")` en cualquier GPU (RTX 4090, A100, H100, etc.), aunque el cuello de botella sera el procesamiento quimico (RDKit) y no la memoria.
- Cabe en cualquier GPU consumer y en CPU.
- Opciones de despliegue: la libreria oficial `arrow-flow-matching` (instalable con `pip install git+https://github.com/mlnpapez/ArrowFlowMatching`), con carga mediante `load_afm("mlnpapez/afm-v1-micro")`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles. El autor recomienda procesar lotes (una llamada con 64 reactivos es mucho mas eficiente que 64 llamadas individuales).

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| afm-v1-nano | 1,3 M | Prediccion de paso mecanistico con flechas | MIT | Hugging Face |
| afm-v1-micro (este) | 2,9 M | Prediccion de paso mecanistico con flechas | MIT | Hugging Face |
| afm-v1-mini | 5,0 M | Prediccion de paso mecanistico con flechas | MIT | Hugging Face |
| afm-v1-small | 11,1 M | Prediccion de paso mecanistico con flechas | MIT | Hugging Face |
| afm-v1-base | 19,7 M | Prediccion de paso mecanistico con flechas | MIT | Hugging Face |

No se dispone de datos de benchmarks de los otros tamanos de la familia ni de modelos externos comparables en la informacion proporcionada. La comparativa con alternativas de otros autores queda como no disponible.

## Limitaciones y advertencias

- El modelo solo redistribuye electrones sobre los atomos que recibe: no puede anadir ni eliminar atomos. Si falta una fuente de proton, un contraion o una molecula de disolvente que participa en el paso, el modelo no puede generar el paso correspondiente (por ejemplo, una hidrolisis sin agua).
- Las entradas deben estar en SMILES con atomos mapeados 1..N e hidrogenos explicitos; `remap_smiles` convierte cualquier SMILES a ese formato.
- Solo admite los 64 elementos de `arrow_flow_matching.chem.ELEM_LIST`; un elemento fuera de ese conjunto detiene el proceso en la featurizacion.
- Esta entrenado en un unico conjunto de datos mecanisticos de quimica organica y organometalica; su generalizacion a otros dominios quimicos no esta documentada.
- La salida debe tratarse como una propuesta para que un quimico la verifique: que un paso sea el que realmente ocurriria en un matraz es una cuestion que el modelo no puede garantizar.
- La decodificacion por muestreo (`decode="sample"`) es no determinista entre ejecuciones salvo que se fije la semilla de `torch`; para resultados reproducibles debe usarse `decode="beam"`.
- La precision top-1 esta limitada por la ambiguedad del conjunto de datos: el propio autor indica que ningun modelo determinista puede superar 0,8840 en k = 1.
- No hay informacion sobre sesgos, riesgos de alucinacion en el sentido habitual (el modelo no genera texto libre) ni restricciones de licencia adicionales mas alla de la licencia MIT.

## Enlaces

- Hugging Face: https://huggingface.co/mlnpapez/afm-v1-micro
- Repositorio de codigo: https://github.com/mlnpapez/ArrowFlowMatching
- Articulo (OpenReview, ICLR 2027): https://openreview.net/forum?id=4JKZDLeJC2
- Checkpoints de la familia:
  - https://huggingface.co/mlnpapez/afm-v1-nano
  - https://huggingface.co/mlnpapez/afm-v1-mini
  - https://huggingface.co/mlnpapez/afm-v1-small
  - https://huggingface.co/mlnpapez/afm-v1-base
- Conjunto de datos de referencia: FlowER, Joung et al., *Nature* 645:115-123, 2025 (enlace directo no disponible en la informacion proporcionada).
