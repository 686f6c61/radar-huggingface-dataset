# koderAP/TickSSM-v3-3.5M

## Resumen

TickSSM-v3-3.5M es un modelo fundacional de flujo de órdenes en tiempo continuo para mercados financieros, desarrollado por koderAP. Se trata de un modelo de espacio de estados (SSM) selectivo condicionado por el intervalo temporal Δt, con discretización Zero-Order Hold (ZOH) de ganancia unitaria exacta en DC. Con 3.537.111 parámetros, está diseñado específicamente para modelar microestructura de mercado tick a tick, no para generación de lenguaje.

El modelo resuelve el problema de predecir variables de microestructura financiera (volatilidad realizada, número de operaciones, retorno, desequilibrio de flujo de órdenes y probabilidad de salto) en múltiples horizontes temporales que van de 5 segundos a 15 minutos. Su innovación principal es un cabezal de decisión anidado y anclado (`DecisionHead`) que emite seis pronósticos monótonos en tiempo de reloj, además de un adaptador causal de sesión (`RunAdapter`) que calibra las predicciones en línea sin reentrenar los pesos.

Es relevante ahora porque demuestra transferencia cero-shot entre mercados (cinco venues, incluidos CLOB de Polymarket y cripto spot) y entre días con separación de cinco días sin reajuste, superando a LightGBM en varias métricas clave. Su estado de streaming constante de 192 KB y su coste O(1) por tick lo hacen adecuado para despliegue en producción de baja latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SSM selectivo (estilo Mamba) condicionado por Δt, con discretización ZOH de ganancia unitaria exacta en DC |
| Parametros totales | 3.537.111 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de streaming con estado recurrente constante de 192 KB) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de series temporales financieras, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | checkpoint PyTorch (`.pt`) |
| Capas | 6 |
| Dimension del modelo (d_model) | 216 |
| Dimension de estado (d_state) | 16 |
| Dimension de convolucion (d_conv) | 4 |
| Dimension de entrada causal | 16 |
| a_min | 1e-4 s⁻¹ |
| Estado de streaming | 192 KB constante, O(1) por tick |
| Kernel | Triton fusionado (forward/backward), speedup 34,2x (403,3 ms → 11,8 ms) |
| VRAM pico de entrenamiento | 4,89 GB con B=24, L=1024 |

## Arquitectura y entrenamiento

TickSSM v3 es un modelo de espacio de estados selectivo (SSM) de 6 capas con d_model = 216, d_state = 16 y d_conv = 4, que procesa 16 canales de microestructura estrictamente causales. La innovación arquitectónica clave es la discretización Zero-Order Hold (ZOH) exacta con ganancia unitaria en DC, condicionada por el intervalo temporal Δt entre eventos, lo que permite un modelado en tiempo continuo real en lugar de pasos discretos uniformes. El kernel de escaneo paralelo fusionado en Triton logra un speedup de 34,2x (de 403,3 ms a 11,8 ms) con un error inferior a 3,8e-6.

El entrenamiento incorpora regularización VICReg (lambda_VIC = 1.0, val_std = 0.94) sobre las representaciones. El cabezal `DecisionHead` está anclado de extremo a extremo a las variables de arrastre (vol_300s, rate_300s) para garantizar monotonicidad del 100% por construcción en los seis horizontes (5, 15, 30, 60, 300 y 900 segundos). El modelo se evaluó con transferencia no solapada de separación de cinco días (sin reajuste en días de entrenamiento), transferencia entre cinco venues y un conjunto de futuros de 24 shards con 40,97 millones de eventos. No se especifica en la información disponible el número total de tokens ni la composición exacta del dataset de entrenamiento, ni si se empleó RLHF o DPO (no aplicable a este dominio).

## Capacidades

- Pronóstico multi-horizonte de volatilidad realizada, número de operaciones, retorno, desequilibrio de flujo de órdenes (OFI) y probabilidad de salto en horizontes de 5 s a 900 s.
- Inferencia en streaming con coste O(1) por tick y estado recurrente constante de 192 KB.
- Adaptación causal en línea mediante `RunAdapter`: calibra pronósticos tras el transcurso de cada horizonte manteniendo congelados los 3,54M de pesos.
- Acoplamiento a señales de estrategia externas en el rango [-1, 1] sin alterar su signo direccional.
- Transferencia cero-shot entre mercados (cinco venues: futuros, cripto spot, CLOB de Polymarket, entre otros).
- Modelado de procesos puntuales temporales (temporal point process) para eventos de mercado.
- No soporta tool calling, function calling, agentes ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Predicción de volatilidad intradía: el modelo emite pronósticos de volatilidad realizada a 5 s, 15 s, 30 s, 60 s, 300 s y 900 s, útiles para dimensionar stops y ajustar el sizing de posiciones en tiempo real con estado de streaming constante.
- Detección de saltos de precio: la probabilidad de salto a 15 min (AUROC 0,738 en transferencia cero-shot) permite activar protecciones o reducir exposición ante régimen de riesgo elevado.
- Estimación de desequilibrio de flujo de órdenes: el OFI pronosticado a múltiples horizontes (4/4 cero-shot superando a LightGBM) sirve como señal de dirección a corto plazo en estrategias de market making.
- Predicción de intensidad de operaciones: el pronóstico de número de operaciones a 5 y 15 min (correlaciones de +0,881 y +0,850) permite anticipar liquidez y ajustar cotizaciones.
- Market making en CLOB: el modelo transfiere cero-shot a libros de órdenes de Polymarket (+0,418 vs. LightGBM +0,350), lo que permite desplegarlo sin reentrenamiento en nuevos venues.
- Calibración en línea de estrategias: el `RunAdapter` ajusta los pronósticos tras cada horizonte sin reentrenar, integrándose en pipelines de trading que requieren adaptación continua a regímenes cambiantes.
- Monitorización de riesgo en cripto spot: la transferencia cero-shot a cripto spot (+0,480) permite usar el modelo como capa de señal en sistemas de gestión de riesgo multi-venue.

## Benchmarks y rendimiento

Resultados de transferencia cero-shot con separación de cinco días no solapada (sin reajuste en días de entrenamiento), comparados con LightGBM:

| Metrica | Horizonte | TickSSM v3 | LightGBM |
|---|---|---|---|
| OFI | 4/4 horizontes | +0,222 / +0,180 / +0,185 / +0,113 | -0,006 (5 min) |
| Retorno | 15 s | +0,070 | no disponible |
| Retorno | 60 s | +0,059 | no disponible |
| Numero de operaciones | 5 min | +0,881 | no disponible |
| Numero de operaciones | 15 min | +0,850 | no disponible |
| Numero de operaciones | 60 s | +0,871 (empate) | +0,871 |
| AUROC de salto | 15 min | 0,738 | no disponible |
| Volatilidad | 15 min | +0,621 (empate) | +0,621 |
| Volatilidad (con RunAdapter) | 15 s | +0,742 | no disponible |
| Volatilidad (con RunAdapter) | 60 s | +0,738 | no disponible |

Transferencia entre mercados (cinco venues):

| Venue | TickSSM v3 | LightGBM |
|---|---|---|
| Polymarket CLOB (cero-shot) | +0,418 | +0,350 |
| Cripto spot | +0,480 | no disponible |

Conjunto de futuros de 24 shards (40,97M eventos): máximos históricos en AUROC de salto a 30 s (0,768) y OFI a 5 s (+0,254).

## Requisitos de hardware

- VRAM de inferencia: muy reducida; el estado de streaming es de 192 KB constantes y el modelo tiene 3,54M de parámetros (aproximadamente 14 MB en FP32), por lo que cabe en cualquier GPU consumer e incluso en CPU.
- VRAM pico de entrenamiento: 4,89 GB con B=24, L=1024.
- GPU recomendadas: cualquier GPU moderna; para entrenamiento se usó un kernel Triton que requiere GPU NVIDIA compatible con Triton.
- Cabe en GPU consumer: sí, en cualquier GPU con soporte CUDA (RTX 4090, RTX 3060, etc.) e incluso en CPU para inferencia.
- Opciones de despliegue: PyTorch nativo con la librería `tickssm` (`FlowSSM`, `OnlineRunSession`); no se mencionan vLLM, llama.cpp ni Ollama (no aplicables a este tipo de modelo).
- Latencia y throughput: kernel Triton fusionado con speedup de 34,2x (403,3 ms → 11,8 ms por lote de B=24, L=1024); inferencia en streaming O(1) por tick.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TickSSM-v3-3.5M | 3,54M | streaming O(1) | SSM selectivo para microestructura financiera | MIT | Hugging Face |
| TickSSM v2.0.0 | no disponible | no disponible | versión anterior del mismo modelo | no disponible | no disponible |
| LightGBM (baseline) | no aplica | no aplica | gradient boosting sobre features | no disponible | librería estándar |

La comparación principal en la información disponible es contra LightGBM como baseline de referencia en las tareas de microestructura, y contra TickSSM v2.0.0 en transferencia entre venues. No se dispone de comparativas con otros modelos fundacionales de series temporales financieras en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en microestructura de mercado; no es un modelo de lenguaje ni soporta tareas generales de NLP.
- Los resultados de transferencia cero-shot se obtuvieron en condiciones específicas de separación de cinco días y cinco venues; el rendimiento en otros mercados o regímenes no está garantizado.
- Riesgo de degradación en regímenes de mercado no representados en el entrenamiento (eventos extremos, cambios estructurales de microestructura).
- La información disponible no detalla sesgos específicos ni el tamaño y composición del dataset de entrenamiento, lo que limita la evaluación de robustez.
- Licencia MIT: permite uso comercial sin restricciones, pero no se ofrece garantía alguna sobre la idoneidad para trading real.
- No se especifican limitaciones de idioma (no aplica) ni de contexto en el sentido de ventana de tokens; el estado recurrente es fijo (192 KB).
- El `RunAdapter` calibra en línea tras el transcurso de cada horizonte, por lo que las predicciones iniciales de una sesión no están calibradas.
- No se han publicado datos sobre cuantización ni sobre despliegue en entornos sin GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/koderAP/TickSSM-v3-3.5M
- Paper (PDF): https://github.com/koderAP/tickssm/blob/v3/paper/tickssm_v3_report.pdf
- Código: https://github.com/koderAP/tickssm
