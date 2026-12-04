# Gilmaru/connectailab-rl-connectailab-rl-gilmaru-v1-v1-teacher

## Resumen

connectailab-rl-connectailab-rl-gilmaru-v1-v1-teacher es un modelo de aprendizaje por refuerzo (RL) desarrollado por Gilmaru dentro del ecosistema CONNECT AI LAB / AI CITY BUILDERS. No es un modelo de lenguaje generativo, sino una política de decisión ("cerebro de empresa") entrenada para operar una compania simulada del juego CONNECT TYCOON durante un ciclo de 20 dias laborables. El modelo toma decisiones sobre asignacion de personal, pedidos de inventario, marketing, atencion al cliente, reembolsos y seguridad, y devuelve cada decision en el formato estructurado JEV (typesafe/jev-1.13).

La arquitectura subyacente no se detalla en la model card; se describe como un modelo de RL profundo entrenado con PPO sobre un simulador de empresa, con una primera fase de aprendizaje supervisado imitando a un "presidente de reglas" (politica heuristica de referencia) y una segunda fase de refinamiento mediante recompensas basadas en el valor de la empresa (beneficio, satisfaccion del cliente y riesgo). Se distribuye como artefacto NumPy y se consume a traves de la libreria `connect_tycoon`, no mediante APIs de inferencia de texto convencionales.

Su relevancia es acotada y educativa: sirve como ejemplo reproducible de un pipeline completo de RL (entorno Gymnasium, imitacion, PPO, evaluacion contra una linea base) aplicado a un dominio de toma de decisiones empresariales, con licencia Apache 2.0 y soporte exclusivo del coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de aprendizaje por refuerzo profundo (detalles de red no disponibles); entrenamiento PPO sobre simulador |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el estado se define por observacion estructurada del entorno, no por tokens) |
| Tipos de cuantizacion | no disponible (artefacto NumPy, no pesos de transformer) |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | artefacto NumPy (libreria `numpy`), cargado via `connect_tycoon` |

## Arquitectura y entrenamiento

La model card describe un entrenamiento en dos fases: primero aprendizaje supervisado a partir de un "presidente de reglas" (politica heuristica que actua como profesor), y despues ajuste con PPO usando como recompensa el valor de la empresa definido como `{"이익": 1.5, "고객 만족": 1.5, "위험": 1.5}` (beneficio, satisfaccion del cliente y riesgo, con pesos iguales de 1.5). El entorno es un simulador de negocio con configuracion fija: `{"warehouse": 250.0, "base_demand": 40.0, "unit_cost": 1.5, "order_scale": 1.0, "staff_bonus": 0, "wage": 0.0, "ad_power": 1.0, "fraud_tool": 0, "extra_cs": 0, "extra_refund": 0}`.

El modelo opera como "corteza prefrontal" del juego: recibe un estado (por ejemplo, departamento, motivo, nivel de cliente, importe y puntuacion de fraude) y responde a preguntas tipadas en formato JEV, devolviendo opciones con probabilidades y un nivel de confianza. No se especifican en la informacion disponible el numero de parametros, la composicion del dataset, el numero de tokens ni innovaciones como decodificacion especulativa o atencion lineal; al no ser un modelo de lenguaje, estas metricas no aplican del mismo modo.

## Capacidades

- Toma de decisiones discretas tipadas (eleccion entre opciones con probabilidades y confianza), devueltas en formato JEV.
- Razonamiento de politica sobre estado estructurado del simulador (departamento, motivo, tier de cliente, importe, fraude).
- Decisiones de negocio simuladas: reembolsos (total, parcial, denegar, escalar a humano), pedidos de inventario, marketing, atencion al cliente y seguridad.
- Integracion con el simulador CONNECT TYCOON via `CompanyBrain.from_hub`.
- Ejecucion como "cerebro" en el juego mediante `connect-tycoon play --brain hf:...`.
- Soporte de un unico idioma (coreano) en instrucciones y criterios.
- No dispone de generacion de texto libre, vision, audio, tool calling generico ni razonamiento multi-paso fuera del bucle del simulador.

## Casos de uso

- Investigacion educativa en RL: usar el modelo como referencia reproducible de un pipeline imitacion + PPO sobre un entorno Gymnasium de negocio simulado, comparando contra la politica de reglas.
- Docencia de reinforcement learning: emplear el cuaderno de Colab y el simulador para mostrar como una politica aprende a equilibrar beneficio, satisfaccion y riesgo.
- Evaluacion de politicas de decision: servir de linea base para nuevas politicas en el mismo entorno CONNECT TYCOON y medir mejoras en beneficio, incidentes y dias de rotura de stock.
- Demostraciones interactivas: ejecutar `connect-tycoon play` para visualizar en el juego como el modelo gestiona la empresa durante 20 dias laborables.
- Estudio de decisiones de reembolso: analizar la distribucion de probabilidades (por ejemplo, `human` 0.7205 frente a `full` 0.2765) para entender cuando la politica prefiere escalar a revision humana en casos con puntuacion de fraude.
- Prototipado de agentes de decision en dominios acotados: reutilizar la interfaz JEV y el patron `CompanyBrain` para conectar otras politicas al mismo simulador sin cambiar el contrato de entrada/salida.
- Benchmark interno de robustez: comparar el comportamiento del modelo frente al "presidente de reglas" en las mismas 40 iteraciones mensuales reportadas por el autor.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (media sobre 40 meses no vistos, comparando con la politica de reglas):

| Metrica | Reglas | connectailab-rl-...-teacher |
|---|---|---|
| Beneficio mensual | 3,24 M KRW | 11,52 M KRW |
| Satisfaccion del cliente | 79 % | 96 % |
| Incidentes de riesgo | 7,8 | 1,3 |
| Escalados a humano | 37,8 | 11,1 |
| Dias sin stock | 10,7 | 0,5 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo no es un LLM.

## Requisitos de hardware

- VRAM estimada: no disponible; el artefacto es NumPy y no requiere GPU para inferencia segun la informacion disponible.
- GPU recomendadas: no aplica para inferencia; el entrenamiento PPO se realizo presumiblemente en GPU, pero no se especifica el hardware.
- Ajuste en GPU de consumo: no aplica (modelo no basado en transformer).
- Despliegue: libreria `connect_tycoon` (Python) y `pip install "connect-tycoon[game]"`; no se contemplan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| connectailab-rl-...-teacher | Politica RL (PPO) sobre simulador | no disponible | no aplica | Apache 2.0 | Hugging Face |
| Politica de reglas ("presidente de reglas") | Heuristica | no aplica | no aplica | incluida en el simulador | GitHub CONNECT TYCOON |
| Otros modelos RL de decision | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Modelo educativo sobre un simulador sintetico; el propio autor advierte que no garantiza ni predice resultados empresariales reales.
- Entrenado y evaluado con una configuracion de empresa fija; su comportamiento puede degradarse fuera de esa distribucion.
- Soporte unicamente en coreano; instrucciones o criterios en otros idiomas no estan cubiertos.
- No es un modelo de lenguaje: no genera texto libre ni admite tool calling generico; su salida esta restringida al esquema JEV.
- Riesgo de sobreajuste al simulador y a la politica de reglas usada como profesor.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no aplica en el sentido de LLM, pero las probabilidades reportadas deben interpretarse como confianza de la politica, no como calibracion garantizada.
- Licencia Apache 2.0 permite uso comercial del artefacto, pero el simulador y el ecosistema CONNECT TYCOON pueden tener sus propias condiciones.
- Sin descargas ni likes en Hugging Face en el momento de la consulta; soporte comunitario limitado.

## Enlaces

- Hugging Face: https://huggingface.co/Gilmaru/connectailab-rl-connectailab-rl-gilmaru-v1-v1-teacher
- Repositorio GitHub CONNECT TYCOON: https://github.com/wonseokjung/connect-tycoon
- Cuaderno Colab de entrenamiento: https://colab.research.google.com/github/wonseokjung/connect-tycoon/blob/main/notebooks/rl_decision_model_qwen_colab.ipynb
- YouTube CONNECT AI LAB: https://www.youtube.com/@CONNECT-AI-LAB
- AI CITY BUILDERS: https://www.aicitybuilders.com/robot
- Connect AI: https://www.ezerai.xyz
- Formato JEV referenciado: `typesafe/jev-1.13` (no se proporciona URL directa en la informacion disponible)
