# JimmyHan2004/HiRE-release

## Resumen

HiRE-release es un paquete de checkpoints de politicas de comportamiento (behavior cloning) publicados por el autor JimmyHan2004 como base para el ajuste fino (finetuning) del metodo HiRE en tareas de manipulacion robotica. No se trata de un modelo de lenguaje, sino de un conjunto de pesos de politicas visomotoras entrenadas para cuatro tareas concretas de los benchmarks MimicGen y RoboMimic Tool Hang: Stack Three, Threading, Three Piece Assembly y Tool Hang.

Cada tarea incluye un checkpoint seleccionado y su configuracion Hydra asociada, que el cargador de finetuning de HiRE utiliza para reconstruir la arquitectura de la politica. Las tres tareas de MimicGen emplean difusion con imagenes de 96 x 96, mientras que Tool Hang usa flow matching con imagenes de 240 x 240 y 20 pasos de integracion Euler. Todas comparten un codificador visual ResNet-18, una cabeza de acciones UNet 1D y un horizonte de accion de ocho pasos.

El interes del release es practico: proporciona puntos de partida reproducibles para quien quiera aplicar HiRE sobre estas tareas sin reentrenar desde cero. El repositorio ocupa 0,8 GB, no registra descargas ni likes en el momento de la consulta y no declara licencia explicita, lo que limita su uso comercial sin aclaracion previa del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica visomotora con codificador ResNet-18, cabeza de acciones UNet 1D; difusion (MimicGen) o flow matching (Tool Hang) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (politica de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (checkpoints en precision original, sin variantes GGUF/AWQ) |
| Idiomas soportados | en (etiqueta de la model card; no aplica a la tarea robotica) |
| Licencia | no disponible |
| Formato de pesos | PyTorch `.pt` (payload con pesos `model` y `ema`); configuracion en YAML Hydra |
| Tamano del repositorio | 0,8 GB |
| Resolucion de imagen | 96 x 96 (MimicGen) y 240 x 240 (Tool Hang) |
| Horizonte de accion | 8 pasos |
| Pasos de integracion | 20 Euler (Tool Hang) |
| Tareas incluidas | Stack Three, Threading, Three Piece Assembly, Tool Hang |
| Checkpoints | `state_75.pt`, `state_100.pt`, `state_75.pt`, `state_500.pt` |
| Semilla BC | 42 en las cuatro tareas |

## Arquitectura y entrenamiento

Las politicas siguen un esquema de behavior cloning visomotor. La entrada visual se procesa con un codificador ResNet-18; la representacion resultante se combina con la propiocepcion del robot y alimenta una cabeza de acciones basada en UNet 1D que predice una secuencia de ocho acciones. En las tres tareas de MimicGen el generador es un modelo de difusion, mientras que Tool Hang emplea flow matching con 20 pasos de integracion Euler sobre imagenes de mayor resolucion (240 x 240).

El entrenamiento se realizo por imitacion supervisada sobre demostraciones, con semilla 42 en todos los casos. El numero de demostraciones varia por tarea: 200 para Stack Three, 30 para Threading, 200 para Three Piece Assembly y 20 para Tool Hang, todas ellas demostraciones humanas proficientes en el caso de Tool Hang. Los checkpoints publicados corresponden a las epocas 75, 100, 75 y 500 respectivamente, y conservan tanto los pesos `model` como los `ema`; el cargador de finetuning de HiRE selecciona `model`.

La procedencia esta documentada en `manifest.json`: los tres checkpoints de MimicGen se copian sin modificacion del dataset `JimmyHan2004/MimicGen-pretrain` en la revision `e0d6818`, y el checkpoint de Tool Hang se publica sin modificacion, aunque su configuracion Hydra fue reconstruida a partir del registro archivado del run de W&B `72kac01d`, desanidando los campos `value` de nivel superior y omitiendo metadatos de logging. No es, por tanto, el `.hydra/config.yaml` original.

## Capacidades

- Ejecucion de politicas de manipulacion robotica en cuatro tareas especificas: apilar tres bloques, enhebrar, ensamblar tres piezas y colgar una herramienta.
- Control visomotor a partir de imagenes de camara y propiocepcion de 9 dimensiones, con acciones delta de 7 dimensiones.
- Prediccion de secuencias de accion con horizonte de 8 pasos.
- Punto de partida para finetuning con el pipeline de HiRE (`scripts/launch.py finetune`).
- Dos familias generativas: difusion (MimicGen) y flow matching (Tool Hang).
- No soporta tool calling, function calling, agentes multi-paso, razonamiento textual ni capacidades multilingues; no es un modelo de lenguaje.
- No dispone de modo thinking, vision general, audio ni generacion de texto.

## Casos de uso

- Investigacion en imitation learning: usar los checkpoints como linea base reproducible para comparar variantes de HiRE sobre las mismas tareas y demostraciones, con semilla fija 42.
- Finetuning en Stack Three: partir de `state_75.pt` y las 200 demostraciones para estudiar como el ajuste fino modifica la politica de apilado con imagenes de 96 x 96.
- Experimentos de baja data en Threading: con solo 30 demostraciones, el checkpoint `state_100.pt` permite analizar la robustez del behavior cloning en tareas de precision.
- Evaluacion de flow matching frente a difusion: comparar Tool Hang (flow matching, 240 x 240, 20 pasos Euler) con las tareas MimicGen (difusion, 96 x 96) para aislar el efecto del generador y la resolucion.
- Reproduccion de resultados: restaurar la arquitectura mediante la configuracion Hydra incluida y verificar las metricas publicadas de las politicas base antes de introducir cambios.
- Preparacion de pipelines de datos: servir como referencia para validar que las demostraciones procesadas y los ficheros `normalization.npz` cumplen el orden de camaras, la convencion de acciones delta y el subconjunto de demostraciones esperados.
- Docencia y divulgacion: ilustrar un flujo completo de behavior cloning visomotor con checkpoints y configuraciones listos para ejecutar en un entorno simulado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio completo ocupa 0,8 GB y los checkpoints individuales son de tamano reducido, por lo que es plausible su ejecucion en GPU de consumo, aunque no se confirma en la model card.
- GPU recomendadas: no disponible. El codigo de HiRE no especifica requisitos minimos en la informacion proporcionada.
- Cabe en GPU de consumo: probablemente si, dado el tamano del repositorio y el uso de ResNet-18, pero no confirmado por el autor.
- Opciones de despliegue: el flujo oficial es el repositorio de codigo de HiRE (`scripts/launch.py finetune`, `scripts/download_checkpoints.py`) sobre un checkout con las tareas registradas en `configs/checkpoints.json`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de politica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HiRE-release | Politicas BC visomotoras (difusion / flow matching) | no disponible | no aplica | no disponible | Hugging Face, 4 tareas |
| MimicGen-pretrain | Checkpoints base de MimicGen | no disponible | no aplica | no disponible | Hugging Face (dataset referenciado) |
| Alternativas de diffusion policy para manipulacion | Politicas de difusion | no disponible | no aplica | variable | no disponible |

No se dispone de datos de rendimiento comparables en la informacion proporcionada para establecer una comparativa cuantitativa con otras politicas de la misma categoria.

## Limitaciones y advertencias

- Licencia no declarada: no se especifican condiciones de uso comercial ni de redistribucion; es necesario contactar con el autor antes de cualquier uso en produccion.
- Alcance muy restringido: solo cuatro tareas de manipulacion en simulacion; no generaliza a otras tareas sin finetuning.
- Dependencia estricta de datos: el finetuning exige demostraciones procesadas y `normalization.npz` con la misma tarea, orden de camaras, convencion de acciones delta y subconjunto de demostraciones que la politica BC original.
- Configuracion de Tool Hang reconstruida: no es el `.hydra/config.yaml` original, sino una reconstruccion desde un run de W&B, lo que introduce un riesgo de discrepancia con el entrenamiento original.
- Checkpoints preservados sin modificacion: incluyen pesos `model` y `ema`, y el cargador selecciona `model`; usar el peso equivocado altera el comportamiento esperado.
- Riesgo de sobreajuste a las demostraciones: con 20 o 30 demostraciones en Tool Hang y Threading, la politica puede degradarse fuera de la distribucion de entrenamiento.
- Sin metricas publicadas: no hay benchmarks en la informacion disponible para validar el rendimiento real de los checkpoints.
- Sin soporte linguistico ni de razonamiento: no debe evaluarse con criterios de modelos de lenguaje; las etiquetas de idioma y pipeline de Hugging Face son herencia del registro, no una capacidad real.
- Sin descargas ni validacion comunitaria: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la evidencia externa sobre su correcto funcionamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JimmyHan2004/HiRE-release
- Repositorio de codigo HiRE: https://github.com/HiRE-Project/HiRE
- Sitio web del proyecto: https://hire-project.github.io/
- Dataset de checkpoints MimicGen: https://huggingface.co/datasets/JimmyHan2004/MimicGen-pretrain
- Guia de datos de Tool Hang: https://github.com/HiRE-Project/HiRE/blob/main/docs/data.md#robomimic-tool-hang
- Run de W&B de referencia (Tool Hang): https://wandb.ai/dice-rl/robomimic-tool_hang-pretrain/runs/72kac01d
