# balllvin/crystal-perf-1.0

## Resumen

Crystal Perf 1.0 es un modelo de predicción de series temporales financieras desarrollado por el usuario balllvin, afinado a partir de `mistralai/Timestral-209M` (209,3 millones de parámetros). Su tarea no es generar texto, sino producir distribuciones de retorno cuantílicas: para cada activo y cada intervalo de tiempo (desde 5 minutos hasta mensual) emite 21 cuantiles de retorno acumulado en horizontes de 1 a 20 barras, junto con la probabilidad de cierre al alza y una puntuación de entrada ajustada al riesgo.

El modelo se entrenó de forma universal sobre 1.155 acciones y ETF globales (EE. UU., Europa, APAC y Canadá), seis marcos temporales y cinco regímenes de mercado plurianuales, reservando 150 símbolos completamente no vistos para evaluación. Se distribuye en formato ONNX con cuantización INT8, lo que permite inferencia en CPU en torno a 17,8 ms por pronóstico sin GPU.

Su relevancia actual radica en que sustituye el pronóstico puntual por una distribución calibrada de escenarios (pesimista, mediana y alcista), algo útil para dimensionamiento de posiciones y gestión de riesgo. La ficha se basa exclusivamente en la model card y en los metadatos de Hugging Face; los detalles de arquitectura interna y de datos de entrenamiento más allá de lo declarado no están disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de mistralai/Timestral-209M); detalles internos no disponibles |
| Parametros totales | 209.312.256 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (acepta al menos 30 precios de cierre recientes) |
| Tipos de cuantizacion | INT8 (ONNX); paridad declarada de +0,0498 % de deriva CRPS frente al modelo sin cuantizar |
| Idiomas soportados | No aplica (modelo de series temporales, no lingüístico) |
| Licencia | mistral-modified-mit (etiqueta `license: other` en Hugging Face) |
| Formato de pesos | ONNX, safetensors |
| Libreria de inferencia | onnxruntime |
| Tamano del repositorio | 2,0 GB |
| Modelo base | mistralai/Timestral-209M |
| Entradas | Series de precios de cierre (mínimo 30 barras) |
| Salidas | 21 cuantiles por horizonte (1 a 20 barras), probabilidad alcista, puntuación de entrada |
| Marcos temporales | 5m, 15m, 1h, 1d, 1W, 1M |
| Descargas / likes | 50 / 0 |

## Arquitectura y entrenamiento

El modelo parte de `mistralai/Timestral-209M`, un transformer de 209 millones de parámetros orientado a series temporales, y se distribuye como grafo ONNX cuantizado a INT8 para ejecución en CPU mediante onnxruntime. La model card no detalla la configuración de capas, el mecanismo de atención ni la tokenización de las series de precios; esa información no está disponible.

El entrenamiento se realizó con un único modelo universal sobre 1.155 activos globales, seis marcos temporales y cinco regímenes de mercado (2020, 2022, 2024, 2025 y 2026), con 150 símbolos retenidos como conjunto no visto. El archivo de entrenamiento purgado contiene 6.932.471 ventanas, con un embargo mínimo de 46 barras entre ventanas de entrenamiento y evaluación para evitar fuga de información. Los modelos de referencia (LightGBM y Random Walk) se ajustaron sobre el mismo archivo con hasta 1.000.000 y 500.000 ventanas respectivamente, sin ajuste específico por benchmark. La evaluación final cubre 97.927 ventanas de prueba en 1.151 símbolos.

## Capacidades

- Pronóstico probabilístico de retornos: 21 cuantiles por horizonte, desde el escenario pesimista hasta la cola superior, en horizontes de 1 a 20 barras.
- Cobertura multi-marco temporal: un mismo modelo sirve para 5m, 15m, 1h, 1d, 1W y 1M.
- Probabilidad de cierre al alza y puntuación de entrada ajustada al riesgo por pronóstico.
- Generalización cross-market: funciona sobre acciones y ETF de EE. UU., Europa, APAC y Canadá, incluidos símbolos no vistos en entrenamiento.
- Robustez por régimen: evaluación específica en regímenes de caída (crash) y rebote (rebound).
- Inferencia en CPU sin GPU, con latencia declarada de 17,8 ms por pronóstico.
- Entrada mínima de 30 precios de cierre, lo que simplifica la integración en pipelines existentes.
- No soporta tool calling, agentes, visión, audio ni generación de texto: es un modelo puramente numérico.

## Casos de uso

- Dimensionamiento de posiciones por presupuesto de riesgo: usar el cuantil p10 como presupuesto de pérdida (por ejemplo, objetivo de drawdown 1 de cada 10) para calcular el tamaño de la posición; la model card reporta un retorno realizado en el percentil 10 de -10,31 % frente a un objetivo del -10 %.
- Gestión de riesgo intradía: pronosticar la distribución de retorno de la próxima hora en barras de 5 minutos para ETF sectoriales y ajustar límites de exposición en consecuencia.
- Ejecución de órdenes limitadas: emplear los cuantiles de corto plazo para fijar descuentos de compra límite causales a 20 barras; el modelo declara una tasa de ejecución del 45,26 % con un ahorro de +116,65 pb en órdenes ejecutadas.
- Señalización sistemática multi-activo: generar pronósticos para una cesta amplia de acciones y ETF globales en varios marcos temporales con un único modelo, reduciendo la complejidad de mantener un modelo por mercado.
- Monitorización de régimen de mercado: comparar la distribución pronosticada con el retorno observado para detectar desviaciones (por ejemplo, movimientos que rompen la banda del 80 % central) y activar alertas de riesgo.
- Investigación cuantitativa y backtesting: integrar el modelo en un motor de backtest offline (la model card ofrece una reproducción interactiva en HTML) para evaluar estrategias de entrada y salida sobre datos históricos.
- Análisis de activos poco cubiertos: al generalizar a símbolos no vistos, puede aplicarse a valores sin historial propio suficiente, siempre que se aporten al menos 30 cierres.

## Benchmarks y rendimiento

Resultados declarados en la model card (índice compuesto: mayor es mejor; CRPS y pinball: menor es mejor):

| Benchmark | Metrica | Crystal Perf 1.0 | LightGBM | Random Walk |
|---|---|---:|---:|---:|
| Same-Day Entry | Save (pb) | -14,05 | -12,31 | -13,57 |
| Horizon Trajectory | CRPS todas las TF | 2,0117 | 2,0224 | 2,0288 |
| Crash Regime | Pinball p10 | 1,4981 | 1,5138 | 1,5115 |
| Rebound Regime | CRPS de régimen | 1,8199 | 1,8240 | 1,8422 |
| Unseen Cross-Market | CRPS no visto | 1,9873 | 2,0028 | 2,0226 |
| Indice global | Compuesto | 107,6 | 101,8 | 90,7 |

Detalles adicionales aportados por el autor: en Same-Day Entry, Crystal Perf 1.0 logra la mayor tasa de ejecución (45,26 % frente a 36,34 % de LightGBM y 38,50 % de Random Walk) y un ahorro de +116,65 pb en órdenes ejecutadas, aunque queda por detrás en el ahorro medio global por el coste de las órdenes no ejecutadas que caen al cierre (-122,10 pb de media). En Horizon Trajectory, con presupuesto de pérdida p10 del 10 %, el retorno realizado en el percentil 10 fue de -10,31 % (0,31 puntos de desviación frente al objetivo, frente a 0,92 puntos de LightGBM). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) porque no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo está pensado para CPU con onnxruntime.
- Memoria RAM estimada: el repositorio ocupa 2,0 GB, por lo que se recomienda al menos 4 GB de RAM libre para cargar el grafo ONNX y los tensores.
- GPU recomendadas: no aplica; cualquier GPU sería innecesaria para la latencia declarada.
- Compatibilidad con GPU de consumo: irrelevante para el caso de uso; el modelo cabe holgadamente en cualquier equipo moderno por CPU.
- Opciones de despliegue: onnxruntime (librería declarada), con posibilidad de servir el grafo desde un servicio propio en Python; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia: 17,8 ms por pronóstico completo en CPU estándar según el autor.
- Throughput: no disponible de forma agregada; puede estimarse a partir de la latencia por pronóstico.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Crystal Perf 1.0 | Transformer de series temporales (ONNX INT8) | 209,3 M | Mínimo 30 cierres; horizontes 1-20 barras | mistral-modified-mit | Hugging Face (balllvin/crystal-perf-1.0) |
| LightGBM (referencia del autor) | Gradient boosting | No disponible | Ventanas del mismo archivo purgado | No disponible | Referencia interna del benchmark |
| Random Walk (referencia del autor) | Modelo ingenuo | No aplica | Último precio como pronóstico | No disponible | Referencia interna del benchmark |
| mistralai/Timestral-209M | Transformer de series temporales (modelo base) | 209,3 M | No disponible | No disponible en la información | Hugging Face (modelo base) |

La comparación se limita a las referencias incluidas por el autor; no se dispone de datos de otros modelos financieros comparables en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de mercado: la propia model card advierte que el borde de la banda de percentiles no es un techo de precio; en el ejemplo del 11 de diciembre de 2026, el retorno observado de SPY (+79,4 pb) quedó fuera del intervalo central del 80 % del pronóstico de las 10:00.
- Sin garantía de rendimiento: los benchmarks son internos del autor y se basan en su propio archivo purgado; no han sido replicados de forma independiente.
- Desempeño inferior en ahorro medio de ejecución: en Same-Day Entry, Crystal Perf 1.0 queda por detrás de LightGBM (-14,05 pb frente a -12,31 pb) por el coste de las órdenes no ejecutadas.
- Sesgo de datos: entrenado con 1.155 activos de EE. UU., Europa, APAC y Canadá; el comportamiento en mercados no representados (por ejemplo, frontera o emergentes fuera de APAC) no está documentado.
- Dependencia del régimen: aunque se evaluó en cinco regímenes, no hay garantía de generalización a condiciones de mercado no presentes en el archivo de entrenamiento.
- Licencia: `mistral-modified-mit` con etiqueta `other`; es necesario revisar el archivo LICENSE antes de un uso comercial, ya que las condiciones exactas no se detallan en la información disponible.
- Uso no lingüístico: no soporta generación de texto, tool calling, agentes, visión ni audio; cualquier expectativa en ese sentido es un error de categoría.
- Idiomas: no aplica; la ausencia de metadatos de idioma en Hugging Face no debe interpretarse como soporte multilingüe.
- Alucinación: en el contexto de series temporales, el riesgo equivalente es emitir distribuciones mal calibradas en activos o marcos temporales alejados de la distribución de entrenamiento; se recomienda validación out-of-sample antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/balllvin/crystal-perf-1.0
- Modelo base: https://huggingface.co/mistralai/Timestral-209M
- Dataset de benchmarks intradía: https://huggingface.co/datasets/balllvin/crystal-intra-benchmarks
- Benchmark Same-Day Entry: https://huggingface.co/datasets/balllvin/crystal-v1-bench-sameday-entry
- Benchmark Horizon Trajectory: https://huggingface.co/datasets/balllvin/crystal-v1-bench-horizon-trajectory
- Benchmark Crash Regime: https://huggingface.co/datasets/balllvin/crystal-v1-bench-crash-regime
- Benchmark Rebound Regime: https://huggingface.co/datasets/balllvin/crystal-v1-bench-rebound-regime
- Benchmark Unseen Cross-Market: https://huggingface.co/datasets/balllvin/crystal-v1-bench-perf-unseen
- Vídeo de demostración: https://huggingface.co/balllvin/crystal-perf-1.0/resolve/main/assets/session.mp4
- Reproducción interactiva offline: https://huggingface.co/balllvin/crystal-perf-1.0/resolve/main/assets/Crystal.html?download=true
