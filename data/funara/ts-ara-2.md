# funara/ts-ara-2

## Resumen

`ts-ara-2` es un sistema de predicción probabilística de series temporales en modo zero-shot publicado por el usuario `funara` bajo licencia Apache-2.0. No es un modelo entrenado desde cero: envuelve el backbone neuronal `amazon/chronos-3-large` (36 capas, 103 cuantiles de salida, hasta 32.768 pasos de contexto y horizontes de 1.024 pasos) y le añade un motor de inferencia causal (`ts-ara` v2) junto con un runtime ONNX sin dependencia de PyTorch.

Su relevancia práctica está en el empaquetado: ofrece el backbone en dos niveles (una versión cuantizada SmoothQuant Mixed-INT8 de 1.437,56 MB y una versión sin cuantizar W16A32 de 2.677,69 MB) con inferencia en CPU a 181 ms de mediana (p50) y 2,61 GB de RAM pico en el tier cuantizado, lo que permite ejecutar un modelo de pronóstico de系列 temporales de gran tamaño sin GPU y sin stack de PyTorch.

El autor reporta el primer puesto en las 20 tareas oficiales de `fev-mini` frente a los 72 modelos base de `autogluon/fev`, con una mejora marginal sobre el propio Chronos-3 Large (96,32 % frente a 95,62 % de win rate en SQL). El repo ocupa 4,3 GB y no registra descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone transformer Chronos-3 Large (36 capas) exportado a ONNX opset-18, con motor causal `ts-ara` v2 y runtime `onnxruntime` sin PyTorch |
| Parametros totales | No disponible (el autor no declara el recuento; el tier sin cuantizar ocupa 2.677,69 MB en W16A32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32.768 pasos de serie temporal; horizontes de predicción de hasta 1.024 pasos |
| Tipos de cuantizacion | SmoothQuant Mixed-INT8 (tier `ts-ara-2`, con 9 nodos `MatMul` de `ResidualBlock` de patch de entrada/salida mantenidos en FP32) y W16A32 sin cuantizar (tier `ts-ara-2-raw`) |
| Idiomas soportados | No disponible (modelo numérico de series temporales; no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset-18); el tier raw incluye fichero `.data` externo |
| Salida | 103 cuantiles por paso de predicción |
| Pipeline | `time-series-forecasting` |
| Modelo base | `amazon/chronos-3-large` |
| Tamano del repo | 4,3 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es el backbone `amazon/chronos-3-large`, un transformer de 36 capas especializado en series temporales que produce una distribución predictiva mediante 103 niveles de cuantil. Sobre ese backbone, `ts-ara-2` no reentrena pesos: aplica una cadena de post-procesado y escalado en tiempo de test estrictamente causal. El autor no documenta en la model card el número de tokens, la composición del dataset ni si hubo RLHF o DPO; esos datos corresponden al modelo base y no se detallan aquí.

Las innovaciones técnicas declaradas son cuatro. Primera, cuantización SmoothQuant Mixed-INT8 con nodos de patch de entrada y salida en FP32 para preservar precisión numérica. Segunda, escalado multi-vista en tiempo de test con promediado horizontal de cuantiles (Vincentization) sobre vistas causales: upsampling multi-resolución 4x/2x para historiales cortos (≤1.024 pasos), una vista complementaria coarsened 0.5x con peso 0,15 activada solo en series sub-horarias (<1 h) y una vista de aislamiento de covariables pasadas con peso 0,20, inspirada en TimeH2O, que descarta drivers solo históricos conservando el target y las covariables futuras conocidas. Tercera, alineación de tendencia causal con diferenciación de primer orden para series diarias o más gruesas (activada con R² ≥ 0,7), promediado equivariante ante cambio de signo, recorte a no negativo para targets no negativos y redondeo a entero para series enteras. Cuarta, runtime sin PyTorch con batching por buckets de longitud irregular, soporte unificado de DataFrames de pandas, polars y pyarrow vía narwhals, alineación opcional de calendario por Fourier y calibración conformal online en NumPy puro (CQR + ACI + DtACI).

## Capacidades

- Pronóstico probabilístico zero-shot de series temporales univariantes y multivariantes, con 103 cuantiles de salida por paso.
- Contexto de hasta 32.768 pasos y horizontes de hasta 1.024 pasos, lo que cubre tanto series de alta frecuencia como históricos largos de baja frecuencia.
- Soporte de covariables: covariables futuras conocidas y covariables históricas, con una vista dedicada que aísla las pasadas para evitar fuga de información.
- Escalado en tiempo de test multi-resolución para historiales cortos y para series sub-horarias.
- Restricciones de dominio integradas: no negatividad, redondeo a entero y diferenciación causal para tendencias diarias o más gruesas.
- Calibración conformal online opcional (CQR, ACI, DtACI) para ajustar la cobertura de los intervalos.
- Ejecución en CPU o CUDA mediante `onnxruntime`, sin PyTorch.
- Batching por buckets de longitud irregular para lotes de series de distinta longitud.
- No dispone de capacidades de generación de texto, código, visión, audio, tool calling ni razonamiento multi-paso: es un modelo exclusivamente numérico de forecasting.

## Casos de uso

- Planificación de demanda en retail: el modelo pronostica ventas por SKU y tienda con intervalos calibrados gracias a los 103 cuantiles y a un contexto de hasta 32.768 pasos, suficiente para incluir varios ciclos estacionales anuales en series diarias.
- Gestión de capacidad en infraestructura: predicción de carga de CPU, tráfico de red o consumo eléctrico con covariables de calendario (festivos, fines de semana) mediante la alineación opcional por Fourier, ejecutándose en CPU a 181 ms p50 por lote.
- Mantenimiento predictivo: pronóstico de sensores de vibración o temperatura con covariables futuras conocidas (regímenes de operación planificados) y la vista de aislamiento de covariables pasadas para separar el efecto de drivers históricos.
- Previsión financiera de series sub-horarias: la vista coarsened 0.5x con peso 0,15 está diseñada específicamente para series con frecuencia inferior a una hora, útil en tick data agregado o métricas de mercado intradía.
- Cuantificación de riesgo e inventario: los intervalos conformales (CQR + ACI + DtACI) permiten fijar niveles de servicio y stocks de seguridad con cobertura empírica ajustada online, sin reentrenamiento.
- Despliegue en entornos sin GPU: el tier cuantizado cabe en 2,61 GB de RAM pico y no requiere PyTorch, por lo que es viable en contenedores CPU, edge o entornos con restricciones de dependencias.
- Forecasting de series enteras o no negativas: el redondeo a entero y el recorte a no negativo integrados evitan post-procesado manual en recuentos de eventos, tickets o unidades vendidas.

## Benchmarks y rendimiento

Evaluación zero-shot sobre las 20 tareas oficiales de `fev-mini` frente a los 72 modelos base de `autogluon/fev`, con `max_context_length=32768` y `batch_size=128`. SQL se refiere a la métrica de quantile loss escalada y MASE al error absoluto escalado medio.

| Rank (SQL / MASE) | Modelo | SQL win rate | SQL skill | SQL GMean | MASE win rate | MASE skill | MASE GMean |
|---|---|---|---|---|---|---|---|
| #1 / #1 | `ts-ara-2` | 96,32 % | 59,31 % | 0,5962 | 95,35 % | 50,19 % | 0,7514 |
| #2 / #2 | Chronos-3 (Large) | 95,62 % | 59,26 % | 0,5970 | 94,44 % | 50,14 % | 0,7521 |
| #3 / #3 | Chronos-3 (Base) | 94,24 % | 58,72 % | 0,6049 | 93,96 % | 49,53 % | 0,7613 |
| #4 / #4 | Chronos-3 (Small) | 89,31 % | 57,98 % | 0,6158 | 89,51 % | 48,77 % | 0,7728 |
| #5 / #5 | TimeRSI-1.5 | 87,85 % | 57,87 % | 0,6174 | 86,32 % | 48,73 % | 0,7734 |
| #6 / #6 | ChakraTS | 83,12 % | 56,25 % | 0,6410 | 80,62 % | 46,81 % | 0,8024 |
| #7 / #11 | D-wabi | 82,01 % | 57,29 % | 0,6258 | 76,94 % | 46,66 % | 0,8045 |
| #8 / #7 | ci-proto | 79,72 % | 57,45 % | 0,6236 | 79,93 % | 48,12 % | 0,7825 |
| #9 / #12 | Chronos-3 (Mini) | 78,96 % | 56,13 % | 0,6428 | 76,81 % | 46,33 % | 0,8096 |
| #10 / #9 | TSFM-1-120M | 78,68 % | 56,63 % | 0,6355 | 78,40 % | 47,36 % | 0,7940 |
| #22 / #22 | t0-gamma | 67,64 % | 54,60 % | 0,6652 | 65,76 % | 44,52 % | 0,8369 |

La ventaja sobre Chronos-3 Large es pequeña (0,70 puntos de win rate en SQL, 0,08 puntos de skill) y proviene del post-procesado causal, no de pesos nuevos. La mejora frente a `t0-gamma`, el linaje anterior del runtime, es de casi 29 puntos de win rate.

## Requisitos de hardware

- VRAM/RAM para inferencia: el tier `ts-ara-2` cuantizado declara 1.437,56 MB de artefacto y 2,61 GB de RAM pico en CPU; el tier `ts-ara-2-raw` sin cuantizar declara 2.677,69 MB de artefacto y 6,84 GB de RAM pico.
- GPU recomendadas: no disponible; el autor publica métricas de CPU (181 ms p50 en el tier cuantizado, 308 ms p50 en el raw) y el runtime soporta CUDA vía `onnxruntime`, pero no se detallan modelos de GPU ni cifras de throughput en GPU.
- Cabe en GPU de consumo: no disponible como dato explícito; por tamaño de artefacto, el tier cuantizado (≈1,4 GB) y el raw (≈2,7 GB) son compatibles con GPUs de consumo de 8 GB o más, aunque el autor no lo confirma.
- Opciones de despliegue: `onnxruntime` en CPU o CUDA mediante el paquete `ts-ara[onnx,dataframe]`; no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: 181 ms p50 (tier cuantizado) y 308 ms p50 (tier raw) en CPU; el throughput no se publica, aunque la evaluación usa `batch_size=128`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en `fev-mini` | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ts-ara-2` | No disponible (backbone Chronos-3 Large, 36 capas) | 32.768 pasos, horizonte 1.024 | #1: SQL win rate 96,32 %, MASE win rate 95,35 % | Apache-2.0 | ONNX, repo de 4,3 GB |
| Chronos-3 (Large) | No disponible (36 capas) | 32.768 pasos, horizonte 1.024 | #2: SQL 95,62 %, MASE 94,44 % | No disponible en la información | Modelo base en Hugging Face |
| TimeRSI-1.5 | No disponible | No disponible | #5: SQL 87,85 %, MASE 86,32 % | No disponible en la información | Incluido en los 72 modelos de `autogluon/fev` |
| TSFM-1-120M | 120 M | No disponible | #10/#9: SQL 78,68 %, MASE 78,40 % | No disponible en la información | Incluido en los 72 modelos de `autogluon/fev` |
| `t0-gamma` | No disponible | No disponible | #22: SQL 67,64 %, MASE 65,76 % | No disponible en la información | `theforecastingcompany/t0-gamma` |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el autor no documenta sesgos de dominio ni sesgos por frecuencia de muestreo.
- Riesgo de alucinación: en el sentido de predicciones mal calibradas, el modelo es zero-shot y no ha visto las series del usuario; los intervalos solo son fiables si se activa la calibración conformal opcional, que es opt-in.
- Limitaciones de contexto e idioma: el contexto máximo es de 32.768 pasos y el horizonte de 1.024; no procesa texto, por lo que la dimensión de idioma no aplica. Las vistas multi-resolución y la diferenciación causal están condicionadas por umbrales (≤1.024 pasos, <1 h, R² ≥ 0,7) que pueden no activarse en series atípicas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo deriva de `amazon/chronos-3-large`; conviene verificar que la licencia del backbone sea compatible, dato no disponible en la información proporcionada.
- Caveats para producción: el repo registra 0 descargas y 1 like en el momento de la consulta, lo que indica una distribución comunitaria sin validación externa. La ventaja de rendimiento sobre Chronos-3 Large es marginal (0,70 puntos de win rate), por lo que el valor real está en el runtime ONNX sin PyTorch y en el post-procesado causal, no en una mejora sustancial de precisión. La model card aparece truncada en el apartado de disclaimer, por lo que podrían faltar avisos del autor.
- Dependencia de `ts-ara`: el uso requiere instalar el paquete `ts-ara[onnx,dataframe]`, cuyo mantenimiento y soporte no se detallan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/funara/ts-ara-2
- Modelo base: https://huggingface.co/amazon/chronos-3-large
- Motor causal `ts-ara`: https://huggingface.co/funara/ts-ara
- Linaje del runtime: https://huggingface.co/theforecastingcompany/t0-gamma
- Referencias arXiv citadas en los tags (no se dispone de título ni contexto en la información): arxiv:2403.07815, arxiv:2510.15821, arxiv:2612.13597, arxiv:2609.24559, arxiv:2211.10438, arxiv:1905.03222, arxiv:2106.00170, arxiv:2208.08401, arxiv:2509.26468
