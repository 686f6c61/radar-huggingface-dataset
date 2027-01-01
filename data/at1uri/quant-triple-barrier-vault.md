# At1uri/quant-triple-barrier-vault

## Resumen

`At1uri/quant-triple-barrier-vault` es un repositorio de investigación publicado en Hugging Face por el autor At1uri, orientado a finanzas cuantitativas bajo la etiqueta "Domain #50: Regime-Aware Online Meta-Labeling & Triple-Barrier Alpha Filter". No es un modelo de lenguaje ni una red neuronal entrenada con pesos publicados: se trata de una librería en NumPy puro que implementa etiquetado triple-barrera y meta-etiquetado para filtrar señales alpha y dimensionar apuestas (*bet sizing*).

El problema que aborda es el clásico del meta-etiquetado de López de Prado: separar la dirección de una señal primaria de su probabilidad de acierto, aplicando barreras dinámicas de take-profit, stop-loss y barrera vertical temporal. El repositorio incluye un simulador de apuestas con meta-probabilidad que compara la estrategia filtrada frente a la señal primaria bruta, además de una batería de verificación de mejoras de Sharpe y drawdown.

Su relevancia es limitada y de nicho: no hay pesos, ni arquitectura de red, ni benchmarks de modelos publicados. Es material de investigación reproducible para equipos quant que quieran auditar la metodología antes de integrarla, con licencia MIT y verificación de integridad mediante hashes SHA-256 en `MANIFEST.json`. El repositorio se creó y actualizó el 1 de enero de 2027, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: librería de código en NumPy puro (sin red neuronal ni pesos) |
| Parametros totales | No disponible |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No aplica: no se distribuyen pesos; solo código fuente y `MANIFEST.json` con hashes SHA-256 y tamaños en bytes |

## Arquitectura y entrenamiento

No existe una arquitectura de modelo neuronal. El repositorio contiene tres componentes de software: `src/triple_barrier.py`, que implementa el etiquetado con barrera superior de take-profit, barrera inferior de stop-loss y barrera vertical temporal; `src/meta_filter.py`, que simula el dimensionamiento de apuestas usando meta-probabilidad y compara la variante filtrada con la señal primaria bruta; y `benchmarks/eval_triple_barrier.py`, una suite de verificación que evalúa tasas de impacto de barrera y mejoras de Sharpe y drawdown.

No se reportan datos de entrenamiento, número de tokens, composición de datasets ni fases de RLHF/DPO, porque el material no es un modelo entrenado sino una implementación algorítmica de metodología cuantitativa. La única garantía de integridad documentada es el manifiesto SHA-256 incluido en el repositorio.

## Capacidades

- Etiquetado triple-barrera con barreras dinámicas de take-profit, stop-loss y barrera temporal vertical.
- Simulación de dimensionamiento de apuestas basada en meta-probabilidad.
- Comparación experimental entre señal primaria bruta y señal meta-filtrada.
- Suite de evaluación de impacto de barreras, Sharpe y drawdown.
- Verificación de integridad de ficheros mediante hashes SHA-256 y tamaños en bytes.
- Uso como librería de investigación reproducible en Python con dependencia de NumPy.
- No dispone de capacidades de generación de texto, razonamiento, código, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- Investigación de señales alpha en estrategias sistemáticas: el módulo `triple_barrier.py` permite etiquetar operaciones con barreras de beneficio, pérdida y tiempo para entrenar o validar clasificadores de señal primaria.
- Filtrado de señales en backtesting: `meta_filter.py` simula el efecto de aplicar una probabilidad meta sobre la señal primaria, útil para decidir si el filtro justifica la complejidad añadida antes de llevarlo a producción.
- Dimensionamiento de posiciones: la comparación entre señal filtrada y señal bruta sirve para calibrar el tamaño de apuesta en función de la confianza estimada del meta-modelo.
- Auditoría de metodología quant: equipos de riesgo pueden revisar el código en NumPy puro y los hashes del manifiesto para validar que el pipeline de etiquetado es reproducible.
- Formación y prototipado: al no requerir GPU ni pesos, el repositorio se puede ejecutar en portátiles o entornos de CI para experimentos rápidos con datos históricos propios.
- Evaluación comparativa de estrategias: la suite `eval_triple_barrier.py` ofrece métricas de Sharpe y drawdown para contrastar configuraciones de barreras antes de desplegar una estrategia.
- Integración en pipelines de investigación interna: al ser MIT y solo NumPy, se puede incorporar como dependencia en notebooks o scripts de análisis sin restricciones de licencia comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No requiere GPU: la librería está escrita en NumPy puro y se ejecuta en CPU.
- VRAM estimada: 0 GB; el consumo depende exclusivamente de la memoria RAM necesaria para los datos históricos que se carguen.
- GPU recomendadas: no aplica.
- Cabe en cualquier equipo consumer, incluidos portátiles sin GPU dedicada.
- Opciones de despliegue: ejecución directa como módulo Python; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI porque no hay pesos de modelo.
- Latencia y throughput: no disponibles; dependen del volumen de datos y de la implementación del bucle de etiquetado, no del hardware de inferencia de un modelo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| At1uri/quant-triple-barrier-vault | Librería NumPy de meta-etiquetado | No aplica | No disponible | Sin benchmarks publicados | MIT | Hugging Face, 0 descargas |
| Implementaciones de triple-barrier en librerías quant (p. ej. mlfinlab) | Librería de código | No aplica | No disponible | No disponible en la información proporcionada | No disponible | No verificada en esta ficha |
| Modelos de lenguaje para finanzas | Modelos generativos | No disponible | No disponible | No disponible | No disponible | No disponible |

No hay modelos de la misma categoría con datos comparables en la información proporcionada; la comparativa con alternativas concretas queda como no disponible.

## Limitaciones y advertencias

- No es un modelo entrenado: no hay pesos, arquitectura de red, contexto, cuantizaciones ni idiomas que evaluar. Cualquier expectativa de uso como LLM es incorrecta.
- No se han publicado benchmarks de rendimiento, por lo que no hay evidencia cuantitativa de mejora de Sharpe o drawdown más allá de lo que declare la suite incluida.
- El repositorio tiene 0 descargas y 0 likes y se creó el 1 de enero de 2027; no hay historial de mantenimiento ni comunidad que lo valide.
- El etiquetado triple-barrera y el meta-etiquetado son metodologías sensibles a la selección de parámetros (barreras, ventana temporal, régimen de mercado); no se documentan valores por defecto ni guías de calibración.
- Riesgo de sobreajuste en backtesting si se aplica sin validación fuera de muestra; la librería no documenta protocolos de walk-forward.
- La licencia MIT permite uso comercial, pero el código no incluye garantías ni asunción de responsabilidad por pérdidas financieras.
- No se documentan sesgos, alucinaciones ni restricciones idiomáticas porque no aplican a una librería de código; los riesgos relevantes son metodológicos y de datos.

## Enlaces

- Hugging Face: https://huggingface.co/At1uri/quant-triple-barrier-vault
- Repositorio de código: incluido en el propio repositorio de Hugging Face (`src/triple_barrier.py`, `src/meta_filter.py`, `benchmarks/eval_triple_barrier.py`, `MANIFEST.json`)
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
