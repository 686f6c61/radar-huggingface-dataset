# iba-technology/chronos-2-onnx

## Resumen

`iba-technology/chronos-2-onnx` es una exportación no oficial a ONNX del modelo **Chronos-2** de Amazon (`amazon/chronos-2`), orientado a series temporales y forecasting zero-shot. Lo publica el usuario `iba-technology` y no está producido, revisado ni respaldado por Amazon. El archivo principal, `chronos-2.onnx`, ocupa 481 MB y contiene 119 477 664 parámetros, con fidelidad verificada frente al código PyTorch original (diferencia relativa máxima de 3,5e-06 en 200 series de prueba).

El interés práctico de esta conversión es que permite ejecutar el modelo con ONNX Runtime en CPU o GPU sin depender del stack de PyTorch, algo útil para aplicaciones de escritorio offline y servicios ligeros. La entrada es un contexto de 1024 puntos (los más recientes al final, con NaN para huecos) y la salida son 21 niveles de cuantiles (de 0,01 a 0,99) para un horizonte de 16 pasos.

Esta es la versión "core" de la conversión, con una serie por fila y sin covariables ni agrupaciones (lo que la card denomina "core del modelo"), por lo que no cubre por sí sola las capacidades multivariantes o con variables exógenas del modelo original. La licencia Apache 2.0 y el formato ONNX opset 18 lo hacen fácil de integrar en pipelines productivos sin GPU dedicada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (la card no detalla la arquitectura interna del modelo original; red neuronal de forecasting) |
| Parámetros totales | 119 477 664 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 puntos de la serie temporal (contexto fijo) |
| Tipos de cuantización | no disponible (el archivo es float32; no se indica una versión cuantizada) |
| Idiomas soportados | no aplica (modelo de series temporales) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 18), 481 MB, SHA-256 `f41f2f209bf21a19e5280579f6a7925b9fe1a8f1cacf0486f6c1f6a36422d76c` |

## Arquitectura y entrenamiento

La card no describe la arquitectura interna ni los datos de entrenamiento del modelo original: solo se indica que es un forecasting de series temporales zero-shot de Amazon, con 119 millones de parámetros y el modelo base `amazon/chronos-2`. La conversión exporta únicamente el "core" del modelo, es decir, procesa una serie por fila, sin covariables ni grupos, con un contexto fijo de 1024 puntos y un patch de salida de 16 pasos.

El proceso de exportación no ha reentrenado ni modificado ningún peso. Los cuantiles se ordenan de forma creciente mediante un máximo bajo una máscara triangular, bit a bit equivalente a `cummax`, según la card. La fidelidad se comprobó comparando la salida ONNX Runtime 1.32.0 con la salida del código PyTorch original (PyTorch 2.16.0+cu132) sobre 200 series variadas (random walks, estacionalidad, tendencia, niveles constantes y series con huecos). El script de exportación y verificación está en el repositorio `Onzk/forecast-onnx`.

## Capacidades

- Forecasting zero-shot de series temporales univariantes.
- Predicción probabilística: devuelve 21 niveles de cuantiles (0,01 a 0,99) para los 16 puntos siguientes.
- Manejo de valores faltantes mediante `NaN` en la entrada.
- Contexto fijo de 1024 observaciones recientes por serie.
- Procesamiento por lotes (batch variable).
- Ejecución offline con ONNX Runtime (proveedor CPU o GPU).
- Integración en aplicaciones de escritorio (la card menciona que la usa la aplicación Nelvo DDV).
- No soporta (en esta conversión) covariables ni agrupaciones de series.

## Casos de uso

- **Previsión de demanda en aplicaciones de escritorio offline:** el modelo es usado por Nelvo DDV y se puede embeber en una aplicación de escritorio con ONNX Runtime sin PyTorch ni conexión a la nube; el contexto de 1024 puntos cubre series históricas largas.
- **Predicción de métricas en servicios y pipelines:** integrar el archivo ONNX en un servicio de inferencia para pronosticar latencias, tasas de error o consumo de CPU a partir de los últimos 1024 muestras. La salida en cuantiles permite construir bandas de incertidumbre.
- **Gestión de inventario y planificación de stock:** para un SKU concreto se alimentan las últimas 1024 observaciones de demanda y se obtienen predicciones con intervalos de confianza para los próximos 16 periodos, lo que permite configurar niveles de safety stock.
- **Detección de anomalías basada en pronóstico:** se compara la observación real con los cuantiles de predicción; desviaciones fuera de los intervalos p1-p99 sirven como señal de anomalía en telemetría o sensores.
- **Integración en pipelines CI/CD de evaluación de modelos:** onnxruntime ejecuta la inferencia de forma liviana y reproducible, lo que permite validar la fidelidad de conversiones o monitorizar métricas de sistemas en pipelines automatizados.
- **Dashboard de previsiones para SaaS:** la baja huella de memoria (481 MB float32) y la ejecución con ONNX Runtime permiten servir predicciones desde contenedores sin GPU en escenarios de carga moderada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La única métrica publicada es la de fidelidad de la conversión (no es un benchmark de calidad):

| Medida | Valor |
|---|---|
| Diferencia relativa máxima ONNX vs. PyTorch | 3,5e-06 |
| Diferencia relativa mediana | 3,3e-07 |
| Umbral fijado antes de la medición | 1e-04 |
| Series de prueba | 200 (random walk, estacionalidad, tendencia, constantes, con huecos) |

## Requisitos de hardware

- **VRAM estimada:** el archivo es 481 MB en float32; la memoria de trabajo en CPU o GPU es del orden de 1 GB en función del tamaño de lote, aunque la card no publica cifras.
- **GPU recomendadas:** la card usa `CPUExecutionProvider`, lo que indica que no requiere GPU; no se han publicado recomendaciones específicas.
- **GPU consumer:** cabe en cualquier GPU moderna, con margen sobrado (un cálculo aproximado de menos de 1 GB de VRAM); no se publican datos específicos de RTX o tarjetas consumer.
- **Despliegue:** ONNX Runtime (probado en la versión 1.32.0); la card no menciona soporte directo de vLLM, llama.cpp ni Ollama, que no aplican a este modelo de series temporales.
- **Latencia y throughput:** no publicados.

## Comparativa con modelos similares

No se dispone de comparativas publicadas en la información suministrada. Como alternativas de referencia de la misma familia se pueden considerar `amazon/chronos-2` original y el modelo base `amazon/chronos-2` (misma arquitectura, aunque el detalle de sus parámetros y capacidades no se ha proporcionado):

| Modelo | Formato | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| iba-technology/chronos-2-onnx | ONNX opset 18 | 119 477 664 | 1024 puntos | Apache 2.0 | Conversión no oficial, univariante, sin covariables |
| amazon/chronos-2 | safetensors/pesos originales | 119 477 664 (según la card de la conversión) | no disponible | Apache 2.0 | Modelo original de Amazon; la conversión ONNX no cambia los pesos |

## Limitaciones y advertencias

- La conversión es no oficial: Amazon no la produce, revisa ni respalda; el modelo original es la referencia.
- Solo exporta el "core": una serie por fila, sin covariables ni grupos, con contexto fijo de 1024 y horizonte de 16 pasos; las capacidades multivariantes o con variables exógenas del original no están disponibles aquí.
- La salida se limita a 16 pasos por invocación; horizontes mayores requieren iteración o procesos externos.
- No hay benchmarks de calidad del forecasting en la información disponible; no se pueden comparar métricas reales de acierto (MAPE, MASE, etc.).
- Riesgo de alucinación y sesgos de los modelos de series temporales: no aplica en el sentido habitual, pero las predicciones fuera de la distribución de entrenamiento pueden ser poco fiables.
- Para redistribuir el archivo ONNX hay que conservar los archivos `LICENSE` y `NOTICE` e indicar que se trata de una conversión; la garantía es nula (Apache 2.0, secciones 7 y 8).
- `FLOPs` y latencia no están publicados; hay que medirlos en el entorno de destino.

## Enlaces

- [Hugging Face: iba-technology/chronos-2-onnx](https://huggingface.co/iba-technology/chronos-2-onnx)
- [Modelo original: amazon/chronos-2](https://huggingface.co/amazon/chronos-2)
- [Repositorio de herramientas de conversión: Onzk/forecast-onnx](https://github.com/Onzk/forecast-onnx)
- [Archivo de fidelidad (fidelite.json)](https://huggingface.co/iba-technology/chronos-2-onnx/blob/main/fidelite.json)
- [Licencia Apache 2.0](https://huggingface.co/iba-technology/chronos-2-onnx/blob/main/LICENSE)
- [NOTICE](https://huggingface.co/iba-technology/chronos-2-onnx/blob/main/NOTICE)
