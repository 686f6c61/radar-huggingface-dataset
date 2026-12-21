# balllvin/crystal-intra-alpha

## Resumen

Crystal Intra Alpha es un modelo de predicción de series temporales financieras desarrollado por el usuario balllvin, especializado en pronósticos intradía a partir de barras de cinco minutos. Se presenta como el primer miembro "intraday" de la familia Crystal y deriva del modelo base mistralai/Timestral-5M, un modelo de 5 millones de parámetros orientado a series temporales. El modelo genera 12 distribuciones de retorno (horizontes de 5 a 60 minutos en pasos de cinco minutos) y un pronóstico de volatilidad realizada a una hora para acciones y ETF del mercado estadounidense en horario regular.

La relevancia de este lanzamiento es limitada y experimental: se trata de una "research release" publicada el 12 de diciembre de 2026 que, según la propia model card, no superó la puerta de validación de la distribución de retornos y tiene el timing direccional deshabilitado. El modelo cuenta con 8.929.552 parámetros en sus pesos completos, un repositorio de 0,1 GB y solo 39 descargas, lo que refleja su carácter de investigación más que de herramienta lista para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (derivado de mistralai/Timestral-5M, cuantizado) |
| Parámetros totales | 8.929.552 |
| Parámetros activos | No disponible (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el modelo base aparece como cuantizado en los tags del Hub) |
| Idiomas soportados | No disponible |
| Licencia | mistral-modified-mit |
| Formato de pesos | ONNX (librería onnxruntime) y safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo. Los metadatos indican que deriva de mistralai/Timestral-5M, un modelo base de 5 millones de parámetros para series temporales, y que se distribuye como modelo cuantizado en formato ONNX para ejecución con onnxruntime. No se especifica si la arquitectura es transformer, SSM u otra variante, ni el número de tokens de entrenamiento.

Respecto al entrenamiento, la model card indica que el modelo se ajustó (fine-tuning) sobre datos de mercado y que todas las fechas de test quedaron fuera de ese ajuste. Se menciona el uso de 47 características contextuales compartidas con los comparadores (empirical y LightGBM). El modelo produce 12 horizontes de predicción con 21 cuantiles cada uno, y la pérdida reportada es el doble de la pérdida pinball promedio. No se documenta el uso de RLHF, DPO ni otras técnicas de alineación, algo esperable en un modelo de forecasting. La superposición con datos de preentrenamiento del modelo base es desconocida según el propio autor.

## Capacidades

- Predicción de retornos logarítmicos acumulados en pasos de cinco minutos hasta una hora (12 horizontes) para acciones y ETF estadounidenses en horario regular.
- Generación de distribuciones de retorno mediante 21 cuantiles por horizonte, con intervalos de confianza (el intervalo central del 90% cubrió el 90,61% de los resultados en evaluación).
- Estimación de volatilidad realizada a partir de los segundos momentos de los retornos individuales de cinco minutos.
- Clasificación de riesgo de volatilidad: para un umbral ilustrativo de 50 pb a una hora, el modelo marcó el 26,9% de las ventanas con una tasa de incumplimiento observada del 81,5% cuando se marcaba y del 9,9% en caso contrario (ROC AUC de 0,940 global).
- Capacidad de ranking relativo de horas dentro de un mismo símbolo (AUC medio de 0,856 frente a la mediana realizada del propio símbolo).
- El timing direccional está deshabilitado según la model card.
- No se documentan capacidades de generación de texto, código, visión, tool calling ni agentes, coherentes con su pipeline de time-series-forecasting.

## Casos de uso

- Gestión de riesgo intradía en mesas de trading: el modelo proporciona un pronóstico de volatilidad realizada a una hora que puede alimentar límites de exposición o alertas cuando la volatilidad prevista supera un umbral configurable, aprovechando la separación observada entre ventanas marcadas (81,5% de incumplimiento) y no marcadas (9,9%).
- Evaluación retrospectiva de estrategias de volatilidad: los 12 horizontes con 21 cuantiles permiten construir intervalos de confianza para backtesting de estrategias que dependen de la distribución de retornos a 5, 15, 30 y 60 minutos.
- Monitorización de liquidez y regímenes de mercado en ETF sectoriales: la model card muestra pronósticos a las 10:00 para ETF de energía, financieros, tecnología y salud, lo que permite comparar regímenes de volatilidad entre sectores en la misma sesión.
- Investigación académica en forecasting financiero: el modelo sirve como referencia reproducible (formato ONNX, licencia abierta) para comparar métodos de predicción distribucional frente a baselines empíricos y LightGBM con las mismas 47 características.
- Sistemas de alerta temprana en infraestructuras de datos de mercado: al ejecutarse con onnxruntime, puede integrarse en pipelines de ingesta de barras de cinco minutos para emitir pronósticos cada cinco minutos sin dependencias de GPU.
- Análisis de riesgo de cartera a corto plazo: la estimación de volatilidad realizada a una hora puede agregarse entre símbolos para aproximar el riesgo agregado de una cesta de ETF durante la sesión.
- Validación de modelos de trading direccional: aunque el timing direccional está deshabilitado, las distribuciones de retorno permiten evaluar si una señal direccional externa cae dentro de los intervalos previstos, usando el modelo como filtro de riesgo.

## Benchmarks y rendimiento

Resultados en held-out: 160.072 ventanas en 114 fechas de trading del 1 de julio al 11 de diciembre de 2026. La cobertura del intervalo central del 90% fue del 90,61% y la dirección mediana fue correcta en el 49,90% de los retornos no nulos.

| Comparador | Ventanas | Pérdida Intra | Pérdida comparador | Diferencia (IC 95%) | MAE vol Intra | MAE vol comparador | Diferencia vol (IC 95%) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Empirical | 160.072 | 17,4978 | 17,6456 | [-0,183; -0,117] | 9,083 | 10,093 | [-1,097; -0,929] |
| LightGBM | 160.072 | 17,4978 | 17,4688 | [-0,006; +0,067] | 9,083 | 9,082 | [-0,030; +0,035] |
| Perf / Vol 1.0 | 2.046 | 17,8093 | 18,5819 | [-0,972; -0,580] | 9,080 | 10,762 | [-2,068; -1,357] |

La pérdida es el doble de la pérdida pinball media en 21 cuantiles y 12 horizontes, en log basis points. Menor es mejor; las diferencias negativas favorecen a Intra.

| Horizonte | Pérdida de retorno | Cobertura 90% | Dirección sin empates | RMS MAE de volatilidad |
|---|---:|---:|---:|---:|
| 5 min | 7,851 | 90,30% | 51,52% | 8,349 |
| 15 min | 12,875 | 90,99% | 50,48% | 9,223 |
| 30 min | 17,664 | 90,66% | 49,85% | 10,135 |
| 60 min | 23,980 | 90,90% | 49,57% | 11,967 |

Los 12 símbolos excluidos de todo el ajuste tuvieron 29.711 ventanas y una cobertura del 91,01%. La puerta de validación exigía que el límite superior del intervalo de confianza de las diferencias de pérdida fuese inferior a cero frente a cada comparador, mejores estimaciones puntuales en símbolos no vistos y una cobertura agregada del 87–93%; según la model card, la distribución de retornos no superó dicha puerta.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 8,93 millones de parámetros y un repositorio de 0,1 GB, la huella es muy reducida y cabe en CPU y en cualquier GPU consumer.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer (incluso integradas) es suficiente, y la ejecución con onnxruntime puede realizarse en CPU.
- Cabe en GPU consumer: sí, con amplio margen.
- Opciones de despliegue: onnxruntime (librería declarada), con pesos también en safetensors. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Crystal Intra Alpha | 8,93 M | No disponible | Pérdida 17,4978 (vs Empirical 17,6456; vs LightGBM 17,4688) | mistral-modified-mit | Hugging Face (39 descargas) |
| Empirical (baseline) | No aplica | No aplica | Pérdida 17,6456; MAE vol 10,093 | No aplica | Baseline de la model card |
| LightGBM (baseline) | No disponible | No aplica | Pérdida 17,4688; MAE vol 9,082 | No disponible | Baseline de la model card |
| Perf / Vol 1.0 (modelos Crystal previos) | No disponible | No disponible | Pérdida 18,5819; MAE vol 10,762 | No disponible | Hugging Face (balllvin/crystal-intra-1.0) |

Frente a los baselines, Intra mejora claramente a Empirical en pérdida y volatilidad, pero no supera a LightGBM en pérdida de retorno (la diferencia incluye el cero en su intervalo de confianza) y empata en MAE de volatilidad. Frente a los modelos previos Perf/Vol 1.0, la comparación se limita a 2.046 ventanas y los autores advierten de posible solapamiento de fechas.

## Limitaciones y advertencias

- La model card declara que la distribución de retornos no superó la puerta de validación y que el timing direccional está deshabilitado; no debe usarse para decisiones direccionales.
- La dirección mediana solo fue correcta en el 49,90% de los retornos no nulos, prácticamente equivalente a azar.
- El intervalo central del 90% no es un techo de precio: en el ejemplo del 11 de diciembre de 2026, el movimiento observado (+79,4 pb) quedó fuera del intervalo previsto a las 10:00 (-59,4 a +64,4 pb).
- La superposición con los datos de preentrenamiento del modelo base es desconocida, lo que impide descartar fuga de información.
- Las fechas de test posteriores a octubre pueden solaparse con los datos de ajuste de los modelos Perf y Vol 1.0, según la propia model card.
- Todos los resultados son simulaciones históricas; no hay evidencia de rendimiento en vivo.
- La licencia mistral-modified-mit impone condiciones adicionales respecto a MIT; deben revisarse antes de uso comercial.
- El modelo solo cubre acciones y ETF estadounidenses en horario regular y horizontes de hasta una hora; no se documentan otros mercados ni idiomas.
- El umbral relativo por símbolo (AUC 0,856) es solo para evaluación retrospectiva, no para uso operativo.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí el riesgo de sobreconfianza en distribuciones mal calibradas; la cobertura observada (90,61%) está cerca del nominal, pero las colas pueden fallar en episodios de estrés.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/balllvin/crystal-intra-alpha
- Dataset de benchmarks: https://huggingface.co/datasets/balllvin/crystal-intra-benchmarks
- Modelo previo Rolling Intra 1.0: https://huggingface.co/balllvin/crystal-intra-1.0
- Vídeo de sesión: https://huggingface.co/balllvin/crystal-intra-alpha/resolve/main/assets/session.mp4
- Replay interactivo: https://huggingface.co/balllvin/crystal-intra-alpha/resolve/main/assets/Crystal.html?download=true
- Modelo base: https://huggingface.co/mistralai/Timestral-5M
