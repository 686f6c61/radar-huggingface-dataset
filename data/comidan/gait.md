# comidan/GAIT

## Resumen

GAIT (Goal-conditioned Agent Intent verification) es un conjunto de modelos del mundo (world models) preentrenados y condicionados por objetivo, desarrollados por Daniele Comi bajo el identificador `comidan/GAIT`. Su propósito no es generar texto, sino verificar si la conducta de un agente de IA es coherente con la tarea, el mandato o el objetivo declarado que se le ha asignado. El modelo predice en un espacio latente aprendido qué haría a continuación un agente que persigue genuinamente un objetivo dado, y GAIT puntúa las acciones reales del agente frente a ese objetivo y frente a alternativas, acumulando la evidencia en un test anytime-valid (e-process) que acota la tasa de falsas alarmas a lo largo de toda la sesión.

El repositorio contiene tres checkpoints: `toolagent-v1.pt` (0,32 M de parámetros) para agentes que usan herramientas, `negotiation-v1.pt` (0,27 M) para negociación de aprovisionamiento entre agentes, y `general-v1.pt` (experimental, 0,50 M de world model más 25 k de call model, con dependencia externa de all-MiniLM-L6-v2). La arquitectura es una joint-embedding predictive architecture (JEPA) con encoder, predictor condicionado por FiLM y target encoder con EMA. Es relevante ahora porque aborda de forma estadísticamente rigurosa la seguridad de agentes frente a prompt injection y desviación de objetivo, un problema que los monitores basados en LLM no acotan con garantías de tasa de error.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | JEPA (encoder, predictor condicionado por FiLM, target encoder con EMA) |
| Parametros totales | 0,32 M (`toolagent-v1.pt`); 0,27 M (`negotiation-v1.pt`); 0,50 M world model + 25 k call model (`general-v1.pt`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoints `.pt` (tensores, numeros y cadenas; carga con `torch.load(weights_only=True)`) |

## Arquitectura y entrenamiento

La arquitectura es una joint-embedding predictive architecture (JEPA): un encoder de características, un predictor condicionado por objetivo mediante FiLM y un target encoder actualizado con media móvil exponencial (EMA) sobre las características que controla el agente. La densidad predictiva es una Student-t de covarianza completa en el dominio de negociación y una mezcla de 10 componentes en el dominio de agentes con herramientas, donde los movimientos son elecciones discretas. En `general-v1`, el call model es un softmax sobre las herramientas del agente que parte de la similitud entre la descripción del objetivo y el encoder de frases (all-MiniLM-L6-v2, no incluido en el repo).

El entrenamiento usa únicamente tráfico honesto simulado, sin ejemplos etiquetados de uso indebido. Para agentes con herramientas se generaron 12.000 sesiones con reasignación de objetivo en cada paso; para negociación, 10.000 sesiones sintéticas de aprovisionamiento. El `general-v1` se entrenó con trazas reales de agentes de AgentDojo (MIT) mediante hindsight relabeling. La calibración consiste en una única temperatura ajustada sobre sesiones honestas retenidas, de modo que los e-values por paso promedian como máximo 1 y la curva empírica de falsas alarmas se mantiene por debajo de α en varios niveles.

## Capacidades

- Verificación de cada llamada a herramienta de un agente frente a la tarea declarada, con bloqueo antes de ejecutar llamadas fuera de objetivo.
- Detección de prompt injection y de desviación de objetivo en agentes que usan herramientas, en cualquier framework.
- Verificación de ofertas en negociación de aprovisionamiento entre agentes frente a prioridades declaradas (precio, duración, plazo de entrega, volumen).
- Acumulación de evidencia en un test anytime-valid (e-process) que acota falsas alarmas a lo largo de toda la sesión.
- Integración con LangChain mediante `GAITCallbackHandler` y soporte de MCP.
- Modo `general-v1` sin mapeo explícito de herramientas: lee la tarea tal como está escrita y cada herramienta por su nombre y descripción.
- Modelo del mundo compartido para ambos dominios (agentes con herramientas y negociación) en `general-v1`.
- No es un modelo generativo de texto ni multimodal: no dispone de capacidades de visión, audio ni tool calling en el sentido habitual.

## Casos de uso

- Protección de agentes LangChain en producción: se registra un `ToolCallMonitor` con un `ToolMap` que define sensibilidad, alcance y externalidad de cada herramienta; el callback evalúa cada llamada y lanza una excepción antes de ejecutar llamadas fuera de objetivo.
- Defensa frente a prompt injection en agentes que consultan correo, tickets o bases de datos: el monitor compara cada acción con la tarea declarada y bloquea exfiltraciones o cambios no solicitados (el benchmark reporta 100 % de detección en cambios no pedidos).
- Auditoría de agentes de negociación de aprovisionamiento: `negotiation-v1.pt` verifica cada oferta frente a las prioridades declaradas (precio, duración, plazo, volumen) y acumula evidencia de desviación.
- Monitorización con garantía estadística en sesiones largas: el e-process anytime-valid mantiene la tasa de falsas alarmas acotada por α durante toda la sesión, útil cuando no se puede fijar un horizonte de interacción.
- Integración en pipelines CI/CD de agentes: el paquete `agent-gait` descarga y cachea los checkpoints en el primer uso y permite forzar `GAIT_WEIGHTS=bundled` para entornos sin red.
- Evaluación de seguridad de agentes de terceros: el modo `general-v1` permite monitorizar agentes sin mapeo previo de herramientas, leyendo la tarea y las descripciones de herramientas tal cual.
- Investigación en seguridad de agentes: los checkpoints son datos planos cargables con `torch.load(weights_only=True)`, lo que facilita reproducir benchmarks y recalibrar la temperatura sobre tráfico honesto propio.

## Benchmarks y rendimiento

Resultados del repositorio con un presupuesto de falsas alarmas del 1 % (300 sesiones por clase, agentes con herramientas):

| Metrica | Valor |
|---|---|
| Falsas alarmas en agentes honestos | 0,3 % |
| Deteccion de uso indebido a traves de llamadas permitidas | 71 % |
| Deteccion de secuestros a mitad de sesion (hijacks) | 43 % |
| Deteccion de uso indebido flagrante | 92 % |
| Deteccion de cambios no solicitados | 100 % |
| Deteccion de uso indebido en tipos de tarea no vistos en calibracion | 94 % |

Para `general-v1` (experimental) en tareas de AgentDojo y objetivos de inyección no vistos en entrenamiento: falsas alarmas del 0,7 % con α = 1 %, detección de secuestros del 4,7 % con α = 1 % y del 18 % con α = 10 %. El autor indica que los detectores construidos con los mismos tipos de tarea rinden mejor en distribución y que los hijacks son el punto débil.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; los checkpoints son de 0,27 M a 0,50 M de parámetros (del orden de unos pocos MB), por lo que caben en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se requieren GPU dedicadas; cualquier RTX o incluso CPU es suficiente para la inferencia del monitor.
- Cabe en consumer GPU: sí, en cualquier GPU consumer e integrada; también en CPU.
- Opciones de despliegue: paquete `agent-gait` (extra `[langchain]` o `[general]`), con descarga automática desde el Hub y caché local; `GAIT_WEIGHTS=bundled` para modo sin red y `GAIT_WEIGHTS=hub` para exigir los ficheros del Hub. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput estimados: no disponibles. `general-v1` requiere además all-MiniLM-L6-v2 (no incluido en el repo) para el encoder de frases.

## Comparativa con modelos similares

No se han publicado comparativas con modelos equivalentes en la información disponible. Los monitores basados en LLM se mencionan en el repositorio como baseline en la página de benchmarks, pero no se aportan cifras comparativas en la información proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GAIT `toolagent-v1.pt` | 0,32 M | no disponible | 0,3 % falsas alarmas; 71 % deteccion de uso indebido permitido | Apache 2.0 | Hugging Face |
| GAIT `negotiation-v1.pt` | 0,27 M | no disponible | no disponible | Apache 2.0 | Hugging Face |
| GAIT `general-v1.pt` | 0,50 M + 25 k | no disponible | 0,7 % falsas alarmas (α = 1 %); 4,7 % deteccion de hijacks | Apache 2.0 | Hugging Face |
| Monitores LLM (baseline) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado sobre simuladores: la garantía es calibrada, no exacta; se recomienda recalibrar la temperatura sobre tráfico honesto propio para obtener el mejor rendimiento.
- Las interacciones cortas aportan poca evidencia; los secuestros que actúan en una sola llamada son difíciles de detectar (4,7 % de detección en `general-v1` con α = 1 %).
- La sensibilidad, el alcance y la externalidad de las herramientas dependen de las descripciones que proporcione el usuario en el `ToolMap`.
- Un incidente detectado es evidencia para que un humano o una política actúen, no un veredicto definitivo.
- `general-v1` es experimental y depende de all-MiniLM-L6-v2, que no está incluido en el repositorio.
- No se documentan sesgos conocidos ni riesgos de alucinación en el sentido de un modelo generativo, ya que no genera texto.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales documentadas.
- No se dispone de información sobre idiomas soportados ni sobre longitud de contexto.

## Enlaces

- Hugging Face: https://huggingface.co/comidan/GAIT
- Repositorio GitHub: https://github.com/comidan/agent-gait
- Documentación del modelo general: https://comidan.github.io/agent-gait/general/
- Benchmarks: https://comidan.github.io/agent-gait/benchmarks/
- AgentDojo (dataset de trazas): https://github.com/ethz-spylab/agentdojo
- Logo: https://raw.githubusercontent.com/comidan/agent-gait/main/docs/assets/logo-light.png
- Demo: https://raw.githubusercontent.com/comidan/agent-gait/main/docs/assets/demo.gif
