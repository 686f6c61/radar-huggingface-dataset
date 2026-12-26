# iba-technology/t0-gamma-onnx

## Resumen

t0-gamma-onnx es una conversión no oficial a ONNX del modelo t0-gamma de The Forecasting Company, publicada por iba-technology. Se trata de un modelo de predicción de series temporales en modo zero-shot: recibe el histórico reciente de una serie y devuelve una distribución de cuantiles para el horizonte futuro, sin necesidad de reentrenamiento específico por serie.

El modelo original tiene 255 614 293 parámetros y está orientado a forecasting con cuantiles (9 niveles de 0,1 a 0,9) sobre un horizonte de 64 pasos, a partir de un contexto fijo de 1024 valores. La conversión a ONNX permite ejecutarlo con ONNX Runtime en CPU, sin dependencia de PyTorch, lo que facilita su integración en aplicaciones de escritorio offline; de hecho, lo utiliza la aplicación Nelvo DDV.

Su relevancia práctica radica en que elimina la fricción de despliegue de modelos de forecasting en producción y en entornos sin GPU: un único fichero de 1028 MB contiene los pesos y la lógica de inferencia, con una fidelidad respecto al original verificada (diferencia relativa máxima de 3,9e-06 sobre 200 series de prueba). No obstante, al ser una conversión no respaldada por el autor original, la referencia sigue siendo el modelo de The Forecasting Company.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de predicción de series temporales; arquitectura interna no detallada en la información disponible) |
| Parametros totales | 255 614 293 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 valores de la serie (ventana fija de entrada) |
| Tipos de cuantizacion | no disponible (se distribuye en float32) |
| Idiomas soportados | no disponible (modelo numérico; no aplica idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 18), fichero `t0-gamma.onnx` de 1028 MB; pesos originales en safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo original: se describe como un modelo de forecasting de series temporales zero-shot de The Forecasting Company, con 255 614 293 parámetros. La interfaz de inferencia expone una entrada `context` de forma [1, 1024] en float32 (los 1024 últimos valores de la serie, el más reciente al final, con NaN para valores ausentes o para relleno por la izquierda) y una salida `quantiles` de forma [1, 9, 64] (9 niveles de cuantil de 0,1 a 0,9 para los 64 pasos siguientes). El lote está fijado a 1 (una serie por llamada).

No se dispone de datos sobre el número de tokens, la composición del dataset de entrenamiento ni el uso de RLHF o DPO. La conversión a ONNX exporta `T0Forecaster.predict` para una única serie, sin covariables, con horizonte de 64 pasos y lote fijo a 1. Durante el export solo se sustituyeron dos lecturas en tiempo de ejecución por sus valores conocidos (el inicio de la región a predecir y el recuento de valores no finitos); no se reentrenó ni modificó ningún peso. La fidelidad se verificó comparando la salida ONNX (ONNX Runtime 1.32.0) con el código PyTorch original (PyTorch 2.16.0+cu132) sobre 200 series de prueba: diferencia relativa máxima 3,9e-06, mediana 5,3e-07, con umbral fijado previamente en 1e-04.

## Capacidades

- Predicción de series temporales en modo zero-shot sin entrenamiento específico por serie.
- Generación de predicciones probabilísticas: 9 niveles de cuantil (0,1 a 0,9) para cada uno de los 64 pasos de horizonte.
- Manejo de valores ausentes mediante NaN en la ventana de entrada.
- Ventana de contexto fija de 1024 valores, con relleno por la izquierda para series más cortas.
- Ejecución offline en CPU mediante ONNX Runtime, sin dependencias de GPU ni PyTorch.
- No dispone de soporte de tool calling, agentes, capacidades multilingües, visión, audio ni modo de razonamiento, al no ser una arquitectura de lenguaje generalista.
- No admite covariables en esta exportación (el export cubre `predict` sin covariables).

## Casos de uso

- Previsión de demanda en aplicaciones de escritorio offline: la aplicación Nelvo DDV ya ejecuta el modelo con ONNX Runtime en local para obtener intervalos de predicción de 64 pasos sin conexión, aprovechando que el fichero ONNX no requiere infraestructura de servidor.
- Planificación de inventario y reposición: con la salida de 9 cuantiles se pueden calcular políticas de stock de seguridad (por ejemplo, usar el cuantil 0,9 como escenario pesimista) a partir del histórico de ventas de cada referencia.
- Monitorización de métricas operativas (tráfico, latencia, consumo energético): la ventana de 1024 puntos permite capturar estacionalidad y tendencia reciente, y los cuantiles permiten definir umbrales de alerta basados en bandas de predicción.
- Integración en pipelines de datos en Python sin GPU: ONNX Runtime con `CPUExecutionProvider` permite desplegar el modelo en contenedores ligeros o servidores sin acelerador, con una única dependencia (`onnxruntime`) y el fichero de pesos.
- Predicción financiera o de series de negocio con incertidumbre: los cuantiles 0,1 a 0,9 permiten construir intervalos de confianza para presupuestos y escenarios, en lugar de una predicción puntual.
- Evaluación comparativa e investigación en forecasting zero-shot: el modelo puede servir como baseline reproducible en CPU para comparar con métodos estadísticos clásicos (ARIMA, ETS) o con otros modelos de series temporales, gracias a su formato ONNX portable y a la verificación de fidelidad publicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos de rendimiento publicados son de fidelidad de la conversión, no de calidad predictiva:

| Medida | Valor |
|---|---|
| Diferencia relativa máxima ONNX vs. PyTorch | 3,9e-06 |
| Diferencia relativa mediana ONNX vs. PyTorch | 5,3e-07 |
| Umbral fijado antes de medir | 1e-04 |
| Series de prueba | 200 (paseo aleatorio, estacionalidad, tendencia, niveles constantes, series con huecos) |

## Requisitos de hardware

- VRAM: no se requiere GPU; la inferencia está pensada para `CPUExecutionProvider` de ONNX Runtime.
- Tamaño en disco/memoria: fichero ONNX de 1028 MB en float32; el modelo tiene 255 614 293 parámetros.
- GPU recomendadas: no aplica (el export está verificado en CPU con ONNX Runtime 1.32.0). Cualquier GPU compatible con ONNX Runtime podría ejecutarlo, pero no hay datos de rendimiento en GPU.
- Cabe en hardware de consumo: sí, al ejecutarse en CPU sin requisitos de acelerador; no se especifican requisitos mínimos de RAM más allá de cargar el fichero de 1 GB.
- Opciones de despliegue: ONNX Runtime (API de Python `InferenceSession`, proveedor CPU); también sería compatible con otros runtimes de ONNX, aunque la verificación publicada se hizo con ONNX Runtime. El repositorio de herramientas es Onzk/forecast-onnx (versión `t0-gamma-v1`).
- Latencia y throughput: no disponibles. La API está limitada a lote 1, es decir, una serie por llamada, lo que condiciona el throughput en cargas con muchas series.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de benchmarks que permitan una comparativa cuantitativa con modelos equivalentes de forecasting zero-shot. Comparativa estructural con el modelo de referencia:

| Modelo | Parametros | Contexto | Horizonte | Formato | Licencia | Notas |
|---|---|---|---|---|---|---|
| iba-technology/t0-gamma-onnx | 255 614 293 | 1024 valores | 64 pasos, 9 cuantiles | ONNX (opset 18) | Apache 2.0 | Conversión no oficial, lote fijo 1, sin covariables |
| theforecastingcompany/t0-gamma | 255 614 293 | 1024 valores | 64 pasos, 9 cuantiles | safetensors (PyTorch) | Apache 2.0 | Modelo original de referencia, commit `fef67abad3eed4f227c7b536a6e8ee4e9ab1080d` |
| Otros modelos de forecasting zero-shot | no disponible | no disponible | no disponible | no disponible | no disponible | No hay información en la búsqueda disponible |

## Limitaciones y advertencias

- Conversión no oficial: The Forecasting Company no produjo, revisó ni respaldó este fichero; el modelo original es la referencia.
- Lote fijo a 1: una serie por llamada, lo que limita el throughput en escenarios con miles de series.
- Sin covariables: el export solo cubre `T0Forecaster.predict` sin variables exógenas, con horizonte fijo de 64 pasos y ventana fija de 1024 valores.
- Entrada y salida rígidas: cualquier serie más corta debe rellenarse con NaN por la izquierda; los valores ausentes deben codificarse como NaN.
- Riesgo de alucinación/predicción fuera de dominio: al ser zero-shot, la calidad en series muy distintas a las de entrenamiento no está documentada en la información disponible.
- Sesgos conocidos: no disponibles.
- Limitaciones de idioma: no aplica (modelo numérico); no se documentan sesgos geográficos o sectoriales.
- Licencia Apache 2.0: permite uso comercial, pero al redistribuir el fichero ONNX deben conservarse `LICENSE` y `NOTICE`, indicarse que el fichero ha sido convertido y tenerse en cuenta que se entrega "tal cual" sin garantía (secciones 7 y 8).
- La información de la model card está parcialmente en francés y no detalla arquitectura ni entrenamiento del modelo original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/iba-technology/t0-gamma-onnx
- Modelo original: https://huggingface.co/theforecastingcompany/t0-gamma
- Repositorio de herramientas de conversión: https://github.com/Onzk/forecast-onnx
- Fichero de verificación de fidelidad: `fidelite.json` (incluido en el repositorio de Hugging Face)
