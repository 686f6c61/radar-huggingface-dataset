# iba-technology/chronos-3-small-onnx

## Resumen

Chronos-3-small es un modelo de prediccion de series temporales en modo zero-shot desarrollado por Amazon. No requiere entrenamiento especifico sobre la serie objetivo: toma un historial de hasta 1024 valores y devuelve 103 niveles de cuantiles para los 16 pasos siguientes. Con 155 645 134 de parametros, esta orientado a forecasting probabilista sobre series univariadas con valores ausentes.

La ficha corresponde a `iba-technology/chronos-3-small-onnx`, una conversion no oficial del modelo original `amazon/chronos-3-small` a formato ONNX, publicada bajo licencia Apache 2.0. Amazon no produjo, reviso ni respalda esta conversion. El artefacto pesa 479 MB, usa opset 18 de ONNX y esta pensado para ejecutarse con ONNX Runtime en CPU, sin dependencias de PyTorch en produccion.

Su relevancia practica radica en que permite desplegar un modelo de forecasting probabilistico en entornos locales o de escritorio. La conversion se uso en la aplicacion Nelvo DDV, que lo ejecuta offline con ONNX Runtime, y mantiene una fidelidad numerica documentada frente al codigo PyTorch original (desviacion relativa maxima de 2,2e-06 sobre 200 series de prueba).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer codificador (encoders), exportado como grafo ONNX opset 18 |
| Parametros totales | 155 645 134 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 1024 valores (entrada fija `context` float32 [lote, 1024]) |
| Tipos de cuantizacion | no disponible (pesos exportados en float32) |
| Idiomas soportados | no disponible (modelo numerico de series temporales, sin entrada de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`chronos-3-small.onnx`, 479 MB, SHA-256 `a29a02caf39659fc49d4b02b01c1899b6c2e5689a66bdf190ce2fe29de40ef58`); pesos originales en `safetensors` |

## Arquitectura y entrenamiento

La conversion exporta el corazon del modelo, es decir, el codificador, procesando una serie por fila. No incluye el manejo de covariables, grupos ni texto que si existen en el flujo completo de Chronos-3. La entrada es una matriz `context` de forma [lote, 1024] en float32, donde los NaN representan valores ausentes o relleno a la izquierda para series mas cortas que 1024 puntos. La salida es `quantiles` con forma [lote, 103, 16]: 103 niveles de cuantiles (de 0,001 a 0,999) para los 16 pasos siguientes. El vector de salida se fuerza a ser monotono creciente mediante un maximo bajo mascara triangular, equivalente bit a bit a la operacion `cummax` del codigo original.

No se han reentrenado ni modificado los pesos: el proceso es una exportacion a ONNX. Los datos de entrenamiento del modelo original no se detallan en la informacion disponible; el repositorio de la conversion incluye un `TRAINING_DATA.md` que lista las fuentes de datos de entrenamiento y sus avisos de atribucion, pero su contenido no se reproduce en la model card. Tampoco se indican detalles sobre RLHF/DPO u otras tecnicas de alineacion, dado que es un modelo numerico y no conversacional.

La verificacion de fidelidad se realizo comparando ONNX Runtime 1.32.0 con PyTorch 2.16.0+cu132 sobre 200 series variadas (paseo aleatorio, estacionalidad, tendencia, niveles constantes y series con huecos): desviacion relativa maxima 2,2e-06, mediana 6,1e-07, con umbral fijado antes de medir de 1e-04.

## Capacidades

- Prediccion de series temporales univariadas en modo zero-shot, sin ajuste previo sobre la serie objetivo.
- Salida probabilista: 103 cuantiles para un horizonte de 16 pasos por lotes de consulta.
- Manejo nativo de valores ausentes mediante NaN en la ventana de contexto.
- Entrada por lotes con tamano de lote variable.
- Inferencia ejecutable con ONNX Runtime en CPU (`CPUExecutionProvider`).
- Sin soporte de tool calling, agentes, texto, vision ni audio en esta exportacion.
- Sin soporte de covariables, agrupaciones por series ni variables exogenas en el grafo exportado.

## Casos de uso

- Planificacion de demanda minorista: dada la serie historica de ventas de un producto (hasta 1024 puntos), el modelo devuelve cuantiles de las 16 siguientes observaciones, lo que permite producir previsiones con intervalos de confianza sin entrenar un modelo por referencia.
- Monitorizacion de infraestructura: aplicar la ventana de contexto a metricas de consumo de CPU, memoria o latencia para anticipar picos a corto plazo y generar alertas a partir de cuantiles altos.
- Gestion de energia y carga: usar las previsiones por lotes para estimar la demanda horaria y alimentar politicas de despacho o tarificacion, con la ventaja de funcionar sin ajuste especifico para cada emplazamiento.
- Aplicaciones de escritorio offline: la conversion esta pensada para la aplicacion Nelvo DDV, que ejecuta el modelo localmente con ONNX Runtime, sin conexion a red ni dependencias de frameworks pesados.
- Deteccion de anomalias frente a un intervalo previsto: comparar las observaciones reales con los cuantiles extremos (0,001 y 0,999) para marcar desviaciones sobre series de sensores que pueden contener valores ausentes.
- Prevision financiera o de trafico a corto plazo en pipelines de datos con CPU: procesar lotes de series de forma masiva en entornos sin GPU, aprovechando el tamano de 479 MB y el lote variable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para la tarea de forecasting. La unica metrica documentada es la fidelidad numerica de la conversion frente al codigo PyTorch original:

| Medida | Valor |
|---|---|
| Desviacion relativa maxima | 2,2e-06 |
| Desviacion relativa mediana | 6,1e-07 |
| Umbral fijado antes de la medicion | 1e-04 |
| Numero de series de prueba | 200 |

## Requisitos de hardware

- El artefacto ONNX pesa 479 MB en float32; la VRAM o RAM necesaria para inferencia escala con ese tamano y con el lote, pero no se proporcionan cifras medidas.
- No se recomiendan GPU especificas en la informacion disponible; el ejemplo oficial usa `CPUExecutionProvider` de ONNX Runtime.
- Cabe en CPU de escritorio sin GPU de forma holgada, al ser un modelo de 155,6 millones de parametros.
- Opciones de despliegue: ONNX Runtime (documentado); no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta exportacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Horizonte | Formato | Licencia |
|---|---|---|---|---|---|
| `iba-technology/chronos-3-small-onnx` (esta ficha) | 155 645 134 | 1024 valores | 16 pasos | ONNX (opset 18) | Apache 2.0 |
| `amazon/chronos-3-small` (original) | 155 645 134 | 1024 valores | 16 pasos en el patch exportado | safetensors | Apache 2.0 |
| Otros modelos de la familia Chronos-3 | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa detallada con modelos de otras familias no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Conversion no oficial: Amazon no la ha producido, verificado ni respaldado; el modelo original sigue siendo la referencia valida.
- Alcance reducido: solo se exporta el codificador, sin covariables, sin agrupaciones por serie y sin entrada de texto, por lo que funcionalidades presentes en Chronos-3 completo no estan disponibles.
- Contexto y horizonte fijos: ventana de entrada de 1024 valores y 16 pasos de salida; series mas largas requieren truncado manual y horizontes mayores requieren encadenar predicciones.
- La salida probabilistica puede no estar calibrada en dominios muy alejados de las series de entrenamiento; se trata de un modelo zero-shot sin garantia de precision por dominio.
- Riesgo de alucinacion: en este contexto, extrapolacion no realista ante patrones fuera de distribucion o series con valores ausentes extensos.
- Los idiomas no aplican como tales; el rendimiento puede degradarse con series no estacionarias, regimenes de cambio abrupto o muestreo irregular.
- Obligaciones de redistribucion de la licencia Apache 2.0: mantener junto al archivo `LICENSE`, `NOTICE` y `TRAINING_DATA.md`, e indicar que el archivo es una conversion; se entrega sin garantia.
- El archivo se publica sin pruebas especificas en esta ficha; la verificacion de fidelidad se limita a las 200 series citadas.

## Enlaces

- Repositorio Hugging Face (conversion ONNX): https://huggingface.co/iba-technology/chronos-3-small-onnx
- Modelo original: https://huggingface.co/amazon/chronos-3-small
- Repositorio de herramientas de conversion: https://github.com/Onzk/forecast-onnx
