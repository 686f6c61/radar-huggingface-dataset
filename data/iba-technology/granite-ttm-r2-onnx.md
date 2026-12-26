# iba-technology/granite-ttm-r2-onnx

## Resumen

`iba-technology/granite-ttm-r2-onnx` es una exportación no oficial a formato ONNX de **Granite TinyTimeMixer R2**, el modelo de predicción de series temporales zero-shot publicado por IBM bajo licencia Apache 2.0. Lo releva el usuario `iba-technology` a partir del checkpoint original `ibm-granite/granite-timeseries-ttm-r2`, y está pensado para ejecutarse con ONNX Runtime en aplicaciones de escritorio o entornos sin PyTorch.

El modelo original es una red TinyTimeMixer de arquitectura ligera (805 280 parámetros), especializada en forecasting de series temporales univariadas en modo zero-shot: no requiere reentrenamiento para producir una previsión de 96 pasos a partir de un contexto fijo de 512 valores. La conversión ONNX conserva toda la lógica de preprocesado y escalado dentro del grafo, de modo que la entrada y la salida son tensores float32 directos.

Su relevancia práctica radica en que permite integrar un modelo de IBM en pipelines ligeros (CPU, aplicaciones de escritorio como Nelvo DDV, servicios embebidos) sin dependencias de PyTorch. La fidelidad numérica respecto al código original es alta (diferencia relativa máxima de 2.0e-06 sobre 200 series de prueba).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TinyTimeMixer (TTM) exportada a ONNX, opset 18 |
| Parámetros totales | 805 280 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 pasos (entrada fija, sin valores ausentes) |
| Tipos de cuantización | no disponible (el archivo ONNX es float32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo numérico, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`granite-ttm-r2.onnx`, 4 MB) |

## Arquitectura y entrenamiento

El modelo subyacente es **TinyTimeMixer (TTM)**, una arquitectura de mezcla temporal diseñada específicamente para forecasting de series temporales, con 805 280 parámetros en el checkpoint original. La conversión a ONNX exporta el modelo completo, incluyendo la capa de escalado, para una única serie univariada: la entrada es un tensor `context` de forma `[lote, 512]` (los 512 valores más recientes, con el más reciente al final) y la salida es `prevision` de forma `[lote, 96]` (predicción puntual de los 96 pasos siguientes). El lote es variable.

Los metadatos del archivo ONNX declaran `nelvo.quantiles`, `nelvo.longueur` y `nelvo.horizon`. No se han reentrenado ni modificado los pesos durante la conversión. El modelo original está entrenado por IBM para forecasting zero-shot, por lo que no necesita ajuste fino sobre la serie objetivo. No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento, número de tokens, composición ni uso de RLHF/DPO.

La verificación de fidelidad se realizó comparando la salida ONNX (ONNX Runtime 1.32.0) con el código PyTorch original (PyTorch 2.16.0+cu132) sobre 200 series de prueba (paseo aleatorio, estacionalidad, tendencia y niveles constantes): diferencia relativa máxima 2.0e-06, mediana 2.5e-07, con umbral fijado a priori en 1e-04.

## Capacidades

- Predicción de series temporales univariadas en modo zero-shot, sin entrenamiento adicional.
- Horizonte de predicción fijo de 96 pasos a partir de un contexto de 512 valores.
- Predicción puntual (no cuantílica, pese a la existencia de metadatos de cuantiles).
- Procesamiento por lotes (batch variable).
- Ejecución en CPU mediante ONNX Runtime (`CPUExecutionProvider`).
- No soporta valores ausentes en la serie de entrada: el histórico debe estar completo.
- No dispone de capacidades de texto, visión, tool calling, agentes ni multilingües.

## Casos de uso

- **Previsión de demanda en aplicaciones de escritorio:** el modelo puede ejecutarse íntegramente en CPU con ONNX Runtime dentro de una app local (como Nelvo DDV), prediciendo los próximos 96 periodos de una serie de ventas o consumo sin conexión ni GPU.
- **Monitorización de métricas de infraestructura:** dado un histórico de 512 muestras de CPU, latencia o tráfico, obtener una previsión de 96 pasos para alertas proactivas de capacidad o anomalías.
- **Planificación energética y de consumos:** forecasting de consumo eléctrico o de recursos a corto plazo en entornos embebidos donde PyTorch no es viable.
- **Predicción de series financieras o de sensores industriales:** integración en pipelines de telemetría por lotes (`[lote, 512]` → `[lote, 96]`) en servidores sin GPU.
- **Prototipado rápido de forecasting zero-shot:** evaluar si TTM es adecuado para un dominio antes de invertir en entrenamiento específico, aprovechando que el ONNX funciona sin fricción de dependencias.
- **Integración en servicios ligeros (edge/IoT):** el archivo de 4 MB cabe en dispositivos con recursos limitados y se ejecuta con operadores ONNX estándar (opset 18).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica documentada es la fidelidad de la conversión frente al modelo PyTorch original:

| Medida | Valor |
|---|---|
| Diferencia relativa máxima (200 series) | 2.0e-06 |
| Diferencia relativa mediana | 2.5e-07 |
| Umbral fijado antes de medir | 1e-04 |

## Requisitos de hardware

- VRAM estimada: no aplica en inferencia CPU; con 805 280 parámetros y 4 MB de pesos, el modelo cabe holgadamente en memoria RAM de cualquier equipo.
- GPU recomendadas: no disponibles; el ejemplo de uso emplea `CPUExecutionProvider`, por lo que no requiere GPU.
- Cabe en cualquier GPU de consumo (y en CPU) dado su tamaño.
- Opciones de despliegue: ONNX Runtime (principal, documentado en la model card); no se documentan despliegues en vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de series temporales).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Horizonte | Licencia | Formato |
|---|---|---|---|---|---|
| `iba-technology/granite-ttm-r2-onnx` (esta ficha) | 805 280 | 512 | 96 | Apache 2.0 | ONNX |
| `ibm-granite/granite-timeseries-ttm-r2` (original) | 805 280 | 512 | 96 | Apache 2.0 | safetensors |
| Otros modelos de forecasting zero-shot | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo original de IBM, que es la referencia directa; no se dispone de datos en la información proporcionada sobre alternativas de la misma categoría.

## Limitaciones y advertencias

- **Conversión no oficial:** IBM no ha producido, verificado ni respaldado este archivo ONNX; el modelo original sigue siendo la referencia.
- **Entrada rígida:** requiere exactamente 512 valores completos, sin valores ausentes; no hay flexibilidad de longitud de contexto.
- **Horizonte fijo:** solo predice 96 pasos y únicamente en modo puntual (sin intervalos de confianza en la salida ONNX).
- **Univariada y un solo canal:** no admite series multivariadas ni múltiples canales en esta exportación.
- **Riesgo de alucinación:** en series temporales se traduce en predicciones fuera de rango o no realistas cuando el histórico presenta régimen distinto al de entrenamiento; no hay garantía de calibración.
- **Sesgos:** no disponibles en la documentación; al ser un modelo entrenado por IBM, pueden heredarse sesgos de los datos originales no documentados aquí.
- **Licencia:** Apache 2.0 permite uso comercial, pero al redistribuir el archivo ONNX deben conservarse `LICENSE` y `NOTICE`, indicar que el archivo ha sido convertido y aceptar la cláusula de "tal cual, sin garantía" (secciones 7 y 8).
- **Idiomas:** no aplica, pero conviene señalar que no es un modelo de lenguaje y no debe usarse para tareas textuales.
- **Caveat de producción:** la ausencia de valores en la serie de entrada no está gestionada; cualquier NaN o hueco provocará resultados inválidos.

## Enlaces

- Repo Hugging Face: https://huggingface.co/iba-technology/granite-ttm-r2-onnx
- Modelo original: https://huggingface.co/ibm-granite/granite-timeseries-ttm-r2
- Repositorio de la herramienta de conversión: https://github.com/Onzk/forecast-onnx
- Otros enlaces relevantes: no disponibles en la información proporcionada.
