# lsy2021/Paidex

## Resumen
Paidex es una familia de modelos vision-language-action (VLA) para manipulacion diestra desarrollada por Primotion (repositorio alojado por el usuario lsy2021 en Hugging Face). Aprende a partir de videos en primera persona de demostraciones humanas emparejados con trayectorias de mano, y utiliza "dense interaction captions" que describen la escena, lo que hace cada mano y el objetivo de cada accion para alinear lenguaje con movimiento.

El modelo resuelve la tarea de distinguir acciones distintas dentro de una misma escena y reconocer habilidades similares entre escenas distintas, un problema central en la transferencia de demostraciones humanas a robots manipuladores. Se distribuye junto con un tokenizador RVQ, codigo de preentrenamiento, postentrenamiento y refuerzo, y checkpoints especializados para cinco benchmarks de simulacion (HandsOn, DexJoCo-X, DexJoCo2, RoboCasa-GR1 y Bench2Dex), ademas de integracion para entrenamiento en robots reales.

Es relevante porque publica pesos, codigo de entrenamiento completo (incluido RL para robots reales) y evaluaciones abiertas de seguimiento de instrucciones, algo poco comun en el ambito VLA. El repo ocupa 169,3 GB y esta asociado al articulo arXiv:2612.44304.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | vision-language-action (VLA); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (model card referencia THIRD_PARTY.md) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
Paidex es una familia de modelos VLA que combina percepcion visual en primera persona, lenguaje (dense interaction captions) y generacion de acciones (trayectorias de mano). La senal de entrenamiento principal son videos de demostraciones humanas con trayectorias de mano anotadas: los captions densos describen escena, accion de cada mano y objetivo, y se alinean con el movimiento para separar acciones en la misma escena y generalizar habilidades entre escenas distintas.

El ecosistema incluye tres modelos base, un tokenizador RVQ (vectores residuales cuantizados) y checkpoints derivados para cinco benchmarks de simulacion, ademas de adaptadores de postentrenamiento. Se menciona un prior conjunto aprendido para cinematica inversa de cuerpo completo (RoboCasa-GR1) y un flujo de RL guiado por "Yuheng" para robots reales. No se detallan numero de tokens de entrenamiento, composicion del dataset completo ni uso de RLHF/DPO.

## Capacidades
- Generacion de acciones de manipulacion diestra a partir de observaciones visuales (pipeline `robotics`).
- Aprendizaje desde demostraciones humanas en video (primera persona) emparejadas con trayectorias de mano.
- Seguimiento de instrucciones en lenguaje natural, evaluado con el dataset Paidex-Instruction Following (1.000 observaciones de Apple EgoDex + 2.000 instrucciones emparejadas).
- Control de cuerpo completo en entornos simulados (RoboCasa-GR1: dos manos diestras y cintura movil).
- Adaptacion a multiples disenos de mano (DexJoCo-X cubre siete disenos).
- Postentrenamiento por fine-tuning de demostraciones y RL guiado (Yuheng) para robots reales.
- No se documentan capacidades generales de chat, codigo, matematicas, vision abierta ni tool calling fuera del ambito de robotica.

## Casos de uso
- Manipulacion diestra en laboratorio: usar los checkpoints de HandsOn/DexJoCo2 para tareas de manipulacion en simulacion antes de trasladar politicas a un robot real, aprovechando que todos los checkpoints comparten la misma interfaz de inferencia.
- Transferencia de video humano a robot: explotar las dense interaction captions para mapear demostraciones en primera persona a trayectorias de mano y reducir el coste de recopilar datos teleoperados.
- Control de torso y brazos en humanoides: emplear RoboCasa-GR1 con el prior conjunto de cinematica inversa para tareas de mesa con dos manos y cintura movil (86,17% de exito medio en 24 tareas).
- Politicas multi-mano para hardware heterogeneo: usar DexJoCo-X para entrenar politicas que generalicen a siete disenos de mano distintos.
- Postentrenamiento con refuerzo en robot real: aplicar el flujo de RL (Yuheng) y fine-tuning de demostraciones para adaptar una politica base al hardware propio.
- Evaluacion reproducible de instrucciones: utilizar Paidex-Instruction Following y el codigo de evaluacion para medir sensibilidad a cambios de objeto o de mano con la misma imagen y pose inicial.
- Investigacion academica: reutilizar el codigo de preentrenamiento y postentrenamiento para probar variantes de captions, tokenizador RVQ o funciones de recompensa.

## Benchmarks y rendimiento

| Benchmark | Metrica | Paidex |
|---|---|---|
| HandsOn Core-50 | Success rate (mayor es mejor) | 50,3% |
| DexJoCo-X Training v1 | Mean success rate en siete manos | 70,67% |
| DexJoCo2 Full (Sync, Vision) | Overall success rate | 45,52% |
| RoboCasa-GR1 Tabletop | Mean success rate en 24 tareas | 86,17% |
| Bench2Dex | Composite score | 72,32 |
| Bench2Dex (Full) | Success rate | 61,62% |

Cada benchmark utiliza un checkpoint y una configuracion dedicados con la misma interfaz de inferencia. No se han publicado comparativas directas frente a otros modelos VLA en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; el repo completo ocupa 169,3 GB, por lo que se recomienda seleccionar un unico checkpoint (HandsOn, DexJoCo-X, DexJoCo2, RoboCasa-GR1 o Bench2Dex).
- GPUs recomendadas: no disponible; por el tamano del despliegue probablemente se requieran GPUs de centro de datos (A100/H100) o similares, aunque el dato no esta publicado.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: el proyecto publica codigo de inferencia propio en el repositorio de Hugging Face y en GitHub; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.
- Entorno de simulacion: los benchmarks se ejecutan en los simuladores de cada benchmark (HandsOn, DexJoCo, RoboCasa, Bench2Dex), no como inferencia generica de texto.

## Comparativa con modelos similares
No se ha proporcionado informacion de modelos comparables, por lo que la comparativa esta no disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Paidex | no disponible | no disponible | 50,3% HandsOn / 86,17% RoboCasa-GR1 | no disponible | safetensors en HF, 169,3 GB |
| Alternativa A | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Licencia no disponible en la ficha de Hugging Face: la model card remite a THIRD_PARTY.md, por lo que el uso comercial debe revisarse antes de adoptarlo.
- Sesgos no documentados; el entrenamiento se apoya en videos humanos en primera persona y trayectorias de mano, lo que puede introducir sesgos de dominio en escena, objeto y anatomia.
- Riesgo de alucinacion: no documentado; al ser un modelo generativo de acciones, errores en la captura visual pueden propagarse a trayectos fisicamente invalidos.
- Idiomas soportados: no disponibles; las instrucciones de evaluacion estan escritas para Paidex y no se especifica cobertura multilingue.
- Longitud de contexto no especificada: no hay garantias para tareas de horizonte largo fuera de los benchmarks evaluados.
- Resultados de DexJoCo2 (45,52%) y Bench2Dex (61,62%) dejan margen significativo frente a los mejores resultados de RoboCasa-GR1 (86,17%): el rendimiento varia considerablemente segun entorno.
- Cada benchmark exige checkpoint y configuracion propios; un mismo peso no debe asumirse valido para todos los entornos.
- Repositorio grande (169,3 GB): conviene descargar solo el checkpoint necesario.
- El proyecto no esta verificado en el repositorio principal (autor lsy2021, 0 descargas, 3 likes); el repo canonico referenciado es primotion-ai/Paidex.

## Enlaces
- Hugging Face: https://huggingface.co/lsy2021/Paidex
- Repo de referencia: https://huggingface.co/primotion-ai/Paidex
- Paper (arXiv): https://arxiv.org/abs/2612.44304
- HF Paper: https://huggingface.co/papers/2612.44304
- Project page: https://primotion-ai.github.io/Paidex/
- PDF: https://primotion-ai.github.io/Paidex/Paidex.pdf
- GitHub: https://github.com/primotion-ai/Paidex
- Dataset Paidex-Human100K-Dense: https://huggingface.co/primotion-ai/Paidex/tree/main/datasets/Paidex-Human100K-Dense
- Dataset Paidex-Instruction-Following: https://huggingface.co/primotion-ai/Paidex/tree/main/datasets/Paidex-Instruction-Following
- Licencias de terceros: https://huggingface.co/primotion-ai/Paidex/blob/main/THIRD_PARTY.md
- Postentrenamiento RoboCasa-GR1: https://github.com/primotion-ai/Paidex/blob/main/posttrain/README.md#robocasa-gr1
- Postentrenamiento DexJoCo2: https://github.com/primotion-ai/Paidex/blob/main/posttrain/README.md#dexjoco2
- Adaptador de robot real: https://huggingface.co/primotion-ai/Paidex/blob/main/posttrain/adapters/robot/README.md
- Codigo de preentrenamiento: https://huggingface.co/primotion-ai/Paidex/tree/main/pretrain
- Apple EgoDex: https://github.com/apple-aiml-research/ml-egodex
