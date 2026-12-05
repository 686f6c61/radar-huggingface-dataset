# koderAP/TickSSM-2.7M

## Resumen

TickSSM-2.7M es un modelo fundacional de flujo de órdenes en tiempo continuo desarrollado por koderAP. Se trata de un modelo de espacio de estados selectivo (SSM) condicionado por el intervalo temporal Δt, con discretización Zero-Order Hold (ZOH) exacta y ganancia unitaria en DC. Con 2.729.358 parámetros, 6 capas, dimensión de modelo 192 y estado de streaming constante de 171 KB, está diseñado específicamente para datos de alta frecuencia en mercados financieros, no para texto.

El modelo resuelve el problema de modelar flujos de órdenes financieros como procesos puntuales temporales, donde los eventos ocurren a intervalos irregulares. A diferencia de los transformers estándar, el SSM permite inferencia en streaming con coste O(1) por tick y un estado recurrente de tamano fijo, lo que lo hace adecuado para despliegue en tiempo real con latencia acotada.

Su relevancia actual radica en la combinación de un modelo fundacional autosupervisado con arquitecturas tipo JEPA (Joint Embedding Predictive Architecture) y regularización VICReg para evitar el colapso de representaciones, aplicado a un dominio (microestructura de mercado) donde predominan modelos ad hoc y no existen muchos modelos fundacionales publicados. El checkpoint se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Selective State-Space Model (Mamba-like) condicionado por Δt con discretización ZOH |
| Parametros totales | 2.729.358 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (streaming O(1) por tick, estado constante de 171 KB) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numérico, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt) |

## Arquitectura y entrenamiento

El modelo es un SSM selectivo de 6 capas con d_model = 192, dimensión de estado N = 16 y d_conv = 4. La innovación principal es la discretización Zero-Order Hold (ZOH) con ganancia unitaria exacta en DC, condicionada por el intervalo temporal Δt entre eventos. Esto permite que el modelo procese flujos de órdenes con intervalos irregulares de forma matemáticamente consistente, manteniendo un estado recurrente de tamano constante (171 KB) y coste O(1) por tick durante la inferencia en streaming. La entrada de 6 dimensiones se compone de log(1+dt/1e-3), side, log(1+q), z_q, arcsinh(dp) y arcsinh(r).

El preentrenamiento es puramente autosupervisado sobre 40 shards diarios de 8 pares de futuros perpetuos USD-M de Binance (BTC, ETH, BNB, XRP, DOGE, ADA, LINK, AVAX) entre el 6 y el 10 de enero de 2025, sin identificadores de símbolo. Se optimizan conjuntamente cuatro objetivos: un proceso puntual temporal (MTPP) con mezcla log-normal de 8 componentes y cabezas causales de marcas; un Market-JEPA multi-horizonte con H en {16, 64, 192, 384} y codificador objetivo EMA; resúmenes de flujo crudo multi-horizonte sin etiquetas; y regularización VICReg de varianza-covarianza contra el colapso, con un rango efectivo RankMe de 48,2 sobre 192.

## Capacidades

- Modelado de flujo de órdenes de alta frecuencia como proceso puntual temporal con intervalos irregulares.
- Predicción de intensidad de eventos mediante mezcla log-normal de 8 componentes (intensity-free MTPP).
- Predicción de marcas (mark heads) asociadas a cada evento del flujo de órdenes.
- Representaciones latentes multi-horizonte mediante Market-JEPA (horizontes 16, 64, 192 y 384 ticks).
- Resúmenes de flujo crudo multi-horizonte sin etiquetas.
- Inferencia en streaming con estado recurrente constante y coste O(1) por tick.
- Procesamiento sin identificadores de símbolo (agnóstico al activo).
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües; es un modelo numérico especializado en series temporales financieras.

## Casos de uso

- Predicción de microestructura de mercado: el modelo estima la intensidad y las marcas de eventos de flujo de órdenes en tiempo real, útil para modelos de ejecución y estimación de impacto.
- Detección de regímenes de liquidez: las representaciones latentes multi-horizonte permiten clasificar estados de mercado (alta/baja liquidez, volatilidad) a partir del flujo crudo sin etiquetas.
- Señales de trading de alta frecuencia: la salida del MTPP y las cabezas de marcas pueden alimentar estrategias de market making o arbitraje estadístico con latencia acotada gracias al coste O(1) por tick.
- Monitorización de riesgo en tiempo real: el estado de streaming de 171 KB permite desplegar el modelo en entornos con memoria limitada para detectar anomalías en el flujo de órdenes.
- Investigación en modelos fundacionales financieros: sirve como base para fine-tuning sobre otros activos o mercados, dado que el preentrenamiento es agnóstico al símbolo.
- Backtesting y simulación de flujos: el modelo puede generar trayectorias sintéticas de eventos de flujo de órdenes condicionadas por Δt para simuladores de mercado.
- Extracción de embeddings para modelos downstream: las representaciones JEPA pueden usarse como features en clasificadores o regresores de retorno a distintos horizontes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32, dado el tamano de 2,7 M de parámetros y un estado de streaming de 171 KB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de VRAM (GTX 1050, RTX 2060, RTX 4090, etc.), e incluso en CPU.
- Opciones de despliegue: PyTorch nativo (el modelo se carga con `torch.load` y `model.backbone.step` para streaming). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no se publican cifras concretas; el diseno garantiza O(1) por tick con estado constante de 171 KB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TickSSM-2.7M | 2,73 M | streaming O(1) | Flujo de órdenes financiero | MIT | Hugging Face |
| Mamba (original) | 130 M–2,8 B | hasta 1 M tokens | Texto/general | Apache 2.0 | Hugging Face |
| Chronos (Amazon) | 20 M–710 M | ventana fija | Series temporales | Apache 2.0 | Hugging Face |
| TimesFM (Google) | 200 M | 512 puntos | Series temporales | Apache 2.0 | Hugging Face |

La comparación con Mamba es arquitectónica (ambos son SSM selectivos), pero TickSSM está especializado en flujos de órdenes con Δt irregular y no procesa texto. Frente a Chronos y TimesFM, que son modelos de pronóstico de series temporales regulares, TickSSM modela procesos puntuales con marcas y ofrece streaming O(1), lo que lo hace más adecuado para datos de alta frecuencia irregulares.

## Limitaciones y advertencias

- Entrenado únicamente con 8 pares de futuros perpetuos de Binance entre el 6 y el 10 de enero de 2025; la generalización a otros exchanges, activos o periodos no está validada.
- El corpus de preentrenamiento es muy reducido (5 días, 40 shards), lo que limita la cobertura de regímenes de mercado.
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni agentes.
- Riesgo de sobreajuste a las condiciones específicas de mercado del periodo de entrenamiento.
- No se documentan evaluaciones de sesgo ni de robustez ante cambios de régimen.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.
- El modelo depende de la librería `tickssm` del repositorio GitHub del autor; no está integrada en ecosistemas estándar como transformers.
- No se especifican requisitos de normalización de entradas más allá de la transformación descrita en el quickstart.

## Enlaces

- Hugging Face: https://huggingface.co/koderAP/TickSSM-2.7M
- Repositorio de código: https://github.com/koderAP/tickssm
- Paper (PDF): https://github.com/koderAP/tickssm/blob/main/paper/tickssm_arxiv.pdf
