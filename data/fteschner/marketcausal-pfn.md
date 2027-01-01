# fteschner/marketcausal-pfn

## Resumen

MarketCausal-PFN es un Prior-Data Fitted Network (PFN) de 15,6 millones de parametros desarrollado por el autor de Hugging Face `fteschner`, orientado a inferencia causal aplicada a marketing mix modeling (MMM). El modelo estima distribuciones posteriores sobre efectos de intervenciones causales del tipo `do(spend = m * spend)` a partir de historial observacional de MMM y, opcionalmente, anclas experimentales de lift, en una unica pasada de inferencia inferior a un segundo en CPU.

Tecnicamente es un Transformer axial preentrenado sobre 1.600.000 entornos sinteticos de marketing (100.000 pasos de entrenamiento), lo que lo convierte en un modelo de inferencia amortizada: no requiere ajustar un modelo causal por cliente, sino que aproxima la posterior directamente en un forward pass. La version por defecto (V7) es la que reporta mejor recuperacion de presupuesto (87,6%-88,4% de Oracle Revenue en ventanas recientes) y un comportamiento bien calibrado de reversion al aumentar la incertidumbre.

Su relevancia ahora radica en que ofrece una alternativa rapida y reproducible a los pipelines Bayesianos tipo `mmm_stan` para estimar iROAS y optimizar asignacion de presupuesto, con licencia MIT y pesos PyTorch publicados en Hugging Face (repo de 0,7 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer axial (prior-data fitted network) |
| Parametros totales | 15,6 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints en PyTorch float; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (modelo numerico/tabular, no linguistico) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`); checkpoint por defecto `marketcausal_latest.pt` |

## Arquitectura y entrenamiento

El modelo es un Transformer axial disenado para entradas tabulares y de series temporales, entrenado como PFN: se preentrena sobre datos sinteticos generados por un prior que simula entornos de marketing, de modo que en inferencia la red approxima la distribucion posterior sobre el efecto causal de una intervencion de gasto sin optimizacion por instancia. El preentrenamiento cubre 1.600.000 episodios sinteticos (100.000 pasos) en la version V7, frente a 1.000.000 episodios (62.500 pasos) en V4 y V6.

La configuracion V7 usa `v2_precision`, `se_scale=0.30` y multiplicadores locales de mROI en el rango `(0.8..1.2)`. Se distribuyen tres checkpoints: V7 (por defecto), V6 (`v2_precision`, `se_scale=0.25`) y V4 (`v1`, con log-SE legado) como archivo de reproducibilidad. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Estimacion de distribuciones posteriores sobre efectos de intervenciones causales `do(spend = m * spend)` a partir de historial observacional de MMM.
- Integracion opcional de anclas experimentales de lift (por ejemplo, resultados de geo-experimentos o tests de incrementalidad).
- Inferencia amortizada en una sola pasada, con latencia inferior a 1 segundo en CPU.
- Soporte de escenarios de cold start (ventanas de 26 semanas) y de ventanas de planificacion recientes (13-26 semanas).
- Comportamiento calibrado de reversion cuando la incertidumbre del gasto crece (`SE=100x` spend: reversion exacta de 1,21x en V7 frente a colapso en V4).
- Optimizacion de asignacion de presupuesto mediante la API `optimize_budget_allocation(...)`.
- No dispone de capacidades linguisticas, de vision, de codigo ni de tool calling: es un modelo numerico/tabular especializado.

## Casos de uso

- Optimizacion de presupuesto de marketing: tras ajustar sobre el historial completo, se consultan ventanas recientes de planificacion (13-26 semanas) con `optimize_budget_allocation(...)` para obtener asignaciones por canal; la V7 es la variante con mejor recuperacion de presupuesto (87,6%-88,4% de Oracle Revenue).
- Estimacion rapida de iROAS en entornos con historial corto: con solo 26 semanas de datos (cold start), V7 reporta un MedAPE de iROAS del 47,1% frente al 71,9% de V4, lo que lo hace util para clientes nuevos sin largo historico.
- Analisis de canales con cobertura cero (por ejemplo, Brand-Search): V7 mantiene la tasa de cero-en-CI90 en el 80% sin ancla y 90% con ancla, permitiendo cuantificar cuando un canal no muestra evidencia suficiente.
- Validacion de resultados experimentales: el modelo acepta anclas de lift para contrastar la estimacion observacional con evidencia experimental y detectar conflictos (V6 amplia el conflicto de 9,28x a 18,39x).
- Escenarios what-if de gasto: evaluar multiplicadores de gasto (`m` en `0x..12x`) y obtener intervalos de credibilidad para cada escenario sin reentrenar.
- Auditoria y reproducibilidad metodologica: cargar los checkpoints V4 o V6 archivados para reproducir resultados previos en informes o papers.
- Prototipado en entornos sin GPU: la inferencia en CPU por debajo de un segundo permite integrar el modelo en notebooks y pipelines ligeros de analisis.

## Benchmarks y rendimiento

| Benchmark | Metrica | V4 (`v1`) | V6 (`v2_precision`) | V7 (`v2_precision`, 1,6M) |
|---|---|---:|---:|---:|
| MMM Bench v1.1 (25 escenarios opacos) | % Oracle Rev (mejor ventana) | 80,5% (full) | 82,2% (full) | 87,6% (ultimas 26s) / 88,4% (ultimas 13s) |
| Brand-Search stress test (`r=0.89`) | Zero-in-CI90 (sin ancla -> con ancla) | 90% -> 100% | 30% -> 30% | 80% -> 90% |
| `mmm_stan` 26s (cold start) | iROAS MedAPE | 71,9% | 53,6% | 47,1% |
| `mmm_stan` 52s ancla | Delta MAE | +29,3% | -7,4% | -7,8% |
| `mmm_stan` 156s | iROAS MedAPE | 60,8% | 53,9% | 60,9% |
| Zalando `SE=100x` spend | Reversion en `0x..12x` | colapsa | 1,96x exacto | 1,21x exacto |

## Requisitos de hardware

- Modelo de 15,6 M de parametros: cabe con holgura en cualquier GPU consumer y en CPU.
- VRAM estimada para inferencia: muy por debajo de 1 GB en float32 (los pesos en disco del repo suman 0,7 GB incluyendo los tres checkpoints); no se documentan requisitos exactos.
- GPU recomendadas: no es necesaria GPU; cualquier RTX consumer (por ejemplo, RTX 3060 o superior) o incluso CPU es suficiente. Para el caso de CPU, la latencia documentada es inferior a 1 segundo por forward pass.
- Opciones de despliegue: la model card ejemplifica carga via `huggingface_hub.hf_hub_download` y la clase `MarketCausalPFNInference.from_checkpoint(..., device="cpu")` del paquete `marketcausal_pfn`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas para modelos linguisticos).
- Latencia y throughput: latencia inferior a 1 segundo en CPU por inferencia; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MarketCausal-PFN (V7) | 15,6 M | PFN sobre Transformer axial, inferencia amortizada | historial MMM + anclas opcionales | MIT | Hugging Face + GitHub |
| `mmm_stan` (referencia usada en el paper) | no disponible | Modelo Bayesiano en Stan ajustado por instancia | historial MMM (26/52/156 semanas) | no disponible | no disponible |
| Baseline V4 / V6 de este modelo | 15,6 M (no confirmado) | Variantes del mismo PFN | igual | MIT | incluido en el mismo repo |

No se identifican en la informacion proporcionada otros modelos comparables de codigo abierto especificos para inferencia causal en MMM en forma de PFN; la referencia `mmm_stan` aparece unicamente como baseline en los benchmarks del autor.

## Limitaciones y advertencias

- Modelo especializado en marketing mix modeling: no es un modelo de lenguaje ni generalista; cualquier uso fuera de series temporales tabulares de marketing no esta soportado.
- Riesgo de alucinacion estadistica: las estimaciones son aproximaciones amortizadas de una posterior, por lo que pueden desviarse del resultado de un modelo Bayesiano ajustado por instancia; en `mmm_stan` 156s la V7 empeora ligeramente respecto a V6 (60,9% frente a 53,9% de MedAPE).
- Calibracion dependiente del checkpoint: V4 colapsa ante `SE=100x` y V6 sobreestima la reversion (1,96x) frente a V7 (1,21x); elegir la version cambia las conclusiones.
- Buenas practicas obligatorias segun el autor: consultar ventanas recientes (13-26 semanas) en lugar del historial completo y evitar ranking de canales con diferencias finitas sin suavizar (`do(1.10) - do(1.00)`).
- Campos no documentados en la informacion disponible: idiomas, contexto, cuantizaciones y latencia/throughput mas alla del dato de CPU menor a 1 s.
- Licencia MIT: permite uso comercial y modificacion con atribucion; no se indican restricciones adicionales.
- Repositorio recien creado (diciembre de 2026) con 0 descargas registradas: madurez del ecosistema y soporte de terceros no verificado.

## Enlaces

- Hugging Face: https://huggingface.co/fteschner/marketcausal-pfn
- GitHub del proyecto: https://github.com/flovv/marketcausal-pfn
- Working paper (PDF): https://github.com/flovv/marketcausal-pfn/blob/main/paper/marketcausal_pfn_working_paper.pdf
