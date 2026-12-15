# DELTACORPS/bbold-btcusd-bot

## Resumen

BBOLD BTCUSD es un repositorio publicado en Hugging Face por DELTACORPS que se presenta como un "sistema cognitivo de trading autónomo de grado institucional" para el par BTCUSD, orientado a operaciones de scalping con objetivos de 5 a 60 pips. No es un modelo de lenguaje en el sentido habitual: la model card describe un sistema completo de software que combina 21 módulos analíticos especializados, un ensamble de más de 30 modelos de machine learning (Random Forest, XGBoost, LightGBM, CatBoost, kNN, SVM, MLP, CNN 1D, Tiny-LSTM, GRU), votación de confluencia neuro-simbólica y un bucle de autoaprendizaje con actualizaciones bayesianas de pesos tras cada operación.

El repositorio incluye código Python 3.11, documentación en cinco documentos maestros, un dashboard en React y Node.js, y un conjunto de tests con un objetivo de cobertura del 80 %. La model card declara objetivos de rendimiento ambiciosos (precisión direccional ≥ 97 %, Sharpe ≥ 1.5, factor de beneficio ≥ 1.4, drawdown máximo ≤ 8 %) y garantías de no-repintado de indicadores. La licencia aparece como "TBD by owner" y no se especifican parámetros, arquitectura de red neuronal concreta ni longitud de contexto, por lo que no es comparable con un modelo fundacional al uso.

Su relevancia actual es limitada: el repositorio tiene 0 descargas y 0 likes, no se han publicado resultados de benchmarks verificables y la documentación describe objetivos de diseño más que métricas obtenidas. Debe tratarse como un proyecto de software de trading algorítmico en estado inicial, no como un modelo de IA listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema híbrido de trading algorítmico: 21 módulos analíticos + ensamble de más de 30 modelos ML (RF, XGBoost, LightGBM, CatBoost, kNN, SVM, MLP, CNN 1D, Tiny-LSTM, GRU) + votación de confluencia neuro-simbólica |
| Parametros totales | No disponible (no es un modelo único con parámetros publicados) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible ("TBD by owner" según la model card) |
| Formato de pesos | No disponible (artefactos ML entrenados en `models/`, índice FAISS; no se especifica formato) |

## Arquitectura y entrenamiento

La model card describe un pipeline de 18 etapas de confluencia en el que ningún módulo individual puede disparar una operación: se exige una votación ponderada suave con un umbral mínimo de confluencia de 0.75. El sistema emplea un ensamble heterogéneo de más de 30 modelos de machine learning clásico y redes neuronales ligeras, entrenados con validación walk-forward y validación adversarial para mitigar el sobreajuste. El diseño de no-repintado se apoya en el uso exclusivo de velas cerradas (`shift(1)`) y se verifica mediante un test específico (`tests/test_no_lookahead.py`).

El bucle de autoaprendizaje incluye actualizaciones bayesianas de pesos después de cada operación, reentrenamiento nocturno y un modo "Dream Mode" de repetición contrafactual. La memoria se organiza en cuatro niveles: de trabajo (RAM), episódica (SQLite), semántica (FAISS) y reflexiva (`memory.md`). El stack técnico declarado es Python 3.11, pandas, scikit-learn, XGBoost, LightGBM, CatBoost, PyTorch en CPU, FAISS, SHAP, Redis, SQLite, Node.js 18, React 18, TradingView Lightweight Charts, Docker y GitHub Actions. No se especifican volúmenes de datos de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de señales de trading para BTCUSD en marcos temporales de 5, 15 y 30 minutos y 1 hora, con objetivos de 5 a 60 pips.
- Votación de confluencia neuro-simbólica entre 21 módulos analíticos, con un umbral mínimo de 0.75 para ejecutar una operación.
- Explicabilidad de cada señal mediante cadena de razones (módulos que votaron) y atribución de características con SHAP.
- Bucle de autoaprendizaje con actualización bayesiana de pesos y reentrenamiento nocturno.
- Memoria en cuatro niveles (de trabajo, episódica, semántica y reflexiva).
- Guardarraíles de riesgo duros no anulables en tiempo de ejecución (0.5 % de riesgo por operación, 2 % de pérdida diaria máxima, 8 % de drawdown máximo, máximo 10 operaciones al día).
- Replay histórico de datos CSV y dashboard web para monitorización.
- No se documentan capacidades de tool calling, agentes multi-paso, visión, audio ni multilingüismo en el sentido de un modelo de lenguaje.

## Casos de uso

- Backtesting histórico de estrategias de scalping en BTCUSD: el sistema permite ejecutar `main.py --mode replay` sobre rangos de fechas concretos (por ejemplo, de enero a junio de 2024) con datos CSV de velas de 5, 15, 30 minutos y 1 hora, lo que facilita evaluar la estrategia antes de operar en real.
- Monitorización en tiempo real con dashboard: el backend en Node.js y el frontend en React con TradingView Lightweight Charts permiten visualizar señales, votos de módulos y estado de riesgo, útil para un operador que quiera supervisar el sistema sin leer logs.
- Investigación de ensembles de machine learning aplicados a series temporales financieras: el repositorio sirve como base reproducible para comparar RF, XGBoost, LightGBM, CatBoost, kNN, SVM, MLP, CNN 1D, Tiny-LSTM y GRU bajo un mismo pipeline de validación walk-forward y adversarial.
- Auditoría de no-repintado de indicadores: el test `tests/test_no_lookahead.py` y el diseño con `shift(1)` permiten verificar que las señales no usan información futura, un requisito habitual en sistemas de trading serios.
- Estudio de explicabilidad en decisiones financieras: la cadena de razones por señal y la atribución SHAP permiten analizar por qué el sistema propone una operación, útil en contextos de investigación o cumplimiento.
- Desarrollo de guardarraíles de riesgo para bots de trading: los límites duros (riesgo por operación, pérdida diaria, drawdown, número de operaciones) sirven como plantilla para otros sistemas que necesiten circuit breakers no anulables.
- Reentrenamiento periódico de modelos con datos nuevos: el flujo de `python modules/ai_engine.py --train` (aproximadamente 30 minutos en 8 núcleos según la model card) permite actualizar el ensamble de forma programada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye únicamente objetivos de diseño declarados por el autor, no mediciones verificadas:

| Metrica | Objetivo declarado (v1.0) |
|---|---|
| Precision direccional (tras aprendizaje) | ≥ 97 % |
| Sharpe anualizado (backtest) | ≥ 1.5 |
| Factor de beneficio | ≥ 1.4 |
| Drawdown maximo | ≤ 8 % |
| Latencia por ciclo | < 1 s |
| Eventos de repintado | 0 |
| Cobertura de tests | ≥ 80 % |

Estos valores deben interpretarse como metas del proyecto, no como rendimiento demostrado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el sistema declara PyTorch en CPU y modelos tabulares/series temporales ligeros, por lo que no requiere GPU para la inferencia descrita.
- GPU recomendadas: no disponible; la model card no menciona GPU.
- Cabe en consumer GPU: no aplica según la información disponible (ejecución en CPU con Python 3.11).
- Opciones de despliegue: ejecución local con Python 3.11 y `requirements.txt`; Docker Compose (incluye Redis); backend Node.js 18 y frontend React 18; CI con GitHub Actions.
- Latencia y throughput estimados: la model card declara un objetivo de latencia por ciclo inferior a 1 segundo; no se publican mediciones reales. El entrenamiento inicial se estima en unos 30 minutos en 8 núcleos.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo fundacional ni un LLM, y no se han identificado en la información proporcionada alternativas comparables de la misma categoría (sistemas de trading algorítmico con ensamble ML y votación de confluencia) con datos públicos verificables.

## Limitaciones y advertencias

- Licencia sin definir ("TBD by owner"): no hay autorización explícita para uso comercial, redistribución ni modificación; cualquier uso en producción requiere aclaración previa con el autor.
- Ausencia total de benchmarks verificados: los objetivos de precisión direccional ≥ 97 % y Sharpe ≥ 1.5 son declaraciones de diseño, no resultados medidos; deben tratarse con escepticismo.
- Repositorio sin tracción: 0 descargas y 0 likes en Hugging Face; no hay evidencia de revisión por la comunidad ni de uso en producción.
- Riesgo de sobreajuste en datos financieros: aunque la model card declara validación walk-forward y adversarial, no se detallan volúmenes de datos, periodos de entrenamiento ni pruebas fuera de muestra.
- Riesgo de alucinación no aplica en el sentido de un LLM, pero sí existe riesgo de señales falsas o sobreconfiadas en mercados no estacionarios.
- Dependencia de datos CSV externos: el sistema no incluye datos de mercado; el usuario debe aportar velas OHLCV, lo que condiciona la reproducibilidad.
- Sin información sobre sesgos, idiomas ni contexto: no disponible.
- El sistema declara operar con riesgo real (0.5 % por operación, límites de pérdida diaria y drawdown); su uso con capital real conlleva riesgo financiero significativo y no debe considerarse asesoramiento financiero.
- La documentación está en inglés y orientada a un propietario no programador y a un equipo técnico; no se ha verificado la calidad ni la completitud de los cinco documentos citados.

## Enlaces

- Hugging Face: https://huggingface.co/DELTACORPS/bbold-btcusd-bot
- Documentación referenciada en la model card (rutas relativas al repositorio, no se proporcionan URL absolutas): `docs/PROJECT_CHARTER.md`, `docs/ARCHITECTURE_AND_DESIGN.md`, `docs/MODULE_SPECIFICATIONS.md`, `docs/IMPLEMENTATION_PLAYBOOK.md`, `docs/OPERATIONS_MANUAL.md`
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos.
