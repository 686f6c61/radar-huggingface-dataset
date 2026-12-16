# deinal/njord-baltic-models

## Resumen

Njord-Baltic models es un repositorio de checkpoints preentrenados para prediccion oceanografica regional en el mar Baltico, desarrollado por el usuario deinal en el marco del proyecto Njord (repositorio GitHub `deinal/njord`). Incluye dos familias de modelos de redes neuronales de grafos (GNN) entrenadas sobre mallas especificas del Baltico: Njord-Baltic (`graph_efm`), un GNN probabilistico de variables latentes orientado a prediccion por conjuntos (ensemble), y SeaCast (`graph_fm`), un GNN jerarquico determinista.

Ambos modelos trabajan con forzamiento lateral de un modelo oceanico global y forzamiento atmosferico, y predicen 23 variables oceanograficas (nivel del mar, hielo marino, temperatura, salinidad y velocidades a cinco profundidades) con paso temporal diario a partir de dos estados oceanicos previos. La relevancia actual radica en que ofrecen prediccion regional de alta resolucion con incertidumbre calibrada (en el caso probabilistico) usando grafos adaptados a la geometria costera del Baltico, una alternativa a los modelos numericos clasicos para aplicaciones de navegacion, gestion costera y energia offshore.

El repositorio ocupa 1,4 GB e incluye cuatro checkpoints (dos preentrenados con reanalisis y dos ajustados finamente con datos de analisis), junto con las configuraciones y los grafos preconstruidos referenciados en el repositorio de GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Graph Neural Network (GNN); Njord-Baltic: GNN probabilistico de variables latentes (`graph_efm`); SeaCast: GNN jerarquico determinista (`graph_fm`) |
| Parametros totales | no disponible (dimension oculta 256, 6 capas de procesador en `graph_efm` y 3 en `graph_fm`; dimension oculta de rejilla 128, de nodos de malla 128 y de aristas 32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada de 2 estados oceanicos previos, paso temporal diario, evaluacion autoregresiva a 4 pasos |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch en precision mixta bf16 durante entrenamiento) |
| Idiomas soportados | no aplica (modelo numerico de prediccion oceanografica, no linguistico) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | checkpoints PyTorch (`.ckpt`: `last.ckpt` y `min_val_loss.ckpt`) |

## Arquitectura y entrenamiento

Njord-Baltic (`graph_efm`) es un GNN probabilistico de variables latentes con 6 capas de procesador y dimension oculta 256 sobre la malla `baltic_cluster`. Se entrena con un esquema probabilistico en cuatro fases dentro de un mismo job de 350 epocas con scheduler coseno: 100 epocas de autoencoder (`kl_beta 0`, 1 paso), 200 epocas de ELBO a un paso (`kl_beta 0.1`), 25 epocas de ELBO desenrollado a 2 pasos y 25 epocas de ELBO desenrollado mas CRPS (`crps_weight 1e4`). El ajuste fino sobre datos de analisis usa ELBO desenrollado mas CRPS durante 400 epocas con learning rate 1e-5 y `ensemble_size 2`.

SeaCast (`graph_fm`) es un GNN jerarquico determinista con 3 capas de procesador y dimension oculta 256 sobre la malla cuadrilateral `baltic_hierarchical`. Su preentrenamiento ejecuta 150 epocas a un paso y 25 epocas con desenrollado a 2 pasos; el ajuste fino usa 200 epocas con desenrollado a 2 pasos. Ambos modelos se entrenaron con 8 nodos y precision mixta bf16, con datos de reanalisis mas ERA5 (entrenamiento 1993-2021, validacion 2022) en la fase preentrenada, y datos de analisis mas ERA5 (entrenamiento 2023, validacion enero-junio de 2024) en el ajuste fino. El ajuste fino normaliza con las estadisticas de los datastores de reanalisis para mantener la misma normalizacion que los modelos preentrenados. La evaluacion se realiza en configuracion de pronostico con 52 inicializaciones semanales a lo largo de 2024 (del 2 de enero al 24 de diciembre).

## Capacidades

- Prediccion oceanografica regional del mar Baltico con paso temporal diario a partir de dos estados previos.
- Prediccion de 23 variables: `sla` (nivel del mar), `siconc` y `sithick` (concentracion y espesor de hielo marino), y `thetao`, `so`, `uo`, `vo` (temperatura, salinidad y componentes de velocidad) a 1, 9, 28, 47 y 91 m de profundidad.
- Prediccion probabilistica por conjuntos con Njord-Baltic (`graph_efm`), con incertidumbre calibrada mediante ELBO y CRPS.
- Prediccion determinista de alta eficiencia con SeaCast (`graph_fm`) sobre malla jerarquica.
- Forzamiento lateral desde un modelo oceanico global y forzamiento atmosferico (ERA5).
- Evaluacion autoregresiva multi-paso (4 pasos en validacion).
- No dispone de capacidades linguisticas, de vision, de tool calling ni de razonamiento simbolico; es un modelo numerico de dominio especifico.

## Casos de uso

- Prediccion operativa de nivel del mar en el Baltico: Njord-Baltic puede generar ensembles diarios de `sla` con incertidumbre calibrada, util para alertas de inundacion costera en ciudades como Estocolmo, Helsinki o Gdansk.
- Gestion de rutas de navegacion invernal: la prediccion de `siconc` y `sithick` a paso diario permite estimar la extension y el espesor del hielo marino con varios dias de antelacion para planificar convoyes y rompehielos.
- Energia offshore: la prediccion de `uo` y `vo` a 1, 9, 28, 47 y 91 m alimenta modelos de corrientes para parques eolicos marinos flotantes y operaciones de instalacion.
- Acuicultura y pesca: la prediccion de `thetao` y `so` por profundidades permite anticipar condiciones termicas y de salinidad en zonas de cultivo y caladeros.
- Investigacion climatica regional: los checkpoints preentrenados sobre reanalisis (1993-2021) sirven como emulador rapido del modelo oceanico regional para experimentos de sensibilidad y downscaling.
- Asimilacion y analisis de datos: el ajuste fino sobre datos de analisis (2023) permite usar los modelos como prior en sistemas de asimilacion o para rellenar huecos en observaciones.
- Planificacion de infraestructura costera: series de `sla` y corrientes a distintas profundidades para estudios de erosion, dragado y diseno de puertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe el protocolo de evaluacion (52 inicializaciones semanales en 2024 con `data/baltic_sea_forecasts.yaml`, indice `init_time` x `lead_time`) pero no incluye metricas numericas en el extracto disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 1,4 GB e incluye cuatro checkpoints; con dimension oculta 256 y 3-6 capas de procesador, cada checkpoint individual es del orden de cientos de MB, por lo que la inferencia cabe con holgura en GPU consumer.
- GPU recomendadas: no disponible. El entrenamiento se realizo con 8 nodos y precision bf16-mixed, lo que sugiere GPUs de centro de datos (A100/H100 o similares), pero la model card no especifica el modelo de GPU.
- Cabe en GPU consumer: previsiblemente si, dado el tamano de los checkpoints, aunque no hay confirmacion en la informacion disponible.
- Opciones de despliegue: el codigo de entrenamiento e inferencia es el paquete `neural_lam` del repositorio `deinal/njord` (comando `python -m neural_lam.train_model`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de comparativas publicadas en la informacion proporcionada. Como referencia cualitativa, los modelos numericos clasicos de prediccion oceanografica regional (por ejemplo, configuraciones de NEMO o ROMS para el Baltico) y otros emuladores basados en GNN para prediccion meteorologica y oceanica (como los de la familia GraphCast o NeuralGCM) cubren tareas relacionadas, pero no se han encontrado datos comparativos en la informacion disponible.

| Modelo | Parametros | Contexto / pasos | Licencia | Disponibilidad |
|---|---|---|---|---|
| Njord-Baltic (`graph_efm`) | no disponible (6x256) | 2 estados previos, paso diario, evaluacion a 4 pasos | CC-BY-4.0 | Hugging Face `deinal/njord-baltic-models` |
| SeaCast (`graph_fm`) | no disponible (3x256) | 2 estados previos, paso diario, evaluacion a 4 pasos | CC-BY-4.0 | Hugging Face `deinal/njord-baltic-models` |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dominio muy restringido: solo cubre el mar Baltico y las 23 variables listadas; no es un modelo de proposito general.
- Dependencia de datos externos: requiere forzamiento lateral de un modelo oceanico global y forzamiento atmosferico (ERA5); sin ellos no genera predicciones.
- Dependencia de datastores zarr locales: las entradas `path` de las configuraciones MDP apuntan a almacenes zarr especificos de la maquina del autor y deben adaptarse a los datos del usuario.
- Riesgo de deriva en predicciones autoregresivas largas: la evaluacion documentada llega a 4 pasos; no hay datos sobre estabilidad mas alla.
- Sesgos y errores: no se documentan analisis de sesgo; al entrenarse con reanalisis y analisis de un periodo concreto (1993-2024), puede degradarse ante regimenes climaticos no vistos.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; no impone restricciones adicionales conocidas, pero conviene verificar los terminos de los datos de reanalisis y ERA5 subyacentes.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validacion por la comunidad ni soporte activo.
- No se proporcionan metricas de rendimiento en la informacion disponible, por lo que no es posible avalar su precision frente a modelos numericos.
- La model card esta truncada en el extracto disponible; pueden existir detalles adicionales de evaluacion no recogidos aqui.

## Enlaces

- Hugging Face: https://huggingface.co/deinal/njord-baltic-models
- Repositorio GitHub del proyecto Njord: https://github.com/deinal/njord
- Configuracion de datos y grafos: https://github.com/deinal/njord/blob/main/data/README.md
