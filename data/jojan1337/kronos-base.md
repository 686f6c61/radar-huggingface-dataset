# Jojan1337/Kronos-base

## Resumen

Kronos-base es un modelo fundacional de series temporales especializado en velas japonesas (K-lines) financieras, desarrollado en el marco del proyecto Kronos y publicado en el Hub bajo la cuenta Jojan1337. Se trata de un transformer decoder-only de 102,3 millones de parametros que opera sobre tokens discretos generados por un tokenizador jerarquico especifico para datos OHLCV, lo que le permite modelar la dinamica de precios y la actividad de negociacion como si fueran una secuencia de lenguaje.

El modelo se presenta como el primer modelo fundacional open source para K-lines, entrenado con mas de 12.000 millones de registros procedentes de 45 bolsas globales. Su relevancia actual radica en que cubre tareas cuantitativas como prediccion de series de precios, prevision de volatilidad y generacion de datos sinteticos en regimen zero-shot, sin necesidad de reentrenamiento por activo.

Pertenece a una familia de cuatro tamanos (mini, small, base y large), de los cuales base es el mayor disponible publicamente junto con mini y small. La longitud de contexto es de 512 tokens, suficiente para ventanas de lookback habituales en analisis tecnico intradia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only autoregresivo con tokenizador jerarquico de K-lines |
| Parametros totales | 102.311.008 (102,3 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (Kronos-Tokenizer-base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numerico, no linguistico) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Kronos sigue un esquema de dos etapas. Primero, un tokenizador especializado cuantiza los datos continuos y multidimensionales de cada vela (apertura, maximo, minimo, cierre y volumen) en tokens discretos jerarquicos, preservando tanto la dinamica de precios como los patrones de actividad de negociacion. Despues, un transformer autoregresivo de gran escala se preentrena sobre esas secuencias de tokens con un objetivo de modelado de lenguaje, lo que convierte la prevision financiera en un problema de generacion de tokens.

El corpus de preentrenamiento comprende mas de 12.000 millones de registros de K-lines procedentes de 45 bolsas internacionales, lo que aporta diversidad de mercados y regimenes de volatilidad. No se detalla en la informacion disponible si hubo fases de ajuste fino supervisado, RLHF o DPO. La innovacion principal es el tokenizador especifico de dominio, que permite discretizar informacion de mercado de alta relacion senal-ruido sin perder la estructura temporal ni la correlacion entre activos.

## Capacidades

- Prediccion de series de precios (forecasting de K-lines) en regimen zero-shot.
- Prevision de volatilidad.
- Generacion de datos sinteticos de mercado.
- Modelado de correlaciones temporales y entre activos gracias al preentrenamiento multi-bolsa.
- Procesamiento de secuencias OHLCV con volumen y importe opcionales.
- Inferencia autoregresiva sobre tokens discretos mediante la clase KronosPredictor, que gestiona normalizacion, truncado de contexto y desnormalizacion.
- No dispone de soporte de tool calling, agentes, vision, audio ni capacidades linguisticas: es un modelo puramente numerico de series temporales.

## Casos de uso

- Prediccion intradia de precios: con una ventana de lookback de hasta 512 velas, el modelo puede generar trayectorias futuras para pares como BTC/USDT a 24 horas, tal como muestra la demo publica, integrandose en paneles de analisis tecnico.
- Gestion de riesgo y prevision de volatilidad: el modelo estima regimenes de volatilidad a partir de secuencias OHLCV, util para calcular margenes, ajustar stops o dimensionar posiciones.
- Generacion de datos sinteticos para backtesting: al muestrear secuencias de tokens se obtienen series sinteticas realistas que permiten ampliar escenarios historicos y evitar sobreajuste en estrategias.
- Investigacion cuantitativa y factor investing: el modelo sirve como extractor de representaciones temporales y entre activos para estudiar senales de momentum o reversion.
- Deteccion de anomalias de mercado: comparando la prediccion con la serie observada se pueden identificar desviaciones abruptas compatibles con eventos de liquidez o noticias.
- Sistemas de alerta temprana en trading algoritmico: las previsiones a corto plazo pueden alimentar reglas de ejecucion o filtros de entrada en pipelines automatizados.
- Evaluacion comparativa de activos: al estar preentrenado en 45 bolsas, permite aplicar el mismo modelo a distintos mercados sin reentrenar, facilitando estudios cross-market.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,4 GB de pesos mas el estado de inferencia; en fp16 o bf16 se reduce a unos 0,2 GB.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090) e incluso en CPU para inferencia por lotes pequenos.
- GPU recomendadas para produccion: A100, H100 o L4 para servir muchos activos en paralelo; RTX 4090 es suficiente para prototipado y cargas moderadas.
- Opciones de despliegue: el repositorio oficial de GitHub expone la clase KronosPredictor sobre PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kronos-base (este) | 102,3 M | 512 | MIT | Publico en el Hub |
| Kronos-small | 24,7 M | 512 | MIT | Publico en el Hub |
| Kronos-mini | 4,1 M | 2048 | MIT | Publico en el Hub |
| Kronos-large | 499,2 M | 512 | MIT | No publico todavia |

No se dispone de datos de benchmarks ni de comparativas con otros modelos fundacionales de series temporales en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo puramente numerico: no procesa texto ni lenguaje natural, por lo que no sirve para tareas de NLP.
- Contexto limitado a 512 tokens en base y small; secuencias mas largas se truncan automaticamente, lo que puede degradar la precision en horizontes largos.
- Riesgo de sobreajuste a patrones historicos: las previsiones financieras son inherentemente inciertas y el modelo puede producir trayectorias plausibles pero incorrectas.
- No se documentan sesgos especificos, pero el corpus de 45 bolsas puede infrarrepresentar mercados emergentes o activos poco liquidos.
- Licencia MIT: permite uso comercial, pero no incluye garantias ni soporte.
- No se han publicado resultados de benchmarks en la informacion disponible, lo que impide validar su rendimiento frente a alternativas.
- La model card original corresponde a la familia Kronos (NeoQuasar); esta ficha describe la copia publicada por Jojan1337, por lo que conviene verificar la integridad de los pesos antes de usarla en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Jojan1337/Kronos-base
- Modelo de referencia en el Hub: https://huggingface.co/NeoQuasar/Kronos-base
- Tokenizador: https://huggingface.co/NeoQuasar/Kronos-Tokenizer-base
- Paper: https://arxiv.org/abs/2508.02739
- Repositorio GitHub: https://github.com/shiyu-coder/Kronos
- Demo en vivo: https://shiyu-coder.github.io/Kronos-demo/
- Kronos-small: https://huggingface.co/NeoQuasar/Kronos-small
- Kronos-mini: https://huggingface.co/NeoQuasar/Kronos-mini
