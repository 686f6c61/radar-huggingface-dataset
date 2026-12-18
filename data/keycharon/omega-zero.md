# keycharon/Omega-zero

## Resumen

Omega-zero (ω-0) es un modelo de accion-mundo latente predictivo orientado a la loco-manipulacion concurrente de robots humanoides. Lo desarrolla keycharon y se publica bajo licencia Apache 2.0 con un repositorio de 14,9 GB en formato safetensors. A diferencia de un VLA clasico que solo mapea observacion a accion, ω-0 predice de forma conjunta la evolucion futura de la escena en espacio latente y una accion de cuerpo completo compatible con el controlador SONIC.

El modelo no reconstruye fotogramas RGB futuros en espacio de pixeles; en su lugar genera representaciones visuales futuras compactas y las acopla con una rama de difusion para la generacion de acciones de cuerpo entero. Acepta instrucciones en lenguaje natural, observaciones visuales (RGB egocentrico, RGB exocentrico y profundidad exocentrica) y estado propioceptivo del robot. La implementacion de referencia se ha demostrado sobre un Unitree G1 con manos diestras Inspire y teleoperacion PICO mediante XRoboToolkit.

Su relevancia actual radica en que unifica locomocion, postura, equilibrio y manipulacion en una sola politica, algo poco comun en la literatura de robotica humanoide, y lo hace con un flujo de trabajo completamente abierto que incluye entrenamiento, inferencia, teleoperacion, grabacion y despliegue. El checkpoint liberado esta pensado para usarse junto con el codigo oficial OMEGA-0, no como un predictor autonomo de posiciones articulares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo accion-mundo latente predictivo con rama de difusion para generacion de acciones de cuerpo completo; encoder multimodal (lenguaje, vision, estado del robot) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las instrucciones se proporcionan en lenguaje natural, sin lista de idiomas publicada) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ω-0 se organiza en tres componentes complementarios: un encoder multimodal que fusiona la instruccion de lenguaje, las observaciones visuales y el estado propioceptivo del robot; un predictor WAM (world-action model) que produce simultaneamente un latente visual futuro y un latente de accion de cuerpo completo; y un pipeline de accion que decodifica ese latente y lo entrega al controlador SONIC, que finalmente ejecuta sobre el Unitree G1. La rama predictiva aporta una representacion compacta de como evolucionara la escena, mientras que la rama de accion genera acciones compatibles con el controlador.

El entrenamiento se divide en dos fases segun la organizacion del repositorio: checkpoints `pretrain/` entrenados sobre conjuntos de datos a gran escala y checkpoints `posttrain/` obtenidos afinando los anteriores sobre el dataset ω-HOME. Los checkpoints publicados originalmente corresponden ahora a la carpeta `posttrain/`. No se dispone de datos sobre numero de tokens, composicion del dataset, uso de RLHF o DPO, ni sobre innovaciones como decodificacion especulativa o atencion lineal. La innovacion tecnica destacable es el modelado predictivo en espacio latente en lugar de reconstruccion de pixeles, lo que reduce el coste computacional de la rama de mundo.

## Capacidades

- Generacion de acciones de cuerpo completo para loco-manipulacion concurrente: coordina locomocion, postura, equilibrio y manipulacion en una unica politica.
- Modelado predictivo latente: anticipa la evolucion futura de la escena como representacion visual compacta, no como fotogramas RGB.
- Condicionamiento multimodal: acepta instrucciones en lenguaje natural, RGB egocentrico, RGB exocentrico, profundidad exocentrica y estado propioceptivo del robot.
- Generacion de acciones basada en difusion, compatible con el controlador SONIC.
- Multiples puntos de vista visuales configurables segun el despliegue.
- Politica unificada: un solo modelo cubre un conjunto diverso de tareas domesticas de loco-manipulacion.
- Flujo de trabajo abierto con codigo de entrenamiento, inferencia, teleoperacion, grabacion y despliegue.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, razonamiento textual ni generacion de codigo, al no ser un modelo de proposito general.

## Casos de uso

- Manipulacion domestica en robot humanoide: el modelo recibe una instruccion como "recoge la ropa de la lavadora" junto con observaciones visuales y estado propioceptivo, y genera acciones de cuerpo completo para acercarse, agarrar y retirar la ropa. Es adecuado porque una sola politica cubre locomocion y manipulacion sin cambiar de controlador.
- Investigacion en world-action models: sirve como base para estudiar el acoplamiento entre prediccion latente del futuro visual y generacion de acciones, gracias a que el checkpoint separa `pretrain/` y `posttrain/` y el codigo de entrenamiento es publico.
- Despliegue en Unitree G1 con manos Inspire: el pipeline completo (instruccion, observacion, estado, latente de accion, decoder, SONIC, G1) esta documentado y probado sobre ese hardware, lo que facilita replicar el montaje experimental.
- Teleoperacion y recogida de datos: el repositorio incluye codigo de teleoperacion con PICO body tracking via XRoboToolkit y de grabacion, util para generar nuevos datasets de loco-manipulacion y afinar el modelo sobre dominios propios.
- Benchmark de politicas humanoides: al ser una politica unificada y de codigo abierto, permite comparar enfoques de loco-manipulacion concurrente frente a pipelines separados de navegacion y manipulacion.
- Prototipado de tareas de hogar en simulacion o laboratorio: la configuracion de inferencia (`src/configs/serve.yaml`) permite levantar un servidor de inferencia en CUDA y validar tareas antes de pasar al robot real.
- Integracion en cadenas de investigacion de robotica encarnada: el checkpoint safetensors y el entorno basado en `uv` con Python 3.10 y flash-attn simplifican la integracion en pipelines existentes de aprendizaje por imitacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 14,9 GB en safetensors, lo que da una cota inferior orientativa del peso de los checkpoints, pero no se especifica el consumo en ejecucion ni el numero de parametros.
- GPU recomendadas: no disponible. La configuracion de inferencia usa `device: cuda` y el entorno instala `flash-attn`, lo que implica GPU NVIDIA compatible con CUDA.
- Cabe en GPU consumer: no disponible; no se indica.
- Opciones de despliegue: servidor de inferencia propio del repositorio OMEGA-0 (`python -m omega.inference` con `src/configs/serve.yaml`), entorno `uv` con Python 3.10 y extras `train` y `deploy`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparables en la informacion proporcionada para establecer una comparativa cuantitativa con otros modelos de loco-manipulacion humanoide o VLA.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Omega-zero (ω-0) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face + GitHub |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El checkpoint no debe interpretarse como un predictor autonomo de posiciones articulares: genera latentes de accion que requieren el decoder de OMEGA-0 y el controlador SONIC.
- Esta disenado para el Unitree G1 con manos Inspire, camara ZED Mini y teleoperacion PICO; adaptarlo a otro hardware exige modificar configuraciones de hardware y software.
- No se documentan sesgos conocidos, tasas de alucinacion ni evaluaciones de robustez fuera del montaje experimental descrito.
- No hay lista publicada de idiomas soportados para las instrucciones en lenguaje natural.
- No se especifican requisitos de VRAM, latencia ni throughput, lo que dificulta planificar despliegues en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo depende del codigo y del controlador SONIC del repositorio oficial, cuyas condiciones deben revisarse por separado.
- El numero de descargas (34) y de likes (1) es muy bajo, por lo que la validacion comunitaria del checkpoint es limitada.
- El modelo esta orientado a robotica encarnada y no ofrece capacidades de proposito general como generacion de texto, codigo o tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/keycharon/Omega-zero
- Codigo oficial: https://github.com/gentlefress/OMEGA-0
- Pagina del proyecto: https://gentlefress.github.io/OMEGA-0_page/
- Dataset ω-HOME: https://huggingface.co/datasets/keycharon/omega-HOME
- Paper (referencia arXiv en tags): arxiv:2608.06375
