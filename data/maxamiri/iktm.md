# maxamiri/iktm

## Resumen

IKTM (Industrial Kinematic Trajectory Model) es un modelo de generacion de trayectorias cinematicas autoregresivas para vehiculos industriales, desarrollado por el usuario maxamiri y publicado como research release en Hugging Face. A diferencia de los modelos de trayectoria convencionales, no predice coordenadas absolutas sino la evolucion de la velocidad y el cambio de rumbo, lo que lo hace invariante a la ubicacion y adecuado para simulacion cinematica sin dependencia de mapas o redes viarias.

Se trata de un Transformer causal decoder-only de 128 dimensiones ocultas y contexto maximo de 60 pasos, con salida probabilistica: una mezcla gaussiana de tres componentes para la velocidad, una mezcla de von Mises de cinco componentes para el cambio de rumbo y una probabilidad de parada. El checkpoint retenido corresponde a la mejor validacion (epoca 24 de 30) y se distribuye como checkpoint nativo de PyTorch, no como modelo de `transformers`.

El modelo es relevante para investigacion en generacion sintetica de telemetria de flotas industriales, simulacion cinematica y evaluacion de transferencia entre sitios, ya que fue entrenado en un unico emplazamiento (Site A) y evaluado zero-shot en tres sitios adicionales (B, C y D). Su licencia MIT y su naturaleza ligera lo hacen accesible para experimentation, aunque no esta pensado para control de vehiculos ni planificacion operativa real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 60 pasos (pasos de 1 segundo) |
| Tipos de cuantizacion | no disponible (checkpoint nativo PyTorch, no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no aplica (modelo de series temporales, no de texto) |
| Licencia | MIT |
| Formato de pesos | checkpoint nativo PyTorch (`iktm_model.pt`) |
| Dimension oculta | 128 |
| Componentes de mezcla (velocidad) | 3 gaussianas |
| Componentes de mezcla (rumbo) | 5 von Mises |
| Epocas de entrenamiento | 30 (checkpoint retenido: epoca 24) |
| Tamano del repositorio | 0.0 GB |

## Arquitectura y entrenamiento

IKTM es un Transformer causal decoder-only que opera sobre secuencias cinematicas de un segundo de resolucion. La entrada combina la velocidad normalizada, el seno y coseno del cambio de rumbo, un flag de inicio de secuencia (beginning-of-sequence) y una caracteristica de duracion restante, lo que permite condicionar la generacion a una duracion objetivo. La salida es probabilistica y factoriza en tres cabezas: una mezcla gaussiana de tres componentes para la velocidad, una mezcla de von Mises de cinco componentes para el cambio de rumbo y una probabilidad de parada. El checkpoint incorpora tambien el prior de duracion aprendido.

El entrenamiento se realizo sobre telemetria anonimizada de vehiculos industriales del Site A, limpiada y remuestreada a series de un segundo. La particion train/validacion/test se hizo a nivel de dispositivo con proporcion 70/15/15 y semilla 42. Se uso AdamW con learning rate 1e-3, weight decay 1e-4, batch size 128 y schedule coseno. La funcion de perdida combina verosimilitud probabilistica de velocidad y rumbo, entropia cruzada binaria para la parada y verosimilitud del prior de duracion. No se documenta uso de RLHF ni DPO; el modelo es puramente supervisado sobre datos de telemetria.

## Capacidades

- Generacion autoregresiva de secuencias cinematicas de velocidad y cambio de rumbo, sin coordenadas absolutas.
- Modelado probabilistico multimodal: mezcla gaussiana para velocidad y mezcla de von Mises para cambio de rumbo.
- Prediccion de parada mediante probabilidad dedicada y terminacion natural de la secuencia.
- Condicionamiento por duracion restante, lo que permite generar trayectorias de longitud objetivo.
- Generacion desde el token de inicio de secuencia (rollout) con muestreo estocastico.
- Evaluacion de transferencia zero-shot entre sitios (entrenado en Site A, evaluado en B, C y D).
- No soporta tool calling, function calling, agentes, vision, audio ni capacidades multilingues: es un modelo de series temporales, no de lenguaje.

## Casos de uso

- Simulacion cinematica de flotas industriales: el modelo genera secuencias realistas de velocidad y rumbo condicionadas a una duracion, utiles para poblar simuladores de movilidad interna en fabricas o almacenes sin necesidad de datos reales.
- Aumento de datos para entrenamiento de modelos downstream: al producir trayectorias sinteticas con estadisticas coincidentes con las reales (JSD de turn-rate de 0.039 bits en Site A), puede ampliar conjuntos de telemetria escasos.
- Evaluacion de transferencia entre emplazamientos: sirve como banco de pruebas para medir cuanto degrada un modelo de movilidad al aplicarse a un sitio nuevo (RMSE de velocidad de 0.1281 a 0.1509 m/s en sitios OOD).
- Analisis de politicas operativas: comparar la distribucion de velocidades y giros generada por el modelo con la observada en una flota permite detectar desviaciones de comportamiento.
- Investigacion en generacion de trayectorias sin mapas: su invariancia a la ubicacion lo hace adecuado para estudiar modelos que no dependen de coordenadas absolutas ni de redes viarias.
- Validacion de protocolos de evaluacion de modelos de trayectoria: el checkpoint y el protocolo de evaluacion acompanantes permiten reproducir metricas teacher-forced y de rollout con semilla fija.
- Prototipado de sistemas de monitorizacion de flotas: las secuencias generadas pueden alimentar pipelines de deteccion de anomalias como datos de referencia.

## Benchmarks y rendimiento

Resultados del protocolo de test retenido con temperatura T=0.2. Las metricas teacher-forced corresponden al checkpoint de produccion; las de rollout usan 100 muestras desde el token de inicio con semilla 42.

| Sitio | Split | Speed RMSE teacher-forced (m/s) | Heading RMSE teacher-forced (grados) | Turn-rate JSD rollout (bits) |
|---|---|---|---:|---:|
| Site A | ID test | 0.1178 | 21.3432 | 0.0390 |
| Site B | zero-shot OOD | 0.1281 | 19.6080 | 0.0569 |
| Site C | zero-shot OOD | 0.1413 | 20.7127 | 0.0310 |
| Site D | zero-shot OOD | 0.1509 | 23.4554 | 0.0329 |

Los 100 rollouts de Site A terminaron de forma natural y coincidieron con la duracion objetivo muestreada, con error de longitud de +0.0 +/- 0.0 segundos. El autor advierte que estas metricas son diagnosticos distribucionales, no garantias para una trayectoria individual.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 128 dimensiones ocultas y contexto de 60 pasos, el modelo es muy pequeno y cabe holgadamente en cualquier GPU consumer, probablemente por debajo de 1 GB en fp32.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien es viable en CPU para inferencia por lotes.
- Cabe en GPU consumer: si, con margen amplio.
- Opciones de despliegue: no es compatible con vLLM, TGI, llama.cpp ni Ollama al no ser un modelo de `transformers`; requiere la implementacion IKTM en `scripts/models.py` del repositorio del proyecto y carga via `torch.load`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de generacion de trayectorias cinematicas sin coordenadas con los que contrastar parametros, contexto, rendimiento y licencia. Se indica por tanto: no disponible.

## Limitaciones y advertencias

- Entrenado en un unico sitio industrial (Site A); puede no representar otras flotas, politicas operativas, tipos de vehiculo o entornos, pese a la evaluacion zero-shot en B, C y D.
- No incorpora informacion de coordenadas absolutas, red viaria, obstaculos ni intencion de ruta; las secuencias generadas no deben interpretarse como trayectorias seguras.
- No debe usarse para control de vehiculos en tiempo real, evitacion de colisiones, decisiones de seguridad ni planificacion operativa sin validacion independiente y sistemas de seguridad adecuados.
- Riesgo de alucinacion en el sentido de generar secuencias plausibles pero no observadas; las metricas son distribucionales y no garantizan el comportamiento de una trayectoria concreta.
- Contexto maximo limitado a 60 pasos (60 segundos a 1 segundo por paso), lo que restringe la generacion de trayectorias largas en una sola pasada.
- Los datos crudos de telemetria e identificadores de sitio son confidenciales y no se incluyen en el release, lo que limita la reproducibilidad completa del entrenamiento.
- Licencia MIT permite uso comercial, pero el autor restringe explicitamente el uso a investigacion y desaconseja aplicaciones de seguridad critica.
- No es un modelo de `transformers`: no puede cargarse con `from_pretrained` y requiere el codigo del proyecto, lo que anade friccion de integracion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maxamiri/iktm
- Paper: https://arxiv.org/abs/2609.22173
- Repositorio del proyecto con `scripts/models.py` y `scripts/evaluate_generator.py`: no disponible en la informacion proporcionada
- Demo: no disponible
