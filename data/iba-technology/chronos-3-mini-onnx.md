# iba-technology/chronos-3-mini-onnx

## Resumen

Chronos-3-mini ONNX es una conversión no oficial a formato ONNX del modelo de predicción de series temporales `amazon/chronos-3-mini`, desarrollado originalmente por Amazon. La conversión la publica el usuario `iba-technology` y está destinada a ejecutarse con ONNX Runtime en aplicaciones de escritorio (concretamente la aplicación Nelvo DDV), sin necesidad de PyTorch ni de conexión a internet.

El modelo original es un modelo de forecasting de series temporales en modo zero-shot, con 46 430 990 parámetros y una ventana de contexto fija de 1024 pasos. La conversión ONNX ocupa 135 MB y reproduce el comportamiento del código PyTorch original con un error relativo máximo de 2,6e-06 sobre 200 series de prueba. Es relevante porque permite integrar predicción de series temporales en entornos con recursos limitados o sin GPU, usando únicamente operadores ONNX estándar (opset 18).

La conversión exporta únicamente el núcleo del modelo (encodeador), procesando una serie por fila, sin covariables, grupos ni texto, con contexto fijo y un horizonte de predicción de 16 pasos expresado como 103 niveles de cuantiles (de 0,001 a 0,999).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (encodeador de series temporales; estructura interna no detallada en la informacion disponible) |
| Parametros totales | 46 430 990 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | 1024 pasos (contexto fijo) |
| Tipos de cuantizacion | no disponible (pesos en float32 en el archivo ONNX) |
| Idiomas soportados | no aplica (modelo de series temporales); no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 18); el modelo original en safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo original. Se conoce que el modelo tiene 46 430 990 parámetros y que la conversión ONNX exporta su encodeador, procesando una fila por serie con una entrada `context` de forma `[lote, 1024]` y una salida `quantiles` de forma `[lote, 103, 16]`. Los 103 niveles de cuantiles cubren el rango 0,001 a 0,999 para los 16 pasos siguientes. Los cuantiles se ordenan de forma creciente mediante un máximo bajo máscara triangular, equivalente a la operación `cummax` original.

No se dispone de información sobre el número de tokens, la composición del dataset de entrenamiento ni si se empleó RLHF o DPO. La model card menciona un archivo `TRAINING_DATA.md` que lista las fuentes de los datos de entrenamiento y sus avisos de atribución, pero su contenido no está incluido en la información proporcionada. La conversión no reentrenó ni modificó ningún peso.

## Capacidades

- Predicción de series temporales en modo zero-shot (forecasting sin reentrenamiento).
- Generación de predicciones probabilísticas mediante 103 niveles de cuantiles (0,001 a 0,999), no solo valores puntuales.
- Horizonte de predicción de 16 pasos por inferencia.
- Manejo de valores faltantes: la entrada admite `NaN` para valores ausentes o para rellenar por la izquierda series más cortas que 1024 pasos.
- Procesamiento por lotes de múltiples series (lote variable).
- Ejecución offline con ONNX Runtime (proveedor CPU), sin dependencia de PyTorch.
- Sin soporte de covariables, grupos ni texto en esta conversión.
- No se han documentado capacidades de tool calling, agentes ni multilingüismo (no aplica a este tipo de modelo).

## Casos de uso

- Predicción de demanda en aplicaciones de escritorio: el modelo puede ejecutarse offline con ONNX Runtime CPU sobre series de hasta 1024 puntos históricos, generando 16 pasos futuros con intervalos de confianza a partir de los cuantiles.
- Planificación de inventario en entornos sin conectividad: al no requerir PyTorch y caber en 135 MB, se integra en aplicaciones locales que pronostican stock sin enviar datos a la nube.
- Monitorización de métricas de infraestructura: predicción de series como uso de CPU, latencia o tráfico, tratando los huecos en las series mediante valores `NaN` en la entrada.
- Planificación energética local: previsión de consumo o generación (por ejemplo, solar) a partir de históricos de hasta 1024 pasos, con cuantiles para gestionar escenarios de riesgo.
- Análisis financiero exploratorio: generación de escenarios probabilísticos de 16 pasos sobre series de precios o volumen, útil para estudios y prototipos con series cortas rellenas por la izquierda.
- Integración en pipelines de datos con ONNX: al usar operadores ONNX estándar (opset 18), el modelo puede desplegarse con cualquier runtime compatible con ONNX, facilitando la interoperabilidad entre lenguajes y plataformas.
- Evaluación comparativa de series: procesamiento por lotes para calcular predicciones sobre muchas series a la vez en tareas de validación o investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la fidelidad de la conversión frente al código PyTorch original:

| Medida | Valor |
|---|---|
| Écart relatif maximal (error relativo máximo) | 2,6e-06 |
| Écart relatif médian (error relativo mediano) | 5,6e-07 |
| Umbral fijado antes de medir | 1e-04 |
| Series de prueba | 200 (paseo aleatorio, estacionalidad, tendencia, niveles constantes, series con huecos) |
| Versiones comparadas | ONNX Runtime 1.32.0 frente a PyTorch 2.16.0+cu132 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el archivo ONNX pesa 135 MB en float32, por lo que la memoria necesaria es reducida y compatible con ejecución en CPU.
- GPU recomendadas: no se especifican; la model card demuestra la ejecución con `CPUExecutionProvider`.
- Cabe en GPU de consumo: no hay datos concretos, pero el tamaño del modelo (46,4 M de parámetros) es compatible con cualquier GPU moderna.
- Opciones de despliegue: ONNX Runtime (probado con la versión 1.32.0), con proveedor CPU; cualquier runtime compatible con ONNX opset 18.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El único punto de referencia mencionado es el modelo original `amazon/chronos-3-mini` en PyTorch:

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| iba-technology/chronos-3-mini-onnx | 46 430 990 | 1024 pasos | ONNX (opset 18) | Apache 2.0 | Hugging Face (conversión no oficial) |
| amazon/chronos-3-mini | 46 430 990 | 1024 pasos | safetensors (PyTorch) | Apache 2.0 | Hugging Face (modelo original de Amazon) |

No se han identificado otros modelos de la misma categoría en la información disponible.

## Limitaciones y advertencias

- Conversión no oficial: Amazon no produjo, verificó ni respalda este archivo; el modelo original es la referencia.
- La conversión exporta solo el encodeador: no soporta covariables, grupos ni texto, y el contexto es fijo en 1024 pasos.
- El horizonte de salida está limitado a 16 pasos por inferencia.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido habitual, pero las predicciones zero-shot pueden ser inexactas en series con patrones no representados en el entrenamiento; no se documentan límites concretos.
- Restricciones de licencia: Apache 2.0; al redistribuir el archivo ONNX deben conservarse los archivos `LICENSE`, `NOTICE` y `TRAINING_DATA.md`, señalarse que el archivo ha sido convertido y tenerse en cuenta que se entrega «en el estado en que se encuentra», sin garantía (secciones 7 y 8 de la licencia).
- Series más cortas que 1024 pasos deben rellenarse por la izquierda con `NaN`; los valores ausentes también se representan con `NaN`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicación reciente y sin validación comunitaria.

## Enlaces

- Hugging Face (conversión ONNX): https://huggingface.co/iba-technology/chronos-3-mini-onnx
- Modelo original: https://huggingface.co/amazon/chronos-3-mini
- Repositorio de herramientas de conversión: https://github.com/Onzk/forecast-onnx
- Archivo de fidelidad: `fidelite.json` (en el repositorio de Hugging Face)
- Archivos de licencia y atribución: `LICENSE`, `NOTICE`, `TRAINING_DATA.md` (en el repositorio de Hugging Face)
