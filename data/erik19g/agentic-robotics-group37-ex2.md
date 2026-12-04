# erik19g/agentic-robotics-group37-ex2

## Resumen

`erik19g/agentic-robotics-group37-ex2` es un repositorio de aprendizaje por imitacion para navegacion de robots moviles, publicado por el usuario erik19g como parte de un ejercicio academico (ejercicio 2, grupo 37). El objetivo es que un robot de traccion diferencial (plataforma Magni, simulada en MuJoCo) navegue hasta una bandera de meta de color indicada mediante una instruccion en lenguaje natural, usando unicamente su camara frontal, un LiDAR planar y las velocidades medidas de las ruedas.

El repositorio no contiene un unico modelo, sino un paquete completo: un dataset de demostraciones teleoperadas (`magni_demos`, 256 episodios y 42.521 fotogramas en formato LeRobotDataset v3) y varias politicas entrenadas sobre el. La politica final de la tarea 3 es un modelo ACT (Action Chunking Transformer) con K = 20 y normalizacion inversa del LiDAR, que alcanza un 76,9 % de exito en 39 episodios de validacion. La politica final de la tarea 4 es un SmolVLA afinado desde `lerobot/smolvla_base`, con un 80,6 % de exito en 31 episodios.

El interes practico esta en que ejemplifica el flujo completo de un pipeline de robotica basada en aprendizaje: recogida de datos, entrenamiento de politicas de imitacion (ACT y VLA), ablaciones controladas (K = 20 frente a K = 1, normalizacion lineal frente a inversa) y evaluacion cuantitativa. Es material de referencia para quien quiera reproducir o adaptar un sistema de navegacion guiada por lenguaje con LeRobot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) y SmolVLA (fine-tuning de `lerobot/smolvla_base`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponible (las instrucciones de navegacion son en lenguaje natural, idioma no especificado) |
| Licencia | no disponible |
| Formato de pesos | safetensors (`best.pt` por variante; tamano del repo 1,1 GB) |

## Arquitectura y entrenamiento

El repositorio contiene dos familias de politicas. La primera es ACT, un transformer de chunking de acciones que predice secuencias de acciones (chunks) a partir de observaciones visuales y de estado; se entrenaron tres variantes: K = 20 con normalizacion inversa del LiDAR (politica final, 76,9 % de exito), K = 20 con normalizacion lineal (61,5 %) y K = 1 sin chunking (12,8 %). La segunda es SmolVLA, un modelo vision-lenguaje-accion afinado desde `lerobot/smolvla_base`; la variante C usa camara frontal mas 27 valores de LiDAR reescalados de forma inversa en el estado, con checkpoint en el paso 15.000 y `n_action_steps` = 10, alcanzando un 80,6 % de exito.

Los datos de entrenamiento son el dataset `magni_demos`: 256 episodios teleoperados y 42.521 fotogramas en LeRobotDataset v3, con metadatos de episodios (`meta/magni_episodes.jsonl`) y particiones (`splits.json`). Las observaciones combinan imagen de camara frontal, LiDAR planar y velocidades de rueda; las acciones son comandos de un robot de traccion diferencial. No se documenta el uso de RLHF, DPO ni el numero total de tokens de entrenamiento.

## Capacidades

- Navegacion de robot movil de traccion diferencial hacia una meta de color especificada en lenguaje natural.
- Percepcion multimodal: camara frontal, LiDAR planar y velocidades medidas de ruedas.
- Aprendizaje por imitacion a partir de demostraciones teleoperadas (no se documenta aprendizaje por refuerzo).
- Prediccion de chunks de acciones (K = 20 en ACT, `n_action_steps` = 10 en SmolVLA).
- Generalizacion a escenarios con una sola bandera y con varias banderas (17/19 y 8/12 en la validacion de SmolVLA).
- Ejecucion en bucle abierto (`open_loop`) documentada para las variantes ACT.
- No se documentan capacidades de tool calling, agentes multi-paso, vision general, audio ni modo de razonamiento.

## Casos de uso

- Navegacion guiada por lenguaje en simulacion: usar la politica SmolVLA o ACT para que un Magni simulado en MuJoCo llegue a la bandera indicada, como banco de pruebas de aprendizaje por imitacion.
- Reproduccion de resultados academicos: el repositorio incluye dataset, particiones y checkpoints de cada ablacion, lo que permite replicar la comparacion entre K = 20 y K = 1 o entre normalizacion lineal e inversa del LiDAR.
- Generacion de datos sinteticos de navegacion: el dataset `magni_demos` puede reutilizarse para entrenar otras politicas o para aumentar datos con variaciones de color de bandera.
- Estudio de chunking de acciones: comparar el rendimiento de K = 20 frente a K = 1 (76,9 % frente a 12,8 %) para justificar decisiones de diseno en pipelines de robotica.
- Evaluacion de modelos VLA ligeros: SmolVLA afinado sirve como referencia para medir el coste y beneficio de incorporar estado LiDAR reescalado en la entrada.
- Docencia y formacion: el flujo completo (teleoperacion, LeRobotDataset, entrenamiento, validacion) es un ejemplo didactico de un pipeline de robotica con LeRobot.
- Prueba de integracion con LeRobot: cargar el dataset con `LeRobotDataset` y validar la compatibilidad de herramientas del ecosistema.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados son las tasas de exito en validacion de las propias politicas del repositorio:

| Politica | Configuracion | Episodios de validacion | Exito |
|---|---|---|---|
| ACT (tarea 3, final) | K = 20, normalizacion inversa LiDAR, `open_loop`, paso 20.000 | 39 | 76,9 % |
| ACT (tarea 3) | K = 20, normalizacion lineal LiDAR, `open_loop` | no disponible | 61,5 % |
| ACT (tarea 3) | K = 1, sin chunking | no disponible | 12,8 % |
| SmolVLA (tarea 4, final) | Variante C, paso 15.000, `n_action_steps` = 10 | 31 | 80,6 % (una bandera 17/19; varias banderas 8/12) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repo es de 1,1 GB, lo que sugiere que los checkpoints son ligeros y podrian caber en GPUs de consumo, pero no se confirma.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; por el tamano de los pesos es plausible en RTX 3060 o superiores, pero no hay dato oficial.
- Opciones de despliegue: el repositorio esta pensado para el ecosistema LeRobot (`lerobot.datasets.LeRobotDataset`, `huggingface_hub.snapshot_download`); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de politica robotica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Exito en validacion | Licencia |
|---|---|---|---|---|---|
| `erik19g/agentic-robotics-group37-ex2` (ACT) | Politica de imitacion ACT | no disponible | no disponible | 76,9 % (39 episodios) | no disponible |
| `erik19g/agentic-robotics-group37-ex2` (SmolVLA) | VLA afinado | no disponible | no disponible | 80,6 % (31 episodios) | no disponible |
| `lerobot/smolvla_base` | VLA base | no disponible | no disponible | no disponible | no disponible |
| Otras politicas ACT de LeRobot | Politica de imitacion ACT | no disponible | no disponible | no disponible | no disponible |

La comparacion con alternativas externas no esta disponible en la informacion proporcionada; solo se puede contrastar internamente contra el modelo base `lerobot/smolvla_base`, del que no se aportan metricas.

## Limitaciones y advertencias

- El repositorio es un artefacto academico (ejercicio de grupo) y no un modelo listo para produccion.
- La licencia no esta especificada, lo que impide confirmar si se permite uso comercial.
- Los idiomas soportados no estan documentados; las instrucciones de navegacion no tienen idioma declarado.
- El rendimiento se ha medido en simulacion (MuJoCo) con la plataforma Magni; no hay evidencia de transferencia a robot fisico.
- La validacion se basa en muestras pequenas (39 y 31 episodios), por lo que las tasas de exito tienen alta incertidumbre estadistica.
- El rendimiento cae drasticamente con varias banderas (8/12 en SmolVLA) frente a una sola (17/19), lo que indica limitaciones en desambiguacion de metas.
- No se documentan sesgos, riesgo de alucinacion ni comportamiento fuera de distribucion; al ser una politica de control, el riesgo principal es de seguridad fisica si se despliega sin supervision.
- El repositorio mezcla dataset y checkpoints; conviene descargar solo las rutas necesarias con `allow_patterns` para no arrastrar el 1,1 GB completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/erik19g/agentic-robotics-group37-ex2
- Modelo base de SmolVLA: https://huggingface.co/lerobot/smolvla_base
- Ecosistema LeRobot: https://github.com/huggingface/lerobot
- Documentacion de LeRobotDataset: https://huggingface.co/docs/lerobot
