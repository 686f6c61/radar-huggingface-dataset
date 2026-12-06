# MubitLabs/Mubit-Chronos-2-RegimePatch

## Resumen

Mubit-Chronos-2-RegimePatch es un checkpoint de forecasting de series temporales de 119,5 millones de parametros publicado por MubitLabs, derivado mediante fine-tuning de `amazon/chronos-2`. Su objetivo es mejorar la deteccion y el seguimiento de shocks de regimen inducidos por covariables, como cambios arancelarios, picos de demanda estacionales o eventos de estimulo macroeconomico, sin degradar el rendimiento sobre series univariantes limpias.

El modelo parte de la arquitectura T5 de Chronos-2 y se distribuye como un checkpoint autonomo, sin adaptadores, archivos de modelado personalizados ni hooks en tiempo de ejecucion, por lo que es compatible con `trust_remote_code=False`. El autor reporta que eleva la sensibilidad de seguimiento de shocks en ventanas contrafactuales retenidas de 0,360 a 0,851, manteniendo una deriva de MASE en series limpias de solo +0,21 % frente al +58,92 % de un fine-tuning sin restricciones.

Es relevante porque aborda un problema clasico del ajuste fino en series temporales: ganar sensibilidad a eventos anomalos a costa de degradar la precision en regimenes normales. La propuesta de Mubit logra practicamente la sensibilidad del fine-tuning sin restricciones con una deriva de error casi nula respecto al modelo base, lo que lo hace atractivo para entornos de produccion donde conviven series estables y shocks puntuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 (transformer encoder-decoder), base `amazon/chronos-2` |
| Parametros totales | 119.477.664 (aprox. 120M) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible como valor fijo; evaluado con `context_length = 128` y `prediction_length = 16` |
| Tipos de cuantizacion | no disponible; checkpoint servido en FP32 (0,48 GB) |
| Idiomas soportados | no aplica (modelo de series temporales, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), FP32 |
| Tamano del repositorio | 0,5 GB |
| Libreria | `chronos-forecasting` |
| Pipeline | `time-series-forecasting` |
| `trust_remote_code` | `False` (no requiere codigo remoto) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `amazon/chronos-2`, un transformer de tipo T5 adaptado al forecasting de series temporales, con tokenizacion de valores numericos y generacion autorregresiva de horizontes de prediccion. El checkpoint se distribuye como pesos densos en safetensors en precision FP32, con 119,5 millones de parametros, sin componentes adicionales de adaptacion.

El entrenamiento consiste en un fine-tuning supervisado sobre `amazon/chronos-2` orientado a shocks de regimen inducidos por covariables. La model card no detalla el volumen de tokens, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO (no aplicables habitualmente en este dominio). La innovacion tecnica declarada es el control de deriva: el ajuste preserva el comportamiento del modelo base en series limpias (deriva de MASE de +0,21 %) mientras aproxima la sensibilidad del fine-tuning sin restricciones (0,851 frente a 0,881). La evaluacion se realizo en una NVIDIA L40S con `context_length = 128` y `prediction_length = 16`.

## Capacidades

- Forecasting de series temporales multivariantes y univariantes con covariables.
- Seguimiento de shocks de regimen: cambios arancelarios, picos de demanda por festivos y eventos de estimulo macroeconomico.
- Prediccion de horizontes cortos (evaluado con `prediction_length = 16`).
- Manejo de contexto de entrada de hasta 128 pasos en la configuracion evaluada.
- Preservacion de la precision en regimenes limpios gracias al control de deriva.
- Integracion directa con la libreria `chronos-forecasting` mediante `Chronos2Pipeline`.
- No soporta tool calling, agentes, vision, audio ni capacidades linguisticas: es un modelo puramente numerico de series temporales.

## Casos de uso

- Planificacion de demanda bajo shocks arancelarios: el modelo incorpora covariables de cambio de tarifas y ajusta la prediccion de ventas o importaciones cuando se produce un cambio de regimen, manteniendo la precision en periodos sin shock.
- Prevision de picos estacionales en retail: con sensibilidad de 0,850 en regimen de "holiday surge", resulta adecuado para dimensionar stock y logistica en campanas como Black Friday o Navidad.
- Modelado de impacto de estimulos macroeconomicos: permite simular el efecto de paquetes de estimulo sobre indicadores como consumo o produccion, con sensibilidad reportada de 0,843 en ese regimen.
- Gestion de inventario en produccion: al limitar la deriva de MASE a +0,21 %, puede desplegarse sobre carteras mixtas de series estables y series afectadas por shocks sin degradar las primeras.
- Analisis de riesgo financiero y macro: forecasting de indicadores economicos con eventos de regimen identificados como covariables exogenas.
- Monitorizacion de KPIs operativos: prediccion de metricas de negocio con deteccion temprana de desviaciones asociadas a eventos externos conocidos.
- Investigacion en forecasting robusto: sirve como checkpoint de referencia para comparar estrategias de fine-tuning con control de deriva frente a ajustes sin restricciones.

## Benchmarks y rendimiento

Evaluacion realizada en 1x NVIDIA L40S con `context_length = 128`, `prediction_length = 16` y `trust_remote_code=False`, sobre 96 ventanas de shock contrafactual retenidas y 64 series univariantes limpias retenidas.

| Modelo | Sensibilidad de seguimiento de shocks (96 ventanas) | Ratio medio de captura de shock | Pearson r retenido | MASE univariante limpio (64 series) | Deriva de MASE vs. base |
|---|---:|---:|---:|---:|---:|
| `amazon/chronos-2` (base) | 0,360 | 0,530 | 0,673 | 0,4568 | +0,00 % |
| Fine-tuning sin restricciones | 0,881 | 1,003 | 0,954 | 0,7260 | +58,92 % |
| `Mubit-Chronos-2-RegimePatch` | 0,851 | 1,017 | 0,931 | 0,4578 | +0,21 % |

Sensibilidad de seguimiento de shocks por regimen:

| Regimen | Base `amazon/chronos-2` | Fine-tuning sin restricciones | `Mubit-Chronos-2-RegimePatch` |
|---|---:|---:|---:|
| Shock arancelario | 0,283 | 0,892 | 0,861 |
| Pico por festivos | 0,410 | 0,880 | 0,850 |
| Estimulo macroeconomico | 0,386 | 0,871 | 0,843 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en FP32 (0,48 GB de pesos), mas memoria para activaciones y batches.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor evaluo en NVIDIA L40S.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: `Chronos2Pipeline` de la libreria `chronos-forecasting` con PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (orientados a modelos linguisticos).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto evaluado | Sensibilidad a shocks | MASE limpio | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| `Mubit-Chronos-2-RegimePatch` | 120M | 128 | 0,851 | 0,4578 | Apache 2.0 | Hugging Face |
| `amazon/chronos-2` (base) | no disponible | 128 | 0,360 | 0,4568 | Apache 2.0 | Hugging Face |
| Fine-tuning sin restricciones (referencia del autor) | 120M | 128 | 0,881 | 0,7260 | no disponible | no disponible |

No se dispone de comparaciones con otros modelos de forecasting de la misma categoria (por ejemplo, variantes de Chronos, TimesFM o Moirai) en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado en series temporales: no procesa texto, imagen ni audio, y no soporta tool calling ni razonamiento multi-step.
- La evaluacion se limita a `context_length = 128` y `prediction_length = 16`; el comportamiento con horizontes o contextos mayores no esta documentado.
- Los benchmarks proceden unicamente de la model card del autor y no han sido verificados de forma independiente; el modelo registra 0 descargas y 0 likes en el momento de la consulta.
- El rendimiento esta medido sobre 96 ventanas de shock y 64 series limpias, un conjunto de evaluacion reducido que puede no representar todos los dominios.
- La sensibilidad a shocks es ligeramente inferior a la del fine-tuning sin restricciones (0,851 frente a 0,881), aunque con mucha menor deriva.
- No se detallan sesgos, composicion del dataset de entrenamiento ni riesgos de alucinacion especificos; en forecasting, el riesgo principal es la extrapolacion incorrecta ante regimenes no vistos.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base `amazon/chronos-2`.
- La fecha de creacion del repositorio (2026-12-06) resulta posterior a la fecha habitual de consulta; verificar la vigencia del checkpoint antes de desplegarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MubitLabs/Mubit-Chronos-2-RegimePatch
- Modelo base: https://huggingface.co/amazon/chronos-2
- Libreria `chronos-forecasting`: no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
- Repositorio de codigo o demo: no disponible en la informacion proporcionada
