# Myungkyu/cosmos3_mot_robodojo_dnf_s30_cps_vf64_scratch_b64_60k_hist2_split99_ema

## Resumen

Cosmos3 MoT RoboDojo DNF es un modelo de politica de accion (action policy) para control de robots en bucle cerrado, construido a partir del modelo de mundo de video Cosmos3-Nano y afinado con un ActionDiT externo. Lo desarrolla el usuario Myungkyu y se publica bajo el framework cosmos-framework, con la etiqueta de world model aplicada a robotica. El modelo combina un backbone de video con un experto de accion desacoplado: el ActionDiT lee las claves y valores (K/V) de la pasada forward de entrenamiento del video, que se encuentran desconectados del grafo (detached), y genera las acciones del robot condicionado de forma unidireccional por el video.

La innovacion principal es el desacoplamiento de los calendarios de ruido: el ruido de la accion se muestrea de forma independiente al del video, lo que permite entrenar la cabeza de accion sin acoplar su difusion a la del modelo de mundo. El modelo se ha entrenado sobre el dataset RoboDojo Sim en formato LeRobot v3.0, con una ventana de historial de 2 pasos (hist2) y un split del 99 %. Los pesos publicados son los pesos EMA (net_ema) del checkpoint final, en bf16, empaquetados como un checkpoint DCP de un solo rango sin estado del optimizador.

El repositorio ocupa 31,7 GB y no registra descargas ni likes en el momento de la consulta. La model card no detalla el numero de parametros ni la longitud de contexto, por lo que esos datos figuran como no disponibles. Es relevante ahora porque ejemplifica la tendencia de reutilizar modelos de mundo de video como base para politicas de robotica con cabezas de accion especializadas, un enfoque que reduce la necesidad de entrenar un modelo de control desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de mundo de video Cosmos3-Nano con ActionDiT externo (condicionamiento unidireccional video-a-accion, calendarios de ruido desacoplados) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (pesos publicados); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | torch.distributed.checkpoint (DCP): `model/.metadata` y `model/__0_0.distcp`, claves `net.*`, bf16 |
| Tamano del repositorio | 31,7 GB |
| Dataset de entrenamiento | RoboDojo Sim (LeRobot v3.0) |
| Ventana de historial | 2 pasos (hist2) |
| Split de entrenamiento | 99 % |
| VAE requerido | Wan2.2_VAE.pth (Wan-AI/Wan2.2-TI2V-5B) |

## Arquitectura y entrenamiento

La arquitectura parte de Cosmos3-Nano, un modelo de mundo de video, y le anade un ActionDiT externo que actua como cabeza de accion. El condicionamiento es unidireccional: el video condiciona la accion, pero la accion no retroalimenta al video. Durante el entrenamiento, el ActionDiT lee las claves y valores (K/V) generados en la pasada forward del entrenamiento de video, que se pasan detached, es decir, sin gradiente hacia el backbone de video. Los calendarios de ruido estan desacoplados: el ruido de la accion se muestrea de forma independiente al ruido del video, de modo que la difusion de la accion no queda atada al nivel de ruido del modelo de mundo.

El entrenamiento se realiza sobre RoboDojo Sim en formato LeRobot v3.0, con un historial de 2 pasos y un split del 99 %. El nombre del checkpoint indica un entrenamiento desde cero (scratch), con batch de 64 y 60 000 pasos (60k), y pesos EMA. El repositorio contiene unicamente los pesos EMA del checkpoint final, convertidos a bf16 y almacenados bajo los nombres `net.*`, sin el otro conjunto de pesos ni el estado del optimizador. El archivo `config.yaml` incluye la configuracion de entrenamiento con rutas locales sustituidas por marcadores de posicion; el servidor construye el modelo a partir de el y lee la longitud de chunk, el ratio de video, el formato de prompt y los ajustes de estado. Es necesario apuntar `vae_path` a un archivo local del VAE Wan2.2. No se documentan en la model card el numero de tokens de entrenamiento, la composicion detallada del dataset ni el uso de RLHF o DPO.

## Capacidades

- Control de robot en bucle cerrado: genera acciones a partir de observaciones de video, pensado para politicas de accion en entornos simulados.
- Condicionamiento video-a-accion: el ActionDiT traduce las representaciones K/V del modelo de video en comandos de accion.
- Modelo de mundo de video: hereda del backbone Cosmos3-Nano la capacidad de modelar dinamica visual.
- Entrenamiento con calendarios de ruido desacoplados: permite muestrear el ruido de accion de forma independiente al del video.
- Soporte de historial de observaciones: ventana de 2 pasos configurada en el entrenamiento.
- Integracion con cosmos-framework: se carga mediante el action policy server con `--checkpoint-path` y `--config-file`.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, razonamiento textual, codigo, matematicas, vision general, audio ni modo thinking.

## Casos de uso

- Manipulacion robotica en simulacion: el modelo genera acciones de control a partir de observaciones visuales en RoboDojo Sim, adecuado para entrenar y evaluar politicas antes de transferir a hardware real.
- Investigacion en modelos de mundo para robotica: sirve como base para estudiar el condicionamiento video-a-accion con calendarios de ruido desacoplados y comparar frente a politicas entrenadas desde cero.
- Generacion de datos sinteticos de trayectorias: al modelar la dinamica visual, puede emplearse para producir rollouts en simulacion que alimenten otros entrenamientos.
- Prototipado de politicas con historial corto: la ventana de 2 pasos encaja en tareas con dependencia temporal inmediata, como empujar, alcanzar o ensamblar piezas.
- Evaluacion de robustez en entornos simulados: permite medir como responde la politica ante variaciones de escena dentro de RoboDojo Sim.
- Reproduccion de experimentos: el repositorio incluye `config.yaml` y `SHA256SUMS`, lo que facilita reconstruir el entorno de inferencia con el action policy server de cosmos-framework.
- Base para fine-tuning en dominios roboticos especificos: los pesos EMA en bf16 pueden servir de inicializacion para adaptar la politica a nuevas tareas o morfologias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio pesa 31,7 GB en bf16, por lo que se necesita al menos esa cantidad de memoria para cargar los pesos completos, mas la memoria del VAE Wan2.2 y de las activaciones.
- GPU recomendadas: no disponible en la model card; por el tamano del checkpoint, se requiere una GPU de datacenter con memoria suficiente (A100 80 GB o H100) para carga completa en bf16.
- Cabe en GPU de consumo: no disponible; con 31,7 GB de pesos en bf16, no cabe en GPUs de consumo de 24 GB sin cuantizacion, y no se documentan cuantizaciones alternativas.
- Opciones de despliegue: action policy server de cosmos-framework con `--checkpoint-path <dir del repo> --config-file config.yaml`; requiere un archivo local `Wan2.2_VAE.pth` de Wan-AI/Wan2.2-TI2V-5B configurado en `vae_path`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria con datos de parametros, contexto o rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribucion.
- Entrenado sobre RoboDojo Sim: el rendimiento fuera de ese simulador o en hardware real no esta documentado.
- Pesos unicamente EMA del checkpoint final: no se incluye el otro conjunto de pesos ni el estado del optimizador, lo que limita reanudar el entrenamiento tal cual.
- Formato DCP de un solo rango: requiere el cargador de cosmos-framework; no es un formato estandar de safetensors o GGUF.
- Dependencia del VAE Wan2.2: hay que descargar y configurar `Wan2.2_VAE.pth` de forma externa.
- Ventana de historial de 2 pasos: puede ser insuficiente para tareas que requieran memoria temporal larga.
- Sin datos de benchmarks ni de evaluacion en bucle cerrado publicados: el rendimiento real no es verificable.
- Riesgo de alucinacion visual y de acciones inconsistentes en escenarios fuera de la distribucion de entrenamiento, inherente a los modelos generativos.
- Sin informacion sobre sesgos, idiomas ni capacidades de razonamiento textual.
- Repositorio sin descargas ni likes: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Myungkyu/cosmos3_mot_robodojo_dnf_s30_cps_vf64_scratch_b64_60k_hist2_split99_ema
- VAE requerido: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- No se han encontrado en la informacion proporcionada enlaces a papers, blogs, repositorios o demos adicionales.
