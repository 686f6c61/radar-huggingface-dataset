# fteschner/marketcausal-pfn

## Resumen

MarketCausal-PFN es un modelo de inferencia causal basado en una red preentrenada sobre datos previos (prior-data-fitted network, PFN) desarrollado por fteschner. Estima distribuciones posteriores sobre efectos de intervenciones causales —por ejemplo, `do(spend = 0)`, holdouts o incrementos fuertes de inversión publicitaria— a partir del histórico observacional de un modelo de mix de marketing (MMM) y, opcionalmente, de anclas de lift experimental, todo en un único pase hacia delante.

El modelo emplea una arquitectura Transformer axial con 15,6 millones de parámetros, preentrenada sobre 1.000.000 de entornos de marketing sintéticos (62.500 pasos). Su relevancia radica en que permite obtener estimaciones contrafactuales rápidas (menos de un segundo en CPU) sin necesidad de reajustar un MMM bayesiano completo, integrándose como capa de razonamiento causal sobre los datos observacionales.

El checkpoint por defecto es la versión V6, que incorpora un codificador de anclas con compuerta de precisión acotada (`v2_precision`, con `se_scale=0.25`), orientado a una ponderación segura por precisión y a la reversión exacta cuando la incertidumbre del ancla tiende a infinito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer axial |
| Parametros totales | 15,6 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | checkpoint PyTorch (`.pt`) |

## Arquitectura y entrenamiento

El modelo es un Transformer axial diseñado para procesar datos tabulares y series temporales de marketing en una sola pasada. Se entrenó bajo el paradigma PFN: en lugar de ajustar parámetros al problema concreto del usuario, el modelo aprende en el preentrenamiento a mapear historial observacional y anclas experimentales a distribuciones posteriores sobre efectos de intervención. El entrenamiento se realizó sobre 1.000.000 de entornos sintéticos durante 62.500 pasos.

La versión V6 introduce el módulo `v2_precision` en el codificador de anclas (*AnchorEncoder*), con una compuerta de precisión acotada y `se_scale=0.25`. Este diseño garantiza que, cuando el error estándar de un ancla experimental crece hacia el infinito, la estimación revierte exactamente al prior observacional, evitando derivas fuera de distribución (OOD). La versión V4 (archivo de reproducibilidad) usa el codificador `v1` basado en log-SE, con actualizaciones más agresivas. No se informa de datos sobre RLHF, DPO ni composición detallada del dataset.

## Capacidades

- Estimación de distribuciones posteriores sobre efectos de intervenciones causales (`do(spend = 0)`, holdouts, incrementos fuertes) en un único pase hacia delante.
- Integración de anclas de lift experimental con ponderación por precisión.
- Conciencia de conflictos: cuando las anclas experimentales no son consistentes, el intervalo de confianza del 90 % se ensancha (se duplica en el caso de test reportado).
- Reversión exacta al prior observacional cuando la incertidumbre del ancla tiende a infinito.
- Inferencia rápida: menos de un segundo en CPU.
- Soporte de escenarios `prior_v1`, `prior_v2_realistic`, `prior_v3_adversarial`, `prior_brand_kpi` y `prior_retail_promo`.
- Compatible con datos de MMM en formato `mmm_stan` (26, 52 y 156 semanas).
- No se documentan capacidades de generación de texto, visión, tool calling ni agentes: es un modelo numérico especializado en tareas tabulares y de series temporales.

## Casos de uso

- Estimación de iROAS (retorno sobre inversión incremental) a partir de datos históricos de MMM: el modelo recibe el historial de spend y KPI y devuelve la distribución posterior sobre el efecto incremental sin requerir reajuste bayesiano.
- Planificación de holdouts: simular `do(spend = 0)` sobre canales y periodos concretos para predecir el impacto de pausar inversión antes de ejecutar un experimento real.
- Integración de resultados de tests de geo-lift: incorporar anclas experimentales al histórico observacional, con ponderación por el error estándar del test y conciencia de conflictos entre experimentos.
- Evaluación de incrementos fuertes de inversión (heavy-ups): extrapolación contrafactual a niveles de spend fuera del rango observado, con reversión controlada cuando no hay ancla fiable.
- Validación rápida de MMM bayesianos: comparar las estimaciones del MMM (por ejemplo, `mmm_stan`) con el posterior del PFN sobre os mismas ventanas de 26/52/156 semanas.
- Marketing Minorista y promociones: uso del escenario `prior_retail_promo` para estimar el efecto de promociones con R² de +0,793 y cobertura del 90 % del 92,7 % según benchmark reportado.
- Auditoría de canales de marca y búsqueda: empleo del escenario `prior_brand_kpi` para atribuir efectos a canales de marca con cobertura controlada.

## Benchmarks y rendimiento

| Benchmark | Metrica | V4 (`v1`) | V6 (`v2_precision`) |
|---|---|---:|---:|
| `prior_v1_clean` | R² / cov90 | +0,706 / 89,5 % | +0,710 / 90,3 % |
| `prior_v2_realistic` | R² / cov90 | +0,704 / 92,2 % | +0,664 / 92,4 % |
| `prior_v3_adversarial` | R² / cov90 | +0,565 / 93,6 % | +0,643 / 93,9 % |
| `prior_brand_kpi` | R² / cov90 | +0,515 / 93,1 % | +0,516 / 93,1 % |
| `prior_retail_promo` | R² / cov90 | no disponible | +0,793 / 92,7 % |
| `mmm_stan` 26 semanas | MedAPE de iROAS | 71,9 % | 53,6 % |
| `mmm_stan` 52 semanas | MedAPE de iROAS | 71,3 % | 76,3 % |
| `mmm_stan` 156 semanas | MedAPE de iROAS | 60,8 % | 53,9 % |
| `mmm_stan` 52 semanas con ancla | ΔMAE | +29,3 % | -7,4 % (sin regresión) |
| Brand-Search stress test | MAE (sin ancla -> con ancla) | 15,6 M USD -> 4,9 M USD | 43,7 M USD -> 41,3 M USD |
| Zalando, test ruidoso `SE=1500K` | ROAS (base 1,96x / 2,29x) | 5,46x (deriva OOD) | 1,97x (reversión exacta) |
| Zalando, spend `SE=100x` | ROAS en 0x..12x | colapsa 6,10x -> 0,18x | 1,96x en todas las filas |
| Zalando, tests conflictivos | Ancho del IC al 90 % | 9,80x | 18,39x (se duplica ante conflicto) |

## Requisitos de hardware

- Con 15,6 millones de parámetros, el modelo es muy ligero: el checkpoint ocupa aproximadamente 0,7 GB en el repositorio, lo que sugiere pesos en `float32` (~62 MB de parámetros, más artefactos del repo o del estado de entrenamiento).
- Inferencia en CPU en menos de un segundo, según la model card. Cabe en cualquier GPU de consumidor (RTX 3060, RTX 4090, etc.), aunque no se documentan cifras concretas de VRAM.
- vLLM y llama.cpp no son aplicables, ya que no es un modelo de lenguaje autorregresivo.
- Despliegue mediante PyTorch, usando `huggingface_hub.hf_hub_download` y la clase `MarketCausalPFNInference` del paquete `marketcausal_pfn`.
- Latencia y throughput: menos de 1 s por pase hacia delante en CPU reportado por el autor; no se documentan otras medidas.

## Comparativa con modelos similares

| Modelo | Categoria | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---:|---|---|---|---|
| MarketCausal-PFN (V6) | PFN para inferencia causal en MMM | 15,6 M | no disponible | Ver benchmarks anteriores | MIT | Hugging Face + GitHub |
| MMM bayesiano (p. ej. Robyn, LightweightMMM) | Modelo de mix de marketing | dependiente del ajuste | n. d. | Estándar del sector, requiere reajuste | dependiente del paquete | Varios repositorios |
| PFNs genéricos tabulares | Fundaciones tabulares | variable | variable | no disponible especifico para MMM | variable | Varios |

No se documentan modelos comparables específicos con las mismas capacidades en la información disponible; los benchmarks del modelo están referenciados contra supuestos propios (`prior_v*`) y contra datos tipo `mmm_stan`.

## Limitaciones y advertencias

- Es un modelo especializado en un dominio muy concreto (MMM y datos de marketing) con las limitaciones de aplicación fuera de ese ámbito.
- No se han publicado datos sobre sesgos, idiomas ni uso multilingüe; no está pensado para el texto.
- Riesgo de alucinación no aplicable en el sentido clásico, pero sí cabe advertencia sobre extrapolaciones fuera de distribución cuando las anclas experimentales tienen errores estándar muy grandes; la versión V6 mitiga este riesgo con reversión exacta al prior observacional.
- En `prior_v2_realistic`, V6 obtiene R² ligeramente inferior a V4 (+0,664 frente a +0,704); la elección de versión debe considerarse según la tarea.
- Los resultados reportados dependen de los conjuntos de datos sintéticos propios (`prior_v*`, `mmm_stan`, Zalando); la generalización a datos de usuario real no está garantizada ni documentada.
- Aunque la licencia MIT permite uso comercial, se recomienda revisar los términos aplicables al uso de los conjuntos de benchmarking propios.
- Los archivos de checkpoint (`.pt`) requieren versión compatible de PyTorch y del paquete `marketcausal_pfn`; no se documenta compatibilidad con safetensors ni con cuantizaciones.

## Enlaces

- Hugging Face: https://huggingface.co/fteschner/marketcausal-pfn
- Repositorio GitHub: https://github.com/flovv/marketcausal-pfn
- Working paper (PDF): https://github.com/flovv/marketcausal-pfn/blob/main/paper/marketcausal_pfn_working_paper.pdf
