# koderAP/TickSSM-2.7M

## Resumen

TickSSM-2.7M es un modelo fundacional de flujo de órdenes en tiempo continuo para mercados de alta frecuencia, desarrollado por el usuario koderAP y publicado bajo licencia MIT. Se construye sobre un modelo de espacio de estados selectivo (SSM, familia Mamba) condicionado por el intervalo temporal entre eventos, con discretización Zero-Order Hold (ZOH) de ganancia unitaria en DC exacta. Con 2.729.358 parámetros (6 capas, dimensión de modelo 192, dimensión de estado N=16 y convolución de 4), está diseñado para procesar secuencias de ticks de libros de órdenes de forma incremental con un estado de streaming constante de 171 KB y coste O(1) por tick.

El modelo se preentrena de forma puramente auto-supervisada sobre 40 fragmentos diarios de 8 pares de perpetuos USD-M de Binance (BTC, ETH, BNB, XRP, DOGE, ADA, LINK y AVAX, del 6 al 10 de enero de 2025), sin identificadores de símbolo, de modo que aprende dinámicas de microestructura transferibles entre activos. Combina cuatro objetivos: un proceso puntual temporal (MTPP) con mezcla log-normal de 8 componentes y cabezas causales de marcas, un objetivo Market-JEPA multi-horizonte con codificador objetivo EMA, resúmenes de flujo crudo sin etiquetas y regularización VICReg contra el colapso de representación.

Su relevancia actual radica en que aborda un problema poco cubierto por los LLM: el modelado de datos financieros de alta frecuencia con muestreo irregular. Frente a aproximaciones basadas en rejillas temporales fijas, TickSSM opera directamente sobre eventos con marcas de tiempo, lo que permite inferencia en streaming de bajo coste y potencial despliegue en infraestructura de trading en tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de espacio de estados selectivo (SSM, tipo Mamba) condicionado por Δt con discretización ZOH de ganancia unitaria DC |
| Parametros totales | 2.729.358 (6 capas, d_model=192, N=16, d_conv=4) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesamiento en streaming, estado constante de 171 KB) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numérico de series temporales, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt, checkpoint con `model_state_dict` y `config`) |

## Arquitectura y entrenamiento

TickSSM emplea un backbone SSM selectivo condicionado por el logaritmo del intervalo temporal entre ticks (`log_dt`), con discretización ZOH que preserva ganancia unitaria en DC exacta. La entrada por tick es un vector de 6 dimensiones: `[log(1+dt/1e-3), side, log(1+q), z_q, arcsinh(dp), arcsinh(r)]`, es decir, intervalo temporal normalizado, lado de la orden, cantidad logarítmica, cantidad estandarizada, variación de precio y retorno en escala arcsinh. El estado recurrente se mantiene constante en 171 KB, lo que habilita inferencia incremental con coste O(1) por evento sin ventana deslizante.

El preentrenamiento es auto-supervisado sobre 40 fragmentos diarios de 8 pares de perpetuos de Binance, sin identificadores de símbolo. Los objetivos incluyen: (1) un proceso puntual temporal con intensidad libre mediante mezcla log-normal de 8 componentes y cabezas causales de marcas; (2) un objetivo Market-JEPA multi-horizonte con H en {16, 64, 192, 384} y codificador objetivo EMA; (3) resúmenes de flujo crudo multi-horizonte sin etiquetas; y (4) regularización VICReg de varianza-covarianza para evitar el colapso de representación, con un rango efectivo RankMe de 48,2 sobre 192. No se documenta uso de RLHF ni DPO, dado que no es un modelo generativo de lenguaje.

## Capacidades

- Modelado de flujo de órdenes en tiempo continuo sobre eventos con marcas de tiempo irregulares.
- Predicción de intensidad de procesos puntuales temporales (MTPP) con mezcla log-normal de 8 componentes.
- Predicción de marcas causales asociadas a cada evento (lado, cantidad, variación de precio, retorno).
- Aprendizaje de representaciones multi-horizonte mediante Market-JEPA (horizontes 16, 64, 192 y 384).
- Inferencia en streaming con estado constante y coste O(1) por tick.
- Transferencia entre activos gracias al entrenamiento sin identificadores de símbolo.
- No soporta tool calling, function calling, agentes ni capacidades multilingües: es un modelo numérico de series temporales, no un LLM.

## Casos de uso

- Predicción de intensidad de eventos en libros de órdenes: el modelo estima la intensidad de llegada de órdenes y operaciones a partir del estado recurrente, útil para modelos de ejecución y market making que necesitan anticipar flujo.
- Señales de microestructura para trading de alta frecuencia: las representaciones multi-horizonte del Market-JEPA pueden alimentar clasificadores o regresores aguas abajo para predecir movimientos de precio a corto plazo.
- Detección de regímenes de liquidez: el estado de 171 KB resume el flujo reciente y puede compararse entre ventanas para identificar cambios en la dinámica del mercado.
- Simulación de flujo de órdenes: las cabezas de marcas permiten generar trayectorias sintéticas de eventos para backtesting de estrategias en escenarios contrafactuales.
- Extracción de features para modelos aguas abajo: las representaciones aprendidas pueden servir como entrada a modelos de riesgo o de asignación de cartera que operen a escala de minutos u horas.
- Monitorización de riesgo en tiempo real: la inferencia O(1) por tick permite desplegar el modelo en pipelines de baja latencia para detectar anomalías en el flujo de órdenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo tiene 2,7 M de parámetros y un estado de streaming de 171 KB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; RTX 3060, RTX 4090, A100 o H100 son suficientes. Para despliegue en producción de baja latencia, una GPU dedicada reduce la latencia por tick frente a CPU.
- Cabe en GPU consumer: sí, en cualquier modelo con soporte CUDA (por ejemplo, GTX 1650 en adelante).
- Opciones de despliegue: PyTorch nativo (el modelo se carga con `torch.load` y `model.load_state_dict`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el coste por tick es O(1) con estado constante, lo que sugiere latencias muy bajas, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. TickSSM-2.7M se posiciona como un modelo fundacional de flujo de órdenes en tiempo continuo, una categoría con pocos referentes públicos de código abierto, por lo que la comparación cuantitativa con alternativas no está disponible.

## Limitaciones y advertencias

- Entrenado únicamente con 8 pares de perpetuos de Binance entre el 6 y el 10 de enero de 2025; la generalización a otros exchanges, activos o regímenes de mercado no está validada.
- El corpus de preentrenamiento es muy reducido (40 fragmentos diarios), lo que limita la cobertura de regímenes de volatilidad y eventos extremos.
- Riesgo de sobreajuste a las condiciones específicas de microestructura de Binance durante el periodo de entrenamiento.
- No es un modelo de lenguaje: no genera texto, no soporta instrucciones en lenguaje natural ni capacidades multilingües.
- No se documentan sesgos específicos, pero al carecer de identificadores de símbolo, el modelo puede no capturar diferencias estructurales entre activos.
- La licencia MIT permite uso comercial, pero no se ofrecen garantías sobre el rendimiento en producción ni sobre el cumplimiento normativo financiero.
- No se han publicado benchmarks que permitan evaluar su rendimiento frente a alternativas; cualquier uso en producción requiere validación propia.
- El enlace al paper en alphaXiv y el repositorio de código deben verificarse antes de confiar en ellos, dado que la información procede de la model card del autor.

## Enlaces

- [Hugging Face: koderAP/TickSSM-2.7M](https://huggingface.co/koderAP/TickSSM-2.7M)
- [Paper (alphaXiv)](https://www.alphaxiv.org/pdf/2612.flowssm-high-frequency-order-flow)
- [Código en GitHub](https://github.com/koderAP/tickssm)
