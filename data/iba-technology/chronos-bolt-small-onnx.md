# iba-technology/chronos-bolt-small-onnx

## Resumen

Chronos-Bolt-Small-ONNX es la exportación no oficial a formato ONNX de `amazon/chronos-bolt-small`, un modelo de predicción de series temporales en modo zero-shot desarrollado originalmente por Amazon. La conversión la publica el usuario `iba-technology` bajo licencia Apache 2.0 y va orientada a la inferencia con ONNX Runtime en entornos sin GPU. El artefacto principal es un único fichero de 193 MB con 47.718.016 parámetros.

El modelo resuelve el problema de previsión de series temporales sin entrenamiento específico por dominio: recibe las últimas 2.048 observaciones de una serie (con NaN para valores ausentes o relleno) y devuelve cuantiles de predicción para los 64 pasos siguientes en una sola pasada. La salida son 9 niveles de cuantiles (de 0,1 a 0,9), lo que permite construir intervalos de confianza sin calibración adicional.

Su relevancia radica en que esta exportación elimina la dependencia de PyTorch y de la librería `chronos-forecasting`, permitiendo integrar el modelo en aplicaciones de escritorio o servicios ligeros con ONNX Runtime. La verificación declarada por el autor reporta una diferencia relativa máxima de 1,7e-06 frente al modelo original en PyTorch sobre 200 series de prueba, sin reentrenar ni modificar pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder tipo T5 (Chronos-Bolt), con escalado incluido; exportado como grafo ONNX opset 18 |
| Parametros totales | 47.718.016 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 pasos de serie temporal (entrada fija) |
| Tipos de cuantizacion | No disponible (el artefacto publicado es float32 sin cuantizar) |
| Idiomas soportados | No disponible (modelo numérico de series temporales, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`chronos-bolt-small.onnx`, 193 MB, SHA-256 `d6f5010ced28f6c372f4cfdeee3a0529fa3712fae9c5c75bb4475aa91b0bd45b`) |

## Arquitectura y entrenamiento

El modelo subyacente es Chronos-Bolt-Small de Amazon, una arquitectura encoder-decoder de tipo T5 adaptada a series temporales. La conversión exporta el modelo completo, incluyendo encoder, decoder y el paso de escalado de la serie. La entrada es un tensor float32 de forma `[lote, 2048]` con las 2.048 últimas observaciones, la más reciente al final, usando NaN para valores ausentes o para rellenar a la izquierda series más cortas. La salida es un tensor float32 de forma `[lote, 9, 64]`: 9 niveles de cuantiles (de 0,1 a 0,9) para los 64 pasos siguientes, calculados en un único pase. El lote es variable.

La conversión no reentrena ni modifica ningún peso. El cálculo de `torch.nanmean` se sustituye por una suma sobre los valores conocidos dividida por su recuento, con idéntico resultado numérico. La fidelidad se comprobó comparando ONNX Runtime 1.32.0 frente al código PyTorch original (PyTorch 2.16.0+cu132) sobre 200 series de prueba variadas (camino aleatorio, estacionalidad, tendencia, niveles constantes y series con huecos), con un error relativo máximo de 1,7e-06 y mediano de 2,0e-07 frente a un umbral fijado a priori de 1e-04. No se dispone de información sobre el conjunto de datos de entrenamiento original, el número de tokens o el uso de RLHF/DPO en la documentación proporcionada.

## Capacidades

- Predicción de series temporales en modo zero-shot, sin ajuste por dominio.
- Previsión probabilística mediante 9 niveles de cuantiles (0,1 a 0,9) para un horizonte de 64 pasos.
- Manejo de valores ausentes y de series más cortas que 2.048 pasos mediante NaN.
- Procesamiento por lotes con tamaño de lote variable.
- Ejecución en CPU o GPU mediante ONNX Runtime (`CPUExecutionProvider` u otros proveedores).
- Inferencia offline, sin dependencia de PyTorch ni de la librería `chronos-forecasting`.
- No dispone de capacidades de generación de texto, código, matemáticas simbólicas, visión, audio ni tool calling.

## Casos de uso

- Previsión de demanda en comercio minorista: el modelo recibe las últimas 2.048 observaciones de ventas por producto y devuelve cuantiles de demanda para los próximos 64 periodos, permitiendo dimensionar stock con intervalos de confianza (por ejemplo, cuantil 0,9 para stock de seguridad).
- Monitorización de infraestructura: predicción de métricas de CPU, latencia o tráfico con 2.048 puntos históricos y horizonte de 64 pasos, útil para alertas anticipadas de saturación.
- Predicción de consumo energético: previsión de carga eléctrica horaria a partir de dos meses de histórico (2.048 horas) con intervalos probabilísticos para planificación de generación.
- Aplicaciones de escritorio offline: el caso declarado por el autor, la aplicación Nelvo DDV, ejecuta el modelo con ONNX Runtime sin conexión para prever series introducidas por el usuario.
- Análisis financiero exploratorio: generación de bandas de predicción (cuantiles 0,1 y 0,9) sobre series de precios o indicadores, sin necesidad de entrenamiento previo.
- Mantenimiento predictivo: previsión de lecturas de sensores (temperatura, vibración) con huecos de datos, aprovechando el manejo de NaN para tolerar fallos de captura.
- Servicios de previsión ligeros en contenedores: al exportarse como ONNX de 193 MB, puede desplegarse en microservicios sin GPU con ONNX Runtime y latencia baja para lotes pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento verificado es la fidelidad de la conversión frente al modelo original:

| Medida | Valor |
|---|---|
| Escritura relativa máxima (ONNX vs PyTorch) | 1,7e-06 |
| Diferencia relativa mediana | 2,0e-07 |
| Umbral fijado antes de medir | 1e-04 |
| Series de prueba | 200 |

## Requisitos de hardware

- VRAM estimada: el fichero ONNX ocupa 193 MB en float32; la inferencia en CPU es viable sin GPU. No se ha publicado un cálculo de VRAM pico para GPU.
- GPU recomendadas: no disponible. Al ser un modelo de 47,7 millones de parámetros y ejecutarse con ONNX Runtime, cabe en cualquier GPU con al menos 1 GB de memoria libre.
- GPU de consumo: cabe en cualquier GPU de consumo, incluidas integradas, ejecutándose en CPU mediante `CPUExecutionProvider`.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), integrable en aplicaciones de escritorio; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Horizonte | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| iba-technology/chronos-bolt-small-onnx | 47.718.016 | 2.048 pasos | 64 pasos, 9 cuantiles | ONNX | Apache 2.0 | Hugging Face |
| amazon/chronos-bolt-small | 47.718.016 | 2.048 pasos | 64 pasos, 9 cuantiles | safetensors (PyTorch) | Apache 2.0 | Hugging Face |
| Otros modelos de prevision de series | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación documentada es frente al modelo original de Amazon, del que esta exportación es una conversión sin cambios de pesos. No se han proporcionado datos de otros modelos de la misma categoría.

## Limitaciones y advertencias

- Conversión no oficial: Amazon no ha producido, revisado ni respaldado este fichero; el modelo original de Amazon sigue siendo la referencia.
- El contexto de entrada es fijo en 2.048 pasos y el horizonte fijo en 64 pasos en un único pase; no se documenta soporte para horizontes mayores.
- No hay datos publicados de sesgos, comportamiento en dominios específicos ni tasas de alucinación (término aplicable aquí como predicciones mal calibradas).
- Al no ser un modelo lingüístico, el campo de idiomas no aplica; toda la documentación de la model card está en inglés y en francés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero redistribuir el fichero exige conservar `LICENSE` y `NOTICE` y señalar que el archivo ha sido convertido; el modelo se ofrece "tal cual", sin garantía (secciones 7 y 8 de Apache 2.0).
- Para producción: validar la fidelidad numérica en el dominio concreto, ya que la verificación reportada (200 series) cubre caminos aleatorios, estacionalidad, tendencia, niveles constantes y series con huecos, pero no todos los dominios posibles.
- No se dispone de información sobre cuantización disponible ni sobre rendimiento en GPU.

## Enlaces

- Hugging Face: https://huggingface.co/iba-technology/chronos-bolt-small-onnx
- Modelo base: https://huggingface.co/amazon/chronos-bolt-small
- Repositorio de conversión: https://github.com/Onzk/forecast-onnx
- Model card y metadatos del modelo: https://huggingface.co/iba-technology/chronos-bolt-small-onnx/blob/main/README.md
