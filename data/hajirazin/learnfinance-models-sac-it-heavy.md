# hajirazin/learnfinance-models-sac-it-heavy

## Resumen

LearnFinance SAC Model v2026-11-27_93fcc760 es un agente de aprendizaje por refuerzo para la optimización de carteras de inversión. Lo desarrolla el usuario hajirazin dentro del proyecto LearnFinance y se publica en Hugging Face como un conjunto de artefactos de pesos para PyTorch (actor, críticos, temperatura de entropía y ficheros auxiliares), no como un modelo de lenguaje. Emplea el algoritmo Soft Actor-Critic (SAC) en su variante v3, con una política gaussiana y atención enmascarada sobre 30 ranuras de acciones más una posición de efectivo (CASH).

El modelo resuelve un problema de asignación dinámica de pesos de cartera: dado un estado del mercado construido a partir de predicciones de PatchTST y de un filtro HMM, el actor produce una distribución de pesos sobre los activos disponibles. Su relevancia actual reside en que combina un algoritmo de RL continuo consolidado con un esquema de atención enmascarada que permite manejar un universo variable de activos, algo poco habitual en los modelos de cartera publicados abiertamente.

La información disponible es limitada: el repositorio ocupa 0,0 GB, no declara licencia ni idiomas, y la model card no detalla la arquitectura interna de las redes ni el volumen de datos de entrenamiento. Los resultados reportados por el autor (Sharpe de evaluación 1,27 y CAGR del 33,4 % en el periodo evaluado) deben interpretarse como cifras autodeclaradas y no auditadas de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAC v3 con atención enmascarada; política gaussiana (actor) y doble crítico Q con red objetivo |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el estado se construye por episodio, no por ventana de tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`.pt`) para actor, crítico, crítico objetivo y log_alpha; `.pkl` para el escalador; `.json` para metadatos y auxiliares |

## Arquitectura y entrenamiento

El agente sigue el esquema Soft Actor-Critic, un método de RL off-policy con maximización de entropía que aprende una política estocástica. La variante v3 incorpora atención enmascarada sobre 30 ranuras de acciones más CASH, lo que permite que el modelo opere sobre un conjunto de símbolos con posiciones fijas y máscaras de disponibilidad. El estado se normaliza mediante un `PortfolioScaler` y se complementa con predicciones de PatchTST y parámetros de un modelo oculto de Markov (HMM) almacenados en `sac_v3_auxiliary.json`, que también guarda el estado de corte causal y la cola de mercado.

La ventana de entrenamiento declarada abarca del 1 de enero de 2018 al 27 de noviembre de 2026, con un universo de 13 acciones, aunque el esquema de 30 ranuras sugiere capacidad para ampliar el conjunto de activos. No se especifican en la información disponible el número de pasos de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de ajuste fino posteriores al entrenamiento por refuerzo. El repositorio incluye artefactos separados para el actor, los dos críticos, la red objetivo y el coeficiente de temperatura de entropía, lo que facilita la inspección y el reentrenamiento parcial.

## Capacidades

- Asignación de pesos de cartera sobre un universo de hasta 30 ranuras de acciones más una posición de efectivo.
- Política estocástica gaussiana con exploración controlada por el coeficiente de entropía aprendido (`log_alpha.pt`).
- Manejo de máscaras de disponibilidad por activo, lo que permite excluir símbolos del universo en tiempo de inferencia.
- Integración de señales de previsión de precios mediante predicciones de PatchTST como parte del estado.
- Incorporación de regímenes de mercado mediante parámetros HMM y etiquetas almacenadas en el fichero auxiliar.
- Normalización de estado mediante `PortfolioScaler` para estabilizar la inferencia.
- No soporta tool calling, function calling, agentes multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.
- No dispone de modo de razonamiento explícito ni de capacidades de visión o audio.

## Casos de uso

- Gestión automatizada de cartera de renta variable: el agente recibe el estado del mercado y devuelve pesos de asignación sobre las 13 acciones del universo entrenado y CASH, adecuado para estrategias sistemáticas con rebalanceo periódico.
- Investigación en RL financiero: sirve como referencia reproducible para comparar variantes de SAC con atención enmascarada frente a políticas lineales o redes densas en tareas de asignación de activos.
- Backtesting de estrategias de inversión: los artefactos permiten reconstruir la política y evaluar su comportamiento sobre series históricas, con métricas de Sharpe, CAGR y drawdown máximo ya reportadas por el autor.
- Integración en pipelines de señales cuantitativas: el estado combina previsiones de PatchTST y regímenes HMM, por lo que puede emplearse como capa de decisión final en un sistema de trading algorítmico.
- Filtrado de universo de activos: la máscara de atención permite desactivar símbolos concretos (por ejemplo, por restricciones de cumplimiento normativo o de liquidez) sin reentrenar el modelo.
- Evaluación de robustez frente a regímenes de mercado: el componente HMM y el estado de corte causal permiten analizar cómo cambia la asignación entre fases de volatilidad alta y baja.
- Prototipado de estrategias con restricciones de efectivo: la ranura CASH integrada facilita modelar estrategias con exposición variable a liquidez sin necesidad de un módulo externo.

## Benchmarks y rendimiento

Los únicos datos disponibles son las métricas autodeclaradas por el autor en la model card. No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

| Metrica | Valor reportado |
|---|---|
| Actor loss | -1,1900537014007568 |
| Critic loss | 0,17598357796669006 |
| Retorno medio por episodio | 0,38663056742971186 |
| Sharpe medio por episodio | 0,19991713365478173 |
| Sharpe de evaluación | 1,2673791447839844 |
| CAGR de evaluación | 0,33402190466492865 (33,4 %) |
| Drawdown máximo de evaluación | 0,2722418107913772 (27,2 %) |

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es de 0,0 GB y no se detalla el número de parámetros, aunque por la naturaleza de las redes (actor y críticos sobre 30 ranuras) probablemente sea un modelo pequeño que cabe en cualquier GPU consumer.
- GPU recomendadas: no disponibles; por el tamaño aparente, una GPU consumer como RTX 3060 o superior sería suficiente para inferencia, pero no hay confirmación en la información proporcionada.
- Cabe en GPU consumer: probablemente sí, aunque no confirmado.
- Opciones de despliegue: carga mediante PyTorch y las clases `SACHuggingFaceModelStorage` y `SACHalalFilteredModelStorage` del paquete `brain_api`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card no cita alternativas ni establece comparaciones con otros agentes de RL para optimización de carteras. Los datos de referencia son, por tanto, no disponibles.

## Limitaciones y advertencias

- Las métricas de rendimiento (Sharpe 1,27, CAGR 33,4 %, drawdown 27,2 %) son autodeclaradas por el autor y no han sido auditadas de forma independiente; el periodo de evaluación no se especifica con detalle.
- El universo de entrenamiento es de solo 13 acciones, aunque el esquema soporta 30 ranuras; generalizar a otros activos requeriría reentrenamiento o validación adicional.
- El riesgo de sobreajuste es relevante en RL financiero con ventanas de entrenamiento largas (2018-2026) y métricas de evaluación que pueden coincidir con datos vistos durante el entrenamiento.
- No se declara licencia, lo que impide determinar si el uso comercial está permitido; debe contactarse con el autor antes de cualquier despliegue productivo.
- No se especifican sesgos conocidos ni limitaciones idiomáticas, al no ser un modelo de lenguaje.
- La dependencia del paquete `brain_api` y de las clases de almacenamiento propias limita la portabilidad; no se documenta una API estándar de inferencia.
- El drawdown máximo del 27,2 % implica un riesgo de pérdida significativo que debe considerarse en cualquier aplicación real.
- No hay información sobre el tratamiento de costes de transacción, slippage ni restricciones regulatorias en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hajirazin/learnfinance-models-sac-it-heavy
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios de código o demos.
