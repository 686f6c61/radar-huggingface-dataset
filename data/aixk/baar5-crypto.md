# aixk/BAAR5-crypto

## Resumen

BAAR5-crypto es un modelo de clasificación tabular publicado por el usuario aixk en Hugging Face, orientado a datos financieros o de criptomonedas según indica su nombre. Se distribuye en formato ONNX y safetensors, con un pipeline declarado de `tabular-classification` y licencia MIT. El repositorio ocupa 0,0 GB y los metadatos del Hub indican 33.935 parámetros de pesos completos, lo que lo sitúa en la categoría de modelos ligeros para inferencia en tablas.

La model card es extremadamente breve: menciona una variante "Unified-3m5m15m ONNX" de 0,79 MB con entrada de dimensión `N x 249` y 522 árboles, así como un resultado de backtest etiquetado como "Unified Limit" con 51 operaciones, tasa de acierto del 45,1 %, retorno de +7,87 %, factor de beneficio de 1,29 y drawdown máximo de -10,44 %. No se documenta arquitectura interna, datos de entrenamiento ni proceso de validación.

Su relevancia es limitada y experimental: no hay descargas, un único "like" y ninguna documentación técnica más allá de esas dos líneas. Debe tratarse como un artefacto de investigación o prueba de concepto, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el nombre "Trees=522" sugiere un ensamblado de árboles de decisión, sin confirmar) |
| Parametros totales | 33.935 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo tabular, no secuencial) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | ONNX y safetensors |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna en la model card. Los únicos indicios son el pipeline `tabular-classification`, el tamaño del artefacto ONNX (0,79 MB), la forma de entrada `N x 249` (249 características por muestra) y la referencia a 522 árboles, lo que apunta a un modelo basado en árboles de decisión o un ensamblado (por ejemplo, gradient boosting o random forest) exportado a ONNX. No se especifica si el entrenamiento empleó datos de criptomonedas, qué periodo cubre, ni si hubo validación cruzada o separación temporal.

Tampoco se documentan datos de entrenamiento, número de tokens (no aplica en tabular), técnicas de regularización, ni proceso de ajuste. La única métrica reportada es un backtest con 51 operaciones, insuficiente para evaluar robustez estadística.

## Capacidades

- Clasificación tabular sobre vectores de 249 características.
- Inferencia mediante ONNX Runtime, lo que permite despliegue en CPU y en entornos con requisitos mínimos.
- Exportación también en safetensors, aunque el pipeline declarado es ONNX.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No se documenta modo de razonamiento extendido ni capacidades de visión o audio.
- No se documenta generación de texto.

## Casos de uso

- Señales de trading algorítmico: el modelo clasificaría vectores de 249 características extraídas de velas o indicadores para emitir una señal binaria o multiclase; el backtest reportado (51 operaciones) sugiere ese uso, aunque su validez estadística es muy limitada.
- Filtrado de operaciones en pipelines de ejecución: podría actuar como capa de veto sobre señales generadas por otras estrategias, aprovechando su bajo coste de inferencia en ONNX Runtime.
- Clasificación de regímenes de mercado: con 249 features de entrada, podría entrenarse o reutilizarse para etiquetar periodos de alta o baja volatilidad, siempre que se validen los datos de entrenamiento.
- Prototipado rápido en notebooks: su tamaño (0,79 MB) permite cargarlo y ejecutarlo en CPU sin dependencias pesadas, útil para experimentos exploratorios.
- Integración en servicios embebidos: al ser ONNX, puede desplegarse en edge o en contenedores ligeros con ONNX Runtime, sin GPU.
- Evaluación comparativa de estrategias: como referencia base en estudios de backtesting, aunque con la advertencia de que el modelo no está validado fuera del periodo reportado.

## Benchmarks y rendimiento

La model card reporta únicamente métricas de backtest, no benchmarks estándar de clasificación tabular:

| Metrica | Valor |
|---|---|
| Operaciones (Trades) | 51 |
| Tasa de acierto (WR) | 45,1 % |
| Retorno (Ret) | +7,87 % |
| Factor de beneficio (PF) | 1,29 |
| Drawdown maximo (MDD) | -10,44 % |
| Tamano ONNX | 0,79 MB |
| Entrada | N x 249 |
| Arboles | 522 |

No se han publicado resultados de benchmarks estándar (por ejemplo, AUC, F1, accuracy en conjuntos públicos) en la información disponible. El número de operaciones (51) es demasiado bajo para extraer conclusiones estadísticamente significativas.

## Requisitos de hardware

- VRAM estimada: 0 GB en GPU; el modelo cabe holgadamente en CPU (0,79 MB en ONNX).
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente.
- Cabe en GPU consumer: sí, en cualquier GPU o incluso sin GPU.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), y potencialmente cualquier runtime compatible con ONNX; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos tabulares.
- Latencia y throughput: no disponibles; por el tamaño (33.935 parámetros y 522 árboles) se espera latencia de microsegundos a milisegundos por muestra en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No disponible. No se han identificado modelos comparables en la información proporcionada, y el autor no referencia alternativas. Como referencia genérica de la categoría, modelos tabulares basados en árboles exportados a ONNX (por ejemplo, exportaciones de scikit-learn o LightGBM) comparten este perfil de tamaño y despliegue, pero no se dispone de datos concretos para comparar rendimiento.

## Limitaciones y advertencias

- Documentación mínima: la model card no describe arquitectura, datos de entrenamiento, periodo temporal ni metodología de validación.
- Riesgo de sobreajuste y de sesgo de supervivencia en el backtest: 51 operaciones y métricas sin intervalo de confianza no permiten afirmar que el rendimiento se mantenga fuera de muestra.
- El resultado de backtest (+7,87 % de retorno, PF 1,29) es modesto y podría deberse a azar; no debe interpretarse como evidencia de rentabilidad futura.
- Sin información sobre idiomas, sesgos ni distribución de los datos de entrenamiento.
- Licencia MIT: permite uso comercial, pero sin garantías; el autor no ofrece soporte ni mantenimiento (0 descargas, 1 like, repositorio de 0,0 GB).
- No apto para producción sin una reevaluación independiente con datos fuera de muestra y validación temporal.
- El nombre "crypto" sugiere un dominio financiero volátil; cualquier uso con capital real conlleva riesgo de pérdida.

## Enlaces

- Hugging Face: https://huggingface.co/aixk/BAAR5-crypto
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
