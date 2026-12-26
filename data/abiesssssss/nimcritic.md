# abiesssssss/NimCritic

## Resumen
NimCritic es un modelo de estimacion de progreso de tarea por fotograma para videos de robotica, desarrollado por el equipo de RimbotAI (Tianchi Xu, Yalin Zheng y colaboradores). Toma como entrada un video de una tarea robotica junto con una instruccion en lenguaje natural y devuelve, para cada fotograma, un valor de progreso y un valor de exito o completado, ambos en el rango 0-1. La version publicada en `abiesssssss/NimCritic` es una copia personal de los pesos originales de `RimbotAI/NimCritic`, sin cambios en el checkpoint ni en el codigo de inferencia.

El modelo se construye sobre Wan-AI/Wan2.2-TI2V-5B. La arquitectura combina un DiT de video de 5,00 mil millones de parametros, un DiT de valor de 1,02 mil millones de parametros, el VAE de Wan2.2 y el codificador de texto UMT5-XXL, todo en el mismo directorio base del checkpoint. La relevancia actual esta en el uso de modelos de recompensa y criticos visuales para evaluar politicas de robotica y modelar progreso a horizonte largo, un componente cada vez mas comun en pipelines de aprendizaje por refuerzo y de generacion de recompensas automaticas.

La model card describe el modelo como un reward-model de robotica entrenado sobre el dataset RimbotAI/LOOM, con un paper asociado (arXiv:2610.32776) y una pagina de proyecto y demo publicas. La inferencia exige al menos 24 GB de memoria de GPU y presenta un JSON por fotograma con los campos `progress` y `success`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT de video (5,00 B) + DiT de valor (1,02 B) + VAE Wan2.2 + encoder UMT5-XXL |
| Parametros totales | 6,02 B (video expert 5,00 B + value expert 1,02 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesado por ventana deslizante; `rollout_stride` configurable) |
| Tipos de cuantizacion | no disponible (checkpoint en bfloat16; no se documenta cuantizacion formal) |
| Idiomas soportados | no disponible (la model card no declara idiomas; las instrucciones se codifican con UMT5-XXL) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.pt` (PyTorch) para NimCritic; `.safetensors` en `base/` para VAE y UMT5-XXL |

## Arquitectura y entrenamiento
NimCritic es un modelo dual basado en Diffusion Transformer (DiT). El video expert, heredado de Wan2.2-TI2V-5B, procesa secuencias de video y la condicion de texto; el value expert posterior estima el progreso y el exito por fotograma. Ambos comparten el VAE y el encoder de texto UMT5-XXL incluidos en `base/`. Los fotogramas se muestrean a 2 Hz desde la tasa del contenedor, se redimensionan a 256x448 con estiramiento y se procesan en ventana deslizante con `rollout_stride=1` por defecto; el delta de progreso es relativo al fotograma condicionante de la ventana y se mapea de vuelta a 0-1 antes de escribirse.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. El dataset declarado es RimbotAI/LOOM y el paper asociado es "Predictive Long-Horizon Progress Modeling with Action-Aware Quantification" (Xu, Zheng, Zhu, Ren, Fu, Wang y Zhong, 2026). El checkpoint publicado es el paso 128000 (`nimcritic_step_128000.pt`). No se describen innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades
- Estimacion de progreso por fotograma en 0-1 a partir de video y una instruccion de tarea en lenguaje natural.
- Estimacion de exito o finalizacion por fotograma (`success`), util como senal de recompensa.
- Condicionamiento por instruccion de texto mediante UMT5-XXL.
- Procesado en ventana deslizante con delta de progreso relativo al fotograma condicionante.
- Agregacion de distancia configurable (`distance` por defecto) y stride de rollout (`rollout_stride`).
- Inferencia tanto sobre videos (`.mp4` u otros contenedores) como sobre directorios de fotogramas ya muestreados a 2 Hz.
- Funcion de autocomprobacion (`--self-check`) para verificar el muestreo de fotogramas y los argumentos sin cargar pesos.
- Uso como critico o reward-model dentro de pipelines de robotica y de modelado de horizonte largo.
- No se documentan capacidades de vision generativa, tool calling, agentes ni audio.

## Casos de uso
- Evaluacion automatica de politicas de robotica: dado el video de una ejecucion y la instruccion, NimCritic devuelve `success` por fotograma, lo que permite calcular tasas de exito sin anotacion humana.
- Modelado de horizonte largo en tareas encadenadas: el progreso por fotograma y la ventana deslizante permiten detectar retrocesos o estancamientos a lo largo de secuencias largas.
- Aprendizaje por refuerzo con recompensas densas: los valores 0-1 por fotograma sirven como senal de recompensa para entrenar politicas, reduciendo la dependencia de recompensas binarias de final de episodio.
- Filtrado de datos de demostracion: al procesar trayectorias grabadas con el modelo, se pueden descartar episodios con baja progresion o trayectorias mal etiquetadas antes de usarlos para fine-tuning.
- Deteccion de fallos en tiempo de ejecucion: la comparacion del progreso estimado con el progreso esperado en un subconjunto de fotogramas permite a un sistema supervisor activar paradas ante estancamientos.
- Analisis postmortem de episodios: el JSON por fotograma con `progress`, `success` y los indices muestreados sirve para identificar el instante exacto de un fallo en una trayectoria de robot.
- Generacion de etiquetas para datasets de robotica: el modelo puede anotar el progreso de videos nuevos usando el dataset LOOM como referencia y la instruccion de tarea como condicion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card se remite a la tabla de resultados del paper y al benchmark LOOM para cifras comparativas; esos numeros no se recogen en la informacion proporcionada.

## Requisitos de hardware
- VRAM: la model card indica reservar al menos 24 GB de memoria de GPU para la inferencia.
- GPU recomendadas: no se indica una lista concreta; 24 GB o mas encaja en A100, H100, L40S, RTX 4090 o RTX 5090 con margen variable segun el driver y el framework.
- Consumer GPU: cabe en GPUs consumer con 24 GB o mas (RTX 4090, RTX 5090). En tarjetas con menos memoria la inferencia no esta garantizada por la documentacion.
- Opciones de despliegue: el repositorio incluye `infer_nimcritic.py` (PyTorch) y `nimcritic_model.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- CPU: soportado con `--device cpu`, mas lento que GPU.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
La model card no propone comparaciones con otros reward-models de robotica y la informacion disponible no permite fijar alternativas concretas con datos verificables. Se indica, por tanto, "no disponible".

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NimCritic | 6,02 B (video 5,00 B + value 1,02 B) | no disponible | no disponible | Apache-2.0 | HF (copia personal de RimbotAI/NimCritic) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- No hay datos publicados de sesgos demograficos, culturales, linguisticos o de dominio en la informacion disponible.
- Como modelo de estimacion de progreso, puede asignar progreso o exito erroneos cuando la tarea se ejecuta de forma ambigua, cuando la instruccion es imprecisa o cuando el video contiene oclusiones.
- La resolucion de entrada es fija a 256x448 con estiramiento, lo que puede degradar la estimacion en videos con relaciones de aspecto muy distintas.
- El muestreo a 2 Hz descarta informacion temporal fina; acciones cortas entre fotogramas pueden pasar desapercibidas.
- No se documentan idiomas soportados fuera del condicionamiento via UMT5-XXL; el rendimiento multilingue no esta verificado.
- La licencia Apache-2.0 permite uso comercial, pero conviene citar el paper (arXiv:2610.32776) y el dataset LOOM al reportar numeros de benchmark.
- La version alojada en `abiesssssss/NimCritic` es una copia personal; las actualizaciones se publican en el repositorio del equipo (RimbotAI/NimCritic).
- El repo pesa 24,8 GB y la inferencia exige 24 GB de VRAM; los entornos con menos memoria no estan soportados por la documentacion.

## Enlaces
- Repositorio Hugging Face (copia personal): https://huggingface.co/abiesssssss/NimCritic
- Repositorio original del equipo: https://huggingface.co/RimbotAI/NimCritic
- Dataset LOOM: https://huggingface.co/datasets/RimbotAI/LOOM
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Paper: https://arxiv.org/abs/2610.32776
- Pagina del proyecto: https://rimbot.com/en/research/nimcritic/
- Demo: https://critic.rimbot.com/
- Pagina del autor principal: https://tianchixu1.github.io/
