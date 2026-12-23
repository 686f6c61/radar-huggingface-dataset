# Dexverse-CSI/DexVerse_XL-VLA_space_held-out

## Resumen

DexVerse_XL-VLA_space_held-out es un modelo de vision-language-action (VLA) orientado a manipulacion diestra y cross-embodiment, desarrollado por Dexverse-CSI. El modelo aprende un espacio latente compartido de 32 dimensiones por mano ("shared hand spaces") que permite transferir habilidades entre distintas manos roboticas (shadow, allegro, inspire, leap, sharpa y wuji) dentro del proyecto DexVerse.

El repositorio publicado corresponde a una evaluacion held-out: las celdas de tarea y mano incluidas en el directorio `right/` no se utilizaron durante el entrenamiento. El entrenamiento se realizo con demos 0-49 de cada celda de entrenamiento, con un 50 % de poses de demos y un 50 % de poses articulares aleatorias, durante 30000 pasos con batch 1024 y learning rate 3e-4 (AdamW, OneCycle, 5 % warmup).

Es relevante porque propone una representacion latente comun entre morfologias de mano muy distintas, lo que reduce la necesidad de entrenar politicas especificas por mano y facilita la generalizacion a configuraciones no vistas. El repositorio tiene un tamano de 0.0 GB y no incluye pesos en formatos estandar como safetensors o GGUF, sino un `model.pt` por carpeta junto con `settings.json`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) con espacio latente compartido de mano de 32 dimensiones; estructura y pesos de perdida segun XL-VLA |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (PyTorch) y `settings.json` por carpeta |
| Manos soportadas | shadow, allegro, inspire, leap, sharpa, wuji |
| Dimension del espacio latente | 32-D por lado de mano |
| Pipeline | robotics |

## Arquitectura y entrenamiento

El modelo sigue la estructura de XL-VLA, un VLA que combina observaciones visuales y de lenguaje con acciones motoras. La innovacion principal es un espacio latente compartido de 32 dimensiones por mano, que actua como representacion intermedia comun entre las seis morfologias de mano consideradas (shadow, allegro, inspire, leap, sharpa, wuji). Esta representacion permite que una misma politica opere sobre manos con numero de dedos, grados de libertad y cinematica diferentes.

El entrenamiento se realizo con las demos 0-49 de cada celda de entrenamiento (54 celdas en total para la mano derecha). Cada batch combino un 50 % de poses de demostracion y un 50 % de poses articulares aleatorias, durante 30000 pasos, con batch de 1024, learning rate 3e-4, optimizador AdamW con scheduler OneCycle y 5 % de warmup. Se selecciono el checkpoint del ultimo paso. Las celdas held-out del directorio `right/` (FunctionalHammerStrike-v0:shadow, FunctionalPourCan-v0:allegro, GraspPot-v0:leap, LiftLid-v0:sharpa, OpenMicrowave-v0:wuji, PickCube-v0:inspire) no se usaron en entrenamiento.

## Capacidades

- Manipulacion diestra con seis morfologias de mano distintas mediante un espacio latente compartido de 32 dimensiones.
- Transferencia cross-embodiment: la misma representacion latente se aplica a manos con diferente numero de dedos y grados de libertad.
- Ejecucion de tareas de manipulacion como golpear con martillo (FunctionalHammerStrike), verter en lata (FunctionalPourCan), agarrar una olla (GraspPot), levantar una tapa (LiftLid), abrir un microondas (OpenMicrowave) y recoger un cubo (PickCube).
- Evaluacion en celdas held-out no vistas durante el entrenamiento, lo que permite medir generalizacion a combinaciones tarea-mano nuevas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (thinking mode, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion de generalizacion cross-embodiment: el modelo permite medir el rendimiento en combinaciones tarea-mano no vistas (por ejemplo, FunctionalHammerStrike con mano shadow o PickCube con mano inspire) para cuantificar la transferencia del espacio latente compartido.
- Politica unica para flotas heterogeneas de robots: al compartir un espacio latente de 32 dimensiones entre seis manos, se puede desplegar una sola politica sobre robots con manos shadow, allegro, inspire, leap, sharpa o wuji sin reentrenar por morfologia.
- Investigacion en representaciones latentes de manos: el espacio de 32 dimensiones sirve como base para estudiar alineamiento entre morfologias y para comparar con representaciones especificas por mano.
- Benchmark de manipulacion diestra: las celdas held-out (FunctionalHammerStrike-v0, FunctionalPourCan-v0, GraspPot-v0, LiftLid-v0, OpenMicrowave-v0, PickCube-v0) proporcionan un conjunto de evaluacion reproducible para comparar metodos VLA.
- Entrenamiento de politicas con datos limitados: el esquema de 50 % demos y 50 % poses aleatorias durante 30000 pasos puede reutilizarse como receta para entrenar politicas en tareas con pocas demostraciones (50 demos por celda).
- Simulacion y evaluacion offline: el checkpoint `model.pt` junto con `settings.json` permite cargar el modelo en entornos de simulacion para evaluar tareas de manipulacion antes de transferir a hardware real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio tiene 0.0 GB y no se especifica el tamano de los pesos).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no disponible.
- Opciones de despliegue: no disponible; el formato de pesos es `model.pt` (PyTorch) con `settings.json`, por lo que no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DexVerse_XL-VLA_space_held-out | no disponible | no disponible | no disponible | no disponible | Hugging Face (repo de 0.0 GB) |
| XL-VLA | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas VLA de manipulacion diestra | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con modelos similares.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada.
- Limitaciones de contexto o idioma: no disponibles; el modelo es de robotica y no se especifican capacidades linguisticas.
- Restricciones de licencia para uso comercial: la licencia no esta disponible, por lo que no se puede confirmar el uso comercial sin consultar al autor.
- El repositorio tiene un tamano de 0.0 GB y no incluye pesos en formatos estandar como safetensors o GGUF; solo se indica `model.pt` y `settings.json` por carpeta.
- El modelo esta disenado para evaluacion held-out: las celdas incluidas en el directorio `right/` no se usaron en entrenamiento, por lo que su rendimiento en esas celdas no debe interpretarse como rendimiento en distribucion de entrenamiento.
- No se especifican requisitos de hardware ni opciones de despliegue, lo que limita la planificacion de produccion.
- El numero de descargas y likes es 0, lo que indica que el modelo no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Dexverse-CSI/DexVerse_XL-VLA_space_held-out
