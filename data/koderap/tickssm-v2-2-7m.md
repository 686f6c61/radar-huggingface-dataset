# koderAP/TickSSM-v2-2.7M

## Resumen

TickSSM-v2-2.7M es un modelo fundacional de series temporales financieras de muy pequeño tamaño (2,73 millones de parámetros) desarrollado por koderAP. Se especializa en el modelado de flujo de órdenes (order flow) en tiempo continuo mediante un modelo de espacio de estados selectivo (SSM, familia Mamba) condicionado por el intervalo temporal entre eventos. A diferencia de los transformers de series temporales convencionales, está diseñado para ingerir ticks de forma incremental con coste computacional constante por evento.

El modelo se entrena de forma estrictamente auto-supervisada sobre datos de alta frecuencia de múltiples mercados: 40 futuros de criptomonedas, 3 acciones del NASDAQ, 10 pares de divisas spot y oro spot a 10 días. Su innovación principal es la discretización Zero-Order Hold con ganancia unitaria en DC y una memoria de decaimiento ultra-lento (a_min = 10⁻⁴ s⁻¹), lo que permite capturar dependencias de larga escala temporal sin explotar numéricamente.

Es relevante para investigadores en finanzas cuantitativas porque propone una alternativa eficiente en parámetros a los modelos de series temporales de gran escala (Chronos, Kronos) para predicción de riesgo realizado, detección de saltos y ejecución adaptativa, con un estado de streaming constante de 171 KB que permite despliegue en entornos de bajísima latencia. El repositorio no tiene descargas ni likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de espacio de estados selectivo (SSM) condicionado por Δt, con discretización ZOH de ganancia unitaria en DC |
| Parámetros totales | 2,73 M (6 capas, d_model = 192, d_state = 16, d_conv = 4) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de streaming con estado recurrente O(1); estado de 171 KB) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No aplica (modelo numérico de series temporales, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | Checkpoint PyTorch (.pt) con diccionario de configuración y state_dict |
| Dimensión de entrada | 9 variables causales invariantes de escala |
| Horizontes de predicción latente | H ∈ {16, 64, 192, 384} |
| Cabecera de resumen temporal | RV-10s, RV-60s, Count-5s (+579 parámetros) |
| Coste por tick | O(1) exacto, estado constante de 171 KB |

## Arquitectura y entrenamiento

La arquitectura es un SSM selectivo de tipo Mamba adaptado a procesos puntuales temporales: cada evento (tick) se procesa con un paso recurrente que incorpora el logaritmo del intervalo temporal (log_dt) como condicionamiento. La discretización ZOH con ganancia unitaria en DC garantiza estabilidad numérica en la recurrencia y una respuesta correcta ante entradas constantes. Se añade una cabecera de resumen temporal (clock-time summary head) que mapea los estados recurrentes congelados a horizontes físicos en tiempo de reloj, y un mecanismo Market-JEPA que condiciona predicciones latentes multi-horizonte sobre shocks exógenos mediante cargas factoriales dependientes del estado β(h_t), descartadas en inferencia para no añadir latencia.

El entrenamiento es estrictamente auto-supervisado, sin RLHF ni DPO (no aplica a este dominio). Los datos provienen de 63 shards multi-mercado balanceados por raíz cuadrada inversa: 40 futuros de criptomonedas, 3 acciones del NASDAQ, 10 pares de divisas spot y oro spot a 10 días. El shard principal de futuros contiene 40,97 millones de eventos. Las entradas de 9 dimensiones se normalizan dividiendo los retornos instantáneos por la volatilidad de los últimos 300 segundos, lo que proporciona invariancia de escala entre activos y regímenes de volatilidad.

## Capacidades

- Predicción de riesgo realizado a horizontes de reloj (RV-10s, RV-60s) y conteo de eventos (Count-5s) en modo zero-shot.
- Detección y predicción de saltos de precio (Jump-30s AUROC).
- Predicción latente multi-horizonte de la dinámica futura del flujo de órdenes.
- Inferencia en streaming con coste O(1) por tick y estado recurrente constante de 171 KB.
- Generalización zero-shot a mercados no vistos (validado en CLOB de Polymarket y en SUIUSDT).
- Modelado de procesos puntuales en tiempo continuo con intervalos irregulares entre eventos.
- No soporta tool calling, function calling, agentes ni capacidades lingüísticas: es un modelo numérico puro.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Predicción de volatilidad realizada en tiempo real: la cabecera de resumen temporal estima RV-10s y RV-60s directamente desde el estado recurrente, útil para sistemas de gestión de riesgo que necesitan recalibrar márgenes o límites de exposición con latencia de microsegundos.
- Ejecución adaptativa de órdenes: el modelo reduce el slippage un 40,5 % frente a TWAP según la model card, por lo que puede integrarse en motores de ejecución que ajustan el ritmo de envío de órdenes según la dinámica prevista del flujo.
- Detección de saltos de liquidez: con AUROC de 0,753 en Jump-30s, sirve como filtro previo en sistemas de market making para retirar cotizaciones antes de eventos de precio adversos.
- Predicción zero-shot en venues poco líquidos: la cabecera de reloj permite pronosticar riesgo en mercados con pocos datos históricos (validado en Polymarket CLOB) sin reentrenamiento.
- Señal de alpha en trading sistemático: el backtest de 60 días en SUIUSDT reporta RankIC de +0,799, lo que lo hace adecuado como generador de features en pipelines de investigación cuantitativa.
- Monitorización de riesgo de cartera multi-activo: al procesar 63 shards de cripto, acciones, FX y oro con entradas invariantes de escala, puede alimentar un motor de riesgo transversal en tiempo real.
- Investigación en modelos fundacionales de series temporales: su tamaño de 2,73 M permite experimentación rápida en una sola GPU consumer para estudiar arquitecturas SSM en dominios financieros.

## Benchmarks y rendimiento

Resultados reportados en la model card (no verificados de forma independiente):

| Benchmark | Resultado | Contexto comparativo |
|---|---|---|
| Media de 7 objetivos (24 shards de futuros, 40,97 M eventos) | 0,468 (1.º) | Primer puesto global |
| Jump-30s AUROC | 0,753 (1.º) | Primer puesto |
| RV-60s R² | +0,248 (1.º) | Primer puesto |
| RankMe effective rank | 97,3 / 192 | Sin colapso de representación |
| Vol-60s IC (640 ventanas de 5 s alineadas) | +0,212 (1.º de 6 modelos) | 3,37× superior a Kronos-small (24,7 M); 2,02× superior a Chronos-Bolt-Small (48 M) |
| Polymarket CLOB zero-shot (RidgeCV) | +0,407 (1.º) | +0,379 en modo estrictamente zero-shot |
| Backtest OOS 60 días en SUIUSDT, RankIC | +0,799 (1.º) | Supera a EventTransformer en 59/60 días (p = 4,2 × 10⁻¹¹) |
| Reducción de QLIKE vs. v1 | 37 % | — |
| Reducción de slippage vs. TWAP | 40,5 % | — |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en FP32 (2,73 M de parámetros más estado de streaming de 171 KB por secuencia).
- GPU recomendadas: cualquier GPU con soporte CUDA, incluidas GTX 1650, RTX 3060, RTX 4090; también funciona en CPU sin problemas de latencia.
- Cabe holgadamente en cualquier GPU consumer e incluso en dispositivos embebidos.
- Opciones de despliegue: PyTorch nativo (librería `tickssm`), exportación manual a TorchScript u ONNX; no se documenta soporte para vLLM, llama.cpp ni Ollama (no aplica a este tipo de modelo).
- Latencia y throughput: coste O(1) por tick con estado constante; el modelo está diseñado para inferencia en línea de alta frecuencia, aunque no se publican cifras absolutas de latencia en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / enfoque | Rendimiento relativo | Licencia |
|---|---|---|---|---|
| TickSSM-v2-2.7M | 2,73 M | SSM streaming O(1), order flow | Vol-60s IC +0,212 (referencia) | MIT |
| Kronos-small | 24,7 M | Transformer de series temporales financieras | 3,37× inferior en Vol-60s IC | No disponible en la información |
| Chronos-Bolt-Small | 48 M | Modelo fundacional de series temporales (Amazon) | 2,02× inferior en Vol-60s IC | No disponible en la información |
| EventTransformer | No disponible | Transformer de eventos de mercado | Inferior en 59/60 días de backtest | No disponible en la información |

## Limitaciones y advertencias

- Modelo de nicho: solo procesa entradas numéricas de 9 dimensiones específicas del esquema de features del autor; no es reutilizable para otras tareas sin adaptación.
- Los benchmarks proceden exclusivamente de la model card del autor y no han sido replicados de forma independiente.
- El backtest de 60 días en un único activo (SUIUSDT) no garantiza robustez en otros regímenes de mercado ni en horizontes más largos.
- Riesgo de sobreajuste a las condiciones de mercado del periodo de entrenamiento; los resultados zero-shot en Polymarket y SUIUSDT son evidencia limitada.
- No se documentan sesgos específicos, pero al entrenarse con datos de mercados concretos puede heredar sesgos de microestructura de esos venues.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías ni soporte; el código y los pesos se publican sin validación externa.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validación por parte de la comunidad.
- No se especifican tipos de cuantización ni formatos alternativos de pesos, lo que limita el despliegue en runtimes no PyTorch.
- Para producción financiera, cualquier uso debe acompañarse de validación propia y controles de riesgo: el modelo no constituye asesoramiento financiero.

## Enlaces

- Hugging Face: https://huggingface.co/koderAP/TickSSM-v2-2.7M
- Paper (PDF): https://github.com/koderAP/tickssm/blob/v2/paper/tickssm_v2_report.pdf
- Código: https://github.com/koderAP/tickssm
