# iba-technology/toto-2.0-22m-onnx

## Resumen

Toto 2.0 22M en formato ONNX es una exportación no oficial del modelo de predicción de series temporales Datadog/Toto-2.0-22m, publicada por iba-technology para su uso con ONNX Runtime. El modelo original, desarrollado por Datadog, es un modelo fundacional de forecasting de series temporales en modo zero-shot, con 21.915.584 parámetros y capacidad de producir predicciones probabilísticas (9 niveles de cuantil del 0.1 al 0.9) sobre un horizonte de 96 pasos a partir de una ventana de contexto de 1024 valores.

La relevancia de esta conversión radica en que permite ejecutar el modelo en entornos sin PyTorch, con un único archivo ONNX de 109 MB compatible con CPU, lo que facilita su integración en aplicaciones de escritorio y servicios ligeros. La conversión se ha validado frente al código PyTorch original sobre 200 series de prueba, con un error relativo máximo de 2.1e-05 (umbral fijado en 1e-04).

No obstante, se trata de un artefacto derivado: no hay pesos reentrenados, no incluye el retorno de la mediana y decodifica el horizonte de 96 pasos en un solo bloque sin caché. Datadog no ha producido, revisado ni avalado este archivo; el modelo original sigue siendo la referencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | modelo de series temporales (basado en transformer; detalles internos de Datadog/Toto-2.0-22m no disponibles en la información) |
| Parámetros totales | 21.915.584 |
| Parámetros activos | no disponible (no es MoE según la información) |
| Longitud de contexto | 1024 valores de serie temporal |
| Horizonte de predicción | 96 pasos |
| Cuantiles de salida | 9 niveles (0.1 a 0.9) |
| Tipos de cuantización | no aplica; exportación en float32 (pesos originales sin modificar en valor) |
| Idiomas soportados | no aplica / no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 18, 109 MB), archivo `toto-2.0-22m.onnx` |
| Librería / runtime | onnx, onnxruntime |
| Tamaño del repositorio | 0.1 GB |
| Modelo base | Datadog/Toto-2.0-22m (commit `685e4ae3e2be8d8998025e53dd98e7fdcb296a89`) |
| SHA-256 del ONNX | `44bfe9232fd7b8e4ccb00caac969ce88a146ccd250f4b31807fa2d3b9217e4e5` |
| Entrada | `context` float32 [lote, 1024]; NaN para valores faltantes o padding a la izquierda |
| Salida | `quantiles` float32 [lote, 9, 96] |

## Arquitectura y entrenamiento

La información disponible no describe en detalle la arquitectura interna del modelo original Datadog/Toto-2.0-22m (no se detalla si usa attention estándar, mecanismos lineales u otras variantes), ni los datos de entrenamiento, el número de tokens de series utilizados, la composición del dataset o si hubo etapas de ajuste tipo RLHF/DPO. Lo que sí se documenta es que el modelo original es un modelo fundacional de forecasting zero-shot con 21.915.584 parámetros. La arquitectura del export ONNX se deriva directamente de `Toto2Model.forecast`.

La conversión exporta `Toto2Model.forecast` para una serie por fila (un canal), con horizonte de 96 pasos decodificado en un único bloque y sin caché ni retorno de la mediana. Algunos nodos `GatherND` y `ScatterND` con índices int32 se convierten a int64 (resultado idéntico). Ningún peso ha sido reentrenado ni modificado en valor. Los niveles de cuantil, la longitud de contexto y el horizonte quedan escritos también en los metadatos del archivo (`nelvo.quantiles`, `nelvo.longueur`, `nelvo.horizon`).

## Capacidades

- Forecasting de series temporales en modo zero-shot, sin entrenamiento específico por serie.
- Predicción probabilística con 9 cuantiles (0.1 a 0.9) sobre 96 pasos futuros.
- Manejo de valores faltantes y series más cortas que la ventana mediante padding con NaN.
- Procesamiento por lotes con tamaño de lote variable.
- Inferencia en CPU mediante ONNX Runtime (`CPUExecutionProvider`) sin dependencias de PyTorch.
- Uso offline en aplicaciones de escritorio (según la model card, es empleado por la aplicación Nelvo DDV).
- Capacidades de tool calling, agentes, visión, audio o multilingüismo: no disponibles (no aplica a un modelo de series temporales).

## Casos de uso

- Predicción de demanda y ventas: el modelo genera bandas de cuantiles a 96 pasos para planificación de inventario, usando series históricas de hasta 1024 puntos y gestionando huecos de datos con NaN.
- Monitorización de métricas de infraestructura: encaja con el origen Datadog del modelo para anticipar picos de CPU, latencia o tráfico en paneles de observabilidad.
- Planificación de capacidad en servicios cloud: proyección de consumo de recursos con intervalos probabilísticos para dimensionar instancias antes de que ocurran saturaciones.
- Gestión energética y predicción de consumo: estimación de curvas de carga con cuantiles para programar producción o compras de energía.
- Mantenimiento predictivo de sensores: forecasting offline en aplicaciones de escritorio (como Nelvo DDV) que leen series de telemetría y avisan de desviaciones antes de que se superen umbrales.
- Pipeline de análisis en entornos sin GPU: al ejecutarse con ONNX Runtime en CPU y tener 109 MB, es adecuado para lotes masivos de series o servicios contenedores ligeros donde no se quiere desplegar PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Tan solo consta la verificación de fidelidad de la conversión frente al código PyTorch original (PyTorch 2.16.0+cu132) con ONNX Runtime 1.32.0 sobre 200 series de prueba variadas (paseo aleatorio, estacionalidad, tendencia, niveles constantes y series con huecos):

| Medida | Valor |
|---|---|
| Error relativo máximo | 2.1e-05 |
| Error relativo mediano | 7.1e-07 |
| Umbral fijado antes de la medición | 1e-04 |

## Requisitos de hardware

- Modelo muy pequeño (21,9 M de parámetros, archivo ONNX de 109 MB en float32); la información no detalla VRAM exacta, pero el tamaño de pesos permite inferencia holgada en cualquier GPU consumo y en CPU.
- GPU recomendadas: no disponibles en la información; por tamaño, cualquier GPU consumer reciente debería ser más que suficiente, y el propio diseño prevé ejecución en CPU.
- Cabe con holgura en consumer GPU y en ejecución puramente de CPU.
- Opciones de despliegue: ONNX Runtime (`CPUExecutionProvider` documentado); vLLM, llama.cpp, Ollama o TGI no están documentados para este artefacto (y no son el utensilio natural para un modelo de forecasting).
- Latencia y throughput estimados: no disponibles.
- Requiere ONNX opset 18 y ONNX Runtime en versión alineada con la verificada (1.32.0).

## Comparativa con modelos similares

La información disponible no incluye modelos comparables de la misma categoría.

| Modelo | Parámetros | Contexto / horizonte | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| iba-technology/toto-2.0-22m-onnx | 21.915.584 | 1024 / 96 | Apache 2.0 | Hugging Face, dominio público; el repositorio de Datadog no está publicado; los Google Sondeos no jerarquizaron | Exportación no oficial validada con error máximo 2.1e-05 |
| Datadog/Toto-2.0-22m | 21.915.584 | 1024 / 96 | Apache 2.0 | Hugging Face, Desconocido | Modelo original de referencia; fuente de esta conversión |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Conversión no oficial: Datadog no ha producido, revisado ni avalado este archivo; el modelo original es la referencia.
- No es un artefacto con pesos reentrenados; la fidelidad medida (2.1e-05) depende de la versión de ONNX Runtime (1.32.0) y de la exportación concreta (`toto-2.0-22m-v1`).
- El export no incluye retorno de la mediana ni caché, y decodifica el horizonte de 96 pasos en un solo bloque, lo que condiciona latencia y consumo de memoria en lotes grandes.
- Entrada fija de 1024 valores por fila; series más largas deben recortarse y las más cortas rellenarse a la izquierda con NaN.
- Un canal por serie: para series multivariantes o con múltiples canales relevantes hay que adaptar el pipeline.
- No se documentan sesgos ni comportamiento multilingüe; el modelo es un predictor numérico de series temporales, no un modelo de lenguaje, y carece de tool calling o agentes.
- Licencia Apache 2.0: si se redistribuye, hay que conservar los archivos `LICENSE` y `NOTICE`, señalar que el archivo ha sido convertido y aceptar la cláusula de "as is" sin garantías (secciones 7 y 8 de la licencia).
- El repositorio no presenta descargas ni likes en el momento de la consulta (0 / 0); el soporte de la comunidad es mínimo.
- Riesgo de comportamiento defectuoso fuera de la distribución de series usada en la validación (200 series de prueba); conviene validar contra datos propios antes de producción.

## Enlaces

- Hugging Face (repositorio de la conversión): https://huggingface.co/iba-technology/toto-2.0-22m-onnx
- Modelo original: https://huggingface.co/Datadog/Toto-2.0-22m
- Repositorio de herramientas de conversión: https://github.com/Onzk/forecast-onnx (herramienta `outils/exporter_toto.py`, versión `toto-2.0-22m-v1`)
- Archivo de fidelidad de la conversión: `fidelite.json` en el repositorio.
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
