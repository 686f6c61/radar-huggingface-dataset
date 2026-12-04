# abel-lab/Simons-178M

## Resumen

Simons-178M es un modelo fundacional de series temporales desarrollado por Abel AI Lab, orientado a la previsión probabilística. Con 177,7 millones de parámetros, resuelve el problema de generar pronósticos con incertidumbre cuantificada (9 cuantiles entre 0,1 y 0,9) sobre series univariantes y multivariantes, admitiendo además covariables conocidas en el futuro. Es relevante porque combina una ventana de contexto muy amplia (hasta 32.768 pasos temporales) con soporte nativo para hasta 32 variables y 16 covariables por serie, algo poco habitual en modelos de este tamaño.

La arquitectura es un transformer causal que opera sobre parches de 32 pasos temporales y añade después una capa de atención entre las variables de una misma serie. El modelo se distribuye con pesos en safetensors y una librería propia (`simons`), con integraciones para GluonTS y TimeCopilot, lo que facilita su adopción en pipelines de forecasting existentes.

Su publicación incluye resultados declarados en tres leaderboards públicos (GIFT-Eval, fev-bench y TIME), lo que permite situarlo frente a alternativas de la categoría. La licencia openmdw-1.1 y el hecho de que el código de la librería sea Apache-2.0 simplifican su evaluación y uso comercial, aunque conviene revisar los términos concretos de openmdw-1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal sobre parches de 32 pasos + atencion entre variables; 12 capas, anchura 1024, 16 cabezas |
| Parametros totales | 177.746.208 (177,7M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 32.768 pasos temporales de historia; 512 pasos por pasada forward |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numerico de series temporales, no linguistico) |
| Licencia | openmdw-1.1 (pesos); codigo de la libreria Apache-2.0 |
| Formato de pesos | safetensors |
| Entradas | hasta 32 variables y 16 covariables futuras conocidas por serie (numericas o categoricas); NaN marca valores faltantes |
| Salidas | 9 cuantiles (0,1 a 0,9) |
| Horizonte | 512 pasos por pasada; horizontes mayores por bloques |
| Framework de inferencia | PyTorch (CPU o GPU), paquete `simons` >= 0.1.0 |
| Tamano del repositorio | 0,7 GB |

## Arquitectura y entrenamiento

El modelo es un transformer causal que tokeniza la serie en parches de 32 pasos temporales y procesa la secuencia de parches con 12 capas de anchura 1024 y 16 cabezas de atención. Sobre esa representación aplica una segunda capa de atención entre las distintas variables (variates) de una misma serie, lo que le permite modelar dependencias multivariantes de hasta 32 variables. Admite covariables conocidas en el futuro (hasta 16 por serie, numéricas o categóricas) y descarta las covariables solo pasadas. La salida son 9 cuantiles, lo que habilita previsión probabilística directa sin muestreo.

El entrenamiento consta de cuatro etapas, desde un preentrenamiento sintético hasta un post-entrenamiento sobre datos reales. Los pesos publicados son la media uniforme de dos continuaciones del entrenamiento (model soup), una técnica de promediado de pesos que suele mejorar robustez y calibración. El corte de conocimiento de los datos reales es octubre de 2026, con la mayoría de conjuntos terminando antes; el autor publica un desglose por dominio del corte temporal. El conjunto de preentrenamiento es `abel-lab/Simons-Pretrain`. No se detalla en la información disponible el número total de tokens ni la composición exacta del dataset.

## Capacidades

- Previsión probabilística de series temporales con 9 cuantiles de salida.
- Soporte de series univariantes y multivariantes (hasta 32 variables).
- Manejo de covariables futuras conocidas (hasta 16 por serie), numéricas y categóricas.
- Tratamiento de valores faltantes mediante NaN.
- Contexto largo de hasta 32.768 pasos temporales, útil para estacionalidades largas y series de alta frecuencia.
- Horizontes largos mediante predicción por bloques de 512 pasos.
- Integración con GluonTS (`SimonsPredictor`) y TimeCopilot (`FoundationForecast`).
- Inferencia en CPU o GPU vía PyTorch.
- No es un modelo de lenguaje: no soporta tool calling, agentes ni capacidades multilingües en sentido textual.

## Casos de uso

- Previsión de demanda energética: el modelo puede consumir series horarias de consumo con covariables de calendario y temperatura, y devolver cuantiles para planificación de capacidad y gestión de picos, aprovechando su contexto de hasta 32.768 pasos para capturar estacionalidades anuales.
- Planificación de inventario en retail: con series de ventas por producto y covariables de promociones conocidas de antemano, genera distribuciones de demanda que alimentan políticas de stock con niveles de servicio objetivo.
- Predicción de tráfico y movilidad: series multivariantes de sensores con covariables de festivos permiten pronosticar flujos por franja horaria y cuantificar la incertidumbre para enrutamiento y gestión de incidentes.
- Monitorización de infraestructura y capacity planning: series de métricas (CPU, latencia, throughput) con contexto largo para detectar patrones estacionales y anticipar saturación con bandas de confianza.
- Previsión financiera de series agregadas: modelado de métricas de negocio (ingresos, transacciones) con cuantiles para escenarios pesimista/base/optimista en reporting y presupuestación.
- Integración en pipelines de MLOps de forecasting: uso vía GluonTS o TimeCopilot dentro de frameworks existentes, sustituyendo o complementando modelos estadísticos clásicos en backtesting automatizado.
- Análisis de series con datos faltantes: el tratamiento nativo de NaN permite trabajar con sensores intermitentes o registros incompletos sin imputación previa manual.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente en la información disponible). Las métricas MASE y CRPS se expresan relativas a Seasonal Naive; en fev-bench se reportan como skill score porcentual.

| Benchmark | Metrica | Valor | Fuente |
|---|---|---|---|
| GIFT-Eval | MASE (relativo a Seasonal Naive) | 0,6754 | Leaderboard GIFT-Eval |
| GIFT-Eval | CRPS (relativo a Seasonal Naive) | 0,4609 | Leaderboard GIFT-Eval |
| fev-bench | SQL skill score (%) | 48,57 | Leaderboard fev-bench |
| fev-bench | MASE skill score (%) | 37,43 | Leaderboard fev-bench |
| TIME | MASE (relativo a Seasonal Naive) | 0,6393 | Leaderboard TIME |
| TIME | CRPS (relativo a Seasonal Naive) | 0,5347 | Leaderboard TIME |

No se han publicado en la información disponible resultados comparativos directos frente a modelos concretos de la misma categoría; las cifras anteriores son las declaradas por el autor y marcadas como no verificadas.

## Requisitos de hardware

- VRAM estimada para inferencia: con 177,7M de parámetros en fp32, aproximadamente 0,7 GB de pesos; en fp16/bf16, en torno a 0,35 GB. El consumo real depende del tamaño del lote, del número de series y de la longitud de contexto (hasta 32.768 pasos), que es el factor dominante en memoria de activaciones.
- GPU recomendadas: cualquier GPU con suficiente memoria para el lote y contexto elegidos; para lotes grandes y contextos largos se recomiendan A100 o H100. Para uso moderado, RTX 4090 o GPUs consumer con 8-24 GB son suficientes.
- Cabe en GPU consumer: sí, dado el reducido tamaño de pesos; la limitación práctica es la memoria de activaciones con contextos muy largos o lotes grandes.
- Opciones de despliegue: paquete `simons` sobre PyTorch (CPU o GPU), con integraciones para GluonTS y TimeCopilot. No se documentan en la información disponible soportes específicos para vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de parámetros, contexto, rendimiento o licencia de modelos comparables de la misma categoría (modelos fundacionales de series temporales). Por tanto, la comparativa se indica como no disponible. Para contextualizar, el modelo declara resultados en GIFT-Eval, fev-bench y TIME, que son los leaderboards de referencia donde pueden contrastarse sus cifras frente a otras propuestas de la categoría.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y están marcados como no verificados; conviene contrastarlos en los leaderboards oficiales antes de tomar decisiones.
- El corte de conocimiento de los datos reales es octubre de 2026, con la mayoría de conjuntos terminando antes; series con dinámicas posteriores o cambios de régimen recientes pueden no estar bien representadas.
- Límite de 32 variables y 16 covariables futuras por serie; series más anchas requieren estrategias de agregación o particionado.
- El horizonte por pasada es de 512 pasos; horizontes mayores dependen de la predicción por bloques, lo que puede acumular error.
- No es un modelo de lenguaje: no admite instrucciones en lenguaje natural, tool calling ni razonamiento multi-paso simbólico.
- Riesgo de mala calibración en dominios poco representados en el preentrenamiento; se recomienda backtesting por dominio antes de producción.
- Sesgos potenciales derivados de la composición del dataset de preentrenamiento (no detallada en la información disponible).
- Licencia openmdw-1.1 para los pesos: es necesario revisar sus términos concretos para uso comercial; el código de la librería es Apache-2.0.
- La librería requiere `simons` >= 0.1.0 y Python 3.10+; versiones anteriores pueden no ser compatibles con los pesos publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abel-lab/Simons-178M
- Dataset de preentrenamiento: https://huggingface.co/datasets/abel-lab/Simons-Pretrain
- Repositorio GitHub: https://github.com/Abel-ai-lab/Simons
- Paquete PyPI: https://pypi.org/project/simons-forecasting/
- Blog de lanzamiento: https://abel.ai/research/introducing-simons/
- Proyecto base nanoTSFM: https://github.com/Abel-ai-lab/nanoTSFM
- Leaderboard GIFT-Eval: https://huggingface.co/spaces/Salesforce/GIFT-Eval
- Leaderboard fev-bench: https://huggingface.co/spaces/autogluon/fev-bench
- Leaderboard TIME: https://huggingface.co/spaces/Real-TSF/TIME-leaderboard
- Integracion TimeCopilot: https://github.com/TimeCopilot/foundationforecast
- Documentacion de inicio (GluonTS): https://github.com/Abel-ai-lab/Simons/blob/main/docs/GETTING_STARTED.md
