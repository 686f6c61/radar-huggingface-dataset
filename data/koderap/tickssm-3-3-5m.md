# koderAP/TickSSM-3-3.5M

## Resumen

TickSSM 3 es un modelo de series temporales financieras de muy pequeño tamaño (3,54 millones de parámetros) desarrollado por el usuario koderAP. Se trata de un modelo de espacio de estados selectivo (SSM, familia Mamba) condicionado por el intervalo temporal Δt, diseñado específicamente para modelar flujo de órdenes (order flow) de alta frecuencia en mercados financieros. Su objetivo no es la generación de texto, sino la previsión de magnitudes de microestructura de mercado a múltiples horizontes temporales.

La propuesta técnica se apoya en tres elementos: una discretización Zero-Order Hold con ganancia DC unitaria exacta, un kernel de escaneo paralelo fusionado en Triton que acelera el entrenamiento 34,2 veces (de 403,3 ms a 11,8 ms por paso), y una cabeza de decisión anidada y anclada (`DecisionHead`) que emite seis previsiones monótonas en tiempo de reloj. Además incorpora un adaptador causal en línea (`RunAdapter`) que calibra las previsiones sin modificar los pesos congelados.

Es relevante ahora porque aborda el problema del transfer entre mercados y entre días sin reentrenamiento: el autor reporta resultados zero-shot en cinco venues distintos y en futuros con 40,97 millones de eventos. El modelo se distribuye con licencia MIT y código en GitHub, lo que facilita su reproducción y auditoría, aunque el repositorio de Hugging Face aparece sin descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SSM selectivo (familia Mamba) condicionado por Δt, con discretización ZOH de ganancia DC unitaria |
| Parametros totales | 3.537.111 (6 capas, d_model = 216, d_state = 16, d_conv = 4, entrada causal de 16 dimensiones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de flujo continuo por tick, estado de streaming constante) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | checkpoint PyTorch `.pt` (`tickssm_v3_3.5m.pt`) |
| Estado de streaming | 192 KB constantes, coste O(1) por tick |
| Canales de entrada | 16 canales de microestructura estrictamente causales |
| Horizontes de predicción | 5, 15, 30, 60, 300 y 900 segundos |
| a_min | 10⁻⁴ s⁻¹ |

## Arquitectura y entrenamiento

El núcleo es un modelo de espacio de estados selectivo con seis capas y dimensión de modelo 216, dimensión de estado 16 y convolución causal de tamaño 4. La innovación principal es el condicionamiento explícito por Δt: cada paso se discretiza mediante Zero-Order Hold con ganancia DC unitaria exacta, de modo que el modelo respeta el espaciado irregular real de los ticks de mercado en lugar de asumir pasos uniformes. La entrada es un vector de 16 canales de microestructura estrictamente causales, lo que evita fugas de información futura.

El entrenamiento incorpora una pérdida VICReg (λ_VIC = 1,0, val_std = 0,94) para regular la representación latente, y una `DecisionHead` anidada y anclada que emite seis previsiones monótonas por construcción (volatilidad realizada, número de operaciones, retorno, desequilibrio de flujo de órdenes y probabilidad de salto) ancladas de extremo a extremo a las magnitudes de arrastre (vol_300s, rate_300s). El escaneo paralelo se implementa como kernel Triton fusionado para forward y backward, con error inferior a 3,8·10⁻⁶ y 4,89 GB de VRAM pico en B=24, L=1024. El `RunAdapter` permite calibración causal en línea tras cada horizonte, manteniendo congelados los 3,54 millones de pesos.

## Capacidades

- Previsión multi-horizonte de volatilidad realizada, recuento de operaciones, retorno, desequilibrio de flujo de órdenes (OFI) y probabilidad de salto en horizontes de 5 s a 900 s.
- Inferencia en streaming con estado constante de 192 KB y coste O(1) por tick.
- Adaptación causal en línea mediante `RunAdapter` sin reentrenar pesos.
- Acoplamiento a señales externas de estrategia en el rango [-1, 1] sin alterar el signo direccional de la señal.
- Transferencia zero-shot entre mercados (cinco venues reportados) y entre días con separación de 5 días sin reajuste.
- Procesamiento de flujo de órdenes de alta frecuencia con entrada de 16 canales causales.
- No soporta generación de texto, tool calling, agentes, visión ni audio: es un modelo numérico de series temporales.

## Casos de uso

- Previsión de volatilidad intradía para gestión de riesgo: el modelo emite volatilidad realizada a 5, 15, 30, 60, 300 y 900 segundos, lo que permite ajustar límites de exposición y stops dinámicos en mesas de trading algorítmico.
- Modelado de probabilidad de salto (jump probability) a 15 y 30 segundos: útil para disparar coberturas o reducir tamaño de posición ante riesgo de discontinuidad de precio, con AUROC reportado de 0,738 a 15 minutos y 0,768 a 30 segundos.
- Previsión de desequilibrio de flujo de órdenes (OFI): sirve como señal de microestructura para estrategias de market making, ya que el autor reporta mejoras zero-shot de +0,222, +0,180, +0,185 y +0,113 frente a LightGBM a 5 minutos.
- Estimación de recuento de operaciones (trade count) a 5 y 15 minutos: permite anticipar intensidad de actividad y ajustar parámetros de ejecución o de provisión de liquidez.
- Transferencia entre venues para arbitraje y cobertura: el modelo mejora la transferencia zero-shot en cinco venues, incluido Polymarket, lo que facilita desplegar una misma señal en mercados nuevos sin reentrenar.
- Acoplamiento a estrategias externas: el `RunAdapter` permite combinar la previsión del modelo con una señal de estrategia en [-1, 1] preservando su signo direccional, útil en pipelines de ejecución existentes.
- Monitorización de régimen de mercado en tiempo real: el estado de streaming constante de 192 KB y el coste O(1) por tick permiten desplegarlo en entornos de baja latencia con recursos limitados.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (transferencia con separación de 5 días, sin reajuste en días de entrenamiento):

| Tarea | Horizonte | TickSSM 3 | LightGBM |
|---|---|---|---|
| OFI (4/4 zero-shot) | 5 min | +0,222 / +0,180 / +0,185 / +0,113 | -0,006 |
| Retorno (ranking 1.º) | 15 s / 60 s | +0,070 / +0,059 | no disponible |
| Trade count (ranking 1.º) | 5 min / 15 min | +0,881 / +0,850 | +0,871 a 60 s |
| Jump AUROC (ranking 1.º) | 15 min | 0,738 | no disponible |
| Volatilidad (empate zero-shot) | 15 min | +0,621 | +0,621 |
| Volatilidad con RunAdapter | 15 s / 60 s | +0,742 / +0,738 | no disponible |
| Polymarket CLOB (zero-shot) | no disponible | +0,418 | +0,350 |
| Spot Crypto (ranking 1.º) | no disponible | +0,480 | no disponible |
| Jump-30s AUROC (futuros, 40,97M eventos) | 30 s | 0,768 | no disponible |
| OFI-5s (futuros) | 5 s | +0,254 | no disponible |

Aceleración del kernel Triton: de 403,3 ms a 11,8 ms (34,2×), con error inferior a 3,8·10⁻⁶.

## Requisitos de hardware

- VRAM de inferencia: muy reducida; el estado de streaming es de 192 KB constantes y el modelo tiene 3,54 millones de parámetros (del orden de decenas de MB en FP32).
- VRAM de entrenamiento reportada: 4,89 GB pico con B=24, L=1024.
- GPU recomendadas: cualquier GPU moderna con soporte Triton; para entrenamiento se reporta consumo compatible con GPUs de gama media-alta. No se especifican modelos concretos en la información disponible.
- Cabe en GPU de consumo: sí, por tamaño de parámetros y por el pico de VRAM reportado en entrenamiento; no se detallan modelos concretos.
- Opciones de despliegue: PyTorch con el paquete `tickssm` (`FlowSSM`, `FlowSSMConfig`, `OnlineRunSession`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles más allá de la aceleración del kernel y del coste O(1) por tick.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TickSSM 3 | 3,54 M | flujo continuo por tick | SSM selectivo condicionado por Δt | MIT | Hugging Face + GitHub |
| TickSSM v2.0.0 | no disponible | no disponible | SSM para order flow | no disponible | referenciado por el autor |
| LightGBM (baseline del autor) | no aplica | no aplica | árboles gradient boosting | MIT | ampliamente disponible |

La comparación con LightGBM es la que aporta el propio autor como baseline en las tareas de microestructura. No se dispone de comparación con otros modelos SSM financieros en la información proporcionada.

## Limitaciones y advertencias

- Modelo de dominio muy específico (microestructura de mercados financieros); no es un modelo de lenguaje ni sirve para tareas generales.
- Tamaño muy reducido (3,54 M de parámetros), lo que limita su capacidad de representación frente a modelos de mayor escala.
- Los resultados reportados son del propio autor y no se han verificado de forma independiente en la información disponible.
- El repositorio de Hugging Face muestra 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas porque el modelo no opera sobre texto.
- Riesgo de sobreajuste a los regímenes de mercado presentes en los datos de entrenamiento; el transfer zero-shot se reporta solo en los venues evaluados por el autor.
- La licencia MIT permite uso comercial, pero no se ofrece garantía alguna sobre el rendimiento en producción ni sobre la idoneidad para decisiones de inversión.
- No se especifican los datos de entrenamiento (composición, número de tokens o eventos, procedencia), lo que dificulta la auditoría.
- El uso en producción financiera requiere validación propia, control de riesgo y cumplimiento normativo; el modelo no constituye asesoramiento financiero.

## Enlaces

- Hugging Face: https://huggingface.co/koderAP/TickSSM-3-3.5M
- Código: https://github.com/koderAP/tickssm
- Paper (PDF): https://github.com/koderAP/tickssm/blob/v3/paper/tickssm_v3_report.pdf
- Checkpoint: `tickssm_v3_3.5m.pt` en el repositorio de Hugging Face
