# iba-technology/chronos-3-tiny-onnx

## Resumen

chronos-3-tiny-onnx es una exportación no oficial a ONNX del modelo de series temporales amazon/chronos-3-tiny, publicado por Amazon bajo licencia Apache 2.0. Lo produce el usuario iba-technology y está pensado para ejecutar predicción zero-shot de series temporales en local con ONNX Runtime, sin depender de PyTorch ni de servicios en la nube. Amazon no ha revisado ni respaldado esta conversión: el modelo original sigue siendo la referencia.

El artefacto es un único fichero de 70 MB con 24.742.254 parámetros que encapsula el codificador del modelo. La entrada es un contexto fijo de 1024 valores (los más recientes al final, con NaN para valores ausentes o relleno a la izquierda) y la salida son 103 niveles de cuantiles (de 0,001 a 0,999) para un horizonte de 16 pasos. Está orientado a su uso dentro de la aplicación de escritorio Nelvo DDV, que lo ejecuta en modo offline.

Su relevancia práctica reside en que permite pronóstico probabilístico zero-shot en CPU con un modelo pequeño y sin covariables, grupos ni texto, lo que simplifica el despliegue en entornos con recursos limitados. La fidelidad frente al código PyTorch original está verificada: discrepancia relativa máxima de 3,0e-06 sobre 200 series de prueba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder para predicción de series temporales (según modelo base Amazon Chronos-3); detalles internos no disponibles |
| Parametros totales | 24.742.254 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 1024 valores de serie temporal (contexto fijo en esta exportación) |
| Tipos de cuantizacion | No documentado como tal; el fichero ONNX almacena los pesos tal como el modelo base, sin cuantización adicional (opset 18) |
| Idiomas soportados | No disponible (modelo numérico de series temporales; no aplica idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`chronos-3-tiny.onnx`, 70 MB, opset 18); el original es `model.safetensors` |
| Entrada | `context` float32 [lote, 1024]; los 1024 valores más recientes, el último al final; NaN para valores ausentes o relleno izquierdo |
| Salida | `quantiles` float32 [lote, 103, 16]; 103 niveles de cuantil (0,001–0,999) para 16 pasos futuros |
| Lote | Variable |
| Metadatos | `nelvo.quantiles`, `nelvo.longueur`, `nelvo.horizon` incluidos en el fichero |
| SHA-256 del ONNX | 99e9f29c386b5b358a804654aef65a48373e62bdfa4a17eb0910d4e48c75d4f4 |
| Modelo base | amazon/chronos-3-tiny (commit 54f1ce6f9b179e4d276c025ba91ccb17c93df235) |

## Arquitectura y entrenamiento

El modelo subyacente es amazon/chronos-3-tiny, un modelo de pronóstico de series temporales de Amazon orientado a predicción zero-shot: toma una ventana de 1024 valores y genera una distribución predictiva en forma de cuantiles para los 16 pasos siguientes. Esta exportación ONNX captura únicamente el codificador del modelo, con una serie por fila, sin covariables, grupos ni texto, y con contexto fijo y un parche de salida de 16 pasos. Los cuantiles se devuelven ordenados mediante un máximo bajo máscara triangular equivalente al `cummax` original (idéntico bit a bit).

En la conversión no se ha reentrenado ni modificado ningún peso. La fidelidad se verificó comparando la salida de ONNX Runtime 1.32.0 con el código PyTorch original (2.16.0+cu132) sobre 200 series diversas (paseo aleatorio, estacionalidad, tendencia, niveles constantes y series con huecos): discrepancia relativa máxima de 3,0e-06, mediana de 7,0e-07, por debajo del umbral de 1e-04 fijado antes de la medición. El detalle está en `fidelite.json`. No se documenta el número de tokens de entrenamiento ni el procedimiento (RLHF/DPO) en esta información; las fuentes de datos de entrenamiento del modelo original se listan en `TRAINING_DATA.md` del repositorio, aunque su contenido no se detalla aquí.

## Capacidades

- Pronóstico zero-shot de series temporales univariadas sin ajuste previo.
- Generación de predicciones probabilísticas mediante 103 niveles de cuantil (0,001–0,999).
- Horizonte de predicción fijo de 16 pasos por llamada.
- Manejo de valores ausentes: la entrada admite NaN para huecos o relleno a la izquierda.
- Procesamiento por lotes con lote variable.
- Ejecución exclusivamente numérica: no maneja covariables, grupos ni texto.
- Ejecución en CPU con ONNX Runtime (proveedor `CPUExecutionProvider`).
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, multilingüismo, visión, audio ni modo think.

## Casos de uso

- Pronóstico de demanda minorista en local: el modelo puede predecir 16 pasos futuros de ventas a partir de las últimas 1024 observaciones, útil en terminales o aplicaciones de escritorio sin conexión gracias a su ejecución en CPU con ONNX Runtime.
- Planificación de inventario en aplicaciones de escritorio: integrado en herramientas como el panel Nelvo DDV, permite estimar cuantiles de demanda para decidir niveles de stock sin infraestructura de servidor.
- Mantenimiento predictivo con datos de sensores: las predicciones por cuantiles aportan intervalos de incertidumbre para anticipar anomalías en series de temperatura, vibración o consumo a corto plazo.
- Monitorización de infraestructura: previsión de métricas (CPU, tráfico, latencia) con 16 pasos de antelación para disparar alertas basadas en umbrales cuantílicos.
- Análisis energético en aplicaciones locales: estimación de consumo futuro a partir del histórico reciente, aprovechando el soporte de NaN para huecos en los registros.
- Prototipado rápido de pipelines de forecasting: al ser un único fichero ONNX de 70 MB con salida determinista y verificada frente a PyTorch, sirve para validar flujos de predicción sin gestionar dependencias de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K ni métricas de forecasting tipo MASE/sMAPE) en la información disponible. La única medida objetiva proporcionada es la fidelidad de la conversión:

| Medicion | Valor |
|---|---|
| Discrepancia relativa maxima (ONNX vs PyTorch) | 3.0e-06 |
| Discrepancia relativa mediana | 7.0e-07 |
| Umbral fijado antes de medir | 1e-04 |
| Series de prueba | 200 |

## Requisitos de hardware

- VRAM estimada: el fichero ONNX ocupa 70 MB y el modelo tiene 24,7 M de parámetros; la inferencia cabe holgadamente en memoria de CPU (del orden de cientos de MB con la sesión de ONNX Runtime cargada). No requiere GPU.
- GPU recomendadas: no necesarias; funciona con `CPUExecutionProvider`. No se documenta rendimiento con proveedores CUDA/TensorRT.
- Cabe en cualquier equipo consumer: es un modelo tiny de 70 MB ejecutable en CPU.
- Opciones de despliegue: ONNX Runtime (documentado en la model card); compatible en teoría con cualquier runtime ONNX, aunque no se documentan configuraciones con llama.cpp, Ollama, vLLM ni TGI (orientados a LLM, no a forecasting).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Horizonte | Formato | Licencia |
|---|---|---|---|---|---|
| iba-technology/chronos-3-tiny-onnx | 24.742.254 | 1024 | 16 pasos | ONNX | Apache 2.0 |
| amazon/chronos-3-tiny | 24.742.254 | 1024 | 16 pasos | safetensors | Apache 2.0 |
| Otros modelos Chronos-3 de Amazon (tamanos superiores) | No disponible en esta informacion | No disponible | No disponible | No disponible | Apache 2.0 (modelo base) |

No se dispone de datos de comparación con otros modelos de forecasting (por ejemplo, alternativas de la familia Chronos u otros modelos zero-shot de series temporales) en la información proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: Amazon no ha producido, verificado ni respaldado este fichero; el modelo original (amazon/chronos-3-tiny) es la referencia.
- La exportación cubre solo el codificador: no admite covariables, grupos ni texto, y tiene contexto fijo (1024) y horizonte fijo (16 pasos).
- Es un modelo numérico de series temporales: no tiene capacidades de lenguaje, ni multilingües, ni de agente.
- Riesgo de alucinación en el sentido de pronósticos erróneos: como todo modelo zero-shot, puede producir predicciones poco fiables ante series muy atípicas o no vistas en el entrenamiento.
- Restricciones de licencia para redistribución: al redistribuir el fichero ONNX deben conservarse `LICENSE`, `NOTICE` y `TRAINING_DATA.md`, y debe indicarse que el fichero ha sido convertido; se suministra «en el estado» sin garantía (Apache 2.0, secciones 7 y 8).
- Sesgos conocidos: no se documentan sesgos específicos, pero la calidad del pronóstico depende de la composición de las series de entrenamiento del modelo original (ver `TRAINING_DATA.md`).
- Descargas y likes registrados en Hugging Face: 0 en el momento de la consulta; el artefacto es reciente (creado el 2026-12-26).

## Enlaces

- Modelo ONNX: https://huggingface.co/iba-technology/chronos-3-tiny-onnx
- Modelo base: https://huggingface.co/amazon/chronos-3-tiny
- Repositorio de herramientas de conversión: https://github.com/Onzk/forecast-onnx
