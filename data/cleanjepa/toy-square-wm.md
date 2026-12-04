# CleanJepa/toy-square-wm

## Resumen

CleanJepa/toy-square-wm es una colección de modelos del mundo (world models) de tipo JEPA entrenados sobre el entorno sintético CleanJepa toy square: un mundo mínimo compuesto por fotogramas de 16x16 píxeles con un único cuadrado que se desplaza mediante acciones 2-D. Cada modelo codifica un fotograma en un vector latente de 64 dimensiones, predice el siguiente latente a partir de la acción y planifica buscando las acciones cuyo latente predicho se aproxima al de un fotograma objetivo. El autor es CleanJepa, y el modelo se distribuye bajo licencia MIT con pesos en formato PyTorch.

El interés de esta publicación no reside en sus capacidades de propósito general —no es un modelo de lenguaje— sino en su valor como banco de pruebas reproducible para investigar representaciones latentes, regularizadores y planificación en el espacio latente. Incluye tres variantes de método (LpWM con regularizador RDMReg, LeWM con SIGReg y un world model VICReg), cada una con tres semillas, y resultados de éxito de planificación medidos con un solver CEM.

Los modelos son deliberadamente pequeños: cada fichero pesa unos 6 MB, comparten una arquitectura ViT con parches de 4x4, 4 capas y 4 cabezas, y pueden cargarse y planificar en la CPU de un portátil o en una GPU Apple Silicon mediante MPS. No soportan reanudación del entrenamiento y no están pensados para tareas fuera de su dominio sintético.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT encoder (patch 4, 4 capas, 4 cabezas) con latente CLS + predictor autorregresivo (2 capas, 4 cabezas) |
| Parametros totales | no disponible (cada fichero pesa aproximadamente 6 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (historial de 3 fotogramas de 16x16) |
| Tipos de cuantizacion | no disponible (pesos PyTorch en punto flotante, entrenados con bf16 autocast) |
| Idiomas soportados | no aplica (modelo del mundo sobre píxeles, no procesa lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`) |
| Dimension latente | 64 |
| Acciones | 2-D |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

La arquitectura es común a las nueve variantes. Un encoder ViT con parches de 4x4, 4 capas y 4 cabezas procesa cada fotograma de 16x16 y produce un latente CLS de 64 dimensiones. Un predictor autorregresivo de 2 capas y 4 cabezas recibe el historial de 3 fotogramas junto con la acción 2-D y predice el siguiente latente. La planificación se realiza en el espacio latente: un solver CEM (cross-entropy method) busca secuencias de acciones cuyo latente predicho se acerque al del fotograma objetivo.

Los datos provienen del generador del dataset CleanJepa/toy-square, con 2000 episodios y semilla de datos 0. El entrenamiento se realizó durante 30 épocas con autocast en bf16 sobre una NVIDIA H200, usando el commit `219011c` de CleanJepa. Las tres variantes se diferencian por el regularizador aplicado a la representación latente: LpWM usa RDMReg (Rectified LpJEPA con p = 1), LeWM usa SIGReg (LeJEPA) y la tercera usa VICReg. Los pesos se exportaron con `cleanjepa.export_world_model`, incluyendo argumentos de entrenamiento, estadísticas de acciones, procedencia y huella del dataset, pero sin estado del optimizador, por lo que no permiten reanudar el entrenamiento. Las rutas absolutas de la máquina de entrenamiento se reescribieron a `runs/toy_bench/...` sin modificar los pesos.

## Capacidades

- Codificación de fotogramas de 16x16 en latentes de 64 dimensiones.
- Predicción del siguiente latente condicionada por acciones 2-D.
- Planificación en espacio latente mediante búsqueda con CEM (horizonte 3, 300 muestras, top-k 30 en el ejemplo de la model card).
- Tres métodos de regularización comparables (LpWM/RDMReg, LeWM/SIGReg, VICReg) con tres semillas cada uno para análisis de varianza.
- Ejecución en CPU de portátil o GPU Apple Silicon (MPS), con selección automática de dispositivo (CUDA, luego MPS, luego CPU).
- Carga mediante `cleanjepa.load_world_model`, que devuelve modelo, configuración y estadísticas de acciones.
- No soporta tool calling, agentes, multilingüismo, visión natural, audio ni generación de texto.

## Casos de uso

- Investigación en representaciones latentes: comparar el efecto de distintos regularizadores (RDMReg, SIGReg, VICReg) sobre la calidad de la planificación con un protocolo idéntico y tres semillas por método.
- Reproducción de experimentos: el repositorio incluye pesos, argumentos de entrenamiento y huella del dataset, lo que permite auditar y reproducir los resultados del benchmark de referencia.
- Docencia y divulgación: el entorno toy square es lo bastante pequeño para explicar world models, planificación en espacio latente y CEM en una sola sesión práctica en un portátil.
- Desarrollo de planificadores: sirve como banco de pruebas rápido para validar variantes de CEM u otros solvers antes de escalar a entornos de mayor dimensión.
- Validación de pipelines de exportación y carga: al usar `cleanjepa.export_world_model` y `load_world_model`, permite probar el ciclo completo de serialización, metadatos y procedencia en un caso controlado.
- Pruebas de infraestructura en CPU/MPS: con ficheros de 6 MB y selección automática de dispositivo, es útil para verificar entornos de ejecución sin depender de GPU dedicada.

## Benchmarks y rendimiento

Éxito de planificación con CEM sobre 100 tareas aleatorias de inicio y objetivo alcanzables en 3 acciones, evaluado en GPU, media ± intervalo de confianza del 95% sobre 3 semillas:

| Metodo | Exito de planificacion |
|---|---|
| LpWM | 0,93 ± 0,06 |
| LeWM | 0,78 ± 0,17 |
| VICReg | 0,76 ± 0,04 |
| Acciones aleatorias | 0,22 ± 0,15 |

Los ficheros de resultados por semilla, registros de entrenamiento y métricas de sondas están disponibles en el repositorio de resultados de CleanJepa. Las ejecuciones DINO-WM del mismo benchmark no se incluyen en esta publicación porque incorporan un encoder DINOv2 congelado y no son adecuadas para planificación rápida en CPU.

## Requisitos de hardware

- VRAM estimada: mínima; cada fichero de pesos ocupa aproximadamente 6 MB, por lo que la inferencia y la planificación caben holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se requiere GPU dedicada; el entrenamiento de referencia usó una NVIDIA H200, pero la evaluación y la planificación están pensadas para hardware modesto.
- Compatibilidad consumer: sí, en CPU de portátil y en GPU Apple Silicon vía MPS; también en cualquier GPU NVIDIA con CUDA.
- Opciones de despliegue: carga mediante la librería CleanJepa (`cleanjepa.load_world_model`) y evaluación con `recipes/eval_toy.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles de forma numérica; la model card solo indica que el modelo es lo bastante pequeño para cargar y planificar en CPU o MPS. El ejemplo de planificación usa horizonte 3, 300 muestras y top-k 30.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CleanJepa/toy-square-wm (LpWM) | no disponible (~6 MB por fichero) | historial de 3 fotogramas | 0,93 ± 0,06 de éxito de planificación | MIT | Hugging Face |
| CleanJepa/toy-square-wm (LeWM) | no disponible (~6 MB por fichero) | historial de 3 fotogramas | 0,78 ± 0,17 de éxito de planificación | MIT | Hugging Face |
| CleanJepa/toy-square-wm (VICReg) | no disponible (~6 MB por fichero) | historial de 3 fotogramas | 0,76 ± 0,04 de éxito de planificación | MIT | Hugging Face |
| DINO-WM (mismo benchmark) | no disponible | no disponible | no incluido en esta publicación | no disponible | no disponible |

No se dispone de datos de otros modelos del mundo comparables en la información proporcionada.

## Limitaciones y advertencias

- Dominio extremadamente restringido: solo modela un cuadrado que se mueve en un fotograma de 16x16 con acciones 2-D; no generaliza a imágenes, texto ni entornos reales.
- No es un modelo de lenguaje ni un modelo multimodal: no procesa idiomas, no genera texto y no soporta tool calling ni agentes.
- Los pesos exportados no incluyen estado del optimizador y no permiten reanudar el entrenamiento.
- Las rutas de los argumentos de entrenamiento y la procedencia se reescribieron respecto a la máquina original, aunque los pesos no se modificaron.
- La variante con mejor éxito de planificación (LpWM) presenta un intervalo de confianza del 95% de ±0,06 sobre solo 3 semillas y 100 tareas, por lo que la comparación entre métodos debe interpretarse con cautela.
- No se han documentado sesgos, tasas de alucinación ni comportamiento fuera de distribución más allá de las tareas de planificación evaluadas.
- Licencia MIT: permite uso comercial, pero el modelo carece de utilidad práctica fuera de investigación y docencia sobre su entorno sintético.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CleanJepa/toy-square-wm
- Dataset CleanJepa/toy-square: https://huggingface.co/datasets/CleanJepa/toy-square
- Resultados del benchmark: https://huggingface.co/datasets/CleanJepa/results/tree/main/toy-square/2026-12-03
- Repositorio CleanJepa: https://github.com/HappyFox001/CleanJepa
