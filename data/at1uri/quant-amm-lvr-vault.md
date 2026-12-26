# At1uri/quant-amm-lvr-vault

## Resumen

`At1uri/quant-amm-lvr-vault` es un repositorio publicado en Hugging Face por el autor At1uri que no contiene pesos de un modelo de lenguaje, sino una librería de Python para finanzas cuantitativas en DeFi. Implementa la geometría de reservas virtuales de las posiciones de liquidez concentrada de Uniswap v3, el cálculo de las tasas de selección adversa por LVR (loss-versus-rebalancing) y la gamma negativa asociada, el análisis de punto de equilibrio entre comisiones y LVR en función de la rotación sobre TVL, y un simulador de arbitraje CEX–DEX a 365 días.

El problema que aborda es el modelado del coste de provisión de liquidez en AMM concentrados: cuantificar cuánto pierde un LP por selección adversa frente a los ingresos por comisiones y evaluar estrategias de cobertura delta. Incluye un manifiesto SHA-256 de integridad de ficheros y una suite de verificación autónoma.

Su relevancia actual es metodológica: ofrece fórmulas verificadas por diferencias finitas (Delta y Gamma con precisión inferior a 1e-5) y un backtest reproducible, aunque el repositorio no presenta datos de adopción (0 descargas, 0 likes) ni métricas de rendimiento publicadas más allá de las comprobaciones internas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: librería de Python (no es un modelo neuronal). Modulos: geometria AMM concentrada, analitica LVR/hedging y backtest CEX-DEX |
| Parametros totales | No disponible (no es un modelo de parametros) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (no aplica) |
| Tipos de cuantizacion | No disponible (no aplica) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No disponible; el repositorio contiene codigo fuente Python y un fichero `MANIFEST.json` con hashes SHA-256 |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado, sino de un vault de investigación con código Python organizado en módulos. `src/concentrated_amm.py` define `ConcentratedLPPosition` con reservas exactas, función de valor V(P), Delta analítico V'(P), Gamma V''(P) y multiplicador de eficiencia de capital para rangos concentrados al estilo Uniswap v3. `src/lvr_hedging.py` calcula la tasa instantánea de selección adversa por LVR con la expresión -1/2 · Gamma · P^2 · sigma^2 / V(P) y la analítica de punto de equilibrio entre comisiones y LVR en función de la rotación respecto al TVL.

`src/cex_dex_backtest.py` implementa un simulador de arbitraje de 365 días que compara una referencia CEX con bandas de comisiones DEX y cuantifica comisiones acumuladas, sangrado por LVR, arrastre por cobertura y ratio de Sharpe. `benchmarks/eval_amm_lvr.py` es la suite de verificación autónoma que valida la precisión de Delta y Gamma por diferencias finitas (por debajo de 1e-5), el punto de equilibrio Fee-vs-LVR y un Sharpe positivo de LP con cobertura delta. No hay datos de entrenamiento, dataset de ajuste ni fases de RLHF/DPO porque no existe un modelo entrenado.

## Capacidades

- Cálculo exacto de reservas, función de valor V(P), Delta y Gamma para posiciones de liquidez concentrada con rangos de precio.
- Estimación de la eficiencia de capital frente a liquidez de rango completo.
- Cálculo de la tasa instantánea de LVR y de selección adversa en función de la volatilidad sigma.
- Análisis de punto de equilibrio entre ingresos por comisiones y pérdida por LVR según la rotación sobre TVL.
- Simulación de arbitraje CEX–DEX a 365 días con desglose de comisiones, LVR, coste de cobertura y Sharpe.
- Verificación numérica de derivadas analíticas mediante diferencias finitas con tolerancia inferior a 1e-5.
- Comprobación de integridad criptográfica de los ficheros del vault mediante SHA-256.
- No soporta tool calling, agentes, visión, audio ni generación de texto: no es un modelo de lenguaje.

## Casos de uso

- Diseño de estrategias de market making en Uniswap v3: usar `ConcentratedLPPosition` para elegir rangos de precio y estimar Delta, Gamma y eficiencia de capital antes de depositar.
- Evaluación de rentabilidad de un pool: calcular con `lvr_hedging.py` el punto de equilibrio Fee-vs-LVR y determinar qué rotación sobre TVL mínima se necesita para cubrir la selección adversa.
- Cobertura delta de posiciones LP: cuantificar la gamma negativa de una posición concentrada y dimensionar la cobertura en un mercado CEX de referencia.
- Backtesting de bots de arbitraje CEX–DEX: ejecutar `cex_dex_backtest.py` durante 365 días para estimar comisiones acumuladas, sangrado por LVR y Sharpe neto de costes de cobertura.
- Investigación académica en DeFi: reproducir y validar analíticamente las pérdidas de LVR en AMM concentrados gracias a la verificación por diferencias finitas.
- Auditoría interna de repositorios cuantitativos: comprobar la integridad de los ficheros del vault con `MANIFEST.json` y reproducir la suite `benchmarks/eval_amm_lvr.py` en CI.
- Docencia y formación técnica: ilustrar con código ejecutable la relación entre rango concentrado, gamma y riesgo de selección adversa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos de rendimiento mencionados en la model card son criterios de verificación interna: precisión de Delta y Gamma por diferencias finitas inferior a 1e-5 y Sharpe positivo de LP con cobertura delta en la suite `benchmarks/eval_amm_lvr.py`. No hay cifras de MMLU, HumanEval, GSM8K ni métricas financieras comparables publicadas.

## Requisitos de hardware

- VRAM estimada: no aplica; es código Python sin pesos de modelo.
- GPU recomendadas: no se requiere GPU. El código es CPU-bound y se ejecuta en cualquier máquina con Python.
- Cabe en cualquier equipo: portátil básico, contenedor o instancia cloud de gama baja.
- Opciones de despliegue: ejecución directa con Python (`python benchmarks/eval_amm_lvr.py`), integración en pipelines CI, notebooks o como librería importable dentro de sistemas de trading.
- Latencia y throughput: no disponibles. Dependen del volumen de la simulación y del hardware; no se publican cifras.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada alternativas comparables publicadas con el mismo enfoque de geometría AMM concentrada, analítica de LVR y backtest CEX–DEX.

| Repositorio | Tipo | Licencia | Descargas | Disponibilidad |
|---|---|---|---|---|
| `At1uri/quant-amm-lvr-vault` | Librería Python DeFi (AMM concentrado, LVR, arbitraje CEX-DEX) | MIT | 0 | Hugging Face |
| Alternativa comparable | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje ni de aprendizaje automático: no se puede usar para generación de texto, código, agentes ni visión.
- Modelo matemático basado en fórmulas analíticas y diferencias finitas; los resultados dependen de los supuestos de volatilidad y liquidez introducidos.
- El simulador CEX–DEX es un backtest; no incorpora necesariamente costes de infraestructura, latencia real ni riesgo de contraparte, por lo que no debe interpretarse como una garantía de rentabilidad en producción.
- Sin datos de uso: 0 descargas y 0 likes en el momento de redactar la ficha, lo que implica ausencia de validación externa y de revisión comunitaria.
- Idiomas no disponibles en la metadata; la documentación del repositorio está en inglés.
- No se especifican versiones mínimas de Python ni dependencias, por lo que la reproducibilidad del entorno no está documentada.
- Aunque el modelo y los ficheros se publican bajo licencia MIT y permiten uso comercial, el aviso MIT no cubre la exactitud numérica ni las decisiones financieras derivadas.
- No se publican benchmarks ni tests estadísticos fuera de la propia suite del autor; la validez científica de las conclusiones sobre LVR depende de revisión independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/At1uri/quant-amm-lvr-vault
- Studio interactivo: https://huggingface.co/spaces/At1uri/amm-lvr-cex-dex-arbitrage-studio
- Motor de alpha AMM LVR: https://huggingface.co/At1uri/amm-lvr-cex-dex-alpha-engine
- Dataset de benchmarks: https://huggingface.co/datasets/At1uri/amm-lvr-cex-dex-benchmarks
