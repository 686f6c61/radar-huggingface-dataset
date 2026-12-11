# DELTACORPS/mt5-intel

## Resumen

MT5 INTEL es un Expert Advisor (EA) para MetaTrader 5 que se presenta como un sistema de trading cognitivo híbrido implementado íntegramente en MQL5. A pesar de su nombre, no se trata de un modelo de lenguaje ni de una variante de mT5: el repositorio de Hugging Face `DELTACORPS/mt5-intel` contiene el código fuente de un bot de trading algorítmico, no pesos de un modelo neuronal publicable. El autor lo describe como un "cerebro" autónomo que ejecuta un bucle cognitivo cerrado de observación, comprensión, predicción, planificación, ejecución, monitorización, aprendizaje y mejora.

La arquitectura interna se organiza en diez capas denominadas "cognitivas" (córtex sensorial, córtex de patrones, memoria temporal, motor de pronóstico, razonamiento, planificación estratégica, inteligencia de riesgo, ejecución, autoevaluación y metaaprendizaje), apoyadas por componentes auxiliares como un perceptrón multicapa (MLP) y una GRU entrenables, un filtro de Kalman, un motor bayesiano, un modelo de Markov y un ensemble de ocho expertos. Todo el cómputo se ejecuta dentro del terminal MetaTrader 5, sin Python, sin DLLs, sin APIs externas y sin nube.

La relevancia de esta ficha es limitada desde el punto de vista de evaluación de modelos de IA open source: no hay pesos publicados, no hay model card con datos de entrenamiento, no hay benchmarks reproducibles y el pipeline de Hugging Face figura como no disponible. Los datos objetivos del repositorio son escasos (0 descargas, 0 likes, sin licencia declarada, sin idiomas declarados), lo que obliga a marcar la mayoría de los campos técnicos como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema de trading en MQL5 con 10 capas cognitivas; MLP y GRU entrenables, filtro de Kalman, motor bayesiano, modelo de Markov y ensemble de 8 expertos |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; opera sobre series de precios multi-timeframe) |
| Tipos de cuantizacion | no disponible (no se distribuyen pesos) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card incluye una sección "License" sin contenido visible en la información proporcionada) |
| Formato de pesos | no disponible (código fuente MQL5: `.mq5`, `.mqh`, `.set`) |

## Arquitectura y entrenamiento

El sistema se estructura en diez módulos que se ejecutan secuencialmente en cada ciclo: `SensoryCortex` construye un tensor de estado de mercado de 40 dimensiones a partir de cuatro timeframes simultáneos; `PatternCortex` clasifica el régimen (tendencia, rango, ruptura, reversión, acumulación, distribución, barrido de liquidez, compresión); `TemporalMemory` combina un codificador recurrente GRU con recuperación episódica k-NN sobre memoria a largo plazo; `ForecastEngine` fusiona ocho expertos independientes mediante log-odds bayesianos y un modelo de regímenes de Markov; y las capas restantes gestionan razonamiento, planificación de la operación, riesgo, ejecución, autoevaluación y metaaprendizaje.

El aprendizaje es online: el MLP y la GRU se entrenan con los resultados realizados, el ensemble ajusta pesos multiplicativos, los priors bayesianos se actualizan por régimen y un metaaprendizaje modula la aversión al riesgo y los objetivos. No se especifican en la información disponible el volumen de datos de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO (conceptos, por otra parte, propios de modelos de lenguaje y no de un EA de trading). Tampoco se detalla la innovación técnica concreta más allá de la combinación de filtros y ensembles descrita.

## Capacidades

- Percepción multi-timeframe: procesa simultáneamente una escalera de cuatro timeframes para estimar tendencia macro y riesgo de retroceso.
- Detección de patrones de mercado: tendencia, rango, ruptura, reversión, acumulación, distribución, barrido de liquidez y compresión.
- Pronóstico probabilístico: dirección, magnitud, riesgo y confianza mediante ensemble de ocho expertos, regímenes de Markov y fusión bayesiana.
- Planificación de operaciones: entrada, stop loss, take profit, escalado, reentrada, trailing, break-even, salida de emergencia y "runners".
- Gestión de riesgo: dimensionamiento por volatilidad, límite de drawdown, topes de exposición y presupuesto de riesgo, tope de apalancamiento por operación.
- Aprendizaje online: red neuronal entrenable, adaptación de pesos del ensemble, priors bayesianos por régimen y metaaprendizaje de umbrales.
- Memoria persistente entre sesiones: STM/MTM/LTM episódica, memoria de operaciones y pesos aprendidos que se guardan en disco y se recargan al reiniciar.
- Explicabilidad: registro de entradas, subpuntuaciones, confianza, valor esperado, sesgo macro, riesgo de retroceso y rationale de cada decisión.
- Validación integrada: Monte Carlo, walk-forward, pruebas de estrés y estabilidad de parámetros sobre la serie de operaciones en vivo.
- No soporta tool calling, function calling, agentes multi-paso genéricos, visión, audio ni capacidades multilingües en el sentido habitual de un modelo de lenguaje.

## Casos de uso

- Trading algorítmico en EURUSD: el EA se desarrolló y probó sobre EURUSD en MetaTrader 5 (build 5836), por lo que su uso más directo es la ejecución automatizada de estrategias en ese par dentro de una cuenta de bróker compatible.
- Scalping de alta frecuencia en M1/M5: el modo Scalping permite operar en timeframes bajos aprovechando la percepción multi-timeframe para filtrar retrocesos y trampas de liquidez.
- Swing trading de posiciones largas: el modo Swing/Long mantiene posiciones durante movimientos amplios, apoyándose en el sesgo macro calculado por la capa sensorial.
- Modo híbrido con "runners": combinación de scalping de pequeñas ganancias con retención de una parte de la posición para capturar movimientos grandes, gestionada por el planificador estratégico.
- Investigación y docencia sobre sistemas multiagente: el código MQL5 es legible y modular (10 capas, componentes auxiliares separados), lo que permite estudiar la integración de Kalman, Markov, bayesiano y ensembles en un entorno de trading real.
- Validación de estrategias con pruebas integradas: el módulo `Validation` permite ejecutar Monte Carlo, walk-forward y pruebas de estrés sobre la serie de operaciones, útil para evaluar robustez antes de desplegar en cuenta real.
- Backtesting y ajuste de parámetros: el preset `MT5INTEL_scalp_live.set` y la referencia de inputs permiten reproducir configuraciones y comparar resultados en el probador de estrategias de MetaTrader 5.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una sección "Verified Results", pero su contenido no está incluido en los datos proporcionados, por lo que no se pueden citar métricas de rentabilidad, drawdown, ratio de Sharpe ni comparaciones con otros sistemas.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el sistema se ejecuta como EA dentro de MetaTrader 5 y no requiere GPU.
- GPU recomendadas: no aplica; el cómputo es CPU dentro del terminal.
- Compatibilidad con GPU de consumo: no aplica.
- Requisitos de software: MetaTrader 5 build 4000 o superior (desarrollado y probado en build 5836), MetaEditor para compilar (resultado esperado: 0 errores, 0 advertencias), y un símbolo con historial suficiente en el bróker (desarrollado en EURUSD).
- Dependencias: ninguna librería de terceros, indicadores ni DLLs.
- Opciones de despliegue: copia de la carpeta `MQL5/` del repositorio en la carpeta de datos del terminal, compilación en MetaEditor y ejecución del EA en el terminal; existe un preset de scalping listo para usar.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada sistemas comparables de la misma categoría (EA cognitivos en MQL5 con ensemble, Markov y aprendizaje online) ni modelos de lenguaje con los que comparar parámetros, contexto o licencia. La comparación con modelos mT5 de Google quedaría fuera de lugar porque este repositorio no contiene pesos de un modelo de lenguaje.

## Limitaciones y advertencias

- No es un modelo de lenguaje: el nombre "mt5-intel" puede inducir a confusión con la familia mT5; el contenido es un Expert Advisor de trading en MQL5.
- Ausencia de licencia declarada: no se especifican términos de uso comercial, redistribución ni modificación; esto impide evaluar su idoneidad para producción.
- Sin pesos ni artefactos de modelo: no hay safetensors, GGUF ni ningún formato de modelo; solo código fuente MQL5.
- Sin datos de entrenamiento ni benchmarks verificables: no se puede evaluar la calidad predictiva del sistema de forma independiente.
- Riesgo financiero inherente: se trata de un sistema de trading automatizado; la model card incluye una sección "Risk Disclaimer" cuyo contenido no está disponible en la información proporcionada, pero cualquier despliegue en cuenta real conlleva riesgo de pérdida de capital.
- Dependencia del bróker y del símbolo: el desarrollo se realizó en EURUSD y en un bróker concreto; el comportamiento puede variar con otros símbolos, spreads, comisiones y calidades de historial.
- Riesgo de sobreajuste: el aprendizaje online y el metaaprendizaje pueden adaptarse a regímenes pasados y degradarse en condiciones de mercado no vistas.
- Explicabilidad declarada pero no verificada: la model card afirma que cada decisión registra su rationale, pero no se aportan ejemplos ni trazas auditables en la información disponible.
- Sin soporte multilingüe ni capacidades de visión, audio o tool calling en el sentido de un modelo de IA generativa.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que limita la validación por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DELTACORPS/mt5-intel
- Documentación de arquitectura referenciada en la model card: `docs/ARCHITECTURE.md` (ruta dentro del repositorio)
- Preset de scalping referenciado: `MQL5/Presets/MT5INTEL_scalp_live.set` (ruta dentro del repositorio)
- Punto de entrada del EA: `MQL5/Experts/MT5INTEL/MT5_INTEL.mq5` (ruta dentro del repositorio)
- No se han encontrado en la información proporcionada enlaces a papers, blogs, demos ni repositorios adicionales.
