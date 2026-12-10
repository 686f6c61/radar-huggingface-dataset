# ma-wam/MA-WAM

## Resumen

MA-WAM es un conjunto de checkpoints de modelos del mundo (world models) para aprendizaje por refuerzo multiagente (multi-agent reinforcement learning, MARL) en entornos de simulación. Lo desarrolla el equipo de ma-wam, con Guowei Zou (Universidad Sun Yat-sen) como mantenedor, y se publica bajo el identificador arXiv:2609.31281. El repositorio agrupa 30 checkpoints en formato PyTorch original distribuidos entre tres familias de entornos: MPE (Multi-Agent Particle Environment), SMAC (StarCraft Multi-Agent Challenge) y MAMuJoCo.

El problema que aborda es el entrenamiento offline de políticas multiagente cuando no se dispone de acceso al entorno en tiempo real: los world models permiten modelar la dinámica y generar trayectorias sintéticas para el aprendizaje. El modelo se apoya en la arquitectura CoFlow como backbone compartido de política, aunque los pesos de política no se duplican en este repositorio y deben obtenerse del bundle CoFlow-checkpoints.

La relevancia actual viene de que el repositorio preserva los ficheros originales con verificación de integridad mediante `MANIFEST.json` (ruta, tamaño y SHA256 de cada fichero), lo que facilita la reproducibilidad en investigación de MARL offline. El tamaño del repositorio es de 8,4 GB y el paquete debe descomprimirse (`MA-WAM-weights.zip`) antes de su uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos del mundo sobre backbone CoFlow (detalles no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica: no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch en precision original) |
| Idiomas soportados | en (segun metadatos; el modelo no procesa lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | Checkpoints PyTorch (`.zip` con ficheros originales + `MANIFEST.json`) |

## Arquitectura y entrenamiento

La información disponible indica que MA-WAM se compone de 30 checkpoints de world models repartidos entre MPE, SMAC y MAMuJoCo, y que la política subyacente se apoya en la arquitectura CoFlow, publicada de forma separada en el repositorio CoFlow-checkpoints. El repositorio no incluye la colección completa de modelos de ablación ni todas las semillas de entrenamiento de políticas; es un bundle del componente principal.

No se detallan en la información proporcionada el número de tokens o pasos de entrenamiento, la composición de los datasets (que se remiten a CoFlow-datasets) ni si se emplearon técnicas de RLHF o DPO, algo que en cualquier caso no aplica a este tipo de modelos de dinámica para RL. Tampoco se especifican innovaciones técnicas concretas más allá del uso del backbone CoFlow y del entrenamiento offline multiagente. Para cargar los checkpoints es necesario usar la arquitectura y las dimensiones de entorno correspondientes del código del proyecto.

## Capacidades

- Modelado de dinámica multiagente en entornos MPE, SMAC y MAMuJoCo.
- Generación de trayectorias sintéticas para entrenamiento offline de políticas.
- Soporte de aprendizaje por refuerzo offline (offline RL) sobre datos previamente recogidos.
- Entrenamiento y evaluación de políticas multiagente en escenarios de cooperación y competición.
- Integración con el backbone de política CoFlow cuando coinciden variante, tarea, calidad, semilla y paso.
- Verificación de integridad de los pesos mediante hashes SHA256 en `MANIFEST.json`.
- No dispone de tool calling, function calling, capacidades de agente conversacional, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en MARL offline: cargar los checkpoints de MPE para reproducir experimentos de coordinación multiagente sin necesidad de interactuar con el entorno en tiempo real.
- Benchmarking de algoritmos de RL offline: usar los 30 checkpoints como referencia fija y comparar nuevas políticas contra ellos en SMAC y MAMuJoCo.
- Generación de datos sintéticos: emplear los world models para simular transiciones y aumentar el volumen de trayectorias disponibles para entrenar políticas con pocos datos reales.
- Estudio de transferencia entre entornos: evaluar cómo se comporta un world model entrenado en MPE al aplicarse a variantes de SMAC con dimensiones compatibles.
- Reproducibilidad de publicaciones: el `MANIFEST.json` con SHA256 permite verificar que los pesos usados en un artículo coinciden exactamente con los publicados.
- Desarrollo de entornos simulados para robótica multiagente: MAMuJoCo proporciona escenarios de control continuo útiles para probar controladores coordinados antes de desplegarlos en simuladores físicos.
- Docencia y formación: servir de material de partida para cursos de RL multiagente con checkpoints ya entrenados y verificables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio pesa 8,4 GB comprimido, pero el tamaño individual de cada checkpoint no se detalla; se recomienda consultar `MANIFEST.json` tras la descarga.
- GPU recomendadas: no disponibles. Al tratarse de checkpoints PyTorch de modelos de dinámica de tamaño moderado, es plausible que quepan en GPUs de consumo, pero no hay datos confirmados.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: carga directa con PyTorch usando el código del proyecto (github.com/ma-wam/MA-WAM). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entornos | Parametros | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MA-WAM | World models MARL offline | MPE, SMAC, MAMuJoCo | no disponible | no disponible | Hugging Face (30 checkpoints) |
| CoFlow-checkpoints | Backbone de politica MARL | Tareas CoFlow | no disponible | no disponible | Hugging Face |
| Alternativas MARL offline | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El repositorio no incluye los pesos de política; es necesario obtenerlos por separado de CoFlow-checkpoints, y la coincidencia de pasos de checkpoint no garantiza pesos idénticos.
- No se incluyen todos los modelos de ablación ni todas las semillas de entrenamiento, lo que limita la reproducibilidad completa de los experimentos originales.
- Los datasets no están alojados en este repositorio y deben descargarse de CoFlow-datasets.
- La licencia no está especificada, por lo que no se puede confirmar el uso comercial; conviene contactar con el mantenedor antes de cualquier despliegue productivo.
- Es imprescindible usar la arquitectura y las dimensiones de entorno correctas del código del proyecto para cargar los checkpoints; una configuración incorrecta provocará errores de carga.
- El modelo está orientado exclusivamente a entornos de simulación de investigación; no es un modelo de lenguaje y no debe evaluarse con métricas tipo MMLU o HumanEval.
- No hay información sobre sesgos, alucinación o robustez fuera de distribución en los entornos simulados.
- El paquete debe descomprimirse antes de su uso y verificarse contra `MANIFEST.json` para descartar corrupción en la descarga.

## Enlaces

- Hugging Face: https://huggingface.co/ma-wam/MA-WAM
- Paper (arXiv:2609.31281): https://arxiv.org/abs/2609.31281
- Página del proyecto: https://ma-wam.github.io/
- Código: https://github.com/ma-wam/MA-WAM
- Checkpoints CoFlow: https://huggingface.co/coflow-project/CoFlow-checkpoints
- Datasets CoFlow: https://huggingface.co/datasets/coflow-project/CoFlow-datasets
- Instrucciones de datos CoFlow: https://github.com/Guowei-Zou/coflow-release#datasets
- Mantenedor (Guowei Zou): https://huggingface.co/Guowei-Zou
