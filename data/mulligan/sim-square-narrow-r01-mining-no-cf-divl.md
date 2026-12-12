# mulligan/sim-square-narrow-r01-mining-no-cf-divl

## Resumen

sim-square-narrow-r01-mulligan-no-cf-divl es un agente de control robótico basado en estado (state-based) publicado por el autor mulligan dentro del proyecto Mulligan, un banco de evaluaciones de políticas de robotica. El modelo resuelve la tarea simulada `sim-square-narrow`, un escenario de manipulacion en el que el agente debe operar en un espacio estrecho, y se distribuye como un conjunto de cinco checkpoints (semillas 1 a 5) entrenados hasta el paso 150001. No es un modelo de lenguaje: es una política de aprendizaje por refuerzo con un actor de difusion congelado y un crítico DIVL (distributional implicit value learning) de tipo distributional.

La relevancia de esta ficha es acotada y muy específica: se trata de un artefacto de investigación para reproducir y comparar algoritmos de RL en robótica simulada. El repositorio pesa 1,4 GB y contiene exclusivamente los pesos (`policy.pt`) y las estadísticas de normalización (`stats.json`) por semilla, junto con un `release.json` que registra el SHA-256 de cada fichero. La licencia es MIT, lo que permite reutilización y modificacion sin restricciones de uso comercial.

La arquitectura subyacente es un actor de difusion congelado heredado del modelo padre `sim-square-narrow-r01-mulligan-no-cf-idql`, sobre el que se entrena un crítico DIVL. El modelo no soporta texto, visión ni tool calling: su entrada es el estado del entorno simulado y su salida es una accion de control. Cualquier evaluación debe hacerse contra el dataset de evaluación `sim-square-narrow-r00-r03-eval`, que reporta tasas de exito por semilla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusion congelado (heredado del modelo idql padre) + critico DIVL distributional |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (agente state-based, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `.pt` sin variantes cuantizadas publicadas) |
| Idiomas soportados | no aplica (modelo de robotica, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickles (`.pt`) y `stats.json` por semilla |

## Arquitectura y entrenamiento

El modelo es un agente de RL para control continuo en simulacion. La política combina dos componentes: un actor de difusion que se mantiene congelado y proviene del checkpoint `sim-square-narrow-r01-mulligan-no-cf-idql`, y un crítico DIVL de naturaleza distributional que se entrena sobre las transiciones recogidas. El prefijo `no-cf` en el nombre del brazo indica la ausencia de una componente de *counterfactual* en el pipeline de entrenamiento, mientras que `divl` identifica el algoritmo del crítico. El entrenamiento se detiene en el paso 150001 y se replica con cinco semillas independientes (1 a 5), cada una en su propia carpeta con su configuración de ejecución asociada.

Los datos de entrenamiento provienen de tres datasets públicos de la organizacion mulligan: `sim-square-narrow-c00-teleop-sobol` (demostraciones de teleoperacion con control SOBOL), `sim-square-narrow-c01-dagger-mulligan-no-cf` (datos de DAgger generados por el agente) y `sim-square-narrow-c01-sobol-policy-rollouts` (rollouts de la política con control SOBOL). No se especifica en la model card el número total de transiciones ni la composición exacta del dataset. Tampoco se documenta el uso de RLHF o DPO, que no aplican a este tipo de modelo. La innovación técnica destacable es el uso de un crítico distributional DIVL sobre un actor de difusion congelado, una combinacion que busca mejorar la estimacion del valor sin reentrenar el generador de acciones.

## Capacidades

- Control robótico en simulación: genera acciones continuas a partir del estado del entorno en la tarea `sim-square-narrow`.
- Politica state-based: no procesa imágenes ni texto; depende de la representacion de estado del simulador.
- Evaluacion multi-semilla: cinco checkpoints independientes permiten medir varianza entre semillas.
- Reproducibilidad: `release.json` incluye el SHA-256 de cada fichero y las configuraciones de ejecución están referenciadas en el repositorio de código de Mulligan.
- No soporta tool calling ni function calling.
- No soporta agentes conversacionales ni razonamiento multi-paso en lenguaje natural.
- No tiene capacidades multilingues.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Reproduccion de experimentos de RL: cargar cada checkpoint `seed-N` y ejecutar la política sobre el simulador para replicar las tasas de exito publicadas en el dataset de evaluación, verificando la variabilidad entre semillas.
- Comparacion de algoritmos de RL: usar este brazo `divl` como referencia frente a otros brazos del mismo proyecto (por ejemplo, el `idql` padre) para aislar el efecto del crítico distributional sobre el actor congelado.
- Investigacion en aprendizaje por imitacion: aprovechar los datasets de teleoperacion y DAgger asociados para estudiar la transicion de demostraciones humanas a políticas autónomas en espacios de manipulacion estrechos.
- Baseline en entornos de manipulacion estrecha: emplear la tarea `sim-square-narrow` como banco de pruebas para nuevos críticos o funciones de recompensa, manteniendo el actor fijo y sustituyendo solo el componente de valor.
- Analisis de robustez entre semillas: con cinco checkpoints y 8000 rollouts de evaluación por semilla, es posible medir la dispersion del rendimiento y detectar inestabilidad del entrenamiento.
- Docencia y divulgacion: servir como ejemplo compacto (1,4 GB) de pipeline completo de RL con actor de difusion y crítico distributional para cursos o talleres de robotica y aprendizaje por refuerzo.

## Benchmarks y rendimiento

Resultados de evaluación sobre la rejilla de estados iniciales retenidos, según la model card:

| Dataset | Semilla | N (estados iniciales) | Exitos |
|---|---|---|---|
| sim-square-narrow-r00-r03-eval | seed-1 | 32 | 7324/8000 |
| sim-square-narrow-r00-r03-eval | seed-2 | 32 | 7467/8000 |
| sim-square-narrow-r00-r03-eval | seed-3 | 32 | 7387/8000 |
| sim-square-narrow-r00-r03-eval | seed-4 | 32 | 7486/8000 |
| sim-square-narrow-r00-r03-eval | seed-5 | 32 | 7410/8000 |

La tasa de exito agregada se sitúa en torno al 91,5-93,3 % por semilla, con un maximo en seed-2 (93,3 %) y un minimo en seed-1 (91,6 %). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio completo pesa 1,4 GB, por lo que cada checkpoint individual es sustancialmente menor y cabe con holgura en GPUs de consumo.
- GPU recomendadas: cualquier GPU con soporte CUDA y suficiente memoria para cargar el `.pt`; no se especifica un minimo en la model card.
- Compatibilidad con GPU de consumo: previsiblemente sí (RTX 3060, RTX 4090, etc.), dado el tamaño reducido de los pesos, aunque no se documenta oficialmente.
- Opciones de despliegue: carga directa con PyTorch (`torch.load`) en un entorno de confianza; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Semillas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sim-square-narrow-r01-mulligan-no-cf-divl | Actor de difusion + crítico DIVL | sim-square-narrow | 5 | MIT | Hugging Face |
| sim-square-narrow-r01-mulligan-no-cf-idql | Actor de difusion + crítico IDQL | sim-square-narrow | no disponible | MIT | Hugging Face |
| Otros brazos del proyecto Mulligan | Variantes de algoritmo | sim-square-narrow y otras | no disponible | MIT | Hugging Face |

La comparacion mas directa es con el modelo padre `sim-square-narrow-r01-mulligan-no-cf-idql`, del que se hereda el actor congelado. La diferencia principal reside en el crítico: DIVL distributional frente a IDQL. No se dispone de datos de rendimiento del padre en la informacion proporcionada, por lo que no es posible cuantificar la mejora. No se conocen otros modelos publicos comparables fuera del ecosistema Mulligan con la misma tarea y configuracion.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un agente de simulacion, los sesgos se manifiestan como comportamientos suboptimos en regiones del espacio de estados no cubiertas por los datos de entrenamiento.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero existe riesgo de acciones fuera de distribucion cuando el estado difiere del observado durante el entrenamiento.
- Limitaciones de contexto o idioma: no procesa lenguaje; la tarea esta restringida a `sim-square-narrow` y al simulador con el que se generaron los datos.
- Restricciones de licencia: MIT permite uso comercial, modificacion y redistribucion, siempre que se incluya el aviso de copyright y la licencia.
- Caveat de seguridad: los ficheros `.pt` son pickles de PyTorch y deben cargarse solo en entornos de confianza, tal como advierte la propia model card.
- Generalizacion limitada: el modelo esta entrenado para una tarea concreta; no se debe esperar transferencia a otros entornos sin reentrenamiento.
- Varianza entre semillas: la diferencia de exito entre seed-1 y seed-2 es de aproximadamente 1,7 puntos porcentuales, lo que sugiere sensibilidad al inicializacion y conviene reportar intervalos, no solo medias.
- Ausencia de cuantizaciones publicadas: no hay versiones GGUF ni ONNX, lo que limita el despliegue fuera de PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r01-mulligan-no-cf-divl
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organizacion en Hugging Face: https://huggingface.co/mulligan
- Modelo padre (idql): https://huggingface.co/mulligan/sim-square-narrow-r01-mulligan-no-cf-idql
- Dataset de teleoperacion: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-sobol
- Dataset DAgger: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-dagger-mulligan-no-cf
- Dataset de rollouts: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-sobol-policy-rollouts
- Dataset de evaluacion: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
