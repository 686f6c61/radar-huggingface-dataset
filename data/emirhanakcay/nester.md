# emirhanakcay/nester

## Resumen

NEŞTER (del turco, "bisturí") es una herramienta y paquete de software para predecir los efectos secundarios de una edición de modelo (model editing) sobre modelos de lenguaje. Desarrollada por emirhanakcay, responde a una pregunta concreta: cuando se corrige una respuesta errónea mediante LoRA, ¿qué otras respuestas cambian de forma no deseada? El paquete incluye código, una tabla de predicciones congelada y frases de control en cinco idiomas (inglés, turco, húngaro, finés y español).

La propuesta se basa en un proceso gaussiano ajustado con 2.899 observaciones procedentes de 123 ediciones sobre 13 familias de modelos. Para cada grupo de frases se toman ocho medidas del modelo sin editar y, tras 20 pasos de ensayo, se actualiza la predicción con los cambios observados. El informe devuelve el cambio esperado en errores por cada 100 frases, intervalos de predicción del 80 % y del 95 % y la probabilidad de un aumento de al menos 5 puntos.

Es relevante porque cuantifica un problema poco tratado en la literatura de edición de modelos: el daño colateral de una corrección. Además, lo hace con coste energético bajo (el pronóstico sin pasos de entrenamiento consume el 2,5 % de la energía GPU de una edición sin protección) y con validación preinscrita sobre 18 modelos que la herramienta no había visto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo de lenguaje: es un paquete de software (herramienta de model editing) que aplica LoRA sobre modelos existentes y usa un proceso gaussiano como predictor |
| Parametros totales | No disponible (no aplica al paquete; opera sobre modelos de terceros de hasta 5.000 millones de parametros) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles, turco, hungaro, fines y espanol |
| Licencia | MIT |
| Formato de pesos | El paquete no incluye pesos de modelo (descarga los del modelo elegido en el primer uso); los adaptadores generados se escriben en formato PEFT/LoRA |

## Arquitectura y entrenamiento

NEŞTER no es una red neuronal entrenada de extremo a extremo, sino un sistema compuesto por dos piezas. La primera es un procedimiento de edición basado en LoRA (rango 4, como máximo 160 pasos) que modifica reglas gramaticales concretas de un modelo de lenguaje sin reentrenarlo. La segunda es un predictor: un proceso gaussiano ajustado con 2.899 observaciones obtenidas de 123 ediciones realizadas sobre 13 familias de modelos distintas.

El flujo de trabajo parte de ocho medidas del modelo sin editar por cada grupo de frases (tasa de error, diferencia de puntuación entre las dos respuestas candidatas y fracción de respuestas que cambiarían ante una pequeña variación de puntuación). Tras 20 pasos de ensayo se actualiza la predicción con la evolución de esas medidas. La herramienta añade entonces intervalos de predicción del 80 % y del 95 % y la probabilidad de que los errores aumenten al menos 5 puntos; si esa probabilidad llega al 20 % o más, se activa la protección. Las reglas evaluadas son seis reglas grammaticales en cinco idiomas, medidas sobre palabras inventadas.

## Capacidades

- Diagnóstico (`teshis`): identifica qué regla gramatical está rota en un modelo dado.
- Pronóstico (`ongor`): predice el efecto de aplicar una corrección sobre otras reglas, con la opción `--sifir` para obtener un pronóstico sin ningún paso de entrenamiento.
- Corrección (`duzelt`): aplica la edición con LoRA y genera un informe en HTML y Markdown, un registro JSON y un adaptador en formato PEFT.
- Protección automática de reglas en riesgo: cuando la probabilidad de empeorar un grupo supera el 20 %, activa salvaguardas.
- Limitación del alcance: la opción `--kapsam bicim` restringe la edición a una única forma gramatical, y `--yon ters` enseña deliberadamente la respuesta incorrecta.
- Soporte de modo sin modelo local: el pronóstico con tabla congelada y la ejecución sobre tarjetas NVIDIA, Apple Silicon y CPU (lentamente).
- Interfaz en la nube mediante una demo en Hugging Face Spaces.
- Idiomas de trabajo: inglés, turco, húngaro, finés y español, tanto en las reglas como en las frases de control y en los informes.

## Casos de uso

- Auditoría de ediciones antes de desplegarlas: antes de aplicar una corrección a un modelo mediante LoRA, el modo `ongor --sifir` estima el impacto sobre el resto de reglas sin gastar apenas GPU, lo que permite descartar ediciones con riesgo de daño colateral.
- Detección de reglas en riesgo de degradación: la probabilidad de aumento de errores por encima de 5 puntos en un 20 % de los casos se usa como umbral para bloquear o reformular una edición antes de que afecte a otros grupos de frases.
- Mantenimiento de modelos multilingües: con reglas y frases de control en cinco idiomas, la herramienta permite corregir una regla gramatical en español (por ejemplo, la concordancia `bajo/baja`) y observar el efecto que tiene sobre adjetivos en otros idiomas del mismo modelo.
- Investigación reproducible en model editing: la herramienta registra cada ejecución en un informe HTML/Markdown y en un JSON con estimaciones e intervalos, lo que facilita la comparación entre métodos de edición y modelos.
- Evaluación de riesgo de ediciones basadas en LoRA: el procedimiento está diseñado para adaptadores de rango 4 con un máximo de 160 pasos, de modo que se puede usar como control de calidad en pipelines de adaptación desplegados en producción.
- Optimización energética en despliegue: el pronóstico de cero pasos consume el 2,5 % de la energía GPU de una edición con evaluación completa y el ensayo de 20 pasos el 25,1 %, lo que permite filtros de calidad con coste reducido en entornos con GPU limitada.
- Validación de adaptadores antes de su publicación: permite comparar el error de la edición sobre la forma enseñada respecto al resto de formas, comprobando si el efecto se ha propagado a donde no debía.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 18 modelos que la herramienta no había visto. De 89 ejecuciones, 86 cumplieron los criterios de inclusión preinscritos. Un punto equivale a un error más o uno menos por cada 100 frases.

| Medida | Resultado |
|---|---|
| Error de pronóstico tras 20 pasos de ensayo | 6,2 puntos (la media del grupo: 11,5 puntos; el ensayo fue mejor en 18 de 18 modelos) |
| Error de pronóstico sin entrenamiento | 8,4 puntos (mejor que la media en 15 de 18 modelos) |
| Cobertura del intervalo del 95 % | 87 %, por debajo del objetivo del 88 % |
| Reparación de errores reales | Tasa de error de 31,7 % a 0,3 % en la forma enseñada; en otras formas, caída de 14,5 puntos (intervalo 11,6-17,4) |
| Protección de reglas en riesgo durante ediciones inversas | Errores +16,2 puntos sin protección y −7,8 puntos con protección |
| Efectos secundarios de reparaciones | En el 0,8 % de los grupos, los errores aumentaron al menos 5 puntos |
| Energía GPU respecto a una edición con evaluación sin protección | Pronóstico de cero pasos: 2,5 %; ensayo de 20 pasos: 25,1 % |
| Restricción de un cambio a una sola forma | En otras formas, los errores subieron 73,7 puntos sin protección; con NEŞTER, −0,4 puntos |
| Procedimiento completo frente a una edición única | 1,11 veces la energía GPU de una edición con evaluación sin protección |

En reparaciones ordinarias, el error correspondiente fue de 2,5 puntos con ensayo y 2,8 puntos con la media del grupo; el intervalo de esa diferencia incluye el cero. Un modelo lineal entrenado con los mismos 20 pasos de datos obtuvo 5,2 puntos frente a los 6,2 de NEŞTER; sin entrenamiento, 8,4 puntos frente a 8,8 de la media histórica del mismo par de reglas. Ninguna de las dos diferencias resultó concluyente.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; depende del modelo de lenguaje sobre el que se opera, que puede llegar hasta 5.000 millones de parámetros según el alcance declarado. El ejemplo de la model card usa Qwen/Qwen3-0.6B-Base, que cabe en cualquier GPU de consumo con cuantización moderada.
- GPU recomendadas: NVIDIA con soporte de PyTorch para el flujo completo, Apple Silicon mediante backend compatible y CPU (funcionamiento lento).
- GPU de consumo: sí, cabe en GPU consumer siempre que el modelo base elegido entre en la VRAM de la tarjeta; para modelos de 5.000 millones de parámetros se necesita una tarjeta con al menos 12 GB en FP16 o 8 GB en 4 bits.
- Opciones de despliegue: instalación del paquete con `pip install -e ".[llm]"`, ejecución de los comandos `python -m nester.tool teshis`, `ongor` y `duzelt`, uso desde Python con `nester.tool.akis` y `nester.tool.yukle`, y descarga de pesos con `hf download`.
- Latencia y throughput: no disponible como cifras absolutas; sí se informa el consumo energético relativo (2,5 % y 25,1 % de la energía GPU de una edición con evaluación sin protección) y que el pronóstico sin entrenamiento no requiere pasos de ajuste.

## Comparativa con modelos similares

| Herramienta | Qué hace | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| NEŞTER | Pronostica efectos secundarios de una edición LoRA y protege reglas en riesgo | Proceso gaussiano sobre medidas del modelo no editado y 20 pasos de ensayo | MIT | Paquete Python, Space en Hugging Face y dataset de mediciones |
| Edición LoRA directa sin predicción | Corrige una regla con LoRA | Ajuste supervisado sobre pares de respuesta | Según el modelo base | Ampliamente disponible |
| Métodos de model editing (ROME, MEMIT y similares) | Editan hechos en pesos del modelo | Edición directa de capas | Según implementación | Repositorios de investigación |

El dato más cercano a una comparativa interna es el del modelo lineal con los mismos 20 pasos de datos: 5,2 puntos de error frente a los 6,2 de NEŞTER en ediciones inversas, diferencia no concluyente. No se dispone de comparativas publicadas frente a otras herramientas de predicción de efectos secundarios.

## Limitaciones y advertencias

- Vigila únicamente seis reglas gramaticales en cinco idiomas, medidas sobre palabras inventadas; no dice nada sobre hechos, opiniones o seguridad.
- Solo está probado con una receta de edición: LoRA, rango 4 y como máximo 160 pasos, y con modelos de hasta 5.000 millones de parámetros. Otros métodos y modelos mayores no están evaluados.
- El daño más grave se subestima: seis grupos que perdieron 60 puntos o más habían sido pronosticados con una pérdida de unos 36 puntos; eso sí, la herramienta señaló y protegió los seis.
- En reparaciones, donde los efectos son pequeños, el pronóstico no mejora la media simple de grupos similares.
- La cobertura del intervalo del 95 % fue del 87 %, por debajo del objetivo declarado del 88 %, por lo que los intervalos pueden ser demasiado estrechos.
- El procedimiento completo consume 1,11 veces la energía GPU de una edición sin protección, un coste que debe valorarse en entornos con límites energéticos.
- Los comandos y los informes están en turco, lo que puede suponer una barrera de uso para equipos hispanohablantes o angloparlantes.
- La regla de seguridad y sesgos propia de los modelos de lenguaje subyacentes no se evalúa en esta herramienta; cualquier sesgo del modelo base persiste tras la edición.
- El proyecto tiene 0 descargas y 2 likes en el momento de la consulta, con un tamaño de repositorio de 0,0 GB: la adopción en producción es todavía muy reducida.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/emirhanakcay/nester)
- [Demo en Hugging Face Spaces](https://huggingface.co/spaces/emirhanakcay/nester)
- [Repositorio de código y estudio completo](https://github.com/emirhanakcay001-ai/nester)
- [Dataset de mediciones](https://huggingface.co/datasets/emirhanakcay/nester-results)
- [Modelo reparado con NEŞTER (Qwen3-0.6B-Base-nester-es-gender)](https://huggingface.co/emirhanakcay/Qwen3-0.6B-Base-nester-es-gender)
- [Vídeo de presentación](https://youtu.be/CjfL27LStYc)
- [Documentación de verificación y reproducción de la comparativa](https://github.com/emirhanakcay001-ai/nester/blob/main/docs/verification.md#reproducing-the-comparison)
