# dancher00/WasserMan-models

## Resumen

WasserMan-models es un repositorio de checkpoints publicado por dancher00 que acompaña al benchmark WasserMan, el primer benchmark de simulación multitarea centrado en el aprendizaje de políticas visuomotoras para manipular mecanismos articulados bajo el agua. El repositorio no contiene un modelo generativo de lenguaje al uso, sino 69 checkpoints de políticas robóticas entrenadas mediante imitación (behavioral cloning) para seis tareas de manipulación submarina.

La colección incluye 54 modelos ACT, Diffusion Policy (DP) y chunked-BC para la comparativa principal de seis tareas (`wm-open-v2-20260929`), seis modelos DP adicionales con interfaz de efector final para PushSlider y PullLever, y nueve modelos SmolVLA para PressButton, PushSlider y PullLever. Se conservan las tres semillas de entrenamiento (17, 43 y 101), incluidas las políticas fallidas y con éxito cero, lo que facilita la reproducibilidad y el análisis de varianza.

El payload de checkpoints ocupa 22,98 GiB y usa el perfil de activos `open-procedural-v1`. Los pesos son checkpoints nativos de PyTorch (archivos `final.pt`) que deben cargarse con los runtime loaders del proyecto, no mediante `AutoModel` de Transformers. El repositorio es relevante ahora porque publica íntegramente las políticas finales y los registros de resultados del paper asociado (arXiv:2610.04536), algo poco habitual en benchmarks de robótica submarina.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Políticas visuomotoras: ACT, Diffusion Policy (DP), chunked-BC y SmolVLA (deltas de parámetros sobre `lerobot/smolvla_base`) |
| Parametros totales | No disponible de forma agregada; los deltas SmolVLA tienen 99.880.992 elementos por checkpoint |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (políticas de control, no modelos de lenguaje) |
| Tipos de cuantizacion | No disponible; se publican checkpoints nativos PyTorch sin cuantizar |
| Idiomas soportados | Inglés (etiqueta `en` del repositorio) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoints PyTorch (`final.pt`) con configuración y estadísticas embebidas; deltas para SmolVLA |

## Arquitectura y entrenamiento

El repositorio agrupa cuatro familias de políticas de imitación entrenadas con behavioral cloning sobre demostraciones del simulador WasserMan. ACT y chunked-BC son políticas tipo transformer con predicción de secuencias de acciones; Diffusion Policy modela la distribución de acciones mediante difusión condicionada en observaciones; SmolVLA se reconstruye aplicando deltas de parámetros entrenables sobre la revisión fijada de `lerobot/smolvla_base` y el tokenizador/configuración de `HuggingFaceTB/SmolVLM2-500M-Video-Instruct`. Cada checkpoint incluye estadísticas de normalización de estado/acción (en ACT, BC y SmolVLA) o normalizadores dentro del state dict (en DP).

El entrenamiento se realizó con tres semillas independientes (17, 43 y 101) y se conservan todos los checkpoints, incluidos los de éxito cero, junto con los registros de configuración, finalización y pérdida de entrenamiento. Los modelos usan el perfil de activos `open-procedural-v1` y requieren preservar la transformación de imagen específica de tarea, el reloj, el historial de observaciones y la interfaz de acción del runtime; un archivo de pesos por sí solo no define el contrato observación/acción correcto. Los checkpoints SmolVLA originales no incluyen estado de reanudación del optimizador.

## Capacidades

- Control visuomotor para manipulación de mecanismos articulados en simulación submarina (PressButton, PushSlider, PullLever y otras tareas del benchmark).
- Predicción de acciones por chunking (ACT, chunked-BC) y por difusión (DP).
- Políticas multimodales con entrada visual y de estado para SmolVLA.
- Evaluación reproducible en el simulador público con protocolos de resets ordenados (30 resets de test en el protocolo primario).
- Interfaz de efector final (EE) en seis modelos DP adicionales para estudios de interfaz.
- No dispone de tool calling, agentes, razonamiento multietapa ni capacidades de lenguaje generativo.

## Casos de uso

- Investigación en aprendizaje por imitación submarino: usar los 54 checkpoints ACT/DP/chunked-BC para reproducir la comparativa primaria de seis tareas y analizar varianza entre semillas 17, 43 y 101.
- Estudio de métodos de difusión en robótica: los checkpoints DP permiten comparar directamente Diffusion Policy frente a ACT y chunked-BC bajo el mismo contrato de observación y horizonte de ejecución.
- Análisis de fallos y políticas de éxito cero: al conservarse todos los checkpoints, es posible estudiar modos de fallo y estabilidad del entrenamiento por semilla.
- Evaluación de interfaces efector final: los seis modelos DP adicionales para PushSlider y PullLever sirven para protocolos de estudio de interfaz con resets emparejados.
- Benchmarking de SmolVLA en manipulación: los nueve modelos SmolVLA permiten evaluar políticas VLA sobre tareas de pulsación y deslizamiento con deltas reconstruidos desde `smolvla_base`.
- Reproducción de resultados del paper: los CSV por episodio y los resúmenes de resultados permiten verificar las cifras publicadas en arXiv:2610.04536.
- Desarrollo de pipelines de evaluación en simulación: el runtime público con `run_policy.py` permite cargas acotadas (`--purpose development`) para validar integración antes de lanzar cohortes completas.

## Benchmarks y rendimiento

Resultados primarios registrados (porcentaje de éxito, media ± desviación estándar muestral entre tres entrenamientos independientes, cada uno evaluado sobre 30 resets ordenados en el protocolo primario):

| Tarea | ACT | DP | Chunked BC |
|---|---:|---:|---:|
| PressButton | 45,6 ± 5,1 | 60,0 ± 12,0 | No disponible en el extracto |

No se han publicado en la información disponible resultados completos para el resto de tareas ni para los modelos SmolVLA.

## Requisitos de hardware

- El payload completo ocupa 22,98 GiB; la descarga selectiva por modelo mediante `tools/download_model.py` reduce el espacio necesario.
- VRAM estimada para inferencia: no disponible de forma explícita; depende de la familia (ACT/BC/DP/SmolVLA) y del tamaño del lote.
- GPU recomendadas: no disponible; los checkpoints son PyTorch y pueden ejecutarse en CPU o GPU, pero el runtime de simulación no especifica requisitos de GPU en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: runtime público de WasserMan (commit `1c3b3108d31f46cb7fa2df9c6f5bded496144bda`) con `tools/run_policy.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Familia | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WasserMan-models (ACT/DP/BC/SmolVLA) | Políticas visuomotoras de imitación | No disponible agregado; deltas SmolVLA de 99.880.992 elementos | No aplica | Apache 2.0 | Hugging Face (dancher00/WasserMan-models) |
| lerobot/smolvla_base | VLA base para imitación | No disponible en la información | No disponible | No disponible en la información | Hugging Face (revisión fijada `d9f33c94...`) |
| Modelos de WasserMan simulation studies | Políticas con historial de observación y mezcla de trayectorias | No disponible | No aplica | No disponible en la información | Hugging Face (dancher00/WasserMan-Review-v3) |

No se dispone de comparativas con otros benchmarks de manipulación submarina en la información proporcionada.

## Limitaciones y advertencias

- Los pesos son checkpoints nativos PyTorch; no deben cargarse con `AutoModel` de Transformers, sino con los runtime loaders del proyecto.
- Un archivo de pesos no define el contrato observación/acción: es obligatorio preservar la transformación de imagen, el reloj, el historial y la interfaz de acción del runtime.
- Los modelos SmolVLA son deltas de parámetros y requieren reconstrucción desde `lerobot/smolvla_base` y el tokenizador de `SmolVLM2-500M-Video-Instruct` en revisiones fijadas.
- Las configuraciones SmolVLA originales heredan campos de plantilla de ACT; los recuentos reales de parámetros están en los archivos de procedencia.
- Los checkpoints no incluyen estado de reanudación del optimizador.
- Los archivos completos de rollouts en bucle cerrado no se incluyen en esta release de Hugging Face.
- Los seis modelos EE adicionales son políticas de estudio de interfaz y no deben tratarse como modelos primarios adicionales.
- Se conservan políticas fallidas y de éxito cero; no deben usarse como referencia de rendimiento sin filtrar.
- El ejemplo acotado con `--purpose development` verifica carga y stepping, pero no mide éxito de tarea.
- Licencia Apache 2.0: uso comercial permitido con atribución; verificar términos del runtime y de las dependencias fijadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dancher00/WasserMan-models
- Sitio del proyecto: https://dancher00.github.io/wasserman/
- Documentación de instalación del runtime: https://dancher00.github.io/wasserman/docs/installation/
- Código: https://github.com/dancher00/wasserman
- Paper: https://arxiv.org/abs/2610.04536
- Dataset de demostraciones: https://huggingface.co/datasets/dancher00/WasserMan
- Modelos de estudios de simulación: https://huggingface.co/datasets/dancher00/WasserMan-Review-v3/tree/main/models
