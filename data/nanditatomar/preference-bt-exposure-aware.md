# nanditatomar/preference-bt-exposure-aware

## Resumen

`nanditatomar/preference-bt-exposure-aware` es un artefacto de investigacion publicado en Hugging Face por Nandita Tomar que contiene cuatro modelos de preferencias entrenados sobre datos sinteticos con verdad de referencia conocida. No es un modelo de lenguaje: es un paquete de parametros de Bradley-Terry y logits por pares almacenados en un unico `model.json`, entrenado con la biblioteca estandar de Python (`train.py`) y semilla 20261228.

Su tesis es metodologica: muestra que ignorar como se recogio el feedback (posicion en que se mostro cada item y motivo de la eleccion) produce modelos mal calibrados incluso cuando la exactitud aparente es identica. En el regimen de exposicion, el modelo naive y el exposure-aware obtienen exactamente 0,7262 de accuracy, pero el error de calibracion medio pasa de 0,1111 a 0,0019 y el MAE de las fuerzas estimadas de 0,3643 a 0,0074. En el regimen con ciclo de preferencias (precio, velocidad, confianza), el Bradley-Terry escalar se queda en 0,5758 frente al 0,7478 del modelo con logits por motivo.

El pipeline declarado es `tabular-classification` y la licencia MIT. El interes practico es de diseno de evaluacion: registrar la posicion mostrada y el motivo de una eleccion convierte un problema no identificable en una covariable rutinaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos de preferencias Bradley-Terry (puntuaciones latentes por item y covariable slot-boost) y logits por pares condicionados al motivo; no es una red neuronal ni un transformer |
| Parametros totales | No disponible (el contenido completo vive en `model.json` y no se publica el numero de parametros) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (no aplica: entrada tabular de pares de items) |
| Tipos de cuantizacion | No disponible (parametros escalares en JSON; no se publican pesos GGUF ni safetensors) |
| Idiomas soportados | No disponible (no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | `model.json` (JSON con parametros escalares y logits); entrenamiento solo con biblioteca estandar de Python |

## Arquitectura y entrenamiento

`model.json` agrupa cuatro variantes entrenadas sobre el dataset sintetico `nanditatomar/preference-feedback-synthetic`. La primera, **exposure-aware Bradley-Terry**, ajusta fuerzas por item mas una covariable `slot-boost` que captura la ventaja de aparecer en primera posicion, sobre datos de exposicion autoseleccionada en los que los items debiles se mostraron primero el 85 % de las veces. La segunda, **naive Bradley-Terry**, usa los mismos datos sin covariable de exposicion y sirve de linea base. La tercera, **reason-aware pairwise logits**, mantiene un logit por cada combinacion (par, motivo) para un ciclo de preferencias precio/velocidad/confianza en el que no existe un orden escalar consistente. La cuarta, **scalar Bradley-Terry on the cycle**, es la linea base que debe comprometerse a un orden escalar y por tanto no puede representar el ciclo.

No se describe uso de RLHF, DPO ni datos reales: el autor indica explicitamente que todo es sintetico e ilustrativo, sin usuarios ni productos reales. La innovacion tecnica es la identificabilidad: el slot-boost estimado es de 0,9013 logits frente a un valor verdadero de 0,9, lo que demuestra que la covariable recupera el parametro cuando se registra la exposicion.

## Capacidades

- Estimacion de probabilidad de preferencia entre dos items a partir de sus puntuaciones latentes mediante el modelo Bradley-Terry.
- Correccion del sesgo de posicion cuando se dispone de la covariable de exposicion (quien se mostro primero).
- Prediccion condicionada al motivo de la eleccion (`--reason price` en el ejemplo de la model card), con probabilidades por par y motivo.
- Deteccion de inconsistencia de orden escalar en ciclos de preferencias: el modelo por motivos evita el compromiso del Bradley-Terry escalar.
- Calibracion frente a la probabilidad verdadera medida con error absoluto medio de calibracion.
- Inferencia por pares mediante `predict.py`, invocable desde linea de comandos.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues: es un modelo tabular de preferencias.
- No hay modo de razonamiento ni etiquetas think en la model card.

## Casos de uso

- **Diseno de experimentos A/B con sesgo de posicion:** registrar la posicion mostrada y ajustar un Bradley-Terry exposure-aware permite recuperar fuerzas de item no contaminadas por el orden de presentacion; el ejemplo de la model card reduce el MAE de 0,3643 a 0,0074.
- **Auditoria de un sistema de ranking existente:** comparar un Bradley-Terry naive con la variante exposure-aware sobre los mismos datos revela si la calibracion de probabilidades esta sesgada aunque la accuracy no cambie (0,7262 frente a 0,7262 con calibracion 0,1111 frente a 0,0019).
- **Sistemas de recomendacion con criterios en conflicto:** cuando los usuarios prefieren un item por precio y otro por velocidad, los logits por (par, motivo) modelan un 0,7478 de accuracy frente al 0,5758 del modelo escalar.
- **Formacion y docencia:** artefacto reproducible con `train.py` y biblioteca estandar de Python para explicar identificabilidad en modelos de preferencias y calibracion de probabilidades.
- **Validacion de pipelines de anotacion:** verificar con verdad sintetica conocida que el registro de metadatos de recogida (posicion, motivo) se propaga correctamente antes de pasar a datos reales.
- **Pruebas de regresion de cabeceras de reward modelling:** usar los valores de `metrics.json` como referencia reproducible con semilla fija 20261228 al modificar el codigo de entrenamiento.
- **Control de calidad de un evaluador LLM-as-judge:** el patron de recoger motivo y posicion es trasladable; el modelo sirve como referencia de que magnitudes de sesgo de posicion son detectables (0,9 logits en la simulacion).

## Benchmarks y rendimiento

Regimen de exposicion, 20.000 pares de test con exposicion equilibrada, fuerzas verdaderas de V 1,2 a Z -1,2 y slot boost verdadero de 0,9 logits:

| Modelo | Accuracy | Log loss | Error de calibracion medio | MAE de fuerza frente a verdad |
|---|---|---|---|---|
| Naive BT | 0,7262 | 0,5846 | 0,1111 | 0,3643 |
| Exposure-aware BT | 0,7262 | 0,5655 | 0,0019 | 0,0074 |

Slot boost estimado por el modelo exposure-aware: 0,9013 logits (verdadero 0,9). Misma accuracy, calibracion muy distinta.

Regimen de ciclo, 9.000 pares de test con A > B en precio, B > C en velocidad, C > A en confianza, con p verdadera de 0,75 en cada relacion:

| Modelo | Accuracy | Log loss | Error de calibracion medio frente a p verdadera |
|---|---|---|---|
| Scalar BT | 0,5758 | 0,6936 | 0,2500 |
| Reason-aware pairwise | 0,7478 | 0,5652 | 0,0063 |
| Oracle (p verdadera) | 0,7478 | 0,5648 | 0,0000 |

Las cifras completas estan en `metrics.json` y se regeneran con `python3 train.py`. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- No requiere GPU: los parametros son escalares en JSON y el entrenamiento y la inferencia se ejecutan con la biblioteca estandar de Python.
- VRAM estimada: no aplica (tamano total de `model.json` no disponible en la informacion proporcionada).
- GPU recomendadas: ninguna; CPUs de cualquier portatil actual son suficientes.
- Despliegue: no hay soporte de vLLM, llama.cpp, Ollama ni TGI, porque no es un modelo de lenguaje; la inferencia se hace con `python3 predict.py` o importando la logica de `model.json`.
- Latencia y throughput: no disponibles como dato publicado; al tratarse de evaluacion de expresiones escalares por par, el coste por prediccion es despreciable.
- Ejemplos de uso de la model card: `python3 predict.py V Z` devuelve P(V gana a Z) = 0,9169 y `python3 predict.py A B --reason price` devuelve P(A gana a B) = 0,7514.

## Comparativa con modelos similares

| Modelo | Enfoque | Datos | Accuracy (exposicion / ciclo) | Calibracion peculiaridad | Licencia |
|---|---|---|---|---|---|
| Exposure-aware BT (este) | Bradley-Terry con covariable slot-boost | Sinteticos | 0,7262 / — | Error de calibracion 0,0019 | MIT |
| Naive BT (incluido en el mismo `model.json`) | Bradley-Terry sin exposicion | Sinteticos | 0,7262 / — | Error de calibracion 0,1111 | MIT |
| Reason-aware pairwise (incluido) | Logits por (par, motivo) | Sinteticos | — / 0,7478 | Error de calibracion 0,0063 | MIT |
| Scalar BT on the cycle (incluido) | Bradley-Terry escalar en ciclo | Sinteticos | — / 0,5758 | Error de calibracion 0,2500 | MIT |

Alternativas externas de bibliotecas de ranking o reward modelling (por ejemplo implementaciones generales de Bradley-Terry) comparables en datos y metricas: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos; el propio autor advierte de que no debe usarse para ordenar items o personas reales.
- Las fuerzas estimadas solo estan identificadas respecto a la verdad sintetica utilizada en la generacion; no hay garantia de validez fuera de ese regimen.
- El modelo no procesa texto, imagenes ni audio: la entrada es un par de identificadores de item y, opcionalmente, un motivo.
- En el regimen de ciclo, el Bradley-Terry escalar no puede representar preferencias ciclicas (0,5758 de accuracy); usar un modelo escalar con datos ciclicos produce resultados mal calibrados.
- Si no se registra la posicion mostrada ni el motivo de la eleccion, la correccion no es posible y se incurre en el sesgo documentado (0,1111 de error de calibracion en el ejemplo).
- El cambio de exposicion de entrenamiento (85 % de items debiles mostrados primero) condiciona la magnitud del slot-boost estimado; extrapolar a otros ratios no esta validado.
- Licencia MIT: permite uso comercial y modificacion con atribucion, sin restricciones adicionales documentadas.
- Descargas y likes registrados: 0, lo que indica un artefacto sin validacion externa de la comunidad.
- No hay parametros en safetensors ni GGUF, por lo que no es desplegable en pilas estandar de inferencia de modelos de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nanditatomar/preference-bt-exposure-aware
- Dataset sintetico: https://huggingface.co/datasets/nanditatomar/preference-feedback-synthetic
- Space de demostracion: https://huggingface.co/spaces/nanditatomar/bradley-terry-miscalibration
- Codigo de entrenamiento y reproduccion: https://github.com/cocoraven/bradley-terry-preference-miscalibration
- Perfil del autor: https://huggingface.co/nanditatomar
