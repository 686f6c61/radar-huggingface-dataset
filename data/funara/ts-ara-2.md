# funara/ts-ara-2

## Resumen

`ts-ara-2` es un sistema de prediccion de series temporales probabilistica y zero-shot, publicado por el usuario `funara` bajo licencia Apache 2.0. No es un modelo entrenado desde cero: envuelve el backbone neuronal `amazon/chronos-3-large` (36 capas, hasta 32.768 pasos de contexto y horizontes de 1.024 pasos, con 103 cuantiles de salida) y le anade un motor de inferencia causal propio (`ts-ara` v2) junto con un runtime ONNX sin PyTorch.

Su relevancia practica esta en el empaquetado: exporta el backbone a ONNX con cuantizacion SmoothQuant Mixed-INT8 (1.437,56 MB, 181 ms de p50 en CPU, 2,61 GB de RAM pico) y anade tecnicas de escalado en test-time (Vincentization sobre vistas causales multi-resolucion, alineamiento de tendencia causal, equivarianza a cambio de signo y calibracion conforme online en NumPy puro). Segun la model card, ocupa el puesto 1 en `fev-mini` tanto en SQL como en MASE frente a 72 modelos base de `autogluon/fev`.

El proyecto esta orientado a entornos de produccion con CPU, sin dependencia de PyTorch, con soporte de DataFrames via `narwhals` (pandas, polars, pyarrow) y calibracion de intervalos de prediccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone transformer tipo Chronos-3 Large (36 capas) exportado a ONNX opset-18, con capa de cuantizacion SmoothQuant Mixed-INT8 y motor de inferencia causal `ts-ara` v2 |
| Parametros totales | no disponible (el repo pesa 4,3 GB; el artefacto ONNX cuantizado mide 1.437,56 MB y el no cuantizado 2.677,69 MB) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | Hasta 32.768 pasos de serie temporal (`max_context_length=32768`) |
| Tipos de cuantizacion | SmoothQuant Mixed-INT8 (tier `ts-ara-2`); W16A32 sin cuantizar (tier `ts-ara-2-raw`) |
| Idiomas soportados | no aplica (modelo de series temporales, no de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/ts-ara-2.onnx` y `onnx/ts-ara-2-raw.onnx` con fichero `.data`) |

## Arquitectura y entrenamiento

El modelo no entrena un backbone nuevo: reutiliza `amazon/chronos-3-large`, un modelo fundacional de series temporales de 36 capas que produce 103 cuantiles y admite contextos de hasta 32.768 pasos con horizontes de 1.024 pasos. Sobre ese backbone, `ts-ara-2` aplica una exportacion a ONNX opset-18 con cuantizacion SmoothQuant Mixed-INT8 a nivel de canal, dejando 9 nodos `MatMul` de los `ResidualBlock` de patch de entrada/salida en FP32 para preservar precision. El tier `ts-ara-2-raw` mantiene almacenamiento W16A32 con computo FP32 completo.

El motor `ts-ara` v2 anade varias capas deterministas sobre la prediccion del backbone: Vincentization (promediado horizontal de cuantiles predichos) sobre vistas estrictamente causales, incluyendo vistas multi-resolucion 4x/2x para historiales cortos (<= 1.024 pasos), una vista companera coarsened a 0,5x con peso 0,15 activada solo en series sub-horarias (< 1 h) y una vista de aislamiento de covariables pasadas con peso 0,20 (diseno clean-room inspirado en TimeH2O) que descarta drivers solo historicos y conserva objetivos y covariables futuras conocidas. Se anaden ademas alineamiento de tendencia causal por primera diferencia para frecuencias diarias o mas gruesas (R^2 >= 0,7), promediado equivariante a cambio de signo, recorte a no negativo para objetivos no negativos y snapping entero para series enteras. El runtime es `onnxruntime` puro en CPU/CUDA con batching por buckets de longitud irregular, y la calibracion de intervalos se hace con conformal prediction online en NumPy (CQR + ACI + DtACI).

## Capacidades

- Prediccion probabilistica zero-shot de series temporales univariantes y multivariantes, con 103 niveles de cuantil configurables.
- Horizontes de prediccion de hasta 1.024 pasos y contextos de hasta 32.768 pasos.
- Soporte de covariables: covariables futuras conocidas y aislamiento de covariables historicas.
- Escalado en test-time causal con Vincentization y vistas multi-resolucion para historiales cortos.
- Guardas de dominio: alineamiento de tendencia, equivarianza a signo, recorte no negativo y snapping entero.
- Calibracion conforme online de intervalos de prediccion (CQR, ACI, DtACI).
- Ejecucion sin PyTorch mediante `onnxruntime` en CPU y CUDA, con batching eficiente por longitud.
- Integracion con pandas, polars y pyarrow a traves de `narwhals`.
- Alineamiento opcional con calendario Fourier.
- No soporta generacion de texto, codigo, vision, audio, tool calling ni razonamiento multi-paso: es exclusivamente un modelo de forecasting.

## Casos de uso

- Prediccion de demanda de retail: el modelo puede generar previsiones probabilisticas de pedidos diarios con horizontes de semanas o meses; la model card reporta un caso real (`rohlik_orders_1D`, horizonte de 61 dias) con WAPE del 2,9 %, SQL de 0,497 y cobertura del intervalo del 80 % del 93,4 %, gracias a la calibracion conforme.
- Prevision de precios de electricidad: el caso `epf_np` (horizonte de 168 horas) alcanza WAPE del 3,5 %, SQL de 0,381 y cobertura del 94,0 %, adecuado para mercados horarios donde importan los intervalos de confianza.
- Planificacion de capacidad en infraestructura: series de metricas sub-horarias (CPU, red, latencia) se benefician de la vista coarsened 0,5x activada para frecuencias inferiores a una hora y de la guarda de covariables historicas para no filtrar informacion futura.
- Gestion de inventario y cadena de suministro: el snapping entero para series enteras y el recorte no negativo evitan predicciones imposibles (unidades negativas o fraccionarias) en horizontes largos.
- Monitorizacion industrial y sensores: el modo zero-shot permite predecir series nuevas sin reentrenamiento, con contexto de hasta 32.768 pasos para capturar estacionalidades largas.
- Forecasting financiero y de riesgo: los 103 cuantiles permiten construir intervalos de prediccion calibrados (CQR/ACI) para escenarios de riesgo y stress testing.
- Despliegue en entornos sin GPU: con 181 ms de p50 en CPU y 2,61 GB de RAM pico en el tier cuantizado, es viable en servidores modestos o contenedores edge para previsiones batch.

## Benchmarks y rendimiento

Evaluacion zero-shot en las 20 tareas oficiales de `fev-mini` frente a los 72 modelos base de `autogluon/fev` (`max_context_length=32768`, `batch_size=128`):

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
| #22 / #22 | `t0-gamma` | 67,64 % | no disponible | no disponible | no disponible | no disponible | no disponible |

Nota: la tabla de la model card esta truncada a partir de la fila de `t0-gamma`; las columnas de skill y GMean de esa fila no aparecen en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM en inferencia: tier cuantizado `ts-ara-2` con 2,61 GB de RAM pico en CPU; tier `ts-ara-2-raw` con 6,84 GB de RAM pico.
- GPU recomendadas: no se especifican modelos concretos; el runtime soporta CPU y CUDA via `onnxruntime`. Por tamano del artefacto (1,4 GB cuantizado, 2,7 GB sin cuantizar), cabe con holgura en GPUs consumer como RTX 3060 12 GB, RTX 4070, RTX 4090, y en GPUs de datacenter como A100 o H100.
- Cabe en GPU consumer: si, con la salvedad de que el modo de ejecucion por defecto documentado es CPU sin PyTorch.
- Opciones de despliegue: `ts-ara` (paquete Python con extra `[onnx,dataframe]`) sobre `onnxruntime`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplica a series temporales).
- Latencia y throughput estimados: p50 de 181 ms en CPU para `ts-ara-2` y 308 ms para `ts-ara-2-raw`. No se publican cifras de throughput ni de latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SQL GMean (fev-mini) | MASE GMean (fev-mini) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `ts-ara-2` | no disponible (artefacto ONNX de 1.437,56 MB) | 32.768 pasos | 0,5962 | 0,7514 | Apache 2.0 | ONNX, runtime sin PyTorch |
| Chronos-3 (Large) | no disponible | 32.768 pasos | 0,5970 | 0,7521 | no disponible en la informacion | Backbone original |
| Chronos-3 (Base) | no disponible | 32.768 pasos | 0,6049 | 0,7613 | no disponible en la informacion | Backbone original |
| TimeRSI-1.5 | no disponible | no disponible | 0,6174 | 0,7734 | no disponible en la informacion | Baseline de `autogluon/fev` |
| `t0-gamma` | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion | Predecesor del runtime ONNX |

La diferencia de `ts-ara-2` frente a su propio backbone (Chronos-3 Large) es pequena en GMean (0,5962 frente a 0,5970 en SQL; 0,7514 frente a 0,7521 en MASE), pero se amplifica en win rate (96,32 % frente a 95,62 %) y en el empaquetado: ONNX cuantizado, sin PyTorch y con calibracion conforme.

## Limitaciones y advertencias

- El modelo hereda los sesgos y errores del backbone `amazon/chronos-3-large`; la mejora sobre el backbone es marginal en GMean, por lo que no debe esperarse un salto cualitativo en dominios fuera de la distribucion de `fev-mini`.
- Riesgo de alucinacion en el sentido de previsiones mal calibradas en regimenes no vistos: la calibracion conforme (CQR/ACI/DtACI) es online y requiere datos de calibracion; sin ellos, los intervalos pueden no ser fiables.
- Las vistas de escalado en test-time (multi-resolucion 4x/2x, coarsened 0,5x, aislamiento de covariables) tienen pesos fijados manualmente (0,15 y 0,20) y umbrales heuristicos (R^2 >= 0,7, historial <= 1.024 pasos, frecuencia < 1 h); pueden no ser optimos para todas las series.
- El snapping entero y el recorte no negativo son guardas de dominio que pueden degradar la precision en series que no cumplen esas condiciones.
- No soporta idiomas ni texto: no es un modelo de lenguaje, por lo que no aplica tool calling, agentes ni razonamiento multi-paso.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `amazon/chronos-3-large` debe verificarse por separado; su licencia no aparece en la informacion disponible.
- El proyecto tiene 40 descargas y 2 likes en el momento de la consulta, lo que indica una adopcion muy baja y poca validacion externa.
- El repositorio ocupa 4,3 GB, con dos tiers ONNX; el despliegue en produccion debe elegir tier segun presupuesto de RAM (2,61 GB frente a 6,84 GB).
- No se publican resultados de benchmarks en GPU ni de throughput, solo latencias p50 en CPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/funara/ts-ara-2
- Backbone base: https://huggingface.co/amazon/chronos-3-large
- Motor predecesor: https://huggingface.co/funara/ts-ara
- Runtime ONNX predecesor: https://huggingface.co/theforecastingcompany/t0-gamma
- Referencias arXiv citadas en los tags: arxiv:2403.07815, arxiv:2510.15821, arxiv:2612.13597, arxiv:2609.24559, arxiv:2211.10438, arxiv:1905.03222, arxiv:2106.00170, arxiv:2208.08401, arxiv:2509.26468
