# axiomorph-research/Axiomorph-Chronos2-v3

## Resumen

Axiomorph-Chronos2-v3 es un ajuste fino (finetune) de pesos del modelo de forecasting probabilístico de series temporales amazon/chronos-2, desarrollado por axiomorph-research. Se distribuye como un checkpoint safetensors "drop-in" para la clase Chronos2Model con 119.477.664 parámetros (119,5M), licencia Apache-2.0 y sin necesidad de código remoto (trust_remote_code=False).

El modelo mantiene exactamente la arquitectura T5 de su base y su interfaz de inferencia, pero incorpora los pesos reentrenados a partir del conjunto Salesforce/GiftEvalPretrain. Su propuesta técnica es mejorar el rendimiento frente al modelo original de Amazon en dos suites de evaluación estándar de forecasting: GIFT-Eval (97 configuraciones) y fev-bench (100 tareas, incluyendo 46 con covariables y 54 sin ellas), sin aumentar el coste de inferencia ni cambiar la arquitectura.

Es relevante porque se presenta como una alternativa lista para producción que hereda la licencia permisiva Apache-2.0 de su base y la integración con la librería chronos-forecasting, lo que permite sustituir directamente los pesos originales en pipelines existentes de predicción de series temporales probabilística.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo T5 (familia Chronos-2, lib chronos-forecasting) |
| Parámetros totales | 119.477.664 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (checkpoint oficial en bfloat16; cuantizaciones adicionales no documentadas) |
| Idiomas soportados | no disponible (modelo numérico de series temporales, no multilingüe) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 0,5 GB) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura T5 de Chronos-2 (amazon/chronos-2): un transformer encoder-decoder pensado para forecasting probabilístico de series temporales, con soporte de decodificación por cuantiles (quantile forecasting) y de variables covariables. El número de parámetros es idéntico al del modelo base (119,5M), lo que confirma que el cambio respecto al original reside exclusivamente en los pesos, no en la estructura de la red.

El entrenamiento se realizó a partir de datos de Salesforce/GiftEvalPretrain, con una superposición declarada del 0% con los conjuntos de test de Salesforce/GiftEval y fev-bench, y una declaración explícita de testdata_leakage: "No". El checkpoint publicado es único y fijo (sin ajuste por dataset); todas las evaluaciones reportadas por el autor se realizaron con bfloat16 y cross_learning=True en las configuraciones estándar de ambas suites. No se documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Forecasting probabilístico de series temporales univariantes y multivariantes con salida por cuantiles y media.
- Soporte de variables covariables (covariate-conditioned forecasting) en tareas de fev-bench.
- Evaluación estandarizada en GIFT-Eval (97 configuraciones, 7 dominios) y fev-bench (100 tareas).
- Compatibilidad drop-in con la API Chronos2Pipeline (predict_quantiles) de la librería chronos-forecasting.
- Verificación de consistencia en el orden de los cuantiles y de estabilidad numérica ante entradas con ceros, valores faltantes y series multiescala (según la model card).
- No es un modelo de lenguaje: no ofrece generación de texto, código, tool calling, agentes ni soporte multilingüe.

## Casos de uso

- Predicción de demanda energética: el modelo puede producir cuantiles de predicción (por ejemplo, P10, P50 y P90) sobre series de consumo eléctrico y activar alertas de riesgo de pico; se beneficia de las mejoras reportadas en el dominio Energy de GIFT-Eval (32 configuraciones, 27 victorias frente a Chronos-2).
- Planificación de operaciones cloud: forecast de métricas de infraestructura (CPU, memoria, tráfico), donde la model card reporta el mayor delta geométrico de CRPS en el dominio Web/CloudOps (−1,42%).
- Previsión de ventas y stock: el soporte de covariables permite incorporar factores como promociones o estacionalidad; el checkpoint reporta 3 victorias en 4 configuraciones del dominio Sales.
- Predicción de series sanitarias: forecasting de indicadores a corto y medio plazo usando el modelo en modo drop-in sobre pipelines existentes, sustituyendo los pesos de amazon/chronos-2.
- Previsión de tráfico y transporte: series de afluencia y técnicas de horizonte medio/largo, donde GIFT-Eval reporta deltas de CRPS entre −0,54% y −1,23% según el horizonte.
- Integración en pipelines de evaluación: al exponer la misma API que chronos-forecasting, el modelo puede sustituir al original en scripts de benchmarking (GIFT-Eval, fev-bench) y en servicios de inferencia existentes sin cambiar código.

## Benchmarks y rendimiento

Resultados en GIFT-Eval (97 configuraciones, métricas normalizadas, cuanto menor es mejor):

| Métrica | amazon/chronos-2 | Axiomorph-Chronos2-v3 | Delta vs. base | Victorias |
|---|---:|---:|---:|---:|
| CRPS / WQL normalizado | 0.48542 | 0.48142 | −0,82% | 71/97 |
| MASE[0.5] normalizado | 0.69779 | 0.69503 | −0,40% | 71/97 |
| MSIS normalizado | 0.40384 | 0.40229 | −0,38% | 62/97 |
| WQL / CRPS medio | 0.20797 | 0.20485 | −1,50% | no disponible |
| WQL / CRPS mediano | 0.11154 | 0.11025 | −1,16% | no disponible |

Desglose por dominio (GIFT-Eval, delta geométrico de CRPS): Econ/Fin 4W/2L (−1,31%), Energy 27W/5L (−0,77%), Healthcare 2W/3L (−0,45%), Nature 10W/5L (−0,69%), Sales 3W/1L (−0,54%), Transport 12W/3L (−0,28%), Web/CloudOps 13W/7L (−1,42%). Por horizonte: short 37W/18L (−0,54%), medium 19W/2L (−1,23%), long 15W/6L (−1,16%).

Resultados en fev-bench (100 tareas, Skill Score, cuanto mayor es mejor):

| Split | Tareas | amazon/chronos-2 | Axiomorph-Chronos2-v3 | Delta error geom. | Victorias |
|---|---:|---:|---:|---:|---:|
| Todas | 100 | 47,281% | 47,473% | −0,365% | 78/100 |
| Con covariables | 46 | 46,155% | 46,307% | −0,282% | 33/46 |
| Sin covariables | 54 | 48,221% | 48,447% | −0,436% | 45/54 |

## Requisitos de hardware

- Con 119,5M de parámetros y pesos bfloat16, la huella de memoria es de aproximadamente 240 MB para los pesos, más overhead de activaciones y del pipeline.
- Cabe en cualquier GPU consumer reciente (RTX 3060, RTX 4070, RTX 4090) y, en CPU, es viable para volúmenes moderados de series, aunque los tiempos de inferencia serán mayores.
- GPU recomendadas para producción: A100, H100 o L40S para servir muchas series o lotes grandes; RTX 4090 para desarrollo y despliegues pequeños.
- Deploy: Chronos2Pipeline con device_map="cuda" y dtype bfloat16 (como en el ejemplo del autor). No hay integración documentada para vLLM, TGI, llama.cpp u Ollama; el formato safetensors es compatible con Hugging Face Transformers siempre que se use la librería chronos-forecasting.
- Latencia y throughput concretos no están documentados; el autor afirma un 0,0% de overhead de inferencia frente a amazon/chronos-2.
- El repositorio ocupa 0,5 GB, principalmente por pesos safetensors y artefactos asociados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Resultados destacados | Disponibilidad |
|---|---:|---|---|---|---|
| Axiomorph-Chronos2-v3 | 119,5M | no disponible | Apache-2.0 | GIFT-Eval CRPS 0.48142; fev-bench Skill Score 47,473% | Hugging Face (safetensors) |
| amazon/chronos-2 | ~119,5M (origen del finetune) | no disponible | Apache-2.0 (según la model card) | GIFT-Eval CRPS 0.48542; fev-bench Skill Score 47,281% | Hugging Face |
| Axiomorph-Chronos2-v2 | no disponible | no disponible | Apache-2.0 (según la model card) | No documentado; la card indica una regresión en tareas con covariables que v3 corrige | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no admite prompts de texto, tool calling, agentes, generación de código ni conversación multilingüe.
- Riesgo de alucinación como forecasting: las predicciones probabilísticas pueden ser erróneas ante cambios de régimen, series con quiebres estructurales o datos fuera de la distribución de entrenamiento; las cifras de mejora son del 0,3%–1,5% sobre la base, no del 100%.
- La evaluación completa procede del autor; las cifras de la model card no han sido verificadas de forma independiente en la información disponible.
- Los deltas de MASE y MSIS son ligeramente positivos (peor) en algunos dominios (Econ/Fin, Transport o el horizonte short en MSIS), por lo que la mejora no es uniforme en todas las métricas y subconjuntos.
- La longitud de contexto y la política de datos de entrenamiento detallada no están documentadas en la información disponible.
- La licencia Apache-2.0 permite uso comercial y modificación, pero conviene revisar las condiciones de la licencia de los datos de entrenamiento (Salesforce/GiftEvalPretrain) antes de producción.
- El modelo no está adaptado a entradas textuales, con lo que cualquier uso en sistemas conversacionales o de agente requiere un componente adicional.

## Enlaces

- [Hugging Face: axiomorph-research/Axiomorph-Chronos2-v3](https://huggingface.co/axiomorph-research/Axiomorph-Chronos2-v3)
- [Modelo base: amazon/chronos-2](https://huggingface.co/amazon/chronos-2)
- [Dataset: Salesforce/GiftEvalPretrain](https://huggingface.co/datasets/Salesforce/GiftEvalPretrain)
- [Dataset: Salesforce/GiftEval](https://huggingface.co/datasets/Salesforce/GiftEval)
- [Repositorio fev-bench (autogluon/fev)](https://github.com/autogluon/fev)
- [Benchmark Hub de axiomorph-research](https://github.com/axiomorph-research/benchmarks)
- Contacto de evaluación: evals@axiomorph-research.org
- Contacto de feedback: feedback@axiomorph-research.org
