# koderAP/TickSSM-v2-2.7M

## Resumen

TickSSM-v2-2.7M es un modelo fundacional de series temporales financieras desarrollado por koderAP, orientado especificamente al modelado de flujo de ordenes (order flow) en tiempo continuo. Se trata de un modelo de espacio de estados selectivo (SSM, familia Mamba) condicionado por el intervalo temporal entre eventos (Δt), con discretizacion Zero-Order Hold (ZOH) de ganancia unitaria en DC exacta. Con solo 2,73 millones de parametros, su propuesta no es competir en escala, sino ofrecer un modelo especializado, estrictamente auto-supervisado, que procesa ticks de mercado con coste O(1) por evento y un estado de streaming constante de 171 KB.

El modelo esta disenado para mercados de alta frecuencia y datos de punto temporal irregular: futuros de cripto, acciones de NASDAQ, FX spot y oro spot. Su innovacion principal es la combinacion de entradas causales de 9 dimensiones invariantes a escala (normalizadas por volatilidad trailing de 300 segundos), una memoria lenta extendida (a_min = 1e-4 s^-1), una cabeza de resumen en tiempo de reloj fisico y un esquema Market-JEPA de prediccion latente multi-horizonte condicionada por shocks externos.

Es relevante ahora porque propone una alternativa ligera y desplegable en produccion (inferencia en CPU, estado constante) frente a modelos de series temporales mucho mayores como Chronos-Bolt o Kronos, y porque su evaluacion incluye backtest continuo fuera de muestra de 60 dias y zero-shot sobre un libro de ordenes CLOB de Polymarket, escenarios poco habituales en la literatura de TSFM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Selective State-Space Model (Mamba) condicionado por Δt, con discretizacion ZOH de ganancia unitaria en DC |
| Parametros totales | 2,73 M (6 capas, d_model = 192, d_state = 16, d_conv = 4) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de streaming con estado recurrente constante; no usa ventana de atencion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numerico, no linguistico) |
| Licencia | MIT |
| Formato de pesos | checkpoint PyTorch (.pt) con config y state_dict |
| Estado de streaming | 171 KB constante, coste O(1) por tick |
| Memoria lenta (a_min) | 1e-4 s^-1 |
| Entrada | 9 dimensiones causales invariantes a escala + log_dt |
| Cabecera de resumen | +579 parametros (RV-10s, RV-60s, Count-5s) |

## Arquitectura y entrenamiento

TickSSM v2 es un SSM selectivo del tipo Mamba en el que la dinamica se condiciona explicitamente por el intervalo temporal entre ticks (log Δt), lo que permite procesar series de punto temporal irregular sin remuestreo. La discretizacion ZOH garantiza ganancia unitaria en DC, propiedad importante para preservar la escala de las senales financieras. El modelo consta de 6 capas con d_model = 192, d_state = 16 y d_conv = 4, y mantiene un estado recurrente de 171 KB que se actualiza en tiempo O(1) por evento, lo que habilita inferencia en streaming y en CPU.

El entrenamiento es estrictamente auto-supervisado sobre 63 shards multi-mercado balanceados por raiz cuadrada inversa: 40 futuros de cripto, 3 acciones de NASDAQ, FX spot y oro spot (10 dias cada uno). La entrada de 9 dimensiones normaliza los retornos instantaneos por la volatilidad trailing de 300 segundos. La memoria lenta se extiende 50 veces mediante a_min = 1e-4 s^-1. Sobre el tronco congelado se anaden dos componentes: una cabeza de resumen en tiempo de reloj fisico (+579 parametros) que alinea estados recurrentes con horizontes de RV-10s, RV-60s y Count-5s, y un esquema Shock-Conditioned Market-JEPA que predice latentes multi-horizonte (H en {16, 64, 192, 384}) condicionados por shocks exogenos mediante factor loadings dependientes del estado β(h_t); estos loadings se descartan en inferencia, por lo que no anaden latencia. No se documenta en la informacion disponible el uso de RLHF ni DPO.

## Capacidades

- Modelado de flujo de ordenes en tiempo continuo con manejo nativo de intervalos irregulares entre eventos.
- Prediccion de riesgo a horizontes de reloj fisico: volatilidad realizada a 10 s y 60 s, y conteo de eventos a 5 s.
- Prediccion latente multi-horizonte (16, 64, 192 y 384 pasos) mediante el esquema Market-JEPA.
- Inferencia en streaming con estado recurrente constante (O(1) por tick, 171 KB).
- Deteccion de saltos (Jump-30s AUROC reportado de 0,753 en el conjunto de futuros).
- Capacidad zero-shot sobre venues no vistos, incluido un libro de ordenes CLOB.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los LLM.
- No es un modelo linguistico: no tiene capacidades multilingues ni de generacion de texto.
- No dispone de vision, audio ni modo thinking.

## Casos de uso

- Prediccion de volatilidad realizada a corto plazo: la cabeza de resumen en tiempo de reloj permite estimar RV-10s y RV-60s directamente desde el estado recurrente, util para ajustar margenes y limites de riesgo en mesas de trading.
- Ejecucion adaptativa de ordenes: el modelo puede alimentar algoritmos de ejecucion que ajusten el ritmo segun la microestructura; la model card reporta una reduccion del slippage del 40,5 % frente a TWAP en el backtest de 60 dias.
- Deteccion de regimenes de shock: la condicion de shocks exogenos y la senal de Jump-30s permiten identificar episodios de estres en el flujo de ordenes y activar protocolos de reduccion de exposicion.
- Monitorizacion de liquidez en libros CLOB: su evaluacion zero-shot sobre Polymarket sugiere uso en plataformas de mercados de prediccion para estimar riesgo y actividad sin reentrenamiento.
- Investigacion cuantitativa y generacion de factores: los estados latentes pueden servir como features para modelos downstream (RidgeCV en la evaluacion) en pipelines de senales.
- Despliegue de bajo coste en produccion: al caber en CPU y mantener estado constante, es adecuado para sistemas embebidos o servicios con restricciones de latencia y memoria donde no es viable un TSFM grande.
- Backtesting y simulacion de microestructura: su procesamiento O(1) por tick permite reproducir flujos de eventos largos con coste computacional acotado.

## Benchmarks y rendimiento

| Evaluacion | Resultado reportado |
|---|---|
| 24-Shard Futures (40,97 M eventos), media de 7 objetivos | 1.º global (0,468) |
| Jump-30s AUROC | 1.º (0,753) |
| RV-60s R² | 1.º (+0,248) |
| RankMe effective rank | 97,3 / 192 (sin colapso) |
| Comparativa directa TSFM (640 ventanas de 5 s alineadas) | 1.º de seis modelos (+0,212 Vol-60s IC) |
| Ventaja frente a Kronos-small (24,7 M) | 3,37× superior en Vol-60s IC |
| Ventaja frente a Chronos-Bolt-Small (48 M) | 2,02× superior en Vol-60s IC |
| Zero-shot Polymarket CLOB | 1.º global (+0,407 RidgeCV; +0,379 estrictamente zero-shot) |
| Backtest OOS 60 dias (SUIUSDT no visto) | 1.º RankIC (+0,799) |
| Frente a EventTransformer | Mejor en 59/60 dias (p = 4,2e-11) |
| Reduccion de QLIKE frente a v1 | 37 % |
| Reduccion de slippage frente a TWAP | 40,5 % |

## Requisitos de hardware

- VRAM estimada para inferencia: minimos, dado que el modelo tiene 2,73 M de parametros (del orden de decenas de MB en FP32) y un estado de streaming de 171 KB.
- GPU recomendadas: no requiere GPU; la model card demuestra inferencia en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es mas que suficiente.
- Cabe holgadamente en cualquier GPU consumer e incluso en entornos sin GPU.
- Opciones de despliegue: PyTorch nativo con el paquete tickssm; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: coste O(1) por tick con estado constante; no se publican cifras concretas de latencia o throughput en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Rendimiento relativo | Licencia |
|---|---|---|---|---|---|
| TickSSM-v2-2.7M | 2,73 M | SSM (Mamba) para order flow | streaming O(1) | 1.º en comparativa directa (+0,212 Vol-60s IC) | MIT |
| Kronos-small | 24,7 M | TSFM financiero | no disponible | 3,37× inferior en Vol-60s IC | no disponible |
| Chronos-Bolt-Small | 48 M | TSFM general | no disponible | 2,02× inferior en Vol-60s IC | no disponible |
| EventTransformer | no disponible | Transformer de eventos | no disponible | Peor en 59/60 dias de backtest | no disponible |

## Limitaciones y advertencias

- Modelo especializado en datos financieros de alta frecuencia; no es utilizable para tareas de lenguaje, vision ni proposito general.
- Los resultados de rendimiento provienen de la propia model card del autor; no se dispone de replicacion independiente en la informacion proporcionada.
- Riesgo de sobreajuste a las condiciones de mercado de los shards de entrenamiento (cripto, NASDAQ, FX, oro); el comportamiento en otros activos o regimenes no esta documentado.
- El rendimiento zero-shot en venues nuevos se ha demostrado en un caso concreto (Polymarket); no hay garantia de generalizacion.
- No se documentan sesgos especificos, pero al ser un modelo financiero puede heredar sesgos de los datos de mercado empleados.
- Riesgo de alucinacion no aplicable en el sentido linguistico, pero si de predicciones erroneas en regimenes atipicos.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantias sobre idoneidad para trading real; cualquier uso en produccion financiera requiere validacion propia.
- No se especifican limitaciones de contexto ni de idioma por su naturaleza numerica.
- El paquete tickssm y el checkpoint (.pt) requieren cargar con weights_only=False, lo que implica precauciones de seguridad al cargar pesos de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/koderAP/TickSSM-v2-2.7M
- Paper: https://www.alphaxiv.org/pdf/2612.tickssm-multimarket-continuous-time-order-flow
- Codigo: https://github.com/koderAP/tickssm
