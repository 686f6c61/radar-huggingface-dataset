# mrpero23/vla_jepa_minus_sort1

## Resumen
vla_jepa_minus_sort1 es un modelo de Vision-Language-Action (VLA) para robótica, publicado por el usuario mrpero23 en Hugging Face y entrenado con LeRobot. Se trata de un fine-tuning de lerobot/VLA-JEPA-Pretrain sobre el dataset de episodios de demostración mrpero23/sort1_20261220_122137, orientado a la tarea concreta de clasificar cubos por color con un robot tipo so_follower y tres cámaras (fix, fix1 y grip).

La arquitectura combina, según la model card, un backbone de lenguaje Qwen3-VL con un modelo del mundo de vídeo auto-supervisado (V-JEPA2) y una cabeza de acciones DiT con flow matching. El modelo consume el estado articular de 6 dimensiones y tres imágenes RGB de 480x640, y produce un vector de acción de 6 dimensiones.

Su relevancia es acotada y experimental: es una política de imitación entrenada por un tercero sobre un dataset propio de 100 episodios, sin resultados de evaluación publicados y con cero descargas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (Vision-Language-Action): backbone Qwen3-VL + world model de video V-JEPA2 + cabeza de acciones DiT con flow matching |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura VLA-JEPA descrita en el articulo arXiv:2602.10098, que integra tres componentes: un modelo de vision-lenguaje Qwen3-VL como backbone de percepcion y comprension, un modelo del mundo de video pre-entrenado de forma auto-supervisada (V-JEPA2, de tipo joint-embedding predictive) y una cabeza de acciones basada en Diffusion Transformer (DiT) entrenada con flow matching. La entrada son observaciones multimodales (estado de 6 dimensiones y tres vistas RGB de 480x640) y la salida es una accion continua de 6 dimensiones.

El fine-tuning se realizo con LeRobot 0.7.0 durante 26000 pasos, con batch size 16, optimizador AdamW, learning rate 0.0001 y semilla 1000. El dataset de entrenamiento mrpero23/sort1_20261220_122137 contiene 100 episodios, 140937 frames a 30 FPS y una unica tarea instruida: "sort cubes based on colors". No se indica uso de RLHF, DPO ni informacion sobre composicion de datos pre-entrenamiento.

## Capacidades
- Generacion de acciones continuas para control robotico de 6 dimensiones (robot so_follower).
- Percepcion multimodal con tres camaras RGB simultaneas (fix, fix1 y grip) y estado articular como entrada.
- Ejecucion de una tarea de imitacion concreta: clasificar cubos por color.
- Condicionamiento por instruccion textual de tarea ("sort cubes based on colors").
- Integracion con el ecosistema LeRobot mediante `lerobot-rollout` y `lerobot-train`.
- No consta soporte de tool calling, razonamiento multi-paso ni capacidades de audio.
- No constan capacidades multilingues especificas.

## Casos de uso
- Clasificacion robotica de cubos por color: es el proposito directo para el que se entreno la politica, ejecutable con `lerobot-rollout` y el robot so_follower.
- Investigacion en imitacion robotica con VLA-JEPA: sirve como referencia reproducible de un fine-tuning completo sobre VLA-JEPA-Pretrain con hiperparametros publicados (26000 pasos, LR 1e-4, AdamW).
- Punto de partida para re-entrenamientos: puede utilizarse como checkpoint inicial o comparativo al fine-tunear sobre datasets propios con la misma configuracion de camaras.
- Validacion de pipelines de LeRobot 0.7.0: permite probar el flujo completo de grabacion, entrenamiento y despliegue (`lerobot-train` y `lerobot-rollout`) con una politica concreta.
- Experimentos de ablacion sobre el dataset sort1: al estar publicado el dataset asociado (100 episodios, 140937 frames), permite reproducir o modificar experimentos de data scaling.
- Tests de integracion de hardware: util para verificar la calibracion de un so_follower con tres camaras antes de entrenar politicas propias.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que aun no se han proporcionado resultados de evaluacion (ni tasa de exito en robot real ni metricas de simulacion).

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; el tamano del repo (43.9 GB) corresponde a pesos y checkpoints, no permite inferir la VRAM necesaria con fiabilidad.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base`); no consta soporte verificado de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Requisitos adicionales: robot so_follower y tres camaras (fix, fix1, grip) a 640x480 y 30 FPS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento publicado |
|---|---|---|---|---|---|
| vla_jepa_minus_sort1 | no disponible | no disponible | apache-2.0 | Hugging Face (0 descargas) | no disponible |
| lerobot/VLA-JEPA-Pretrain | no disponible | no disponible | no disponible | Hugging Face | no disponible |
| Politicas de imitacion de LeRobot (ACT, SmolVLA, etc.) | no disponible | no disponible | variable | Hugging Face | no disponible |

No hay datos suficientes en la informacion disponible para hacer una comparativa cuantitativa frente a modelos comparables.

## Limitaciones y advertencias
- Sin evaluacion publicada: no hay tasas de exito en robot real, por lo que el rendimiento real es desconocido.
- Entrenado sobre un unico dataset y una unica tarea ("sort cubes based on colors"); el comportamiento fuera de esa distribucion no esta caracterizado.
- Requiere exactamente el mismo hardware y configuracion de observaciones (robot so_follower y camaras fix, fix1, grip con imagenes de 480x640); cualquier cambio de camaras, encuadre o robot puede invalidar la politica.
- Riesgo de alucinacion no aplicable en el sentido generativo de texto, pero si existe riesgo de acciones erroneas o inseguras en manipulacion real; conviene limitar velocidades y fuerzas en el entorno.
- Sesgos conocidos: no disponibles; dependen de la distribucion del dataset de 100 episodios y de las condiciones de iluminacion y objetos grabados.
- Soporte de idiomas no declarado; la instruccion de tarea se proporciona en ingles.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base lerobot/VLA-JEPA-Pretrain y los pesos del backbone Qwen3-VL pueden tener condiciones adicionales que conviene revisar antes de produccion.
- Repo de 43.9 GB: requiere espacio en disco y tiempos de descarga considerables.
- Cero descargas y cero likes en el momento de la ficha: no hay comunidad que haya validado su funcionamiento.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/mrpero23/vla_jepa_minus_sort1
- Modelo base: https://huggingface.co/lerobot/VLA-JEPA-Pretrain
- Dataset de entrenamiento: https://huggingface.co/datasets/mrpero23/sort1_20261220_122137
- Articulo VLA-JEPA: https://arxiv.org/abs/2602.10098
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia VLA-JEPA en LeRobot: https://huggingface.co/docs/lerobot/main/en/vla_jepa
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Documentacion de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
