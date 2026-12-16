# mifffy/chronos-bolt-small-onnx

## Resumen

Chronos-Bolt small en formato ONNX es una exportación no oficial del modelo de predicción de series temporales `amazon/chronos-bolt-small` de Amazon, realizada por el usuario mifffy. El modelo original es un transformer de tipo T5 encoder-decoder preentrenado específicamente para forecasting de series temporales, y esta versión lo empaqueta en un único grafo ONNX (opset 18) para su despliegue con onnxruntime sin dependencias de PyTorch.

La relevancia de esta exportación radica en la portabilidad: al eliminar la dependencia de PyTorch y consolidar todo el pipeline (escalado, parcheado, token [REG], encoder/decoder T5 y cabeza de cuantiles) en un solo grafo, facilita la integración en entornos de producción ligeros, APIs en lenguajes distintos de Python o despliegues en edge. El repositorio ocupa 0,2 GB y la licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 encoder-decoder (transformer) con parcheado de series y cabeza de cuantiles |
| Parametros totales | No disponible (modelo base: chronos-bolt-small; no se indica cifra exacta) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el grafo admite cualquier longitud de contexto de entrada) |
| Tipos de cuantizacion | No disponible (exportación en float32 según la model card) |
| Idiomas soportados | No aplica (modelo numérico de series temporales) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (un único grafo, opset 18) |

## Arquitectura y entrenamiento

El modelo subyacente, Chronos-Bolt small de Amazon, emplea una arquitectura T5 encoder-decoder adaptada a series temporales: las series de entrada se escalan por la media, se dividen en parches y se procesan junto con un token especial [REG], tras lo cual el decoder genera directamente una distribución de cuantiles. Esta exportación ONNX cubre todo ese pipeline en un único grafo, con entradas `context` (float32, forma [batch, length], con NaN para valores faltantes) y salidas de cuantiles con forma [batch, 9, 64] para los niveles 0,1 a 0,9, en las unidades de la entrada.

La exportación se realizó con `torch.onnx` (exportador TorchScript) desde torch 2.15.0 y chronos-forecasting 3.0.0, y la model card indica que re-exportar produce los mismos bytes (sha256 `7ac77bdaa3d704647231bd2e5d53db65e461ae876745941a5af3e0c6a4d6e82d`). La paridad se verificó en onnxruntime 1.32.0 frente al modelo PyTorch sobre 1.000 contextos reales, con una diferencia absoluta máxima de 1,5e-4 en unidades de la serie y una mediana relativa a la desviación estándar de la serie de 1,7e-7. No se dispone de detalles sobre el dataset de entrenamiento ni sobre el uso de RLHF/DPO en la información proporcionada.

## Capacidades

- Predicción de series temporales (forecasting) probabilístico mediante 9 niveles de cuantiles (0,1 a 0,9) y 64 pasos de horizonte por defecto.
- Manejo de valores faltantes en la entrada mediante NaN en el tensor `context`.
- Escalado automático por la media de la serie, incluido en el grafo.
- Longitud de contexto y tamaño de batch arbitrarios (el grafo no fija dimensiones).
- Ejecución con onnxruntime sin dependencia de PyTorch.
- No soporta generación de texto, código, visión, tool calling ni capacidades de agente: es un modelo exclusivamente numérico de forecasting.

## Casos de uso

- Predicción de demanda en retail: el modelo recibe el histórico de ventas por producto (con NaN para huecos) y devuelve cuantiles de demanda futura, permitiendo planificación de stock con intervalos de confianza.
- Monitorización de infraestructura: forecasting de métricas como uso de CPU, latencia o tráfico para detección temprana de anomalías comparando la observación real con los cuantiles predichos.
- Previsión energética: estimación de consumo o generación renovable a corto plazo con incertidumbre cuantificada, útil para balance de red.
- Despliegue en edge o entornos sin PyTorch: al ser un único grafo ONNX ejecutable con onnxruntime, puede integrarse en servicios en C++, Rust o Java, o en dispositivos con recursos limitados.
- Servicios de forecasting como API: el grafo admite batch y contexto variables, lo que permite servir predicciones para múltiples series en una sola llamada dentro de un microservicio.
- Análisis financiero exploratorio: generación de escenarios probabilísticos a partir de series históricas de precios o indicadores, usando los cuantiles como bandas de escenario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de paridad numérica frente al modelo PyTorch original (diferencia absoluta máxima de 1,5e-4 y mediana relativa de 1,7e-7 sobre 1.000 contextos).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,2 GB, por lo que la inferencia en float32 debería caber holgadamente en GPUs consumer y previsiblemente ejecutarse en CPU.
- GPU recomendadas: no se especifican; por tamaño del modelo, cualquier GPU consumer moderna (RTX 3060 o superior) es suficiente, y también es viable en CPU con onnxruntime.
- Cabe en GPU consumer: sí, con alta probabilidad, dado el tamaño de 0,2 GB del repositorio.
- Opciones de despliegue: onnxruntime (librería declarada), en Python, C++, C#, Java o Rust; también podría convertirse a otros runtimes ONNX compatibles.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| mifffy/chronos-bolt-small-onnx | No disponible (repo 0,2 GB) | Variable (sin límite fijado en el grafo) | Time-series forecasting | Apache-2.0 | ONNX |
| amazon/chronos-bolt-small | No disponible | No disponible | Time-series forecasting | Apache-2.0 | PyTorch (safetensors/bin) |
| Otros modelos de forecasting (p. ej. Chronos-Bolt base/large) | No disponible en la información | No disponible | Time-series forecasting | Apache-2.0 (familia Chronos) | PyTorch |

La diferencia principal frente al modelo base es el formato (ONNX frente a PyTorch) y la ausencia de dependencia de PyTorch en inferencia; el comportamiento numérico es equivalente según la verificación de paridad. No se dispone de datos de benchmarks comparativos en la información proporcionada.

## Limitaciones y advertencias

- Exportación no oficial: no es un release de Amazon; para producción conviene validar la paridad en el propio entorno.
- Modelo exclusivamente numérico: no procesa texto ni otros dominios; no debe usarse para tareas de NLP.
- Riesgo de extrapolación pobre fuera de la distribución de las series de entrenamiento (comportamiento habitual en forecasting; no se detalla en la información disponible).
- Los cuantiles de salida están en las unidades de la entrada; cualquier post-procesado debe tener en cuenta el escalado por la media incluido en el grafo.
- No se especifican sesgos ni limitaciones idiomáticas porque el modelo no opera sobre lenguaje.
- Licencia Apache-2.0: permite uso comercial, pero deben conservarse `LICENSE` y `NOTICE` del repositorio.
- Al ser un repositorio con 0 descargas y 0 likes, no hay evidencia comunitaria de uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mifffy/chronos-bolt-small-onnx
- Modelo base: https://huggingface.co/amazon/chronos-bolt-small
- Librería chronos-forecasting: no disponible en la información proporcionada
- Paper de Chronos: no disponible en la información proporcionada
