# minjunglee27/connectailab-rl-highj-v2-teacher

## Resumen

connectailab-rl-highj-v2-teacher es una política de decisión de aprendizaje por refuerzo (RL) desarrollada por Minjung Lee (Highj) dentro de CONNECT AI LAB, entrenada mediante PPO en el simulador de negocio CONNECT TYCOON. No es un modelo de lenguaje generativo, sino un "cerebro" de decisión serializado en un fichero `brain.json` y consumido a través de la librería `numpy`; se distribuye con el pipeline `reinforcement-learning`. Su función es actuar como profesor (teacher) que genera datos de decisión de alta calidad para destilarlos en el modelo `connectailab-rl-highj-v2`.

El modelo resuelve un problema concreto: la gestión autónoma de una empresa simulada equilibrando tres valores (beneficio, satisfacción del cliente y aversión al riesgo). En una simulación de 40 meses no vistos durante el entrenamiento, alcanza un beneficio neto mensual medio de 11,76 millones de KRW frente a 3,24 millones de un CEO basado en reglas (+263 %), una satisfacción del 95,0 % frente al 79,0 %, 2,5 incidentes de riesgo al mes frente a 7,8 (-68 %) y 0,6 días de rotura de stock al mes.

Es relevante ahora por su enfoque poco habitual: en lugar de un transformer, emplea una política RL compacta basada en NumPy que se integra en un entorno tipo Gymnasium y se consulta mediante un esquema de preguntas y respuestas (estilo JEV) sobre el estado de la empresa. Sirve como referencia para quienes investigan agentes de decisión autónomos en dominios de negocio, detección de fraude (FDS) y simulación financiera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de decisión RL (PPO) serializada como `brain.json`; sin red neuronal transformer |
| Parametros totales | no disponible (pesos en `brain.json`, tamaño no especificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (opera sobre un estado estructurado por paso, no sobre texto) |
| Tipos de cuantizacion | no disponible (no aplica cuantización de pesos LLM) |
| Idiomas soportados | ko, en |
| Licencia | Apache 2.0 |
| Formato de pesos | `brain.json` (JSON consumido vía `numpy`); sin safetensors ni GGUF |

## Arquitectura y entrenamiento

La política se entrena con PPO (Proximal Policy Optimization) en el entorno CONNECT TYCOON, un simulador de gestión empresarial construido sobre Gymnasium. El agente recibe un estado estructurado —departamento, motivo, nivel de cliente, importe, puntuación de fraude— y responde a preguntas de decisión con opciones discretas (por ejemplo, reembolso total, parcial, denegación o revisión humana). El resultado del entrenamiento se exporta como un `brain.json` que la librería `connect_tycoon` carga mediante `CompanyBrain.from_hub`. La configuración de empresa empleada en la evaluación incluye `warehouse: 250.0`, `base_demand: 40.0`, `unit_cost: 1.5`, `order_scale: 1.0`, `ad_power: 1.0` y sin personal ni herramientas de fraude adicionales.

La innovación destacable es el papel de teacher: esta política v2 se usa para destilar decisiones equilibradas en el modelo `connectailab-rl-highj-v2`, de modo que el alumno hereda el comportamiento del profesor en lugar de entrenarse desde cero. El entrenamiento busca explícitamente un equilibrio de tres valores (beneficio 1.0, satisfacción 1.0, aversión al riesgo 1.0), lo que se refleja en métricas balanceadas en lugar de maximizar una sola. No se especifican en la información disponible el número de pasos de entrenamiento, la composición exacta del dataset ni detalles de la función de recompensa.

## Capacidades

- Toma de decisiones discretas de negocio: gestión de reembolsos, reposición de inventario, asignación de personal y publicidad.
- Detección de fraude en pagos (FDS): clasifica solicitudes sospechosas y decide entre aprobar, denegar o escalar a revisión humana.
- Equilibrio multiobjetivo: optimiza simultáneamente beneficio, satisfacción del cliente y reducción de incidentes de riesgo.
- Razonamiento de un solo paso sobre estado estructurado: responde a preguntas tipadas (`choice`) con criterios predefinidos.
- Integración como agente autónomo en bucles de simulación (Gymnasium) y como generador de datos de destilación.
- Soporte multilingüe en la documentación y etiquetas (coreano e inglés); el modelo en sí opera sobre estados numéricos y categóricos, no sobre texto libre.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los LLM; su "razonamiento" es la política RL.

## Casos de uso

- Simulación de gestión empresarial: se carga como `CompanyBrain` y se ejecuta mes a mes en CONNECT TYCOON para evaluar estrategias de negocio antes de trasladarlas a un entorno real; su ventana de evaluación de 40 meses sin reentrenamiento lo hace adecuado para pruebas de robustez.
- Generación de datos de destilación: se usa como profesor para producir decisiones etiquetadas de alta calidad que entrenan al modelo alumno `connectailab-rl-highj-v2`, reduciendo el coste de anotación manual.
- Política de reembolsos y atención al cliente: decide entre reembolso total, parcial, denegación o revisión humana según importe, nivel de cliente y puntuación de fraude, con un coste explícito por revisión humana (0,8 unidades por caso).
- Detección de fraude en pagos (FDS): clasifica transacciones con `fraud_score` y decide el escalado, con una reducción de incidentes del 68 % frente a reglas.
- Gestión de inventario: política de reposición que logra 0,6 días de rotura de stock al mes, útil como referencia para sistemas de planificación de demanda.
- Evaluación comparativa de agentes: sirve como baseline fuerte frente a políticas basadas en reglas en experimentos de RL aplicada a negocio.
- Docencia e investigación en RL: ejemplo reproducible de PPO con exportación a JSON y consumo vía NumPy, útil para cursos y prototipos ligeros sin GPU.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 40 meses de simulación no vistos:

| Métrica (media mensual) | CEO basado en reglas | connectailab-rl-highj-v2-teacher |
|---|---|---|
| Beneficio neto | 3,24 M KRW | 11,76 M KRW (+263 %) |
| Satisfacción del cliente | 79,0 % | 95,0 % |
| Incidentes de riesgo | 7,8 / mes | 2,5 / mes (-68 %) |
| Confirmaciones humanas excedidas | 37,8 / mes | 12,4 / mes |
| Días de rotura de stock | 10,7 / mes | 0,6 / mes |

Valores de equilibrio reportados: beneficio 1.0, satisfacción 1.0, aversión al riesgo 1.0. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible; la política se carga como JSON y se evalúa con NumPy en CPU, sin requisitos de GPU.
- GPU recomendadas: no aplica; funciona en CPU. Cualquier GPU sirve si se integra en un pipeline mayor.
- Cabe en cualquier equipo consumer: el coste dominante es la memoria del proceso Python y el simulador, no el modelo.
- Opciones de despliegue: librería `connect_tycoon` (`CompanyBrain.from_hub`), entornos Gymnasium y scripts Python con NumPy. No aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma explícita; al ser una política tabular/JSON evaluada en CPU, la latencia por decisión es del orden de microsegundos a milisegundos, dominada por el simulador.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| connectailab-rl-highj-v2-teacher | Política RL (PPO) | no disponible | no aplica | 11,76 M KRW/mes, 95 % satisfacción | Apache 2.0 | Hugging Face |
| connectailab-rl-highj-v2 | Modelo de lenguaje destilado | no disponible | no disponible | Hereda comportamiento del teacher | no disponible | Hugging Face |
| connectailab-rl-highj-v1 | Política RL | no disponible | no aplica | 3,62 M KRW/mes de beneficio | no disponible | Hugging Face |
| CEO basado en reglas (baseline del simulador) | Reglas | no aplica | no aplica | 3,24 M KRW/mes, 79 % satisfacción | no aplica | Incluido en el simulador |

No se dispone de comparación con políticas RL de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Específico del simulador CONNECT TYCOON: el comportamiento está ajustado a la configuración de empresa indicada; fuera de ese entorno o con otra configuración los resultados pueden no transferirse.
- No es un modelo de lenguaje: no genera texto libre, no responde a prompts abiertos y no debe evaluarse con benchmarks de LLM.
- Riesgo de sobreajuste a la dinámica del simulador; la evaluación de 40 meses no vistos mitiga pero no elimina este riesgo.
- Sin datos publicados sobre sesgos, robustez ante distribuciones de estado fuera de rango o comportamiento ante fraude adversarial.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre decisiones financieras reales recae en el integrador; no debe usarse como sistema de decisión autónomo en producción sin supervisión humana.
- Documentación mayoritariamente en coreano; la información técnica en inglés es limitada.
- No disponible información sobre el tamaño del `brain.json`, el número de parámetros ni el proceso exacto de destilación.

## Enlaces

- Hugging Face: https://huggingface.co/minjunglee27/connectailab-rl-highj-v2-teacher
- Modelo alumno: https://huggingface.co/minjunglee27/connectailab-rl-highj-v2
- Modelo v1: https://huggingface.co/minjunglee27/connectailab-rl-highj-v1
- Repositorio CONNECT TYCOON: https://github.com/wonseokjung/connect-tycoon
- Notebook de Colab: https://colab.research.google.com/github/wonseokjung/connect-tycoon/blob/main/notebooks/rl_decision_model_qwen_colab.ipynb
- Canal de YouTube CONNECT AI LAB: https://www.youtube.com/@CONNECT-AI-LAB
- AI CITY BUILDERS: https://www.aicitybuilders.com/robot
