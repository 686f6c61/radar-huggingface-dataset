# iba-technology/timesfm-2.5-200m-onnx

## Resumen

TimesFM 2.5 200M en formato ONNX es una exportación no oficial del modelo de predicción de series temporales `google/timesfm-2.5-200m-pytorch` de Google Research, publicada por el usuario `iba-technology`. Se trata de un modelo de 231.289.280 parámetros (unos 200 M nominales) entrenado para forecasting zero-shot: predice los siguientes 128 pasos de una serie temporal sin necesidad de reentrenamiento ni ajuste específico sobre el dominio. La conversión a ONNX (opset 18, 816 MB) permite ejecutar la inferencia con ONNX Runtime en CPU y en aplicaciones de escritorio offline, como la aplicación Nelvo DDV.

El problema que resuelve es la predicción de series temporales en entornos sin GPU ni infraestructura de entrenamiento: el modelo recibe una ventana de 1024 valores (con soporte para NaN como valor faltante o relleno) y devuelve nueve niveles de cuantiles (0,1 a 0,9) para los 128 pasos siguientes, lo que permite cuantificar la incertidumbre además de la predicción puntual. Es relevante ahora porque elimina la dependencia de PyTorch en producción y reduce la fricción de despliegue en pipelines de forecasting.

Conviene señalar que Google Research no ha producido, verificado ni respaldado este fichero: la referencia oficial sigue siendo el modelo PyTorch original. La fidelidad numérica declarada frente al código PyTorch en 200 series de prueba es de un error relativo máximo de 5,9e-06 (mediana 5,8e-07), muy por debajo del umbral fijado de 1e-04.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (TimesFM 2.5); el export incluye el pase único del decodificador `decode` con normalización RevIN |
| Parametros totales | 231.289.280 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 valores de entrada (ventana de contexto); horizonte de predicción de 128 pasos |
| Tipos de cuantizacion | no disponible (el fichero publicado es float32) |
| Idiomas soportados | no aplica / no disponible (modelo numérico de series temporales, sin entrada de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 18, 816 MB); el original es `model.safetensors` |

## Arquitectura y entrenamiento

El modelo subyacente es TimesFM 2.5, un transformer de 231.289.280 parámetros diseñado específicamente para forecasting de series temporales en régimen zero-shot. La conversión a ONNX exporta únicamente el pase único del decodificador (`TimesFM_2p5_200M_torch_module.decode`) para un horizonte de 128 pasos, con la normalización RevIN incluida en el grafo. No se han reentrenado ni modificado los valores de ningún peso durante la exportación.

La interfaz del grafo es simple: una entrada `context` de tipo float32 con forma `[lote, 1024]` (los 1024 últimos valores de la serie, el más reciente al final, con NaN para valores ausentes o para rellenar por la izquierda las series más cortas) y una salida `quantiles` de tipo float32 con forma `[lote, 9, 128]`, correspondiente a nueve niveles de cuantiles (0,1 a 0,9) para los 128 pasos siguientes. Los niveles de cuantiles, la longitud de contexto y el horizonte están también escritos en las metadatos del fichero (`nelvo.quantiles`, `nelvo.longueur`, `nelvo.horizon`). La exportación omite las opciones de nivel superior de `TimesFM_2p5.forecast` (normalización global de entradas, invarianza al signo, corrección de cruces de cuantiles y positividad) y descarta la salida puntual (media), conservando los 9 cuantiles.

No se dispone de información detallada sobre la composición del dataset de entrenamiento, el número de tokens ni el uso de técnicas de alineación como RLHF o DPO en la información proporcionada.

## Capacidades

- Forecasting zero-shot de series temporales: predice 128 pasos futuros sin reentrenamiento.
- Predicción probabilística mediante 9 niveles de cuantiles (0,1 a 0,9), lo que permite construir intervalos de confianza.
- Manejo de valores faltantes mediante NaN en la ventana de entrada.
- Procesamiento por lotes (dimensión de lote variable), lo que permite predecir múltiples series simultáneamente.
- Entrada de hasta 1024 valores de contexto, con relleno por la izquierda para series más cortas.
- Inferencia offline en CPU mediante ONNX Runtime (compatible con `CPUExecutionProvider`).
- No soporta tool calling, agentes, visión, audio ni texto: es un modelo puramente numérico.

## Casos de uso

- Previsión de demanda en comercio minorista: dadas las 1024 últimas observaciones de ventas diarias, devuelve cuantiles para las próximas 128 unidades de tiempo, permitiendo planificar stock con márgenes de seguridad basados en los cuantiles 0,1 y 0,9.
- Monitorización de infraestructura: predicción offline de métricas de uso (CPU, memoria, tráfico) en aplicaciones de escritorio o servidores sin GPU, aprovechando la ejecución con ONNX Runtime en CPU.
- Planificación energética: forecasting de consumo eléctrico o producción renovable con intervalos de confianza para ajustar la programación de recursos.
- Gestión financiera y tesorería: proyección de flujos de caja o de indicadores de negocio a corto plazo a partir de series históricas, con manejo de huecos mediante NaN.
- Aplicaciones de escritorio offline: integración directa en software local (como la aplicación Nelvo DDV) que necesita predicciones sin conectividad ni infraestructura cloud.
- Detectores de anomalías derivados: comparar la observación real con los cuantiles 0,1–0,9 predichos para marcar valores fuera de rango como potenciales anomalías.
- Investigación y prototipado: evaluación rápida de enfoques de forecasting zero-shot sin levantar un entorno PyTorch completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica de rendimiento aportada es la fidelidad de la conversión frente al código PyTorch original:

| Medida | Valor |
|---|---|
| Écart relatif maximal (error relativo máximo) | 5,9e-06 |
| Écart relatif médian (error relativo mediano) | 5,8e-07 |
| Seuil fixé avant la mesure (umbral fijado antes de medir) | 1e-04 |

Comparación realizada sobre 200 series de prueba variadas (paseo aleatorio, estacionalidad, tendencia, niveles constantes y series con huecos), con ONNX Runtime 1.32.0 frente a PyTorch 2.16.0+cu132. No se dispone de resultados de MMLU, HumanEval, GSM8K ni de métricas específicas de forecasting (MAE, MASE, CRPS) en la información proporcionada.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el fichero ONNX pesa 816 MB en float32; en CPU el consumo de memoria será del orden de esa cifra más los buffers de activación (no cuantificado en la información disponible).
- GPU recomendadas: no especificadas; el modelo está pensado para ejecutarse en CPU con ONNX Runtime (`CPUExecutionProvider`). Cualquier GPU compatible con ONNX Runtime puede usarse, pero no hay datos de rendimiento.
- Cabe en GPU de consumo: el tamaño (200 M parámetros, 816 MB) cabe con holgura en cualquier GPU de consumo moderna, aunque no se publican medidas.
- Opciones de despliegue: ONNX Runtime (probado con la versión 1.32.0), con proveedores de ejecución CPU; despliegue offline en aplicaciones de escritorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TimesFM 2.5 200M ONNX (este) | 231.289.280 | 1024 | 128 | Apache 2.0 | ONNX, listo para ONNX Runtime |
| `google/timesfm-2.5-200m-pytorch` (original) | 231.289.280 | 1024 | no disponible en la información | Apache 2.0 | PyTorch (`model.safetensors`) |
| Otros modelos de forecasting zero-shot | no disponible | no disponible | no disponible | no disponible | no disponible |

La única alternativa caracterizada con datos en la información disponible es el modelo PyTorch original de Google Research, del cual este fichero es una conversión matemáticamente equivalente (error relativo máximo 5,9e-06). No se dispone de datos de otros modelos comparables.

## Limitaciones y advertencias

- Conversión no oficial: Google Research no ha producido, verificado ni respaldado este fichero; el modelo original sigue siendo la referencia.
- La exportación omite las opciones de `TimesFM_2p5.forecast`: normalización global de entradas, invarianza al signo, corrección de cruces de cuantiles y positividad. Si el caso de uso requiere esas garantías, deben implementarse fuera del grafo o usarse el modelo PyTorch original.
- La salida puntual (media) no está incluida; solo se devuelven los 9 cuantiles.
- El horizonte está fijado en 128 pasos y la ventana de contexto en 1024 valores; no es configurable en el fichero exportado.
- No se dispone de información sobre sesgos, idiomas o dominios de entrenamiento del modelo original.
- Obligaciones de redistribución: conservar los ficheros LICENSE y NOTICE junto al fichero ONNX, indicar que el fichero ha sido convertido y tener en cuenta que se ofrece «tal cual», sin garantía (Apache 2.0, secciones 7 y 8).
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribución y aviso correspondientes.
- Riesgo de degradación en series con distribución muy distinta a la de entrenamiento; no hay datos publicados de rendimiento por dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iba-technology/timesfm-2.5-200m-onnx
- Modelo original: https://huggingface.co/google/timesfm-2.5-200m-pytorch
- Repositorio de herramientas de conversión: https://github.com/Onzk/forecast-onnx
- Licencia: https://huggingface.co/iba-technology/timesfm-2.5-200m-onnx/blob/main/LICENSE
- Aviso NOTICE: https://huggingface.co/iba-technology/timesfm-2.5-200m-onnx/blob/main/NOTICE
- Detalle de fidelidad: https://huggingface.co/iba-technology/timesfm-2.5-200m-onnx/blob/main/fidelite.json
