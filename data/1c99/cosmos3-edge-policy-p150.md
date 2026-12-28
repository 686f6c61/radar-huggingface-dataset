# 1c99/cosmos3-edge-policy-p150

## Resumen

Cosmos3-Edge-Policy-P150 es un paquete de despliegue para hardware Tenstorrent p150 del modelo Cosmos3-Edge-Policy-DROID de NVIDIA, un "world action model" orientado a robotica y ajustado sobre el conjunto de datos DROID para el brazo robotico Franka. El autor del paquete es 1c99 y publica los pesos sin modificar del modelo base de NVIDIA, junto con el codigo de servidor propio del modelo y las herramientas de Tenstorrent (tt-cli y tt-model-manager 0.1.0). Se distribuye con un repositorio de 1.0 GB y etiquetas especificas de hardware p150.

El modelo resuelve un problema concreto de robotica: dado un prompt de tarea y una observacion multimodal (imagenes de tres camaras, posicion articular y estado del gripper), genera un bloque de 32 pasos de acciones a 15 Hz (posiciones articulares absolutas y comandos de gripper) y, opcionalmente, un video imaginado del rollout de 33 fotogramas. La arquitectura combina dos torres transformer de 28 capas y 1.4B de parametros cada una que comparten cada capa de atencion; una torre de comprension lee el prompt y otra de generacion denoisa conjuntamente video y acciones mediante flow matching.

Es relevante ahora porque permite evaluar y reproducir la politica DROID de NVIDIA sobre aceleradores Tenstorrent p150, con dos perfiles de servicio (fast y accurate) documentados y un servidor HTTP propio explicito para `/predict`, `/rollout`, `/health` e `/info`, no para chat. El paquete esta pensado para investigacion en aprendizaje de robots, no para control real de robots cerca de personas sin un stack de seguridad completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de dos torres (comprension y generacion) de 28 capas cada una, 1.4B parametros por torre, atencion compartida entre torres; denoising conjunto de video y acciones con flow matching UniPC y latentes Wan2.2 |
| Parametros totales | 1.4B por torre (2.8B en total) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos en bf16 (dtype del checkpoint base); perfiles fast y accurate con matmuls HiFi2/HiFi4 y acumulacion fp32 en Tenstorrent p150 |
| Idiomas soportados | No disponibles |
| Licencia | OpenMDW License 1.1 (license_name: openmdw-license-1.1) |
| Formato de pesos | Pesos de nvidia/Cosmos3-Edge-Policy-DROID (acdc72b2dec7057255a43b9a9c35f8e1d5bd69ab) descargados del cache de Hugging Face; formato concreto no disponible |

## Arquitectura y entrenamiento

El modelo se basa en Cosmos3-Edge-Policy-DROID de NVIDIA: dos torres transformer de 28 capas y 1.4B parametros cada una que comparten cada capa de atencion. La torre de comprension procesa el prompt de tarea y la torre de generacion denoisa conjuntamente un video de 33 fotogramas (los 2.2 segundos siguientes, con latentes Wan2.2) y 33 filas de acciones. El proceso usa flow matching con 4 pasos de UniPC y classifier-free guidance de 3.0. La observacion de entrada es una composicion de 640x540 con la camara de muneca arriba y las dos camaras exteriores debajo, a mitad de tamano, junto con las 7 posiciones articulares, la posicion del gripper y la tarea.

El paquete de 1c99 no modifica los pesos del modelo base; anade el codigo de servidor y los perfiles de despliegue para Tenstorrent p150. Segun la model card, el codigo sigue el cosmos-framework de NVIDIA y su port a diffusers. El perfil `fast` usa pesos bf16, matmuls HiFi2 con acumulacion fp32, SDPA con exponencial aproximada y rope en bf16, con residual stream en fp32. El perfil `accurate` (por defecto) usa matmuls HiFi4 y SDPA con acumulacion fp32, exponencial exacta, y rope y residual stream en fp32. No hay informacion disponible sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO en la documentacion proporcionada.

## Capacidades

- Generacion de bloques de accion de 32 pasos a 15 Hz: 7 posiciones articulares absolutas en radianes y posicion del gripper por paso.
- Generacion condicionada por prompt de tarea, 3 camaras (muneca, exterior_1, exterior_2), posicion articular de 7 grados de libertad y posicion del gripper.
- Generacion de video imaginado del rollout: 33 fotogramas de 528x640 mediante el endpoint `/rollout`, con decodificacion en host.
- Control de aleatoriedad mediante `seed`: la misma semilla produce el mismo bloque de acciones.
- Soporte de dos perfiles de precision en p150: `fast` y `accurate` (por defecto).
- Servidor HTTP propio con endpoints `/predict`, `/rollout`, `/health` e `/info`; no es una API compatible con OpenAI.
- No se documentan capacidades de chat, tool calling, agentes, vision general, audio ni multilingueismo; el pipeline es `robotics`.
- Entrada alternativa de imagen compuesta unica en lugar de las tres camaras separadas, redimensionada a 640x540 si es necesario.

## Casos de uso

- Evaluacion de la politica DROID sobre observaciones grabadas de DROID: se envia una observacion held-out (el paquete incluye `droid_000016_0058` con JSON y tres PNG) a `/predict` para obtener el bloque de 32 acciones y compararlo con otras politicas o con registros de referencia.
- Estudio de rollouts imaginados: se usa `/rollout` con la misma observacion y semilla para obtener los 33 fotogramas de video, de modo que un investigador puede analizar si la trayectoria visual imaginada es coherente con las acciones generadas.
- Benchmark reproducido sobre p150: el paquete fija los pesos en el commit `acdc72b2dec7057255a43b9a9c35f8e1d5bd69ab` de nvidia/Cosmos3-Edge-Policy-DROID y el perfil de precision, lo que permite comparar latencias y salidas entre ejecuciones.
- Comparacion de perfiles fast frente a accurate: el mismo payload y la misma semilla pueden enviarse a ambos perfiles para medir el efecto de HiFi2 frente a HiFi4 en las acciones y los tiempos (`timing_ms` en la respuesta).
- Simulacion de tareas de manipulacion con el brazo Franka en DROID: se compone la entrada de camaras (muneca arriba, dos exteriores debajo) y se usa el prompt de tarea para obtener el chunk de acciones, util en estudios de imitacion dentro de entornos simulados.
- Analisis de sensibilidad al prompt y a la semilla: variando `prompt` y `seed` en `/predict` se puede estudiar la dispersion de las acciones generadas para una misma observacion sin reentrenar el modelo.
- Integracion en pipelines de evaluacion offline: el cliente `code/tt_cosmos3_policy/server/client.py` puede generar el cuerpo JSON (`--out req.json`) sin enviarlo, lo que facilita construir lotes de pruebas o revisar el payload antes de ejecutar en p150.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona el benchmark RoboLab en la model card original de nvidia/Cosmos3-Edge-Policy-DROID, pero no incluye cifras de resultados.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent p150 (la model card cita un equipo de pruebas con Tenstorrent p150a por PCIe Gen5 x16, AMD Ryzen 7 9700X, ASRock B850M, 64 GB DDR5 y Ubuntu 24.04.5 con tt-metal 18b718f8).
- Memoria de acelerador estimada: no disponible en la informacion proporcionada.
- GPU consumer: el paquete esta preparado para Tenstorrent p150 y no se documenta soporte en GPU NVIDIA o AMD.
- Despliegue: `tt serve 1c99/cosmos3-edge-policy-p150` (con Tenstorrent CLI, `uv tool install tenstorrent`) o `tt-model serve 1c99/cosmos3-edge-policy-p150` sin tt-cli; requiere Docker y descarga la imagen Docker mas los pesos de nvidia/Cosmos3-Edge-Policy-DROID en el cache de Hugging Face.
- Puertos y arranque: el servidor escucha en el puerto 20000 o en el siguiente libre; la primera ejecucion compila kernels para el dispositivo y tarda varios minutos; el servidor esta listo cuando registra `Application startup complete`.
- Perfiles: `fast` (bf16, HiFi2, SDPA con exponencial aproximada, rope bf16, residual fp32) y `accurate` por defecto (bf16, HiFi4, SDPA con acumulacion fp32 y exponencial exacta, rope y residual fp32).
- Latencia y throughput: la respuesta incluye `timing_ms` con `model_call` y `total`, pero no se publican valores numericos; la decodificacion del video imaginado de `/rollout` tarda decenas de segundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pipeline | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 1c99/cosmos3-edge-policy-p150 | 2 x 1.4B (dos torres) | No disponible | robotics | OpenMDW 1.1 | Hugging Face, 0 descargas y 0 likes en la informacion disponible; requiere p150 |
| nvidia/Cosmos3-Edge-Policy-DROID | 2 x 1.4B (dos torres), segun la model card citada | No disponible | robotics | OpenMDW 1.1, segun el enlace de licencia | Modelo base en Hugging Face; pesos en el commit acdc72b2dec7057255a43b9a9c35f8e1d5bd69ab |
| Otras politicas de robotica comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica alternativa identificada en la informacion es el modelo base de NVIDIA, del que este paquete hereda los pesos sin modificar y al que anade el empaquetado para Tenstorrent p150. No hay datos de benchmarks para comparar rendimiento entre ambos.

## Limitaciones y advertencias

- Uso previsto limitado a investigacion en aprendizaje de robots: la model card indica explicitamente que no debe usarse para controlar un robot cerca de personas sin las salvaguardas de un stack de robot real.
- Los pesos no estan modificados respecto a nvidia/Cosmos3-Edge-Policy-DROID; el paquete solo aporta el servidor y los perfiles de despliegue para p150.
- La API no es compatible con OpenAI: los formatos de peticion y respuesta son propios del modelo, lo que impide conectarlo directamente a clientes de chat genericos.
- Dependencia fuerte de hardware y software: requiere Tenstorrent p150, Docker, tt-cli o tt-model, y tt-metal; no se documenta ejecucion en GPU convencional.
- Riesgos de alucinacion y sesgos: no se documentan en la informacion disponible, pero al tratarse de un modelo generativo de acciones y video existe el riesgo de acciones o rollouts imaginados no fiables; no hay datos de evaluacion publicados aqui para cuantificarlo.
- La decodificacion del video de `/rollout` en el host tarda decenas de segundos en CPU, lo que limita su uso en bucles de tiempo real.
- Codigos de error documentados: 400 para imagenes no decodificables, 413 para imagenes sobresalientes de tamano, 422 para campos ausentes o mal formados, 503 mientras carga el modelo y 500 para un chunk no finito.
- Licencia OpenMDW License 1.1: las condiciones de uso comercial no se detallan en la informacion proporcionada; conviene revisar el enlace de licencia del modelo base antes de usarlo en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de adopcion ni de mantencion a largo plazo.
- Idiomas soportados y longitud de contexto no disponibles, por lo que no se puede evaluar el comportamiento multilingue ni entradas de prompt largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/1c99/cosmos3-edge-policy-p150
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Edge-Policy-DROID
- Licencia (enlace del modelo base): https://huggingface.co/nvidia/Cosmos3-Edge-Policy-DROID
- Repositorio NVIDIA cosmos-framework: https://github.com/NVIDIA/cosmos-framework
- Tenstorrent tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Tenstorrent CLI y prerrequisitos: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
- Cliente de ejemplo del servidor: https://huggingface.co/1c99/cosmos3-edge-policy-p150/resolve/main/code/tt_cosmos3_policy/server/client.py
- Observacion de ejemplo (JSON): https://huggingface.co/1c99/cosmos3-edge-policy-p150/resolve/main/code/tt_cosmos3_policy/samples/droid_000016_0058.json
