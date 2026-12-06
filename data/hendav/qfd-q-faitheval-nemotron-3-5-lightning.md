# HenDav/qfd-q-faitheval-nemotron-3.5-lightning

## Resumen

El repositorio `HenDav/qfd-q-faitheval-nemotron-3.5-lightning` no es un modelo de lenguaje completo, sino una cabeza estimadora de la funcion Q utilizada por Q-Filtered Decoding (QFD), una tecnica de decodificacion presentada en el articulo "Q-Filtered Decoding: Tuning LLMs While Retaining Their Strengths" (Davidov, Einbinder, Gal, Romano, Teh y Rebeschini, 2026). El adaptador se ha entrenado especificamente para la tarea FaithEval sobre el modelo base `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16` (revision `a9904d24bcc1`), y su funcion es puntuar cada token candidato durante la generacion segun su probabilidad estimada de conducir a una respuesta fiel al contexto.

El mecanismo consiste en una unica matriz M de 2688 × 2688 que se aplica al estado oculto de la ultima capa del modelo base y se pasa por la cabeza LM congelada del propio modelo, de modo que la estimacion de Q se obtiene en una sola pasada sobre todos los tokens del vocabulario. QFD no modifica los pesos del modelo base: en cada paso de decodificacion elimina los candidatos cuya probabilidad estimada de fracaso supera un umbral calibrado y muestrea el resto en sus proporciones originales. El resultado es un ajuste hacia el criterio de exito (fidelidad contextual) conservando las capacidades originales del modelo.

La relevancia de esta ficha es doble: por un lado, documenta un componente de investigacion muy reciente (diciembre de 2026) que aborda el problema de la alucinacion en contextos contrafactuales, inconsistentes o sin respuesta; por otro, aclara que el artefacto publicado pesa solo 7,2 millones de parametros y no puede ejecutarse de forma autonoma, ya que requiere el modelo base de 30B con arquitectura MoE. La licencia del adaptador es MIT, mientras que el uso del modelo base queda sujeto a sus propios terminos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza estimadora de Q sobre estado oculto (matriz M 2688 × 2688) + cabeza LM congelada del modelo base |
| Parametros totales | 7.225.344 (solo el adaptador); el modelo base Nemotron 3.5 Lightning 30B-A3B no esta incluido |
| Parametros activos | No aplica al adaptador; el modelo base es MoE con 30B totales y 3B activos (segun su denominacion) |
| Longitud de contexto | No disponible para el adaptador; depende del modelo base |
| Tipos de cuantizacion | No disponible; el adaptador se distribuye en safetensors (BF16 presumiblemente, no confirmado) |
| Idiomas soportados | No disponible |
| Licencia | MIT (adaptador); el modelo base tiene su propia licencia y terminos de uso |
| Formato de pesos | `model.safetensors` con un unico tensor `weight`, mas `config.json` |

## Arquitectura y entrenamiento

El adaptador implementa la funcion Q de QFD como \(\widehat Q(s,\cdot) = 1 - \sigma(W_{LM} M h)\), donde \(h\) es el estado oculto de la ultima capa del modelo base, \(M\) es la matriz entrenada de 2688 × 2688 y \(W_{LM}\) es la cabeza LM congelada del propio Nemotron. Esto permite puntuar simultaneamente todos los tokens candidatos del vocabulario en una sola pasada, sin necesidad de evaluar cada continuacion por separado. El formato del repositorio (un tensor `weight` y un `config.json`) esta especificado en `docs/qfd_hub_format.md` de la libreria `value-steer`.

El entrenamiento se realizo sobre rollouts del modelo base en los prompts de entrenamiento de FaithEval (8 generaciones por prompt; 2 por prompt en validacion), etiquetados segun el criterio de exito de la tarea. El objetivo es entropia cruzada binaria entre el logit de cada token muestreado y la etiqueta de fracaso de la generacion, promediada primero sobre los tokens de cada generacion y luego sobre el lote. Se optimizo durante un maximo de 30 epocas con tasa de aprendizaje 0,0001, 1000 pasos de calentamiento, tamano de lote de 16 generaciones, parada temprana con paciencia 3 y semilla 0. La calibracion se hizo mediante cuantil conformal de la probabilidad maxima de fracaso por generacion sobre 759 generaciones de validacion exitosas (de 923), alcanzando un AUC de validacion de 0,978 para predecir el fracaso.

## Capacidades

- Filtrado de decodificacion orientado a fidelidad contextual: elimina tokens candidatos con alta probabilidad estimada de producir una respuesta infiel al contexto.
- Deteccion de conflictos en contextos inconsistentes: el modelo base, guiado por QFD, aprende a senalar la contradiccion en lugar de resolverla silenciosamente.
- Abstención ante preguntas sin respuesta: en contextos no respondibles, el criterio de exito premia que el modelo declare que no puede contestar.
- Manejo de contextos contrafactuales: prioriza la opcion que el contexto respalda aunque contradiga el conocimiento previo del modelo.
- Generacion con razonamiento previo a la respuesta: la configuracion de muestreo asume que el modelo razona antes de emitir la respuesta final.
- Integracion con la libreria `value-steer` mediante `QHead.from_pretrained`, `make_engine` y `generate`, con control del nivel \(\alpha\) y de la semilla.
- No soporta tool calling, vision, audio ni capacidades multimodales por si mismo; hereda las del modelo base si este las tuviera.
- Multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de fidelidad contextual en pipelines de investigacion: usar el adaptador para medir como cambia la tasa de exito del modelo base en FaithEval al variar el nivel \(\alpha\), comparando la generacion filtrada con la original mediante el campo `forked` que devuelve `generate`.
- Mitigacion de alucinaciones en preguntas sobre documentos: en un sistema RAG donde el contexto puede ser contrafactual o contradictorio, QFD puede forzar la abstención o la senalizacion del conflicto en lugar de una respuesta inventada.
- Despliegue de asistentes documentales con contexto no fiable: cuando el corpus de referencia contiene errores, el filtrado por Q reduce la probabilidad de que el modelo adopte afirmaciones no respaldadas.
- Investigacion sobre decodificacion controlada: el adaptador sirve como referencia reproducible para comparar QFD con otras tecnicas de filtrado (contrastive decoding, DoLa, etc.) sobre un modelo MoE de 30B.
- Calibracion de umbrales en produccion: los cinco niveles \(\alpha\) publicados (0,05 a 0,85) permiten ajustar el compromiso entre retencion de generaciones exitosas (97,3 % a 40,8 %) y ganancia en fidelidad (-0,001 a +0,022) segun la tolerancia al fallo del caso de uso.
- Auditoria de robustez de modelos base: emplear el adaptador para identificar en que tipos de contexto (contrafactual, inconsistente, no respondible) el modelo base falla mas y con que frecuencia.
- Docencia y divulgacion: ejemplo compacto (7,2 M de parametros) de como una cabeza ligera puede modificar el comportamiento de un LLM grande sin reentrenar sus pesos.

## Benchmarks y rendimiento

Resultados publicados en la model card para FaithEval sobre Nemotron 3.5 Lightning 30B-A3B (tasa de exito del modelo base: 0,811). La configuracion de muestreo es temperatura 1, sin top-k, top-p 0,95 y razonamiento activado.

| Nivel \(\alpha\) | Umbral de fracaso | \(c\) sobre \(\widehat Q\) | Tasa de exito QFD | Ganancia sobre base | Fraccion de exitos base retenidos |
|---|---|---|---|---|---|
| 0,05 | 0,995470 | 0,004530 | 0,809 | -0,001 | 0,973 |
| 0,25 | 0,962011 | 0,037989 | 0,811 | +0,001 | 0,862 |
| 0,45 | 0,894179 | 0,105821 | 0,819 | +0,009 | 0,739 |
| 0,65 | 0,755705 | 0,244295 | 0,825 | +0,015 | 0,595 |
| 0,85 | 0,541877 | 0,458123 | 0,833 | +0,022 | 0,408 |

AUC de validacion de la probabilidad maxima de fracaso como predictor de fracaso: 0,978. No se han publicado resultados de benchmarks en la informacion disponible para otras tareas (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- El adaptador por si solo no es ejecutable: requiere cargar el modelo base `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16` (30B totales, 3B activos) en BF16.
- VRAM estimada para el modelo base en BF16: aproximadamente 60 GB para los pesos, mas overhead de activaciones y cache KV; en cuantizacion de 8 bits, en torno a 30 GB; en 4 bits, en torno a 15-18 GB. Estas cifras son estimaciones a partir del tamano declarado y no estan confirmadas en la informacion disponible.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para BF16; A100 40 GB, L40S o RTX 6000 Ada para cuantizacion de 8 bits; consumer de gama alta (RTX 4090 24 GB) solo con cuantizacion agresiva y posible offload.
- El adaptador en si ocupa unos 7,2 M de parametros (decenas de MB), por lo que su coste de memoria es despreciable frente al modelo base.
- Opciones de despliegue: la libreria `value-steer` (integracion nativa con `QHead`, `make_engine` y `generate`); el modelo base puede servirse con vLLM, TGI o llama.cpp segun su formato, pero la integracion de QFD esta pensada para el motor de `value-steer`. No disponible informacion sobre compatibilidad con Ollama.
- Latencia y throughput: no disponibles. El filtrado de Q anade una pasada de la matriz M (2688 × 2688) y de la cabeza LM por cada paso de decodificacion, lo que incrementa el coste respecto a la generacion estandar sin cuantificar en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| HenDav/qfd-q-faitheval-nemotron-3.5-lightning | Cabeza Q de QFD (adaptador) | 7,2 M (adaptador) + 30B base | Depende del base | Fidelidad contextual (FaithEval) | MIT (adaptador) | Hugging Face, 0 descargas |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | LLM MoE | 30B totales / 3B activos | No disponible | Proposito general | Licencia propia de NVIDIA | Hugging Face |
| Otros adaptadores QFD del mismo autor (otras tareas/modelos) | Cabeza Q de QFD | Variable | Depende del base | Segun tarea | MIT | Hugging Face |
| Tecnicas alternativas de decodificacion controlada (contrastive decoding, DoLa, etc.) | Metodos de decodificacion | No aplica | Depende del base | Mitigacion de alucinacion | Segun implementacion | Repositorios de investigacion |

No se dispone de comparativas numericas con otras tecnicas de filtrado sobre la misma tarea en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador no es un modelo autonomo: sin el modelo base `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16` (revision `a9904d24bcc1`) no produce ninguna salida.
- Los umbrales estan calibrados para una configuracion de muestreo concreta (temperatura 1, sin top-k, top-p 0,95, razonamiento activado); usarlos con otra configuracion invalida la garantia de nivel \(\alpha\).
- La garantia de nivel \(\alpha\) es estadistica y se refiere a la fraccion de generaciones exitosas del modelo base que QFD puede no retener; no garantiza un aumento de fidelidad en cada caso individual.
- La ganancia observada en FaithEval es modesta (maximo +0,022 en tasa de exito al nivel \(\alpha\) = 0,85, con retencion del 40,8 % de los exitos base); el compromiso entre fidelidad y conservacion de capacidades debe evaluarse por caso de uso.
- Entrenado exclusivamente para FaithEval (contextos contrafactuales, inconsistentes y no respondibles); no hay evidencia de generalizacion a otras tareas de fidelidad o de razonamiento.
- Riesgo de sesgo y alucinacion del modelo base subyacente: QFD filtra hacia el criterio de exito entrenado, pero no corrige sesgos ni errores que el propio criterio no penalice.
- Idiomas soportados no disponibles: se desconoce si el filtrado funciona igual de bien fuera del ingles, idioma presumible de FaithEval.
- Uso comercial: el adaptador es MIT, pero el modelo base esta sujeto a la licencia y terminos de uso de NVIDIA, que deben revisarse por separado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni de validacion independiente.
- No se han publicado datos de latencia, throughput ni consumo de memoria del pipeline completo en la informacion disponible.

## Enlaces

- Repositorio del adaptador en Hugging Face: https://huggingface.co/HenDav/qfd-q-faitheval-nemotron-3.5-lightning
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Libreria `value-steer`: https://github.com/HenDav/value-steering
- Repositorio de experimentos del articulo QFD: https://github.com/HenDav/qfd
- Articulo: Davidov, H., Einbinder, B.-S., Gal, Y., Romano, Y., Teh, Y. W., Rebeschini, P. (2026). "Q-Filtered Decoding: Tuning LLMs While Retaining Their Strengths". No se ha proporcionado URL directa al paper en la informacion disponible.
- Documentacion del formato de hub QFD: `docs/qfd_hub_format.md` dentro del repositorio `value-steer` (no se ha proporcionado URL directa).
