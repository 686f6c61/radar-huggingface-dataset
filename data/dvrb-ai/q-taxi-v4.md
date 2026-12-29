# dvrb-AI/q-Taxi-v4

## Resumen

`dvrb-AI/q-Taxi-v4` es un agente de aprendizaje por refuerzo entrenado con Q-learning tabular sobre el entorno `Taxi-v4` de Gymnasium. Lo publica el usuario `dvrb-AI` en Hugging Face y se distribuye como un único fichero `q-learning.pkl` con la tabla Q serializada, no como pesos de una red neuronal. El modelo resuelve el problema clásico de recoger y dejar pasajeros en una cuadrícula de 5x5 con 500 estados y 6 acciones: lleva al pasajero al destino y recibe recompensa positiva al completar el trayecto.

Su relevancia no es de escala (no es un LLM, no tiene parámetros de red ni contexto), sino didáctica y de referencia: sirve como línea base reproducible para validar algoritmos de RL y pipelines de RL de Hugging Face (`stable-baselines3`, `RL Zoo`, `deep-rl-class`). El entrenamiento declarado en la model card se resume en una métrica: recompensa media de 7,56 +/- 2,71 en `Taxi-v4`, marcada como no verificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-learning tabular (tabla Q de 500 estados x 6 acciones; sin red neuronal) |
| Parametros totales | No disponible (tabla Q tabular; 3.000 entradas máximas por construcción) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no aplica a un agente de RL) |
| Tipos de cuantizacion | No aplica (no hay pesos en coma flotante que cuantizar) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | Pickle de Python (`q-learning.pkl`) con la tabla Q y metadatos del entorno |

## Arquitectura y entrenamiento

El agente es un Q-learning tabular clásico: mantiene una tabla Q que asigna un valor a cada par (estado, acción) sobre el entorno `Taxi-v4` de Gymnasium, que tiene 500 estados observables (25 posiciones del taxi multiplicadas por las combinaciones de posición del pasajero y destino) y 6 acciones discretas (norte, sur, este, oeste, recoger, dejar). La actualización sigue la regla de Bellman con una tasa de aprendizaje y un factor de descuento, y la exploración se gestiona con una política epsilon-greedy. La model card no detalla hiperparámetros concretos (alpha, gamma, epsilon, número de episodios), ni tampoco si el entorno se instanció con `is_slippery=False`.

El entrenamiento se ha realizado de forma personalizada (`custom-implementation`), según los tags del repositorio. El modelo se carga con `load_from_hub(repo_id="dvrb-AI/q-Taxi-v4", filename="q-learning.pkl")`, y la propia model card advierte de que hay que verificar atributos del entorno como `is_slippery` al reconstruirlo con `gym.make`. No se registran datos de RLHF, DPO ni innovaciones de decodificación; el objeto es una línea base de RL, no un modelo generativo.

## Capacidades

- Resolución de la tarea de control de `Taxi-v4`: recoger al pasajero y dejarlo en la parada destino.
- Política determinista greedy extraíble de la tabla Q.
- Compatible con el ecosistema Hugging Face `load_from_hub` y `stable-baselines3`.
- No soporta generación de texto, visión, audio ni razonamiento simbólico.
- No soporta tool calling ni function calling.
- No soporta uso como agente conversacional ni multi-step reasoning en sentido amplio.
- Multilingüismo no aplicable.

## Casos de uso

- Validación de un pipeline de RL de Hugging Face: sirve como smoke test para comprobar que `load_from_hub` y `gym.make` funcionan antes de cargar modelos de RL más complejos en un entorno de entrenamiento o de CI.
- Docencia de Q-learning: el fichero `q-learning.pkl` permite inspeccionar directamente la tabla Q, ver la política aprendida estado a estado y compararla con los hiperparámetros usados en clase.
- Reproducción de una línea base: útil para comparar implementaciones propias de Q-learning, SARSA o DQN sobre el mismo entorno con la métrica de recompensa media 7,56 +/- 2,71 como referencia.
- Generación de trayectorias para depurar entornos Gymnasium: se puede ejecutar la política greedy y registrar pasos para detectar errores en wrappers, recompensas o condiciones de terminación del propio entorno.
- Benchmark de infraestructura de inferencia de RL: al ser un agente sin red neuronal, permite medir el coste del propio bucle del entorno frente al coste del forward pass en modelos de RL neuronales.
- Ejemplo mínimo para integrar RL con instancias de Hugging Face Hub: sirve como plantilla para publicar y consumir agentes RL con el esquema `model-index`.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Entorno | Tarea | Metrica | Valor | Verificado |
|---|---|---|---|---|
| Taxi-v4 | reinforcement-learning | mean_reward | 7,56 +/- 2,71 | No |

No se han publicado otros resultados de benchmarks en la información disponible. No se inventan comparaciones numéricas.

## Requisitos de hardware

- VRAM: virtualmente nula; el artefacto cabe en memoria RAM convencional (tabla Q de 500 x 6 entradas en un pickle de tamaño de repositorio 0,0 GB).
- GPU: no necesaria; el Q-learning tabular se ejecuta en CPU en microsegundos por decisión.
- Consumer GPU: no aplica, es un agente tabular; funciona en cualquier CPU actual.
- Despliegue: no procede servir con vLLM, TGI ni llama.cpp; el consumo se hace con Python + `gymnasium` + el helper `load_from_hub` de Hugging Face. Opcionalmente, `stable-baselines3` para cargar y evaluar políticas.
- Latencia y throughput: no disponibles en la información proporcionada. El cuello de botella es el propio entorno `Taxi-v4`, no el modelo.

## Comparativa con modelos similares

No se han aportado datos sobre agentes RL comparables publicados en el mismo esquema. La tabla siguiente se limita a la información disponible y marca los campos sin datos.

| Modelo | Entorno | Algoritmo | Recompensa media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dvrb-AI/q-Taxi-v4 | Taxi-v4 | Q-learning tabular | 7,56 +/- 2,71 | no disponible | Hugging Face (`q-learning.pkl`) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

Para referencia conceptual, en el mismo entorno `Taxi-v4` los agentes basados en DQN del `RL Zoo` suelen alcanzar métricas superiores, pero no se han proporcionado cifras concretas y no se recogen aquí.

## Limitaciones y advertencias

- Sesgos: no aplica en el sentido semántico; el comportamiento depende exclusivamente de la inicialización Q y de los hiperparámetros, no de un dataset sesgado.
- Alucinación: no aplica; la política es una lookup determinista sobre la tabla Q.
- Generalización: la tabla Q está fuertemente acoplada al entorno `Taxi-v4`; cualquier cambio en el tamaño de la cuadrícula o en la dinámica invalida el agente.
- Se recomienda verificar `is_slippery` al construir el entorno, tal como advierte la model card: si el entorno de entrenamiento y el de evaluación no coinciden, la métrica declarada no es extrapolable.
- Licencia: no disponible en la información proporcionada; conviene aclararla antes de cualquier uso comercial o de redistribución.
- La métrica `mean_reward` de 7,56 +/- 2,71 está marcada como no verificada y la desviación típica es amplia en relación a la media.
- Repositorio sin descargas ni likes (0 descargas, 0 likes) y con tamaño 0,0 GB; el agente no ha sido validado por terceros.
- No es un modelo de lenguaje ni un modelo multimodal; no debe confundirse con un LLM pese a su publicación en Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/dvrb-AI/q-Taxi-v4
- Repositorio de la fuente: https://huggingface.co/dvrb-AI/q-Taxi-v4/tree/main
- Entorno Gymnasium Taxi-v4 (referencia del entorno): https://gymnasium.farama.org/environments/toy_text/taxi/
- Helper `load_from_hub` de Hugging Face para RL: https://huggingface.co/docs/hub/models-uploading
- `stable-baselines3` (carga de agentes RL): https://github.com/DLR-RM/stable-baselines3
