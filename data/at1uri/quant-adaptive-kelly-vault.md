# At1uri/quant-adaptive-kelly-vault

## Resumen

`At1uri/quant-adaptive-kelly-vault` no es un modelo de lenguaje, sino una librería de investigación escrita en NumPy puro orientada a finanzas cuantitativas. La publica el usuario At1uri en Hugging Face bajo licencia MIT y se centra en el dimensionamiento de posiciones mediante Kelly fraccional adaptativo a regímenes de mercado, junto con control de riesgo online basado en detección de puntos de cambio (changepoints).

El repositorio implementa cuatro componentes principales: cálculo de apalancamiento Kelly óptimo en tiempo continuo, detección online de rupturas de deriva mediante CUSUM bilateral combinada con varianza EWMA, un simulador walk-forward que compara Kelly fraccional adaptativo con Kelly completo y con apalancamiento estático 1.0x, y una suite de verificación analítica y por simulación. Incluye además un `MANIFEST.json` con sumas SHA-256 de todos los artefactos.

Su relevancia es acotada: no contiene pesos de red neuronal ni pipeline de inferencia, por lo que no es un modelo evaluable con benchmarks de IA. Resulta útil como referencia reproducible para investigadores de gestión de riesgo cuantitativo que quieran validar fórmulas de Kelly y detectores CUSUM con datos propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Librería desoftware en NumPy puro (no es un modelo neuronal) |
| Parametros totales | No disponible (no aplica) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (no aplica) |
| Tipos de cuantizacion | No disponible (no aplica) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No disponible; artefactos verificados con SHA-256 en `MANIFEST.json` |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni proceso de entrenamiento con datos. La librería expone módulos funcionales: `src/kelly_sizing.py` implementa el apalancamiento Kelly óptimo en tiempo continuo (fórmula f* = μ/σ²), la curva de crecimiento logarítmico g(f), la comprobación del teorema Half-Kelly (75 % del crecimiento con 25 % de la varianza) y un multiplicador convexo de colchón frente a drawdown. `src/changepoint_detector.py` combina varianza EWMA online con un detector CUSUM bilateral de rupturas de deriva, produciendo la señal `regime_stress_prob` y disparadores de alarma.

El simulador `src/kelly_backtest.py` realiza backtests walk-forward multi-régimen para comparar tres políticas de apalancamiento: Kelly fraccional adaptativo, Kelly completo y 1.0x estático. La suite `benchmarks/eval_adaptive_kelly.py` valida analíticamente y por simulación las fórmulas implementadas. No hay datos de entrenamiento, RLHF ni ajuste por preferencias.

## Capacidades

- Cálculo del apalancamiento Kelly óptimo en tiempo continuo a partir de deriva y varianza estimadas.
- Evaluación de la curva de crecimiento logarítmico g(f) y de la relación rentabilidad-varianza del Half-Kelly.
- Multiplicador convexo de colchón ante drawdowns.
- Detección online de puntos de cambio mediante CUSUM bilateral sobre varianza EWMA.
- Emisión de probabilidad de estrés de régimen (`regime_stress_prob`) y alarmas.
- Backtest walk-forward multi-régimen con comparativa entre políticas de apalancamiento.
- Verificación analítica y por simulación de los métodos implementados.
- Integridad de artefactos mediante checksums SHA-256.

No dispone de generación de texto, razonamiento, código, matemáticas generales, visión, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Investigación académica en dimensionamiento de posiciones: validar empíricamente la fórmula f* = μ/σ² y el teorema Half-Kelly sobre series financieras propias.
- Control de riesgo en carteras sistemáticas: desplegar el detector CUSUM para reducir exposición cuando `regime_stress_prob` supere umbrales configurados.
- Backtesting de estrategias de trading: usar `kelly_backtest.py` para comparar apalancamiento adaptativo frente a políticas fijas antes de pasar a producción.
- Auditoría reproducible de código cuantitativo: los checksums en `MANIFEST.json` permiten verificar que los artefactos evaluados no han cambiado.
- Formación y docencia: ilustrar con código mínimo en NumPy los conceptos de Kelly fraccional, CUSUM y varianza EWMA.
- Prototipado rápido sin dependencias pesadas: al ser NumPy puro, se integra en entornos restringidos sin frameworks de deep learning.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La librería incluye una suite propia de evaluación (`benchmarks/eval_adaptive_kelly.py`) pero no se reportan métricas numéricas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no aplica; no ejecuta redes neuronales ni requiere aceleración por GPU.
- GPU recomendadas: no aplica; CPU es suficiente.
- Cabe en cualquier equipo con Python y NumPy instalados.
- Opciones de despliegue: importación directa de los módulos de `src/` o ejecución de los scripts de `benchmarks/`.
- Latencia y throughput: no disponibles; dependen del tamaño de las series y de la configuración del backtest.

## Comparativa con modelos similares

| Libreria | Enfoque | Licencia | Formato | Estado |
|---|---|---|---|---|
| At1uri/quant-adaptive-kelly-vault | Kelly fraccional adaptativo + CUSUM online | MIT | Código numpy puro | Publicada, 0 descargas |
| Otras librerías de gestión de riesgo cuantitativo | No verificado en la información disponible | No disponible | No disponible | No disponible |

No se dispone de comparativa con alternativas concretas dentro de la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de IA: no contiene pesos, no ofrece inferencia lingüística ni genera texto.
- La utilidad depende de que el usuario aporte series de datos; la librería no incluye datasets.
- Las señales (`regime_stress_prob`, alarmas CUSUM) son indicadores estadísticos, no recomendaciones de inversión.
- No hay documentación de rendimiento empírico publicado ni resultados de benchmarks.
- Sin apoyo declarado para idiomas ni localización; el autor publica la documentación en inglés.
- Licencia MIT permite uso comercial, pero la ausencia de resultados validados en el README impide inferir fiabilidad operativa sin pruebas propias.

## Enlaces

- [Hugging Face: At1uri/quant-adaptive-kelly-vault](https://huggingface.co/At1uri/quant-adaptive-kelly-vault)
- No se encontraron papers, blogs, repositorios ni demos adicionales en la información disponible.
