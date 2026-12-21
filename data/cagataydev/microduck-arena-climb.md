# cagataydev/microduck-arena-climb

## Resumen

`cagataydev/microduck-arena-climb` es una política de control aprendida (policy) para el robot simulado MicroDuck, publicada por el usuario cagataydev como participación en la competición MicroDuck Arena de Pollen Robotics. El modelo parte de la política `cagataydev/microduck-024-runway-model` y la adapta a la prueba "Hill Climb 1.5 m", en la que el robot debe subir una pendiente de ocho grados con una consigna de avance estable.

No es un modelo de lenguaje: se trata de un controlador de red neuronal exportado a ONNX que mapea 61 entradas de observación del simulador a 14 articulaciones. El exportador adapta el controlador original de 65 entradas y 15 salidas, fijando el pico en posición cerrada y estacionaria y eliminando su acción; la red entrenada permanece congelada.

Su relevancia es acotada pero concreta: documenta un resultado oficial reproducible en el banco de pruebas de la Arena (28,862 s de media y 3/5 llegadas) y sirve como referencia de cómo adaptar una política entrenada para un conjunto de comandos a otro distinto sin reentrenar. El repositorio es de tamaño 0.0 GB según Hugging Face y no declara licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (policy) exportada a ONNX; arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelo de control robótico) |
| Tipos de cuantizacion | no disponible (se distribuye un único `policy.onnx`) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) |
| Entradas / salidas | 61 entradas, 14 articulaciones de salida (adaptadas desde 65/15) |
| Modelo base | `cagataydev/microduck-024-runway-model` |
| Pipeline | robotics |
| Libreria | microduck |
| Tamano del repo | 0.0 GB |

## Arquitectura y entrenamiento

La información disponible no describe la topología interna de la red (capas, número de parámetros ni función de activación). Lo que sí se documenta es el proceso de adaptación: el controlador original de 65 entradas y 15 salidas se transforma mediante `arena_export.py` en uno de 61 entradas y 14 articulaciones. El exportador fija el pico (beak) en una posición cerrada y estacionaria y elimina su acción; los 13 valores de comando restantes provienen de la Arena. La red entrenada no se modifica durante este proceso.

La política resultante utiliza el stack de control y la marcha entrenada de Pollen Robotics (`pollen-robotics/microduck-training`). El modelo base es una política de "runway" con giros; esta variante recibe una consigna de subida constante sin los giros del circuito original. No se dispone de datos sobre el número de tokens, la composición del dataset, ni sobre si hubo técnicas de ajuste por refuerzo o preferencias, dado que no es un modelo de lenguaje.

## Capacidades

- Control de locomoción bípeda simulada del robot MicroDuck sobre una pendiente de ocho grados.
- Seguimiento de una consigna de velocidad de avance (0,76 m/s en la prueba local).
- Adaptación de una política entrenada para un conjunto de comandos a otro (61 entradas / 14 articulaciones) sin reentrenamiento.
- Ejecución en el simulador MicroDuck Arena mediante el comando `arena score`.
- Exportación a ONNX para inferencia en el servidor de la Arena.
- No soporta generación de texto, razonamiento, código, visión, tool calling, agentes ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Evaluación reproducible de políticas en competición: el repositorio incluye `result.json`, `local.json` y el comando `uv run arena score policy.onnx --event hill-climb-1m5` para replicar la puntuación oficial en un checkout de la Arena.
- Estudio de transferencia de comandos entre entornos: sirve como ejemplo documentado de cómo adaptar una política de 65/15 a 61/14 fijando una articulación y eliminando su acción.
- Referencia para el desarrollo de controladores de locomoción en simulación: la política puede compararse con otras entradas de la Arena para medir el efecto de la pendiente frente al circuito con giros.
- Análisis de robustez en condiciones de fallo: el resultado oficial registra un fallo y un timeout, lo que permite estudiar el comportamiento de la política ante perturbaciones.
- Integración en pipelines de simulación con ONNX Runtime: el formato ONNX permite cargar el controlador en entornos de simulación compatibles sin depender de PyTorch.
- Docencia y experimentación en robótica simulada: el repositorio incluye vídeo de repetición (`replay.mp4`), póster y manifiesto (`manifest.json`) para inspeccionar el comportamiento paso a paso.
- No debe emplearse para controlar un robot físico: la propia model card lo desaconseja explícitamente.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Hill Climb 1.5 m (oficial, Arena) | 28,862 s de media · 3/5 llegadas |
| Inicio 1 | 8,055 s |
| Inicio 2 | Fallo |
| Inicio 3 | 8,160 s |
| Inicio 4 | 8,095 s |
| Inicio 5 | Timeout |
| Ensayo local (5 inicios, 0,76 m/s) | 18,630 s de media · 4/5 llegadas |

Las tres llegadas oficiales difieren en solo 0,105 s. La media oficial incluye una penalización de 60 s por cada inicio no completado (un fallo y un timeout). No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0.0 GB y el artefacto es un único `policy.onnx` de tamaño no especificado, por lo que la inferencia es previsiblemente ligera en CPU.
- GPU recomendadas: no disponible; no se documenta ningún requisito de GPU.
- Compatibilidad con GPU de consumo: no disponible; el formato ONNX permite ejecución en CPU y en GPU compatibles con ONNX Runtime, pero no se confirma.
- Opciones de despliegue: ONNX Runtime y el comando `uv run arena score policy.onnx --event hill-climb-1m5` dentro del checkout de la Arena. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; los tiempos publicados (8,055 s a 8,160 s por llegada) son tiempos de recorrido de la prueba, no métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Entradas / salidas | Resultado en Hill Climb 1.5 m | Licencia |
|---|---|---|---|---|
| `cagataydev/microduck-arena-climb` | Política ONNX (derivada) | 61 / 14 | 28,862 s · 3/5 (oficial) | no disponible |
| `cagataydev/microduck-024-runway-model` | Política base (runway) | 65 / 15 | no disponible | no disponible |
| Otras entradas de MicroDuck Arena | Políticas de simulación | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento frente a otras políticas de la Arena en la información proporcionada.

## Limitaciones y advertencias

- Uso exclusivamente en simulación: la model card indica explícitamente que no debe emplearse para controlar un robot físico.
- Los comandos de la competición difieren de la rutina original del panel de control, por lo que el comportamiento fuera del evento no está garantizado.
- Resultado oficial con 3/5 llegadas: un fallo y un timeout penalizan la media en 60 s cada uno, lo que indica fragilidad ante determinados inicios.
- Diferencias de hardware y numéricas pueden alterar el resultado entre el servidor oficial y la ejecución local (18,630 s local frente a 28,862 s oficial).
- Licencia no declarada: no se especifican condiciones de uso comercial ni de redistribución.
- Sin información sobre sesgos, alucinación o cobertura idiomática, por no tratarse de un modelo de lenguaje.
- El repositorio no documenta la arquitectura interna ni el número de parámetros, lo que dificulta estimar coste de inferencia o reproducir el entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/cagataydev/microduck-arena-climb
- Modelo base: https://huggingface.co/cagataydev/microduck-024-runway-model
- Revisión original de la política base: https://huggingface.co/cagataydev/microduck-024-runway-model/tree/4f162e13369c15732b5689ce4c4b2bea5dd07b60
- Arena (Space): https://pollen-robotics-microduck-arena.hf.space
- Repetición en la Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena#/r/01MAB55CBXK3XBKDGVAT8B
- Checkout de la Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena/tree/a49419a8911052d75628072a38fd3acf1b37abeb
- Stack de entrenamiento de Pollen Robotics: https://huggingface.co/pollen-robotics/microduck-training
- Artefactos del repositorio: `policy.onnx`, `manifest.json`, `replay.mp4`, `poster.png`, `result.json`, `local.json`, `arena_export.py`, `source.json` (rutas relativas al repositorio de Hugging Face)
