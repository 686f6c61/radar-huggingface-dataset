# dClimate/persistence-1deg

## Resumen

Persistence, 1 degree es un modelo de referencia meteorologico desarrollado por dClimate que implementa una prediccion de persistencia: mantiene constante el analisis mas reciente en cada hora de plazo, sobre una rejilla global de 1 grado (181 x 360, de polo a polo inclusive, longitud 0-360). No es un modelo de aprendizaje automatico en el sentido convencional, sino un artefacto de evaluacion que sirve como linea base de habilidad predictiva.

El modelo toma como entrada un analisis de 0,25 grados y selecciona los puntos colocados de la rejilla de 1 grado, que es un subconjunto estricto de aquella, sin interpolar ni inventar valores. La salida es `temperature_2m` en Kelvin con forma `(lead, lat, lon)` en pasos de 6 horas hasta +168 horas (7 dias de plazo).

Su relevancia es metodologica: la persistencia es la prediccion de referencia estandar en meteorologia, trivial de calcular y con una curva de error conocida de antemano (pequena a plazos cortos y creciente de forma sostenida). Esto la convierte en un suelo de habilidad frente al que medir modelos de prediccion meteorologica mas complejos y en una comprobacion de que una tuberia de puntuacion funciona correctamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal; regla de persistencia (copia del analisis mas reciente) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (plazo de prediccion de 6 horas a +168 horas) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible (no aplica; salida numerica) |
| Licencia | MIT |
| Formato de pesos | no disponible (incluye `predict.py` y `earthboi.yaml`; sin pesos) |

## Arquitectura y entrenamiento

No hay arquitectura neuronal ni entrenamiento. El "modelo" es una regla determinista: en cada hora de plazo se repite el valor del analisis de entrada correspondiente al punto de rejilla colocado. La entrada es un analisis de 0,25 grados y la salida se evalua sobre una rejilla global de 1 grado (181 x 360), que es un subconjunto estricto de la de entrada, por lo que la seleccion de puntos colocados no requiere interpolacion y no se generan valores sinteticos.

La innovacion tecnica, en sentido inverso, es la ausencia de ella: la utilidad del artefacto reside en su simplicidad y en que su curva de error es conocida a priori. El repositorio incluye `predict.py` con la funcion `run(inputs, declaration, init_time)` y `earthboi.yaml`, la declaracion que fija variables, horas de plazo y rejilla.

## Capacidades

- Prediccion de persistencia de `temperature_2m` en Kelvin sobre rejilla global de 1 grado.
- Salida con forma `(lead, lat, lon)` en pasos de 6 horas hasta +168 horas.
- Seleccion de puntos colocados de un analisis de 0,25 grados sin interpolacion.
- Linea base de habilidad para evaluar modelos de prediccion meteorologica.
- Comprobacion de integridad de tuberias de puntuacion (scoring).
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues.

## Casos de uso

- Linea base de habilidad en evaluacion de modelos meteorologicos: se compara el error de un modelo candidato con el de persistencia a cada plazo; si el candidato no supera esta referencia a plazos cortos, la tuberia o el modelo presentan un problema.
- Verificacion de tuberias de puntuacion: al conocer de antemano la curva de error de persistencia, un resultado anormalmente bajo o alto delata fallos en el calculo de metricas o en el alineamiento temporal.
- Pruebas de integracion de un pipeline de prediccion: el contrato de entrada (analisis 0,25 grados) y salida (rejilla 1 grado, 6 horas a +168 horas) permite validar el formato y las dimensiones antes de conectar modelos reales.
- Docencia y demostracion de conceptos de verificacion: ilustra de forma directa la diferencia entre error de persistencia y habilidad de un modelo fisico o de aprendizaje automatico.
- Referencia en estudios de atribucion de mejora: cuantifica cuanto aporta un modelo sobre la inercia del sistema en cada plazo de 6 horas.
- Deteccion de regresiones en produccion: si el error relativo frente a persistencia empeora tras un despliegue, se detecta sin necesidad de un modelo de comparacion adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; no hay pesos ni inferencia neuronal.
- GPU: no requiere GPU; la seleccion de puntos colocados es una operacion de indexado.
- GPU de consumo: no aplica.
- Despliegue: ejecucion directa del script `predict.py` en CPU; no requiere vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; por la naturaleza de la operacion (indexado sobre rejilla de 181 x 360) cabe esperar coste despreciable, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Rejilla | Plazo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dClimate/persistence-1deg | Persistencia | 1 grado (181 x 360) | 6 h a +168 h | MIT | Hugging Face |
| Alternativas de referencia meteorologica | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos de persistencia o lineas base comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- No es un modelo predictivo con habilidad real: su error crece de forma sostenida con el plazo y no captura evolucion atmosferica.
- Solo produce `temperature_2m`; no cubre otras variables meteorologicas.
- Solo acepta analisis de 0,25 grados y evalua sobre rejilla de 1 grado; no hay soporte para otras resoluciones en la informacion disponible.
- No hay datos sobre sesgos, alucinacion o comportamiento fuera de dominio porque no genera texto ni contenido abierto.
- Licencia MIT, que permite uso comercial y modificacion; conviene conservar el aviso de copyright.
- En produccion debe tratarse como referencia de evaluacion, no como sustituto de un modelo fisico o de aprendizaje automatico.

## Enlaces

- Hugging Face: https://huggingface.co/dClimate/persistence-1deg
- Repositorio del autor: no disponible
- Paper: no disponible
- Blog o demo: no disponible
