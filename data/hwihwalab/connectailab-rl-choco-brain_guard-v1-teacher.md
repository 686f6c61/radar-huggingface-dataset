# hwihwalab/connectailab-rl-CHOCO-BRAIN_GUARD-v1-teacher

## Resumen

connectailab-rl-CHOCO-BRAIN_GUARD-v1-teacher es una matriz de politica (policy matrix) de aprendizaje por refuerzo desarrollada por Hwihwa Lab, publicada bajo el identificador `brain.json` con un tamano de 142 KB. No es un modelo de lenguaje en el sentido convencional: se trata de una tabla de decisiones precalculada mediante PPO (Proximal Policy Optimization) en el simulador empresarial CONNECT TYCOON, concebida como "corteza prefrontal externa" para el control de riesgo en entornos de fintech y comercio electronico.

El modelo resuelve un problema concreto: los LLM conversacionales generan secuencias de tokens con latencia y riesgo de alucinacion, lo que los hace inadecuados para la intercepcion de fraude en tiempo real. Esta matriz ofrece decisiones deterministas en menos de 0,01 segundos, con una funcion de recompensa calibrada con una penalizacion de riesgo de 3,0 (frente al 1,0 simetrico de modelos genericos), priorizando la proteccion de capital, la confianza del cliente y el cumplimiento normativo.

La relevancia actual reside en su uso como ancla de verdad fundamental (ground-truth decision anchor) para destilar y alinear el LLM conversacional `hwihwalab/connectailab-rl-CHOCO-BRAIN_GUARD-v1`, basado en Qwen3.5-0.8B con LoRA. La libreria declarada es numpy, lo que confirma que la inferencia no requiere un runtime de deep learning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matriz de politica RL (policy matrix) calibrada con PPO; no es un transformer |
| Parametros totales | No disponible (artefacto `brain.json` de 142 KB; no se expresan parametros neuronales) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (formato JSON, sin cuantizacion) |
| Idiomas soportados | Ingles (en), coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | JSON (`brain.json`) |
| Libreria de inferencia | numpy |
| Pipeline | reinforcement-learning |
| Funcion de recompensa | 0,8 x Beneficio/10 + 1,0 x (Delta Satisfaccion x 100) - 3,0 x (Incidentes x 5) |

## Arquitectura y entrenamiento

La arquitectura no es un transformer ni un modelo neuronal convencional: es una matriz de politica tabular generada mediante aprendizaje por refuerzo multiobjetivo con PPO en el simulador CONNECT TYCOON. El artefacto resultante es un fichero JSON de 142 KB que se carga con numpy y se consulta de forma determinista, sin paso forward de red neuronal. El entrenamiento se realizo sobre entornos estocasticos de operacion empresarial, con una calibracion de pesos que asigna 0,8 a beneficio, 1,0 a satisfaccion del cliente y 3,0 a penalizacion por incidentes de riesgo.

La innovacion tecnica destacable es la separacion de responsabilidades: la matriz actua como capa de decision rapida y determinista (guardrail), mientras que el LLM conversacional asociado se encarga de la explicacion y el razonamiento en lenguaje natural. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO, ya que no se trata de un modelo de lenguaje.

## Capacidades

- Decision determinista de enrutamiento y gating de riesgo en menos de 0,01 segundos.
- Puerta de seguridad agresiva: termina transacciones con probabilidad de fraude mayor o igual a 0,70.
- Enrutamiento proactivo de revision de reembolsos: aisla reclamaciones de alto riesgo (mayor o igual a 0,60) para verificacion dedicada.
- Centinela de inventario y rotura de stock: ajusta buffers de seguridad dinamicos.
- Actua como ancla de verdad fundamental para destilar el LLM `connectailab-rl-CHOCO-BRAIN_GUARD-v1`.
- Soporte de agentes autonomos en el framework JEV y en entornos Gymnasium.
- Capacidades multilingues limitadas a documentacion en ingles y coreano; la matriz en si no procesa lenguaje natural.
- No soporta tool calling ni function calling en sentido estricto: su interfaz es la consulta a la matriz de politica.
- No dispone de vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Intercepcion de fraude en tiempo real: la matriz evalua cada transaccion y la bloquea si la probabilidad de fraude alcanza 0,70, con latencia inferior a 0,01 s, lo que permite integrarla en el flujo de autorizacion de pagos sin anadir latencia perceptible.
- Revision de reembolsos de alto riesgo: las reclamaciones con probabilidad mayor o igual a 0,60 se derivan automaticamente a verificacion manual, reduciendo perdidas por devoluciones fraudulentas en comercio electronico.
- Gestion de inventario y rotura de stock: el centinela ajusta buffers de seguridad dinamicos y, segun la model card, reduce los dias de rotura de 10,7 a 0,3 en el simulador, lo que resulta util para planificacion de reposicion en e-commerce.
- Guardrail de LLM en produccion: se usa como capa externa que valida o veta las decisiones de un LLM conversacional antes de ejecutar acciones financieras, mitigando alucinaciones en flujos de alto riesgo.
- Destilacion y alineacion de modelos conversacionales: sirve como fuente de trayectorias de decision optimas para entrenar el LLM `connectailab-rl-CHOCO-BRAIN_GUARD-v1` mediante LoRA sobre Qwen3.5-0.8B.
- Simulacion y evaluacion de politicas de riesgo: al ejecutarse en CONNECT TYCOON y Gymnasium, permite comparar politicas basadas en reglas frente a politicas RL en escenarios estocasticos de 40 meses (800 dias laborables).
- Cumplimiento normativo y gestion de riesgo operacional: la penalizacion de riesgo 3,0 prioriza la reduccion de incidentes, lo que encaja en flujos de compliance que exigen trazabilidad de decisiones de bloqueo.

## Benchmarks y rendimiento

Datos publicados en la model card para una evaluacion de 40 meses simulados (800 dias laborables) bajo condiciones estocasticas:

| Metrica (media 40 meses) | Baseline basado en reglas | CHOCO-BRAIN_GUARD-v1-teacher | Ventaja neta |
|---|---|---|---|
| Beneficio neto mensual | 3,24 M KRW / mes | 11,11 M KRW / mes | +243 % de rentabilidad neta |
| Satisfaccion del cliente | 79 % | No disponible (truncado en la informacion) | No disponible |
| Dias de rotura de stock | 10,7 dias | 0,3 dias | Reduccion de 10,4 dias |
| Latencia de decision | No disponible | Menos de 0,01 s | No disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el artefacto no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el artefacto es un JSON de 142 KB cargado con numpy en CPU.
- GPU recomendadas: no requiere GPU; funciona en cualquier CPU. Opcionalmente puede ejecutarse en A100, H100 o RTX 4090 sin aprovechamiento de aceleracion, ya que no hay calculo tensorial.
- Cabe en cualquier GPU consumer e incluso en dispositivos embebidos (el tag `on-device` lo confirma).
- Opciones de despliegue: carga directa con numpy en Python; integracion en entornos Gymnasium; uso como capa externa en pipelines de agentes JEV. No aplica vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de pesos neuronales.
- Latencia y throughput: latencia de decision inferior a 0,01 s segun la model card; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| connectailab-rl-CHOCO-BRAIN_GUARD-v1-teacher | Matriz de politica RL (PPO) | 142 KB (JSON) | No aplica | Apache-2.0 | Hugging Face |
| connectailab-rl-CHOCO-BRAIN_GUARD-v1 | LLM conversacional (Qwen3.5-0.8B + LoRA) | 0,8 B (base) | No disponible | No disponible | Hugging Face |
| Baseline basado en reglas (CONNECT TYCOON) | Sistema de reglas | No aplica | No aplica | No disponible | Simulador |
| Modelos guardrail genericos basados en LLM | LLM de clasificacion | Variable | Variable | Variable | Hugging Face |

La comparativa con modelos de la misma categoria (matrices de politica RL para guardrails) no esta disponible en la informacion proporcionada; el ecosistema de artefactos tabulares de este tipo es muy reducido y no se identifican alternativas publicas directas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona en lenguaje natural y no debe evaluarse con benchmarks de LLM.
- Las metricas de rendimiento provienen exclusivamente del simulador CONNECT TYCOON; su transferencia a entornos financieros reales no esta validada.
- La matriz esta calibrada para un dominio concreto (fintech, e-commerce, gestion de riesgo); su uso fuera de ese dominio puede producir decisiones suboptimas.
- Riesgo de sobreajuste al simulador: los umbrales (0,70 para fraude, 0,60 para reembolsos) pueden no generalizar a distribuciones reales de transacciones.
- Idiomas soportados limitados a ingles y coreano en la documentacion; la matriz no procesa texto multilingue.
- Aunque la licencia es Apache-2.0 y permite uso comercial, la ausencia de validacion regulatoria externa exige auditoria propia antes de desplegarla en produccion financiera.
- La model card esta truncada en la informacion disponible; faltan datos sobre satisfaccion del cliente final y sobre el proceso completo de evaluacion.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hwihwalab/connectailab-rl-CHOCO-BRAIN_GUARD-v1-teacher
- LLM conversacional asociado: https://huggingface.co/hwihwalab/connectailab-rl-CHOCO-BRAIN_GUARD-v1
- Documentacion en coreano: https://huggingface.co/hwihwalab/connectailab-rl-CHOCO-BRAIN_GUARD-v1-teacher/blob/main/README_KR.md
- Licencia: https://huggingface.co/hwihwalab/connectailab-rl-CHOCO-BRAIN_GUARD-v1-teacher/blob/main/LICENSE
- Repositorio GitHub de Hwihwa Lab: https://github.com/Hwihwa-Lab
- Simulador CONNECT TYCOON: https://github.com/wonseokjung/connect-tycoon
- Perfil del autor en Hugging Face: https://huggingface.co/hwihwalab
