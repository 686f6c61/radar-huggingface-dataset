# Giuliocc/windtunnel-response-cross-wave

## Resumen

`Giuliocc/windtunnel-response-cross-wave` es un modelo estadistico de regresion logistica calibrada publicado por el autor Giuliocc dentro del proyecto TACITUS, orientado a la investigacion de encuestas (survey research). No es un modelo de lenguaje: se trata de un artefacto predictivo que estima la distribucion de respuestas a preguntas de encuesta a partir de datos de olas previas, con soporte explicito de abstencion cuando la pregunta, el instrumento o la celda de poblacion no estan soportados.

El modelo se distribuye con pesos serializados en JSON (`research-model.json`), un runner en Python de biblioteca estandar (`predict_cross_wave.py`) y un runtime con verificacion de integridad por SHA-256 (`runtime.py`, `runtime-manifest.json`). Su rol declarado en el proyecto es `research-baseline`, es decir, linea base de investigacion, no un componente listo para produccion. La licencia es Apache 2.0 y el unico idioma declarado es ingles.

Su relevancia actual es metodologica: documenta de forma explicita los limites de validez (no sirve para forecasting de preguntas no vistas, no admite inferencia causal ni afirmaciones de muestreo probabilistico) y bloquea la promocion de pesos de reemplazo mediante una puerta de calificacion (`expansion-release-qualification.json`). Es un ejemplo de publicacion reproducible con recibos de inferencia y control de versiones por commit inmutable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica calibrada (modelo estadistico, no red neuronal) |
| Parametros totales | No disponible (pesos en `research-model.json`, numero de coeficientes no publicado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje; entrada estructurada por pregunta e instrumento) |
| Tipos de cuantizacion | No aplica (pesos en JSON; no hay cuantizacion) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | JSON (`research-model.json`) con manifiesto de integridad SHA-256 |

## Arquitectura y entrenamiento

El modelo es una regresion logistica calibrada entrenada sobre el dataset `Giuliocc/windtunnel-ces-cross-wave`, que contiene respuestas de encuesta de tipo CES (Comparative Election Study) en formato cross-wave. La model card no documenta el numero de tokens ni de filas de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de ajuste adicionales mas alla de la calibracion de probabilidades.

Existen dos modos de inferencia: un modo historico y un modo calibrado con etiquetas de desarrollo de 2024 (activado con `--calibrated`). La model card advierte explicitamente que el modo asistido por etiquetas no debe interpretarse como un pronostico, porque utiliza etiquetas objetivo de desarrollo. La evaluacion ampliada (`expansion-evaluation.json`) anade ocho pares de items historicos exactos repartidos en tres familias, de las cuales solo una es completamente nueva respecto a la version 1; la comparacion numerica mejora respecto a la marginal de 2022, pero la puerta de calificacion bloquea el reemplazo de pesos porque el criterio predeclarado de nueva familia es ambiguo. Los pesos originales permanecen sin cambios.

## Capacidades

- Prediccion de distribucion de respuestas por opcion (salida indexada por ID de opcion) para preguntas de encuesta soportadas.
- Dos modos de inferencia: historico y calibrado con etiquetas de desarrollo de 2024.
- Abstencion explicita (`abstained`) con motivo especifico y prediccion nula ante preguntas desconocidas, instrumentos modificados o celdas de poblacion no soportadas.
- Inferencia por lotes (`--batch`) con recibos por fila que registran linea de entrada, request ID, benchmark, checksum del modelo, identificador del split de test congelado y resultado.
- Verificacion de integridad por SHA-256 del modelo antes de escribir resultados; un checksum incorrecto aborta la ejecucion.
- Replay local verificado mediante `runtime.py`, `runtime-manifest.json` y `example-request.json`.
- No soporta generacion de texto, codigo, matematicas, vision, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Linea base de investigacion en encuestas: usar el modo historico para comparar predicciones de distribucion de respuestas frente a la marginal de 2022 en items ya observados, con recibos trazables por fila.
- Validacion de calibracion: ejecutar el modo `--calibrated` sobre el split de desarrollo de 2024 para medir la mejora de calibracion respecto al modo historico, sin interpretar el resultado como pronostico.
- Auditoria de reproducibilidad: reejecutar `predict_cross_wave.py` con el `MODEL_SHA256` del manifiesto para verificar que los bytes de peso producen exactamente los mismos recibos.
- Control de calidad de instrumentos: detectar cambios de instrumento o preguntas no soportadas mediante las respuestas `abstained`, integrandolo en un pipeline de validacion previa al analisis.
- Experimentos de generalizacion entre familias de items: emplear `expansion-evaluation.json` y `expansion-instrument-crosswalk.json` para estudiar la transferencia entre familias, sabiendo que solo una familia es nueva respecto a la version 1.
- Integracion en pipelines de investigacion reproducible: cargar el modelo con `snapshot_download` fijando el commit `c6b2600bde90eb96dd48fa6e451c6921d1b1eb92` y consumir la funcion `predict` del runtime en un entorno Python 3.10+ sin dependencias externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una comparacion numerica frente a la marginal de 2022 en el archivo `expansion-evaluation.json`, pero no se proporcionan cifras concretas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo es una regresion logistica en JSON y se ejecuta en CPU.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier equipo consumer: si, incluido un portatil basico, siempre que disponga de Python 3.10 o superior.
- Opciones de despliegue: ejecucion directa con `predict_cross_wave.py` (biblioteca estandar de Python 3.10+) o mediante `runtime.py` con `predict(path, request)`. No hay soporte para vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el coste dominante es la lectura del JSON de pesos y la verificacion SHA-256 en modo lote.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoria (regresion logistica calibrada para respuesta de encuestas) en la informacion disponible.

## Limitaciones y advertencias

- Prohibido su uso para promocionar pesos de reemplazo: la puerta de calificacion de nueva familia esta bloqueada.
- No admite afirmaciones de forecasting sobre preguntas no vistas ni olas futuras.
- El modo asistido por etiquetas (`--calibrated`) utiliza etiquetas objetivo de desarrollo y no debe tratarse como pronostico.
- No generaliza a nivel de familia a partir de la expansion de ocho items, que esta sesgada hacia ideologia.
- No permite afirmaciones de muestreo probabilistico ni causales a partir de reconstrucciones de panel opt-in.
- La evaluacion ampliada expuso etiquetas objetivo mediante resultados publicos historicos y un diagnostico de encoder separado; no se reclama validacion fresca ni prospectiva.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de interpretar las probabilidades de opcion como estimaciones poblacionales validas cuando no lo son.
- Cobertura limitada: solo ingles, solo preguntas, instrumentos y celdas de poblacion soportados; el resto devuelve `abstained` o `error`.
- En modo lote, los codigos de salida son 0 (exito), 1 (algun error o abstencion) y 2 (error de invocacion, fichero o verificacion del modelo); los consumidores deben gestionarlos explicitamente.
- Licencia Apache 2.0: permite uso comercial, pero las restricciones metodologicas de la model card siguen aplicando como advertencias de validez cientifica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Giuliocc/windtunnel-response-cross-wave
- Dataset de benchmark: https://huggingface.co/datasets/Giuliocc/windtunnel-ces-cross-wave
- Aplicacion Wind Tunnel: https://windtunnel.tacitus.me/research/response-lab
- Coleccion Wind Tunnel: https://huggingface.co/collections/Giuliocc/wind-tunnel-population-responses-and-human-validation-6b09e8b46000e7910fd4cb4e
- Metodos de modelos y datos TACITUS: https://huggingface.co/datasets/Giuliocc/doxa-methods
