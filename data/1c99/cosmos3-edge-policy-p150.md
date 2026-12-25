# 1c99/cosmos3-edge-policy-p150

## Resumen

`1c99/cosmos3-edge-policy-p150` es un paquete de despliegue que empaqueta el modelo de politica robotica `nvidia/Cosmos3-Edge-Policy-DROID` de NVIDIA para ejecutarse sobre el acelerador Tenstorrent p150 mediante el servidor `tt-dit-server`. Los pesos son los originales del modelo base, sin modificar; lo que aporta este repositorio es la integracion con el stack de Tenstorrent (`tt-model-manager` 0.1.0, esquema de manifiesto 5.1), los perfiles de servicio y la imagen de contenedor necesaria para lanzarlo.

El modelo es un world action model orientado a la manipulacion con el brazo Franka de DROID: toma una observacion multimodal (tres camaras, posiciones articulares, estado del gripper y la instruccion en lenguaje natural) y devuelve un bloque de 32 pasos de comandos absolutos de articulacion y gripper a 15 Hz, opcionalmente acompanado del video imaginado del despliegue. Su arquitectura son dos torres transformer de 28 capas y 1.4B parametros cada una que comparten todas las capas de atencion, con difusion por flow matching para denoising conjunto de video y acciones.

La relevancia es doble: por un lado, publica una politica robotica de referencia de NVIDIA en un formato ejecutable fuera de GPU NVIDIA, sobre hardware Tenstorrent; por otro, expone el modelo propio del autor mediante HTTP en el puerto 20000, con endpoints `/predict`, `/rollout`, `/health` e `/info`. El repositorio tiene 1.0 GB, cero descargas y cero likes en el momento de la consulta, y se publico el 25 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de dos torres (28 capas cada una) con atencion compartida entre torres; torre de comprension y torre de generacion con denoising por flow matching (UniPC) |
| Parametros totales | 2.8B (1.4B por torre) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la entrada es una unica observacion, no una ventana de texto) |
| Tipos de cuantizacion | No disponible como cuantizacion de pesos; pesos en bf16; el perfil `accurate` usa HiFi4 en matmul y atencion y el perfil `fast` usa HiFi2 |
| Idiomas soportados | No disponible (el prompt de tarea es texto; no se declaran idiomas) |
| Licencia | OpenMDW License 1.1 (etiqueta `license: other` con `license_name: openmdw-license-1.1`) |
| Formato de pesos | Pesos del checkpoint original `nvidia/Cosmos3-Edge-Policy-DROID` descargados del Hub al iniciar; manifiesto de `tt-model-manager` (esquema 5.1); repo de 1.0 GB |

Datos adicionales de despliegue:

| Parametro | Valor |
|---|---|
| Hardware objetivo | Tenstorrent p150 (malla P150) |
| Perfiles de servicio | `accurate` (por defecto) y `fast` |
| Servidor | HTTP propio en el puerto 20000 (o el siguiente libre) |
| Endpoints | `POST /predict`, `POST /rollout`, `GET /health`, `GET /info` |
| Frecuencia de salida | 15 Hz, 32 pasos por bloque (7 articulaciones + gripper, 8 floats por fila) |
| Video imaginado | 33 fotogramas a 528 x 640, decodificacion en host (decenas de segundos en CPU) |
| Pasos de denoising | 4 pasos UniPC con classifier-free guidance 3.0 |

## Arquitectura y entrenamiento

El modelo base es un world action model con dos torres transformer de 28 capas y 1.4B parametros cada una que comparten todas las capas de atencion. La torre de comprension procesa el prompt de tarea y la observacion; la torre de generacion denoising de forma conjunta un video de 33 fotogramas que cubre los siguientes 2.2 segundos (con latentes de Wan2.2) y 33 filas de accion. El denoising usa flow matching con 4 pasos de UniPC y classifier-free guidance de 3.0.

La observacion de entrada es una composicion de 640x540 que coloca la camara de muneca arriba y las dos camaras exteriores abajo a mitad de tamano, junto con las 7 posiciones articulares en radianes, la posicion del gripper (0 abierto, 1 cerrado) y el prompt de tarea. La salida es un bloque de 32 pasos de posiciones articulares absolutas y comandos de gripper a 15 Hz; bajo peticion, el servidor devuelve tambien el video imaginado del despliegue (33 fotogramas de 528 x 640, incluida la observacion).

Los detalles de datos de entrenamiento, composicion del dataset, numero de tokens y si hubo RLHF o DPO no se proporcionan en la informacion disponible: la model card remite a la del modelo original `nvidia/Cosmos3-Edge-Policy-DROID` para datos de entrenamiento, evaluacion y el benchmark RoboLab. El codigo del modelo sigue el `cosmos-framework` de NVIDIA y su port a diffusers. La innovacion de este paquete concreto es la portabilidad a Tenstorrent p150: kernels compilados para el dispositivo, dos perfiles de precision numerica y un servidor HTTP con la forma de peticion y respuesta propia del modelo.

## Capacidades

- Prediccion de acciones de manipulacion robotica: genera bloques de 32 pasos (7 articulaciones en radianes mas gripper) a 15 Hz para el brazo Franka de DROID.
- Entrada multimodal compuesta: tres camaras (muneca, exterior 1, exterior 2) o una imagen compuesta ya preparada a 640x540, mas posiciones articulares y estado del gripper.
- Condicionamiento por prompt en lenguaje natural: la tarea se pasa como cadena en el campo `prompt`.
- Generacion de video imaginado del despliegue: endpoint `/rollout`, con 33 fotogramas de 528 x 640 que muestran la observacion primero y la evolucion prevista despues.
- Control de determinismo: el campo `seed` fija el ruido; la misma semilla produce el mismo bloque de acciones.
- Perfiles de precision seleccionables en servicio: `accurate` (HiFi4, exponencial exacta, rope y flujo residual en fp32) y `fast` (HiFi2, exponencial aproximada, rope en bf16).
- Informe de estado y trazabilidad: `GET /health` y `GET /info`; la respuesta incluye `model`, `backend`, `profile`, `seed`, `fps` y `timing_ms` de la llamada.
- No expone una API de chat compatible con OpenAI: la forma de peticion y respuesta es la del modelo.
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues.

## Casos de uso

- Evaluacion de politicas sobre observaciones DROID grabadas: usar `/predict` con el JSON de una observacion held-out para obtener el bloque de 32 acciones y compararlo con otros modelos de politica sobre exactamente la misma entrada.
- Analisis de rollouts imaginados: invocar `/rollout` para recuperar el video de 33 fotogramas y estudiar si la trayectoria prevista es coherente con las acciones emitidas, util para depurar politicas antes de llevarlas a un simulador.
- Comparacion de politicas en benchmark RoboLab: el modelo base remite a RoboLab para evaluacion, y este paquete permite ejecutar la politica en hardware Tenstorrent y contrastar resultados con ejecuciones en GPU NVIDIA.
- Investigacion de cuantizacion y precision numerica en aceleradores: los perfiles `accurate` y `fast` del mismo modelo permiten medir la deriva de las acciones entre HiFi4 y HiFi2 sobre una misma observacion y semilla.
- Reproducibilidad de experimentos: el campo `seed` y el clonado de la observacion con los ficheros de muestra (`droid_000016_0058` y su sidecar) permiten reproducir una peticion concreta y verificar la estabilidad del chunk de acciones ante cambios de perfil o de backend.
- Integracion en una pila de investigacion con servidor propio: el servidor HTTP del puerto 20000 con peticion JSON de imagenes en base64, mas posiciones articulares y gripper, se puede llamar desde un script en Python (`client.py` enviando a `--url` o generando `req.json` con `--out`) para alimentar un bucle de simulacion.
- Estudio de fallos en robotica: capturar el video imaginado y las acciones para tareas concretas con el brazo Franka y revisar discrepancias entre promesa y ejecucion, sin conexion a robot real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la model card original de `nvidia/Cosmos3-Edge-Policy-DROID` para el benchmark RoboLab y los datos de evaluacion.

Rendimiento de servicio declarado en la card (plataforma de medida: PC AMD Ryzen 7 9700X, ASRock B850M, 64 GB DDR5, Tenstorrent p150a por PCIe Gen5 x16, Ubuntu 24.04.5, tt-metal 18b718f8):

| Dato | Valor |
|---|---|
| Frecuencia de las acciones | 15 Hz |
| Tiempo de arranque | Compilacion de kernels en el primer arranque, varios minutos |
| Decodificacion del video imaginado | Decenas de segundos en CPU (en host) |
| Latencia por peticion | No disponible como cifra; la respuesta incluye `timing_ms.model_call` y `timing_ms.total` |

## Requisitos de hardware

- Acelerador: Tenstorrent p150 (malla P150, PCIe Gen5 x16 en la plataforma de medida). Requisito declarado en la card.
- Otro hardware: no se indica soporte para GPU NVIDIA, GPU de consumo ni CPU.
- Software: Docker y la CLI de Tenstorrent `tt` (`uv tool install tenstorrent`), o `tt-model` de forma independiente.
- Arranque: `tt serve 1c99/cosmos3-edge-policy-p150` descarga la imagen Docker y los pesos de `nvidia/Cosmos3-Edge-Policy-DROID` en la revision `acdc72b2dec7057255a43b9a9c35f8e1d5bd69ab` en la cache de Hugging Face (no van dentro de la imagen), y levanta el servidor en el puerto 20000 o el siguiente libre.
- Servidor listo cuando el log muestra `Application startup complete`.
- Opciones de despliegue: servidor propio del modelo sobre `tt-dit-server`, gestionado por `tt-model-manager` 0.1.0. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: solo se declaran la frecuencia de 15 Hz y los campos `timing_ms` en la respuesta; no hay cifras publicadas de tokens por segundo ni de latencia extremo a extremo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `1c99/cosmos3-edge-policy-p150` | 2x1.4B (dos torres de 28 capas) | Una observacion: tres camaras 640x540, 7 articulaciones, gripper y prompt | 32 acciones a 15 Hz; video imaginado opcional de 33 fotogramas | OpenMDW 1.1 | Ejecutable en Tenstorrent p150 via `tt serve`; 1.0 GB en el Hub |
| `nvidia/Cosmos3-Edge-Policy-DROID` | Mismo modelo, sin modificar | No detallado en la informacion disponible | No detallado en la informacion disponible | OpenMDW 1.1 | Hub de Hugging Face; pesos originales |
| Otras politicas DROID de la misma familia | No disponible | No disponible | No disponible | No disponible | No disponible |

No hay datos suficientes en la informacion proporcionada para comparar con modelos de tercera parte en parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Uso previsto restringido: investigacion en aprendizaje robotico sobre observaciones DROID grabadas o simuladas, comparacion con otras politicas y estudio de acciones y rollouts imaginados. No debe usarse para controlar un robot cerca de personas sin las salvaguardas de una pila robotica real.
- La licencia es OpenMDW License 1.1 con etiqueta `license: other`; en el Hub figura `license_link` apuntando a `nvidia/Cosmos3-Edge-Policy-DROID`. Conviene revisar los terminos exactos del modelo base antes de uso comercial.
- La salida es de una sola observacion: no hay ventana de contexto conversacional ni estado mantenido entre peticiones; cada llamada parte de la observacion que se envia.
- El servidor no es compatible con OpenAI: los clientes deben adaptarse al esquema JSON propio de `/predict` y `/rollout`.
- El determinismo depende de `seed`; con semilla distinta cambia el chunk de acciones.
- El resto del contenido de la model card citada se corta a mitad de frase en la linea de "Expected performance", por lo que no se dispone de mas datos de rendimiento, latencia ni evaluacion.
- Riesgo de alucinacion en el video imaginado: los fotogramas generados son una prediccion del modelo, no una medida, y pueden no corresponderse con la ejecucion real.
- Errores documentados del servidor: 400 para imagenes no decodificables, 413 para imagenes demasiado grandes, 422 para campo ausente o mal formado, 503 mientras carga el modelo, 500 si el chunk no es finito.
- El primer arranque compila kernels durante varios minutos; no es un despliegue de arranque instantaneo.
- Repositorio con cero descargas y cero likes en el momento de la consulta: el ecosistema de usuarios que lo respalden es minimo.
- No se declaran sesgos, cobertura de idiomas ni composicion del dataset de entrenamiento; debe consultarse la model card de `nvidia/Cosmos3-Edge-Policy-DROID`.
- No hay datos de cuantizacion a menores precisiones ni de ejecucion en GPU de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/1c99/cosmos3-edge-policy-p150
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Edge-Policy-DROID
- Repositorio cosmos-framework de NVIDIA: https://github.com/NVIDIA/cosmos-framework
- Herramienta tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Prerrequisitos de la CLI de Tenstorrent: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
- Cliente y muestras del paquete: https://huggingface.co/1c99/cosmos3-edge-policy-p150/resolve/main/code/tt_cosmos3_policy/server/client.py
- Revision de pesos referenciada: `acdc72b2dec7057255a43b9a9c35f8e1d5bd69ab` en `nvidia/Cosmos3-Edge-Policy-DROID`
