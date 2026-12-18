# amazon/chronos-3-synth-mini

## Resumen

Chronos-3-Synth (Mini) es una variante del modelo fundacional de prediccion de series temporales Chronos-3 (Mini) desarrollado por Amazon. Su particularidad es que ha sido entrenado exclusivamente con datos sinteticos, sin emplear ningun conjunto de datos del mundo real, lo que lo convierte en una alternativa interesante para evaluar la viabilidad de modelos de forecasting entrenados en regimen puramente sintetico.

El modelo pertenece a la familia Chronos-3, una coleccion de modelos fundacionales para series temporales publicada por Amazon bajo licencia Apache 2.0. Con aproximadamente 46,4 millones de parametros y un repositorio de solo 0,1 GB, es la variante mas ligera junto con la tiny, lo que facilita su despliegue en entornos con recursos limitados. Su relevancia actual radica en que demuestra que un modelo entrenado solo con datos sinteticos puede acercarse notablemente al rendimiento de su equivalente entrenado con datos reales y sinteticos, con diferencias de entre 0,5 y 1,0 puntos porcentuales en las metricas evaluadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 46.430.990 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numerico de series temporales) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo, mas alla de identificarlo como un modelo fundacional de prediccion de series temporales dentro de la familia Chronos-3. No se especifica si emplea un transformer, un SSM o una arquitectura hibrida, ni se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset sintetico o si se aplicaron tecnicas de RLHF o DPO.

El aspecto diferencial de esta variante es su regimen de entrenamiento: a diferencia de Chronos-3 (Mini), que se entreno con datos reales y sinteticos combinados, Chronos-3-Synth (Mini) se entreno unicamente con datos sinteticos. La model card remite a la ficha de `amazon/chronos-3-mini` y a la coleccion Chronos-3 para obtener detalles adicionales sobre el metodo de entrenamiento y la arquitectura, que no se incluyen en esta ficha.

## Capacidades

- Prediccion probabilistica de series temporales (forecasting), con metricas de habilidad probabilistica como SQL y WQL.
- Prediccion puntual (point forecasting), evaluada con la metrica MASE.
- Generacion de pronosticos en multiples horizontes temporales, segun la evaluacion en los benchmarks fev-bench, GIFT-Eval y TIME.
- Modelo fundacional preentrenado, orientado a su uso directo o como base para ajuste fino.
- No dispone de capacidades de generacion de texto, codigo, vision, audio, tool calling ni razonamiento multi-paso, al tratarse de un modelo especializado en series temporales.
- No se ha documentado soporte multilingue ni de agentes.

## Casos de uso

- Prediccion de demanda en retail: el modelo puede generar pronosticos probabilisticos de ventas por producto y tienda a partir de series historicas, permitiendo planificar inventario con intervalos de confianza en lugar de estimaciones puntuales.
- Gestion de energia y prevision de carga: util para estimar la demanda electrica horaria o diaria en redes de distribucion, donde el caracter probabilistico del modelo ayuda a dimensionar reservas y margenes de seguridad.
- Monitorizacion de infraestructura y capacidad: aplicable a series de metricas operativas (uso de CPU, latencia, trafico) para anticipar saturaciones y disparar alertas antes de que ocurran incidentes.
- Planificacion financiera y presupuestaria: prediccion de flujos de caja o ingresos mensuales a partir de series historicas, con evaluacion de escenarios mediante la distribucion de pronosticos.
- Investigacion sobre entrenamiento sintetico: al estar entrenado solo con datos sinteticos, sirve como referencia para estudiar la brecha de rendimiento frente a modelos entrenados con datos reales, comparando directamente con `chronos-3-mini` en los mismos benchmarks.
- Despliegue en entornos con recursos limitados: con 46,4 millones de parametros y un repositorio de 0,1 GB, el modelo puede ejecutarse en CPU o en GPU de gama baja para tareas de forecasting en produccion o en prototipos.
- Evaluacion comparativa de modelos de series temporales: util como linea base ligera en pipelines de evaluacion interna con fev-bench, GIFT-Eval o TIME.

## Benchmarks y rendimiento

Habilidad de pronostico probabilistico (en % relativo a la linea base Seasonal Naive; mayor es mejor), con SQL en fev-bench y WQL en GIFT-Eval y TIME:

| Modelo | fev-bench | GIFT-Eval | TIME |
|---|---|---|---|
| `chronos-3-synth-mini` | 50.2 | 54.3 | 46.4 |
| `chronos-3-mini` | 51.2 | 55.0 | 46.9 |
| Delta (synth - real) | -1.0 | -0.7 | -0.5 |

Habilidad de pronostico puntual (MASE, %), todas las tallas de la variante sintetica:

| Modelo | fev-bench | GIFT-Eval | TIME |
|---|---|---|---|
| `chronos-3-synth-large` | 41.5 (-1.5) | 35.3 (-1.0) | 37.9 (-0.5) |
| `chronos-3-synth-base` | 41.2 (-1.4) | 35.3 (-0.3) | 37.6 (-0.5) |
| `chronos-3-synth-small` | 40.7 (-1.2) | 34.4 (-0.5) | 37.5 (-0.2) |
| `chronos-3-synth-mini` | 39.3 (-1.0) | 32.7 (-0.8) | 36.5 (-0.2) |
| `chronos-3-synth-tiny` | 38.6 (-0.2) | 31.7 (-0.6) | 35.4 (-0.2) |

Habilidad probabilistica del resto de tallas sinteticas (delta frente a Chronos-3 de la misma talla):

| Modelo | fev-bench | GIFT-Eval | TIME |
|---|---|---|---|
| `chronos-3-synth-large` | 52.2 (-1.3) | 56.3 (-0.7) | 47.6 (-0.7) |
| `chronos-3-synth-base` | 51.9 (-1.2) | 56.1 (-0.4) | 47.4 (-0.7) |
| `chronos-3-synth-small` | 51.4 (-1.2) | 55.4 (-0.5) | 47.5 (-0.3) |
| `chronos-3-synth-mini` | 50.2 (-1.0) | 54.3 (-0.7) | 46.4 (-0.5) |
| `chronos-3-synth-tiny` | 49.6 (-0.3) | 53.5 (-0.4) | 45.5 (-0.4) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 46,4 millones de parametros en safetensors y un repositorio de 0,1 GB, la huella en memoria es muy reducida y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, el modelo es ejecutable en GPU de gama baja, en CPU y en entornos embebidos.
- Cabe en GPU consumer: si, por el reducido numero de parametros.
- Opciones de despliegue: la libreria oficial es `chronos-forecasting`; no se han documentado en la informacion proporcionada integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (fev-bench / GIFT-Eval / TIME, skill probabilistico) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `chronos-3-synth-mini` | 46.430.990 | no disponible | 50.2 / 54.3 / 46.4 | Apache 2.0 | Hugging Face (amazon) |
| `chronos-3-mini` | no disponible en esta ficha | no disponible | 51.2 / 55.0 / 46.9 | Apache 2.0 | Hugging Face (amazon) |
| `chronos-3-synth-tiny` | no disponible en esta ficha | no disponible | 49.6 / 53.5 / 45.5 | Apache 2.0 | Hugging Face (amazon) |
| `chronos-3-synth-small` | no disponible en esta ficha | no disponible | 51.4 / 55.4 / 47.5 | Apache 2.0 | Hugging Face (amazon) |

## Limitaciones y advertencias

- El modelo se ha entrenado exclusivamente con datos sinteticos, por lo que puede presentar un comportamiento distinto al de modelos entrenados con datos reales en dominios con patrones especificos no representados en la distribucion sintetica.
- La brecha de rendimiento frente a Chronos-3 (Mini) es pequena pero consistente: entre 0,5 y 1,0 puntos porcentuales en habilidad probabilistica y entre 0,2 y 1,0 puntos en habilidad puntual, segun el benchmark.
- No se dispone de informacion sobre sesgos, riesgos de alucinacion en el sentido de pronosticos fuera de distribucion, ni sobre el rango de longitudes de contexto o frecuencias soportadas.
- La licencia Apache 2.0 permite uso comercial con atribucion, pero deben revisarse las condiciones de la coleccion Chronos-3 y de la libreria `chronos-forecasting`.
- No se han documentado en la informacion disponible los requisitos de hardware, la latencia ni las opciones de cuantizacion, lo que obliga a validar el despliegue en produccion con pruebas propias.
- Los datos de descargas y likes son 0 en el momento de la consulta, lo que sugiere un modelo recien publicado y con poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/amazon/chronos-3-synth-mini
- Modelo de referencia: https://huggingface.co/amazon/chronos-3-mini
- Coleccion Chronos-3: https://huggingface.co/collections/amazon/chronos-3-models
- Libreria chronos-forecasting: no disponible como enlace directo en la informacion proporcionada
