# Eurong2/rldx2-openarm-real-retrain

## Resumen

RLDX-2 OpenArm real-retrain es una colección de políticas de robótica (visión-lenguaje-acción, VLA) desarrollada por el usuario Eurong2, publicada en Hugging Face el 17 de diciembre de 2026. Cada política parte del checkpoint *sim-only* de 60k pasos `Eurong2/rldx2-openarm-simonly` y se reentrena durante 10k pasos con batch 32 sobre 7.412 episodios simulados más los rollouts reales recogidos por el propio brazo OpenArm, lo que la convierte en un caso de estudio de adaptación sim-to-real con datos limitados (12-15 rollouts reales).

La relevancia del repositorio es metodológica: organiza en una matriz de 19 políticas las combinaciones de entrada sensorial (RGB con render del robot frente a RGB solo), tipo de ajuste (LoRA r32 o solo el DiT de acción) y tratamiento de los rollouts reales (solo vídeo, acciones propias, instrucción vacía, vídeo dado como ground truth o dinámica inversa). El repo pesa 1.908 GB y almacena los pesos en formato DCP (checkpoints distribuidos de PyTorch), no en safetensors ni GGUF.

Según la model card, la evaluación en lazo abierto real favorece los checkpoints de 1k pasos frente a los de 10k, y los entrenamientos de 10k de la tanda 12-15 vieron solo una parte de los rollouts, repetidos miles de veces seguidas por un muestreador de ventanas defectuoso que se corrigió en la tanda 12-19.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; la model card menciona un "gen-tower" con atención, un DiT de acción y un VAE, compatibles con una arquitectura VLA de difusión |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se describe como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se publican en DCP sin cuantizar) |
| Idiomas soportados | No disponible (las instrucciones se manejan como texto; no se listan idiomas) |
| Licencia | no disponible |
| Formato de pesos | DCP (.metadata + `__*_0.distcp`) |
| Tamano del repositorio | 1.908 GB |
| Entrada de politica | RGB + render del robot, o solo RGB (segundo nivel de carpeta) |
| Pasos de entrenamiento | 10k (mayoría) y 1k (tanda 12-19), batch 32 |
| Datos de entrenamiento | 7.412 episodios simulados + 12-15 rollouts reales de OpenArm |
| Pipeline en Hugging Face | robotics |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura completa, pero sí sus componentes entrenables: un «gen-tower» con capas de atención y un DiT de acción, más un VAE referenciado en el `config.yaml` de cada variante. Las dos modalidades de ajuste son LoRA de rango 32 sobre la atención del gen-tower y el DiT de acción (0,37 % de los pesos) o el ajuste exclusivo del DiT de acción con el backbone congelado y sin pérdida de vídeo. Cada política arranca del checkpoint sim-only de 60k pasos y añade a los 7.412 episodios simulados los rollouts reales de su propia política, empleando la mitad de las ventanas muestreadas.

El repositorio explora cinco tratamientos distintos de los rollouts reales: *own actions* (las ventanas entrenan vídeo y las acciones ejecutadas), *video only* (pérdida de acción anulada, al estilo VLAW), *video only con instrucción vacía* (los fallos caen en la ranura incondicional de CFG y la ruta instruida aprende solo de los éxitos de simulación), vídeo real o render dados como ground truth (prediciendo la otra modalidad y las acciones) y dinámica inversa (ambos vídeos como ground truth para predecir las acciones). La tanda 12-19 reduce el entrenamiento a 1k pasos con un muestreador de ventanas corregido, porque, según el autor, el rendimiento real en lazo abierto era mejor a 1k que a 10k en todas las variantes.

## Capacidades

- Generación de acciones robóticas para el brazo OpenArm a partir de observaciones visuales e instrucciones de texto.
- Predicción de fotogramas de vídeo (render del robot o RGB) y de acciones ejecutadas de forma conjunta, según la variante.
- Condicionamiento por instrucción en lenguaje natural, con modo de instrucción vacía para separar la ruta condicional de la incondicional (CFG).
- Entrada multimodal: RGB real más render del robot, o únicamente RGB.
- Aprendizaje de dinámica inversa en las variantes `1218_idm_dit` (acción a partir de dos secuencias de vídeo).
- Inferencia con guiado por classifier-free guidance y varios pasos de muestreo configurables (`num_steps=4`, `guidance=3.0` por defecto).
- No se documentan capacidades de tool calling, agentes, matemáticas ni multilingüismo.

## Casos de uso

- Adaptación sim-to-real con pocos datos: el repositorio sirve como receta reproducible para pasar de una política entrenada solo en simulación a una política ajustada con una docena de rollouts reales, comparando LoRA frente a DiT de acción.
- Evaluación de estrategias de tratamiento de datos reales: las 19 variantes permiten aislar el efecto de usar los rollouts como vídeo, como acciones, con instrucción vacía o como ground truth, útil para investigadores que diseñan pipelines de imitación.
- Manipulación con brazo OpenArm en laboratorio: la política servida con `rj/policy_server_openarm.py` controla el brazo a partir de cámara e instrucción, adecuada para tareas de pick-and-place reproducidas en el entorno de recogida.
- Estudio de dinámica inversa: la variante `1218_idm_dit` predice acciones a partir de dos vídeos, aplicable a la extracción de etiquetas de acción desde grabaciones existentes.
- Referencia para depuración de muestreadores de datos: la tanda 12-19 documenta cómo un muestreador de ventanas sesgado degrada el entrenamiento, caso útil para auditar pipelines propios.
- Prototipado de servidores de política en red: el script de servicio expone la política en un puerto, lo que facilita integrarla con bucle de control externo o teleoperación asistida.
- Benchmark interno de checkpoints cortos frente a largos: la observación de que 1k pasos supera a 10k en lazo abierto real sirve de guía para acotar presupuestos de reentrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo recoge una observación cualitativa: en lazo abierto real, los checkpoints de 1k pasos rindieron mejor que los de 10k en todas las variantes de la tanda 12-15.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio completo ocupa 1.908 GB, pero cada variante se descarga por carpeta independiente y el tamaño de una política individual no se indica.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: servidor propio de la política (`rj/policy_server_openarm.py` del repositorio `EuroMinyoung186/openarm-mine`), invocando DCP con PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el servidor admite `num_steps` (4 por defecto) y `guidance` (3.0 por defecto), parámetros que afectan al coste de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RLDX-2 OpenArm real-retrain | no disponible | no disponible | sin benchmarks; mejor lazo abierto a 1k que a 10k | no disponible | Hugging Face, 0 descargas |
| RLDX-2 OpenArm sim-only (`Eurong2/rldx2-openarm-simonly`) | no disponible | no disponible | punto de partida de 60k pasos del reentrenamiento | no disponible | Hugging Face |
| VLAW (enfoque citado en la model card) | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card menciona VLAW únicamente como referencia metodológica para el entrenamiento «video only» con pérdida de acción anulada; no se aportan datos comparativos de rendimiento entre ellos.

## Limitaciones y advertencias

- Corpus real muy reducido: solo 12-15 rollouts por política, lo que limita la generalización a condiciones no vistas.
- Advertencia del propio autor: en lazo abierto real, 1k pasos superó a 10k en todas las variantes, por lo que los checkpoints de 10k pueden estar sobreajustados a los pocos rollouts.
- Los entrenamientos de 10k de la tanda 12-15 vieron solo una parte de los rollouts, repetidos miles de veces seguidas, por un muestreador de ventanas defectuoso.
- Licencia no declarada: no puede asumirse uso comercial sin consultar al autor.
- Repositorio de 1.908 GB y formato DCP: la descarga y la carga requieren infraestructura de almacenamiento y PyTorch, y no hay versiones cuantizadas ni GGUF.
- Los `config.yaml` contienen rutas de clúster (checkpoint base, VAE, `OA_INDEX`), por lo que hay que reescribirlas para ejecutar fuera del entorno del autor.
- No hay información sobre sesgos, idiomas, alucinación ni evaluación cuantitativa de éxito de tareas; con 0 descargas y 0 likes, tampoco existe validación externa.
- La política está específicamente entrenada para el hardware OpenArm y sus cámaras; no se garantiza transferencia a otro brazo.

## Enlaces

- Hugging Face: https://huggingface.co/Eurong2/rldx2-openarm-real-retrain
- Checkpoint base sim-only: https://huggingface.co/Eurong2/rldx2-openarm-simonly
- Código de servicio de la política: https://github.com/EuroMinyoung186/openarm-mine
