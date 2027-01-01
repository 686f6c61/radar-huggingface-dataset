# Eurong2/cosmos3-policy-edge-openarm-render-only-fixed

## Resumen

Cosmos 3 Policy (Edge) para OpenArm es un modelo de politica robotica desarrollado por el usuario Eurong2, obtenido mediante ajuste fino del modelo base Cosmos3-Edge y orientado al control de un robot bimanual OpenArm. Genera comandos articulares de 28 dimensiones en forma de chunks de 32 acciones a 20 Hz, a partir de una vista RGB de una camara de cabeza, un render del robot desde esa misma camara, el estado articular y una instruccion textual.

La particularidad de esta variante es que las acciones pueden leer el flujo de render, el estado y la instruccion, pero tienen bloqueada la atencion hacia el flujo RGB en todos los fotogramas, incluido el actual; la imagen de camara solo influye en las acciones de forma indirecta a traves del render, que si atiende al RGB. El modelo predice de forma conjunta el RGB futuro, el render futuro y las acciones.

La version "fixed" corrige un bug de entrenamiento presente en variantes anteriores (render-current-rgb y rgb-render), consistente en que la mayoria de las muestras de un lote recibian un nivel de ruido distinto del indicado a la red; se reentreno desde el base con esa correccion. El modelo no ha sido evaluado todavia: no hay error offline, ni prueba en lazo cerrado, ni ejecucion sobre el robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de politica sobre el base Cosmos3-Edge (categoria fundacional de mundo/video-accion; detalle exacto de bloques no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en bfloat16 y EMA en float32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch distributed checkpoint (DCP) con dos copias: `net.*` en bfloat16 y `net_ema.*` en float32 |

## Arquitectura y entrenamiento

El modelo se basa en Cosmos3-Edge y actua como politica visuomotora: recibe una vista RGB de la camara de cabeza, un render del robot desde la misma camara, el estado articular y una instruccion, y predice simultaneamente RGB futuro, render futuro y 28 comandos articulares, en chunks de 32 pasos a 20 Hz. Existe una restriccion de atencion: las acciones no atienden al flujo RGB en ningun fotograma, ni siquiera en el actual; la informacion visual solo les llega a traves del render, que si atiende al RGB. El texto de la instruccion y el estado articular tambien alimentan las acciones.

El entrenamiento parte de Cosmos3-Edge y usa 7.069 episodios simulados de pick-and-place, con 343 episodios adicionales reservados para evaluacion; no incluye datos de robot real. Se ejecutaron 60.000 pasos con batch 32, con la velocidad de movimiento grabada (1.0x). Las entradas de video son RGB y render con 9 fotogramas cada uno por cada 32 acciones y resolucion 256. La correccion de la version "fixed" afecta solo al entrenamiento (nivel de ruido aplicado a las acciones), por lo que el codigo del servidor de inferencia es el mismo que el de versiones anteriores.

## Capacidades

- Prediccion de acciones articulares: 28 dimensiones de comando conjunto bimanual en chunks de 32 pasos a 20 Hz.
- Generacion conjunta de video: prediccion de RGB futuro y de render futuro del robot desde la camara de cabeza.
- Condicionamiento multimodal: vista RGB, render, estado articular e instruccion textual.
- Aislamiento controlado de flujos: atencion de acciones a RGB bloqueada por diseno, con influencia indirecta via render.
- Ejecucion en simulacion y orientacion a despliegue en servidor de politica para uso en robot.
- Soporte documentado de descarga via Hugging Face CLI y arranque de un servidor de politica con VAE y tokenizer externos (Wan2.2_VAE y Cosmos3-Edge text tokenizer).
- Soporte de tool calling, agentes, razonamiento multietapa, multilingue o modo de pensamiento: no disponible; el modelo esta especializado en un unico dominio robotico.

## Casos de uso

- Pick-and-place simulado sobre OpenArm: el modelo genera comandos de 28 articulaciones en chunks de 32 pasos a 20 Hz a partir de la camara y el estado, por lo que se puede integrar en un bucle de simulacion para probar politicas aprendidas sin riesgo fisico.
- Prototipado de politicas de manipulacion bimanual: con 7.069 episodios simulados de referencia y un indice de episodios y normalizacion articular incluidos (`openarm_index/oa_v5sq20.json`, `oa_v5sq20_hand.npz`), sirve como punto de partida para fine-tuning con datos propios.
- Investigacion sobre condicionamiento de acciones por renders: la arquitectura permite bloquear la atencion de acciones a RGB y evaluar si el render intermedio basta como representacion visual, un experimento util para estudiar generalizacion y sensibilidad a la camara.
- Desarrollo de servidores de politica robótica: el repositorio proporciona un servidor (`policy_server_c3policy.py`) con puerto configurable y rutas a VAE y tokenizer, util como plantilla para infraestructura de inferencia en robotica.
- Validacion de reproducibilidad de entrenamiento: la version "fixed" documenta un bug de niveles de ruido en el entrenamiento, por lo que puede emplearse como caso de estudio de diferencias entre variantes entrenadas con y sin correccion.
- Comparacion entre variantes de condicionamiento (solo render frente a render + RGB actual o velocidad 0.7x): util para disenar experimentos controlados sobre el impacto de la entrada visual en el exito de la tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el modelo no ha sido evaluado: no hay error offline, ni prueba en lazo cerrado, ni ejecucion sobre el robot.

## Requisitos de hardware

- El repositorio ocupa 20,2 GB, lo que da una cota inferior del espacio en disco necesario para el checkpoint; la VRAM de inferencia no esta documentada.
- El checkpoint incluye pesos en bfloat16 (`net.*`) y una copia EMA en float32 (`net_ema.*`), lo que incrementa el consumo de memoria si se cargan ambas.
- GPUs recomendadas: no disponible. No hay datos publicados sobre A100, H100 ni RTX 4090.
- Cabida en GPU de consumo: no disponible; no se especifica si cabe en tarjetas como RTX 4090 o RTX 3090.
- Opciones de despliegue: servidor propio documentado en el repositorio (`rj/policy_server_c3policy.py`), con `--port`, `--vae ckpt/wan22_vae/Wan2.2_VAE.pth` y `--tokenizer ckpt/Cosmos3-Edge/text_tokenizer`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. El control opera a 20 Hz con chunks de 32 acciones, pero no se publican tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Eurong2/cosmos3-policy-edge-openarm-render-only-fixed | no disponible | no disponible | Sin evaluar (0 descargas, 0 likes) | no disponible | Hugging Face |
| Eurong2/cosmos3-policy-edge-openarm-render-current-rgb-fixed | no disponible | no disponible | Sin evaluar | no disponible | Hugging Face |
| Eurong2/cosmos3-policy-edge-openarm-render-current-rgb-fixed-slow07 | no disponible | no disponible | Sin evaluar | no disponible | Hugging Face |
| Eurong2/cosmos3-policy-edge-openarm-render-current-rgb | no disponible | no disponible | Entrenado con bug de ruido | no disponible | Hugging Face |
| Eurong2/cosmos3-policy-edge-openarm-rgb-render | no disponible | no disponible | Entrenado con bug de ruido | no disponible | Hugging Face |

No hay comparativas frente a modelos de la misma categoria (politicas roboticas sobre OpenArm) en la informacion disponible.

## Limitaciones y advertencias

- Modelo sin evaluar: no existen metricas de error offline, pruebas en lazo cerrado ni despliegue en robot real; no debe asumirse fiabilidad en produccion.
- Entrenado exclusivamente en simulacion (7.069 episodios de pick-and-place, velocidad 1.0x); el rendimiento en robot real y en tareas distintas no esta caracterizado.
- Las acciones no atienden directamente al RGB en ningun fotograma; la influencia de la camara depende por completo del flujo de render, lo que limita la capacidad de reaccion ante cambios visuales que el render no represente.
- Historial de bugs de entrenamiento en variantes previas (niveles de ruido incorrectos en la mayoria de muestras del lote); esta variante corrige el problema, pero los resultados de las versiones antiguas no son comparables.
- Licencia no disponible: no puede determinarse si se permite uso comercial, modificacion o redistribucion.
- Idioma y cobertura multilingue no disponibles; el condicionamiento textual se limita a instrucciones de la tarea.
- El checkpoint no incluye el estado del optimizador, lo que impide reanudar exactamente el entrenamiento original.
- Los archivos de configuracion contienen rutas de cluster, por lo que hay que reescribirlas para su uso local.
- Tamanos y requisitos de memoria no documentados; con 20,2 GB de repositorio y copias en float32, conviene planificar el almacenamiento y la precision antes de servir el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Eurong2/cosmos3-policy-edge-openarm-render-only-fixed
- Repositorio de codigo y despliegue: https://github.com/EuroMinyoung186/openarm-mine/tree/main/cosmos3_policy
- Guia de configuracion: `cosmos3_policy/OPENARM.md` (en el repositorio anterior)
- Variante render + RGB actual corregida: https://huggingface.co/Eurong2/cosmos3-policy-edge-openarm-render-current-rgb-fixed
- Variante render + RGB actual a velocidad 0.7x: https://huggingface.co/Eurong2/cosmos3-policy-edge-openarm-render-current-rgb-fixed-slow07
- Variantes antiguas con bug de ruido: https://huggingface.co/Eurong2/cosmos3-policy-edge-openarm-render-current-rgb y https://huggingface.co/Eurong2/cosmos3-policy-edge-openarm-rgb-render
