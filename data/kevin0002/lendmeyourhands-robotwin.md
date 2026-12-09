# kevin0002/LendMeYourHands-robotwin

## Resumen

LendMeYourHands-robotwin es un modelo de acción y mundo (world-action model, WAM) para robótica de manipulación, desarrollado por el usuario kevin0002. Se obtiene por post-entrenamiento del modelo base LendMeYourHands-pretrain (un WAM preentrenado 90.000 pasos exclusivamente con datos egocéntricos) sobre demostraciones limpias del benchmark RoboTwin 2.0, con un total de 21.450 pasos de ajuste fino. El resultado es un checkpoint especializado en tareas de manipulación bimanual dentro del entorno simulado RoboTwin 2.0, evaluado sobre escenas aleatorizadas.

El modelo se distribuye como pesos en formato PyTorch (`.pt`) y no como safetensors ni GGUF, lo que refleja su naturaleza de modelo de robótica más que de lenguaje: la carga se realiza mediante la función `wam.training.checkpoint.load_wam_checkpoint` del repositorio de código asociado. Incluye además un fichero `norm_stats.json` con las estadísticas de normalización de estados y acciones, necesario para reproducir la inferencia.

Su relevancia es doble: por un lado, forma parte de una familia de checkpoints (pretrain, LIBERO y RoboTwin) que permiten comparar el efecto del post-entrenamiento en distintos entornos; por otro, el enfoque de world-action model combina predicción del estado del mundo con generación de acciones, una línea de investigación activa en robótica de manipulación. La licencia MIT facilita su reutilización, aunque el ecosistema de herramientas es todavía muy específico y poco estandarizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World-action model (WAM); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en `.pt`; sin versiones GGUF ni cuantizadas publicadas) |
| Idiomas soportados | no disponible (modelo de robótica; sin capacidades de lenguaje declaradas) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`), checkpoint `robotwin_ego90k_step21450.pt` |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo más allá de su etiqueta como world-action model (WAM). Por la nomenclatura del repositorio y la función de carga (`wam.training.checkpoint`), se trata de un modelo que combina la predicción del estado del mundo con la generación de acciones motoras, entrenado sobre observaciones egocéntricas. El modelo base, LendMeYourHands-pretrain, se preentrenó durante 90.000 pasos exclusivamente con datos egocéntricos (anotaciones procesadas de OpenAoE y Gen-HumanEgo, publicadas en el dataset LendMeYourHands-data).

El post-entrenamiento sobre RoboTwin 2.0 se realizó con demostraciones limpias del benchmark, usando la configuración `configs/posttrain/robotwin.yaml` durante 21.450 pasos, y se evaluó sobre escenas aleatorizadas. No se especifican en la información proporcionada el número de tokens, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO; en el contexto de modelos de robótica, estos mecanismos no son habituales y no se mencionan.

## Capacidades

- Manipulación robótica: el modelo genera acciones motoras para tareas de manipulación en el simulador RoboTwin 2.0.
- Modelado del mundo: al ser un world-action model, predice la evolución del entorno junto con las acciones.
- Aprendizaje de datos egocéntricos: hereda del preentrenamiento la capacidad de operar con observaciones en primera persona.
- Bimanualidad: RoboTwin 2.0 es un benchmark de manipulación bimanual, por lo que el checkpoint está ajustado a tareas con dos brazos.
- Generalización a escenas aleatorizadas: la evaluación declarada se realiza sobre escenas con variación, no solo sobre configuraciones fijas.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad de lenguaje; el modelo opera en el bucle percepción-acción del simulador.
- Capacidades multilingües: no disponibles; no es un modelo de lenguaje.
- Capacidades especiales (thinking mode, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Investigación en manipulación bimanual: servir como checkpoint de referencia para comparar el efecto del post-entrenamiento sobre RoboTwin 2.0 frente al modelo base y al checkpoint de LIBERO, usando el mismo código de carga y las mismas estadísticas de normalización.
- Reproducción de experimentos del benchmark: cargar `robotwin_ego90k_step21450.pt` junto con `norm_stats.json` y la configuración `configs/posttrain/robotwin.yaml` para replicar la evaluación sobre escenas aleatorizadas declarada por el autor.
- Punto de partida para ajuste fino en tareas propias: al estar licenciado bajo MIT, puede usarse como inicialización para post-entrenar en un conjunto de demostraciones propio dentro del mismo tipo de tareas de manipulación.
- Estudio de world-action models: analizar cómo un modelo que predice el estado del mundo y las acciones se comporta en entornos simulados con alta variabilidad visual y física.
- Evaluación de robustez ante aleatorización: emplear las escenas aleatorizadas de RoboTwin 2.0 para medir la degradación del rendimiento cuando cambian posiciones de objetos, iluminación o texturas.
- Docencia y divulgación en robótica: usar el checkpoint y su dataset asociado como material didáctico para explicar el flujo preentrenamiento egocéntrico → post-entrenamiento en simulación → evaluación.
- Integración en pipelines de simulación a gran escala: desplegar el modelo dentro del simulador para generar trayectorias de demostración que alimenten otros entrenamientos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una evaluación sobre escenas aleatorizadas, pero no incluye cifras de éxito, tasas de finalización ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 12,4 GB, lo que sugiere que los pesos en precisión completa o mixta requieren al menos ese orden de magnitud de memoria, pero no se confirma el tamaño exacto del checkpoint.
- GPU recomendadas: no disponibles en la información proporcionada; por el tamaño del repositorio, es razonable esperar GPUs de gama alta (A100, H100) o consumer de gama alta con suficiente VRAM, pero el autor no lo especifica.
- ¿Cabe en GPU consumer?: no confirmado; depende del tamaño real de los parámetros, que no se declara.
- Opciones de despliegue: carga mediante `wam.training.checkpoint.load_wam_checkpoint` del repositorio de código; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Entorno de post-entrenamiento | Pasos de post-entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|
| LendMeYourHands-robotwin | RoboTwin 2.0 | 21.450 | MIT | Hugging Face |
| LendMeYourHands-libero | LIBERO | no disponible | MIT | Hugging Face |
| LendMeYourHands-pretrain | ninguno (solo egocéntrico) | 90.000 (preentrenamiento) | MIT | Hugging Face |

No se dispone de información sobre otros world-action models comparables (parámetros, contexto o rendimiento) en la documentación proporcionada, por lo que la comparación se limita a los checkpoints de la misma familia.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está post-entrenado específicamente para RoboTwin 2.0; su rendimiento fuera de ese entorno o de tareas de manipulación similares no está documentado.
- Sin métricas publicadas: no hay cifras de éxito ni comparaciones numéricas, lo que impide valorar su calidad objetiva frente a alternativas.
- Formato de pesos no estándar: se distribuye como `.pt` y requiere el código del autor para cargarse; no hay versiones safetensors, GGUF ni cuantizadas, lo que complica el despliegue en herramientas convencionales.
- Dependencia de estadísticas de normalización: es imprescindible usar `norm_stats.json` para que las acciones tengan la escala correcta; omitirlo produce inferencias incorrectas.
- Sesgos conocidos: no documentados; al entrenarse con datos egocéntricos y demostraciones simuladas, puede heredar sesgos de las distribuciones de esas fuentes.
- Riesgo de alucinación: en el contexto de un modelo de acción, se traduce en predicciones de estado o acciones no realistas ante situaciones fuera de distribución.
- Limitaciones de idioma: no aplica, al no ser un modelo de lenguaje; no se declaran idiomas soportados.
- Restricciones de licencia: MIT permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene revisar las licencias de los datos de preentrenamiento (OpenAoE, Gen-HumanEgo) antes de un uso comercial.
- Madurez del proyecto: repositorio con 0 descargas y 0 likes en el momento de la consulta, lo que indica poca validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kevin0002/LendMeYourHands-robotwin
- Modelo base (pretrain): https://huggingface.co/kevin0002/LendMeYourHands-pretrain
- Checkpoint LIBERO: https://huggingface.co/kevin0002/LendMeYourHands-libero
- Dataset de anotaciones egocéntricas: https://huggingface.co/datasets/kevin0002/LendMeYourHands-data
- Código: https://github.com/kevin2000A/LendMeYourHands
- Página del proyecto: https://kevin2000a.github.io/lend_me_your_hands/
