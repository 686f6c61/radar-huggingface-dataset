# melos77/Reinforce-CartPole-v1

## Resumen

Reinforce-CartPole-v1 es una política neuronal mínima entrenada desde cero con el algoritmo Reinforce (policy gradient) en PyTorch para resolver el entorno CartPole-v1 de Gymnasium. Lo publica el usuario melos77 como ejercicio de la Unidad 4 del curso Deep RL de Hugging Face, no como un modelo de propósito general.

Se trata de una red fully connected de dos capas (4 entradas, 16 neuronas ocultas con activación ReLU y 2 salidas) que mapea el estado de 4 dimensiones del entorno a la probabilidad de las dos acciones posibles (empujar el carro a izquierda o derecha). El repositorio declara un `mean_reward` de 500.00 ± 0.00 sobre 100 inicios fijos de CartPole-v1, que es el máximo del entorno.

Su relevancia es exclusivamente didáctica: sirve como referencia reproducible de una implementación manual de Reinforce, con pesos de apenas unos cientos de parámetros y sin dependencias de librerías de RL de alto nivel.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Perceptrón multicapa (MLP) de 2 capas: Linear(4, 16) + ReLU + Linear(16, 2) |
| Parámetros totales | 114 (4×16 + 16 sesgos + 16×2 + 2 sesgos) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (política sobre estados de 4 dimensiones) |
| Tipos de cuantización | No disponible (pesos en punto flotante PyTorch) |
| Idiomas soportados | No aplica (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`model.pt`, cargado con `torch.load`) |

## Arquitectura y entrenamiento

La política es una red secuencial `nn.Sequential(nn.Linear(4, 16), nn.ReLU(), nn.Linear(16, 2))`. Recibe el vector de estado de CartPole-v1 (posición del carro, velocidad, ángulo del mástil y velocidad angular) y devuelve dos logits; en inferencia se selecciona la acción con `argmax`, es decir, la más probable.

El entrenamiento se realizó con una implementación desde cero de Reinforce en PyTorch: 1.000 episodios de práctica, tasa de aprendizaje 0.01 y factor de descuento gamma 1.0, sin línea base, sin GAE ni recorte de ventaja (PPO). La evaluación se hizo sobre 100 inicios fijos tomando siempre la acción más probable, lo que explica el resultado determinista de 500.00 ± 0.00.

## Capacidades

- Control de políticas discretas en entornos de observación continua y acción discreta (CartPole-v1).
- Selección determinista de acción mediante `argmax` sobre logits.
- Implementación mínima y legible, reutilizable como plantilla de Reinforce.
- Sin soporte de tool calling, agentes multi-paso, visión, audio ni capacidades multilingües.
- No es un modelo de lenguaje: no genera texto ni mantiene contexto conversacional.

## Casos de uso

- Docencia de policy gradient: usar los pesos como punto de partida para comparar Reinforce frente a PPO o DQN en el mismo entorno.
- Verificación de entorno Gymnasium: comprobar que la instalación de `gymnasium` y `torch` funciona cargando el agente y ejecutando el bucle de la model card.
- Reproducción de experimentos: servir de baseline con `mean_reward` conocido (500.00) para validar scripts de evaluación propios.
- Integración en pipelines de RL: incorporar la política como agente de referencia en tests de regresión de librerías de RL.
- Demostración de carga distribuida: practicar el flujo `hf_hub_download` + `load_state_dict` con un artefacto pequeño y sin cuantización.
- Análisis de sensibilidad: modificar la arquitectura (más neuronas ocultas, otras activaciones) y comparar curvas de aprendizaje contra esta referencia.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Tarea | Dataset | Métrica | Valor | Verificado |
|---|---|---|---|---|
| reinforcement-learning | CartPole-v1 | mean_reward | 500.00 ± 0.00 | No |

El valor 500.00 coincide con el máximo de recompensa de CartPole-v1; no se han publicado comparaciones con otros agentes en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB; los pesos ocupan unos cientos de bytes en punto flotante de 32 bits.
- GPU recomendadas: no aplica; funciona igual en CPU.
- Cabe en cualquier GPU consumer y en CPU sin requisitos especiales.
- Opciones de despliegue: PyTorch nativo (`torch.load`), tal como muestra la model card; no hay pesos GGUF ni soporte para vLLM, Ollama o TGI.
- Latencia y throughput: no disponible; por el tamaño de la red, la inferencia por paso es del orden de microsegundos en CPU.

## Comparativa con modelos similares

No hay modelos comparables documentados en la información proporcionada. Como referencia cualitativa, los agentes de CartPole habituales (DQN, PPO, A2C) suelen ser también redes pequeñas (por ejemplo, una o dos capas ocultas de 64-128 unidades) y alcanzan igualmente la recompensa máxima, pero sus repositorios no aparecen en la información disponible.

## Limitaciones y advertencias

- Licencia no declarada: no puede asumirse uso comercial sin consultar al autor.
- `verified: false` en el resultado: la métrica de 500.00 es una declaración del autor sin verificación.
- Específico de CartPole-v1: la política no puede transferirse a otros entornos ni escalarse a tareas más complejas.
- Reinforce base es de alta varianza; el resultado de 500.00 proviene de evaluar sobre inicios fijos y con política determinista, no de una evaluación estocástica general.
- Repositorio de 0.0 GB y `model.pt` de tamaño mínimo: verificar la integridad del archivo antes de cargarlo.
- No es un modelo de lenguaje: no ofrece alucinación, sesgos lingüísticos ni capacidad de razonamiento textual; las advertencias típicas de LLM no aplican.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/melos77/Reinforce-CartPole-v1
- Curso Deep RL de Hugging Face (referencia mencionada en la model card): no disponible en la información proporcionada.
