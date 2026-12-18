# amazon/chronos-3-synth-large

## Resumen

Chronos-3-Synth (Large) es un modelo fundacional de prediccion de series temporales desarrollado por Amazon, variante del modelo Chronos-3 (Large) entrenada exclusivamente con datos sinteticos, sin ningun conjunto de datos del mundo real. Pertenece a la familia Chronos-3, disenada para forecasting probabilistico zero-shot sobre series temporales arbitrarias, y se distribuye bajo licencia Apache 2.0 con pesos en formato safetensors.

El modelo cuenta con 1.507.479.406 parametros (aproximadamente 1.500 millones) y un tamano de repositorio de 3,0 GB en el Hub de Hugging Face. Su relevancia radica en que demuestra que un modelo entrenado solo con datos sinteticos puede igualar casi por completo el rendimiento de su equivalente entrenado con datos reales y sinteticos: la diferencia en habilidad de prediccion probabilistica frente a Chronos-3 (Large) es de solo 0,7 a 1,3 puntos porcentuales en los benchmarks fev-bench, GIFT-Eval y TIME.

La variante "synth" resulta especialmente interesante para equipos que necesitan forecasting sin depender de datos propietarios o con restricciones de privacidad en el entrenamiento, ya que todo el pipeline de datos es sintetico. La familia completa incluye cinco tamanos: tiny, mini, small, base y large.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo fundacional de series temporales de la familia Chronos-3) |
| Parametros totales | 1.507.479.406 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numerico de series temporales, no textual) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo (tipo de transformer, mecanismo de atencion, tokenizacion de series temporales, etc.); unicamente indica que pertenece a la familia Chronos-3 y que la variante Synth se ha entrenado exclusivamente con datos sinteticos, sin datasets del mundo real. Para detalles de arquitectura y uso se remite a la model card de `amazon/chronos-3-large` y a la coleccion Chronos-3.

El dato diferencial del entrenamiento es la ausencia total de datos reales: frente a Chronos-3 (Large), que combina datos reales y sinteticos, esta variante sacrifica entre 0,7 y 1,3 puntos porcentuales de habilidad probabilistica en los benchmarks evaluados. No se especifica el numero de tokens de entrenamiento, la composicion del dataset sintetico, ni si se aplicaron tecnicas de RLHF/DPO (poco habituales en modelos de forecasting).

## Capacidades

- Prediccion probabilistica de series temporales (forecasting) en modo zero-shot sobre series arbitrarias.
- Prediccion puntual (point forecast) evaluada con MASE en fev-bench, GIFT-Eval y TIME.
- Evaluacion de habilidad probabilistica mediante SQL en fev-bench y WQL en GIFT-Eval y TIME.
- Integracion con la libreria `chronos-forecasting` (pipeline `time-series-forecasting` en Hugging Face).
- Disponible en cinco tamanos dentro de la familia Synth: tiny, mini, small, base y large.
- No se indica soporte de tool calling, agentes, capacidades multilingues ni modos de razonamiento, por tratarse de un modelo numerico de forecasting.

## Casos de uso

- Planificacion de demanda en retail: el modelo puede generar pronosticos probabilisticos de ventas por producto y tienda en modo zero-shot, sin reentrenamiento por serie, lo que permite desplegarlo sobre miles de SKUs nuevos directamente desde el primer dia.
- Gestion de inventario y cadena de suministro: usar las predicciones con intervalos de confianza (habilidad probabilistica medida con WQL/SQL) para dimensionar stocks de seguridad y puntos de reorden en funcion del riesgo aceptado.
- Prevision de carga y consumo energetico: aplicar forecasting sobre series de consumo electrico o demanda de red, aprovechando la evaluacion del modelo en GIFT-Eval y TIME, benchmarks con series de dominios diversos.
- Monitorizacion de infraestructura y capacidad: predecir metricas de uso (CPU, memoria, trafico) para escalado proactivo, con la ventaja de que el modelo no requiere entrenamiento especifico por metrica.
- Analisis financiero y de series economicas: generar escenarios probabilisticos de indicadores economicos o financieros para analisis de riesgo, usando los cuantiles de la prediccion.
- Evaluacion y benchmarking interno: al estar entrenado solo con datos sinteticos, sirve como referencia limpia para medir cuanto aportan los datos reales en un pipeline de forecasting propio, comparando contra `chronos-3-large`.
- Escenarios con restricciones de privacidad de datos: al no haberse entrenado con datos reales, es adecuado en entornos donde el uso de datasets propietarios en el entrenamiento esta limitado o es auditable.

## Benchmarks y rendimiento

Habilidad de prediccion probabilistica en % relativo a la linea base Seasonal Naive (mayor es mejor). SQL en fev-bench, WQL en GIFT-Eval y TIME:

| Modelo | fev-bench | GIFT-Eval | TIME |
|---|---|---|---|
| `chronos-3-synth-large` | 52,2 | 56,3 | 47,6 |
| `chronos-3-large` | 53,5 | 57,0 | 48,3 |
| Δ (synth − real) | −1,3 | −0,7 | −0,7 |

Habilidad de prediccion puntual (MASE, %) para todos los tamanos Synth, con la diferencia frente a Chronos-3 del mismo tamano entre parentesis:

| Modelo | fev-bench | GIFT-Eval | TIME |
|---|---|---|---|
| `chronos-3-synth-large` | 41,5 (−1,5) | 35,3 (−1,0) | 37,9 (−0,5) |
| `chronos-3-synth-base` | 41,2 (−1,4) | 35,3 (−0,3) | 37,6 (−0,5) |
| `chronos-3-synth-small` | 40,7 (−1,2) | 34,4 (−0,5) | 37,5 (−0,2) |
| `chronos-3-synth-mini` | 39,3 (−1,0) | 32,7 (−0,8) | 36,5 (−0,2) |
| `chronos-3-synth-tiny` | 38,6 (−0,2) | 31,7 (−0,6) | 35,4 (−0,2) |

Habilidad probabilistica de todos los tamanos Synth (con Δ frente a Chronos-3 del mismo tamano):

| Modelo | fev-bench | GIFT-Eval | TIME |
|---|---|---|---|
| `chronos-3-synth-large` | 52,2 (−1,3) | 56,3 (−0,7) | 47,6 (−0,7) |
| `chronos-3-synth-base` | 51,9 (−1,2) | 56,1 (−0,4) | 47,4 (−0,7) |
| `chronos-3-synth-small` | 51,4 (−1,2) | 55,4 (−0,5) | 47,5 (−0,3) |
| `chronos-3-synth-mini` | 50,2 (−1,0) | 54,3 (−0,7) | 46,4 (−0,5) |
| `chronos-3-synth-tiny` | 49,6 (−0,3) | 53,5 (−0,4) | 45,5 (−0,4) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa, un modelo de 1.507 millones de parametros en safetensors ocupa aproximadamente 3,0 GB en precision de 16 bits; el consumo real en inferencia dependera de la implementacion y del tamano de lote.
- GPU recomendadas: no disponible. Por tamano de pesos, cabria esperar ejecucion en GPU de consumo, pero la model card no especifica requisitos.
- Opciones de despliegue: la libreria indicada es `chronos-forecasting`; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (fev-bench / GIFT-Eval / TIME, habilidad probabilistica) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `chronos-3-synth-large` | 1.507.479.406 | no disponible | 52,2 / 56,3 / 47,6 | apache-2.0 | Hugging Face (amazon) |
| `chronos-3-large` | no disponible | no disponible | 53,5 / 57,0 / 48,3 | apache-2.0 (segun coleccion) | Hugging Face (amazon) |
| `chronos-3-synth-base` | no disponible | no disponible | 51,9 / 56,1 / 47,4 | apache-2.0 | Hugging Face (amazon) |
| `chronos-3-synth-tiny` | no disponible | no disponible | 49,6 / 53,5 / 45,5 | apache-2.0 | Hugging Face (amazon) |

No se dispone de datos de modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos: puede presentar un comportamiento distinto al de modelos entrenados con datos reales en series con caracteristicas poco representadas en el generador sintetico.
- Rendimiento ligeramente inferior a `chronos-3-large` en todos los benchmarks evaluados (entre 0,7 y 1,3 puntos porcentuales en habilidad probabilistica), por lo que no es la opcion optima si el objetivo es maximizar precision.
- No se detallan sesgos conocidos ni riesgos de alucinacion especificos; en forecasting, el riesgo principal es la extrapolacion incorrecta en series con cambios de regimen o valores atipicos.
- No se especifica la longitud de contexto ni la longitud maxima de serie soportada, lo que limita planificar su uso en series muy largas sin consultar la documentacion de `chronos-3-large`.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los terminos de la coleccion Chronos-3 y de la libreria `chronos-forecasting`.
- No se indica soporte multilingue ni capacidades de texto: es un modelo numerico de series temporales, no un modelo de lenguaje.
- El modelo se publico con 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amazon/chronos-3-synth-large
- Modelo de referencia Chronos-3 (Large): https://huggingface.co/amazon/chronos-3-large
- Coleccion Chronos-3: https://huggingface.co/collections/amazon/chronos-3-models
- Los resultados de busqueda web proporcionados no contienen enlaces relevantes al modelo (solo paginas generales de Amazon).
