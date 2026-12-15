# EmbodiedCity/MAWAM

## Resumen
MAWAM (Multi-Agent World Action Model) es un modelo de accion y mundo para robotica colaborativa desarrollado por EmbodiedCity junto con la Universidad de Ciencia y Tecnologia de China, la Universidad de Nanjing, la Academia de Zhongguancun, la Universidad de Tsinghua y Manifold AI. Extiende los modelos world-action de un solo cuerpo a lo largo de un eje de agentes explicito: varios robots imaginan conjuntamente sus observaciones futuras y despues decodifican acciones especificas de su morfologia bajo pesos compartidos. Se construye sobre LingBot-VA (`robbyant/lingbot-va-base`) y se publica como siete checkpoints BF16 de `Stage2WanTransformer3DModel` con unos 6,24 mil millones de parametros cada uno (~12,49 GB en safetensors). Su relevancia radica en que aborda la coordinacion multi-robot sin ramas de red especificas por robot: el numero de parametros es independiente del tamano del equipo. Se evalua en las siete tareas de simulacion de MA-Bench que requieren necesariamente varios agentes y se transfiere a ejecucion en lazo cerrado en tiempo real sobre un equipo heterogeneo Franka FR3 + AgileX Cobot Magic de doble brazo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer 3D (`Stage2WanTransformer3DModel`, variante `shared_theta_v1`), 30 bloques DiT |
| Parametros totales | ~6,24 mil millones (1.233 tensores) por checkpoint |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana temporal definida por chunking de latentes de video, no por tokens de texto) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; los pesos se publican en BF16 |
| Idiomas soportados | No disponible (modelo de robotica, no de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`diffusion_pytorch_model.safetensors`), BF16 |

## Arquitectura y entrenamiento
MAWAM emplea un transformer de difusion causal compartido entre todos los robots del equipo. La atencion propia causal conjunta alinea los latentes de video futuro predichos por cada robot antes de decodificar las acciones, de modo que el coste en parametros no crece con el numero de agentes N. Cada bloque combina una atencion cruzada local de rol con una atencion cruzada global de tarea con compuerta, y se anaden codificaciones fisicas Fourier fijas de identificacion, vectores de rol normalizados y mascaras binarias de vista y accion para diferenciar agentes sin ramas de red por robot. El backbone tiene 30 bloques DiT, 24 cabezas de dimension 128 (3072), dimension FFN de 14336 y RoPE 3D.

La interfaz de video usa latentes de 48 canales con patch `[1, 2, 2]` a 6,25 Hz RGB (tres ranuras de camara por agente, con mascara de vista para robots de un solo brazo). La interfaz de accion unificada es un espacio de 30 dimensiones con mascara binaria de morfologia: 8 dimensiones activas para Panda/UR5 y 16 para ALOHA de doble brazo, a 25 Hz de control. El modelo se afina desde `robbyant/lingbot-va-base` y se evalua sobre el dataset MA-Bench. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO (no son tecnicas habituales en modelos de robotica).

## Capacidades
- Prediccion conjunta de observaciones futuras (video latente) para varios robots simultaneamente.
- Decodificacion de acciones especificas de morfologia bajo pesos compartidos para equipos homogeneos y heterogeneos.
- Coordinacion multi-agente con distintos regimenes temporales: asincrono, parcialmente sincronizado y sincronizado.
- Complementariedad espacial, informacional y de capacidad entre agentes (segun las tareas de MA-Bench).
- Acondicionamiento jerarquico de lenguaje (tarea global) y de identidad/rol (agente local).
- Control a 25 Hz con chunking de latentes de video.
- No dispone de generacion de texto, tool calling, razonamiento simbolico ni capacidades multilingues: es un modelo de accion y mundo para robotica.

## Casos de uso
- Manipulacion colaborativa de doble brazo en laboratorio: el modelo coordina dos ALOHA que deben colocar cuencos conjuntamente, aprovechando la atencion causal conjunta para alinear sus predicciones antes de actuar.
- Equipos heterogeneos brazo + plataforma movil: permite que un Panda y un UR5, con morfologias y dimensiones de accion distintas, compartan pesos y se coordinen en tareas como verter y recoger, gracias a la mascara binaria de morfologia.
- Tareas que exigen informacion distribuida: en "Find common color" dos robots deben intercambiar observaciones para identificar un color comun, algo que un modelo de un solo agente no puede resolver.
- Sincronizacion de tareas con dependencia temporal: en "Lift tray, keep blocks" y "Lift tray, pour food", el regimen sincrono del modelo asegura que ambos robots actuen en fase.
- Transferencia a robot real en lazo cerrado: el sistema se ha llevado a ejecucion en tiempo real sobre Franka FR3 + AgileX Cobot Magic, lo que permite usarlo como politica de control en montajes fisicos.
- Investigacion en world-action models: sirve como linea base reproducible sobre MA-Bench para comparar metodos de imaginacion conjunta multi-agente.
- Planificacion de politicas con chunking: el chunking de latentes permite reducir la frecuencia de inferencia manteniendo control a 25 Hz, util en entornos con computo limitado.

## Benchmarks y rendimiento
No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card menciona evaluacion en las siete tareas multi-agente de MA-Bench y transferencia a robot real, pero no incluye cifras de exito ni comparativas cuantitativas.

## Requisitos de hardware
- VRAM estimada para inferencia: cada checkpoint pesa ~12,49 GB en BF16, por lo que se necesita al menos ~13-16 GB de VRAM solo para pesos, mas memoria para latentes de video, activaciones y el estado del equipo multi-agente.
- GPU recomendadas: A100 40/80 GB, H100, o GPUs de 24 GB como RTX 4090 para un unico checkpoint con margen ajustado.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) o similar; en GPUs de 16 GB requeriria cuantizacion, no documentada en la informacion disponible.
- Opciones de despliegue: libreria `diffusers` (el repo se etiqueta con `diffusers`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; la model card indica control a 25 Hz y chunking de latentes, pero no publica cifras de latencia por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Multi-agente | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MAWAM | ~6,24 B por checkpoint | World-action diffusion transformer | Si, nativo | Apache 2.0 | Hugging Face (7 checkpoints) |
| LingBot-VA (`robbyant/lingbot-va-base`) | No disponible | World-action de un solo cuerpo | No | No disponible | Hugging Face |
| Modelos world-action de un solo agente | No disponible | Prediccion de video + accion | No | Variable | Variable |

La comparativa cuantitativa con alternativas concretas no esta disponible en la informacion proporcionada; el unico pariente directo identificado es LingBot-VA, del que MAWAM parte como modelo base.

## Limitaciones y advertencias
- Es un modelo de robotica, no de lenguaje: no genera texto ni responde a prompts conversacionales.
- Los checkpoints publicados estan especializados por tarea de MA-Bench (siete tareas), no son un modelo generalista.
- El rendimiento fuera de las tareas y morfologias de MA-Bench (ALOHA, Panda, UR5) no esta documentado.
- La interfaz de accion asume un espacio de 30 dimensiones con mascara de morfologia; robots con otra configuracion requeririan adaptacion.
- Riesgo de alucinacion en el sentido de predicciones de video futuro inconsistentes con la fisica real; no se documentan tasas de fallo.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales de los datos de entrenamiento (MA-Bench).
- El repo ocupa 87,4 GB por los siete checkpoints; desplegar todos simultaneamente exige almacenamiento y VRAM considerables.
- No se documentan sesgos ni evaluaciones de robustez fuera de simulacion y del montaje real descrito.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/EmbodiedCity/MAWAM
- Pagina del proyecto: https://embodiedcity.github.io/MAWAM/
- Paper (arXiv): https://arxiv.org/abs/2611.29501
- Paper (PDF): https://arxiv.org/pdf/2611.29501
- Dataset MA-Bench: https://huggingface.co/datasets/EmbodiedCity/MA-Bench
- Repositorio GitHub: https://github.com/EmbodiedCity/MAWAM
- Modelo base LingBot-VA: https://huggingface.co/robbyant/lingbot-va-base
