# KUAN-HSUN/IOL_dev

## Resumen

IOL (Inference of Objectives from Language, segun la nomenclatura implicita del repositorio) es un modelo de aprendizaje por refuerzo para control de un humanoide con 69 grados de libertad en el entorno HumEnv. Lo desarrolla el usuario KUAN-HSUN y se distribuye como un repositorio de Hugging Face de 0,2 GB con pesos en PyTorch y TorchScript, orientado a la tarea de inferir una funcion de recompensa a partir de muestras y derivar una politica de control.

El flujo descrito en la model card es: muestras de recompensa, una rama (Branch), un codigo de tarea fijo, un actor y 69 controles del humanoide. El informe de evaluacion asociado cubre las tareas de composicion de HumEnv 54 y 672, con recompensas de tres vias excluidas del entrenamiento de IOL. El control del brazo recibio supervision adicional a partir de objetivos fisicos en trayectorias de dos habilidades.

El modelo no es un modelo de lenguaje: es un checkpoint de politica para aprendizaje por refuerzo, por lo que las secciones habituales de contexto, idiomas y cuantizacion no aplican y se marcan como no disponibles. Su relevancia es la de un artefacto de investigacion reproducible para experimentos de inferencia de recompensas en robtica humanoide.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de aprendizaje por refuerzo (actor-critico con TD3 multi-tarea y modulo de inferencia de recompensa con "reward probes", rama y actor) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (.pt) y TorchScript (.pt) |
| Tarea | Reinforcement learning (HumEnv, control humanoide de 69 dimensiones) |
| Tamano del repositorio | 0,2 GB |
| Framework | PyTorch |

## Arquitectura y entrenamiento

La arquitectura combina un modulo de inferencia de recompensa ("reward probes"), una rama de decision y un actor que produce 69 senales de control para un humanoide. El entrenamiento principal es de aprendizaje por refuerzo: se menciona IOL entrenado con recompensas de tres vias mantenidas fuera del conjunto de entrenamiento, y un agente Multi-Task TD3 entrenado directamente sobre las tareas de prueba personalizadas. El informe de evaluacion indica que Multi-Task TD3 alcanza 30 millones de pasos de entorno y que FB-CPR (con datos propios) alcanza 2,1 millones de pasos de entorno.

El control del brazo recibio supervision adicional a partir de objetivos fisicos en trayectorias de dos habilidades. El checkpoint `complete/trunk.pt` corresponde al critico final de entrenamiento antes de la calibracion de gestos y solo se necesita para inspeccionar el critico. La evaluacion de TD3 usa `train.pt` y `td3/goals.pt` del dataset; la de FB-CPR usa los bancos de demostracion nativos y emparejados. No se detalla la composicion del dataset, el numero total de transiciones ni si hubo tecnicas de RLHF o DPO (no aplicables a este dominio).

## Capacidades

- Control de un humanoide con 69 salidas de control continuas en el entorno HumEnv.
- Inferencia de funciones de recompensa a partir de muestras de recompensa ("reward samples") mediante el modulo Branch.
- Generacion de codigo de tarea fijo para condicionar el actor.
- Ejecucion de tareas de composicion de HumEnv 54 y 672.
- Politica exportada como TorchScript (`student_all.pt`) con reward probes, Branch y Actor empaquetados.
- Control de brazo con supervision adicional sobre objetivos fisicos.
- No soporta tool calling, agentes de texto ni capacidades multilingues: no es un modelo de lenguaje.
- No dispone de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Experimentacion academica en inferencia de recompensas: reproducir los resultados del informe de evaluacion sobre HumEnv 54 y 672 usando los checkpoints y el dataset publicados.
- Comparacion de algoritmos de RL: usar los checkpoints de IOL, Multi-Task TD3 (30M pasos) y FB-CPR (2,1M pasos) como lineas base en el mismo entorno para medir eficiencia de muestras.
- Investigacion en control de manipulacion con brazos: aprovechar la supervision adicional en objetivos fisicos para estudiar transferencia a trayectorias de dos habilidades.
- Validacion offline de criticos: cargar `complete/trunk.pt` para inspeccionar el critico previo a la calibracion de gestos y diagnosticar el proceso de entrenamiento.
- Despliegue como politica TorchScript en pipelines de simulacion: `student_all.pt` se carga directamente sin reconstruir el grafo en Python, lo que simplifica la integracion en simuladores de HumEnv.
- Generacion de datos sinteticos de recompensa: usar el banco Single-Task TD3 del dataset para construir nuevos conjuntos de recompensas y entrenar agentes derivados.
- Referencia para investigacion en robtica humanoide: comparar el rendimiento de politicas con 69 grados de libertad frente a alternativas mas simples.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a un informe de evaluacion externo (`DOCUMENT.md` en el repositorio `syun413/IOL_dev`) que cubre HumEnv 54 y 672, pero los valores numericos no se incluian en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,2 GB, lo que sugiere un checkpoint pequeno, pero no se especifica el consumo de memoria de la politica.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada. Un checkpoint de 0,2 GB en PyTorch es probablemente ejecutable en GPU de consumo, pero no hay datos oficiales de VRAM ni de latencia.
- Entrenamiento: el informe de evaluacion menciona 30 millones de pasos de entorno (Multi-Task TD3) y 2,1 millones (FB-CPR), lo que implica simulacion masiva de HumEnv; no se indica el hardware empleado.
- Opciones de despliegue: carga directa mediante PyTorch o TorchScript; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a politicas de RL).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Entorno | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IOL (KUAN-HSUN) | Politica RL + inferencia de recompensa | no disponible | HumEnv (69 controles) | no disponible | Hugging Face (KUAN-HSUN/IOL_dev) |
| FB-CPR-S | Politica RL | no disponible | HumEnv | no disponible | Distribucion separada |
| FB-CPR-M | Politica RL | no disponible | HumEnv | no disponible | Distribucion separada |
| Multi-Task TD3 | Linea base RL | no disponible | HumEnv | no disponible | Incluido en el repositorio (actor_0030000000.pt) |

## Limitaciones y advertencias

- Licencia no disponible: no puede asumirse uso comercial; es necesario contactar con el autor antes de cualquier despliegue productivo.
- Es un artefacto de investigacion con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion externa ni soporte.
- No se publican resultados numericos de benchmarks en la model card, solo una referencia a un informe externo.
- No es un modelo de lenguaje: no dispone de capacidades de texto, codigo general, tool calling ni agentes conversacionales.
- El dominio es especifico de HumEnv y de un humanoide de 69 controles; no hay evidencia de generalizacion fuera de ese entorno.
- Riesgo de alucinacion no aplicable en el sentido habitual, pero si existe riesgo de politicas que sobreajustan a las recompensas de entrenamiento si se usa fuera de la distribucion de tareas.
- El checkpoint `complete/trunk.pt` es un critico intermedio previo a la calibracion de gestos y no debe usarse como politica final.
- No hay informacion sobre composicion del dataset, sesgos ni limitaciones de contexto.
- Fecha de publicacion muy reciente (2027-01-01), lo que limita la validacion comunitaria.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/KUAN-HSUN/IOL_dev
- Dataset asociado: https://huggingface.co/datasets/KUAN-HSUN/IOL_dev
- Informe de evaluacion: https://github.com/syun413/IOL_dev/blob/9af8468f0659657903ca470fdd008e738a2b43a6/results/final/DOCUMENT.md
