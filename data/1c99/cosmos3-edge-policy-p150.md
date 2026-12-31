# 1c99/cosmos3-edge-policy-p150

## Resumen

Cosmos3-Edge-Policy-DROID es un world action model de NVIDIA orientado a la manipulacion robotica con el brazo Franka del dataset DROID. El paquete `1c99/cosmos3-edge-policy-p150` publicado por el usuario 1c99 no modifica los pesos originales: los reempaqueta para ejecutarse en hardware Tenstorrent p150 mediante el servidor HTTP propio del modelo y el gestor `tt-model-manager` 0.1.0 (esquema de manifiesto 5.1).

El modelo combina dos torres transformer de 28 capas y 1.4B parametros cada una (2.8B totales) que comparten todas las capas de atencion. La torre de comprension procesa el prompt de la tarea y la torre de generacion desruidiza conjuntamente un video de 33 fotogramas (los siguientes 2.2 segundos, con latentes de Wan2.2) y 33 filas de acciones, en 4 pasos de flow matching UniPC con classifier-free guidance de 3.0. La salida es un chunk de 32 pasos de posiciones articulares absolutas y comandos de pinza a 15 Hz.

Es relevante porque permite ejecutar una politica robotica de NVIDIA sobre aceleradores Tenstorrent, con perfiles de servicio seleccionables (`fast` y `accurate`) que ajustan precision numerica a latencia, y porque expone tanto las acciones como el video imaginado del rollout para analisis e investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Doble torre transformer (28 capas cada una) con capas de atencion compartidas; torre de comprension y torre de generacion; difusion por flow matching UniPC sobre latentes de video Wan2.2 |
| Parametros totales | 2.8B (dos torres de 1.4B cada una) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 para pesos; fp32 en el residual stream y en las partes de host; perfil `fast` con matmuls HiFi2 y perfil `accurate` con matmuls HiFi4 y acumulacion fp32 |
| Idiomas soportados | no disponible (entrada textual limitada al prompt de tarea) |
| Licencia | OpenMDW License 1.1 (`license: other`, `license_name: openmdw-license-1.1`) |
| Formato de pesos | safetensors del checkpoint `nvidia/Cosmos3-Edge-Policy-DROID` (commit acdc72b2dec7057255a43b9a9c35f8e1d5bd69ab), descargados aparte de la imagen Docker |

## Arquitectura y entrenamiento

La arquitectura es un world action model con dos torres transformer de 28 capas y 1.4B de parametros cada una que comparten todas las capas de atencion. La torre de comprension lee el prompt de la tarea; la torre de generacion desruidiza a la vez un video de 33 fotogramas que cubre los siguientes 2.2 segundos y 33 filas de acciones. El proceso de generacion usa flow matching UniPC con 4 pasos y classifier-free guidance de 3.0, y trabaja sobre latentes de Wan2.2.

La entrada es una observacion unica: una imagen compuesta de 640x540 con la camara de muneca arriba y las dos camaras exteriores abajo, las 7 posiciones articulares, la posicion de la pinza y el texto de la tarea. La salida es un chunk de 32 pasos de posiciones articulares absolutas y comandos de pinza a 15 Hz, y de forma opcional el video imaginado del rollout. No se proporcionan en la informacion disponible datos sobre volumen o composicion del conjunto de entrenamiento, ni sobre uso de RLHF o DPO; la model card remite a la ficha original de NVIDIA para datos de entrenamiento y evaluacion.

## Capacidades

- Generacion de acciones roboticas: produce chunks de 32 pasos con 7 posiciones articulares (radianes) y posicion de pinza a 15 Hz.
- Imagined rollout opcional: mediante `POST /rollout` devuelve un video de 33 fotogramas (528x640) que incluye la observacion inicial.
- Condicionamiento multimodal de entrada: tres camaras DROID (muñeca, exterior_1, exterior_2) o una imagen compuesta, mas estado articular, pinza y prompt de tarea.
- Control por semilla: el parametro `seed` fija el ruido y hace determinista el chunk generado.
- Perfiles de servicio: `fast` (matmuls HiFi2, exponencial aproximada, rope en bf16) y `accurate` (por defecto; matmuls HiFi4, exponencial exacta, rope y residual stream en fp32).
- Servidor HTTP propio con endpoints `POST /predict`, `POST /rollout`, `GET /health` y `GET /info`; no es una API compatible con OpenAI.
- Codigos de error definidos: 400 para imagenes no decodificables, 413 para imagenes demasiado grandes, 422 para campos ausentes o mal formados, 503 mientras carga el modelo y 500 para chunks no finitos.
- No dispone de tool calling, function calling, modo de razonamiento ni capacidades multilingues documentadas.

## Casos de uso

- Investigacion en aprendizaje robotico con observaciones DROID grabadas o simuladas: se envia una observacion al endpoint `/predict` y se compara el chunk de acciones con el de otras politicas sobre las mismas entradas.
- Analisis de rollouts imaginados: usando `/rollout` se obtiene el video de 2.2 segundos que el modelo anticipa, util para estudiar la coherencia entre accion y prediccion visual antes de ejecutar nada.
- Evaluacion comparativa de precisiones: los perfiles `fast` y `accurate` permiten medir el impacto de HiFi2 frente a HiFi4 y de la exponencial aproximada en la calidad del chunk y en el tiempo de respuesta.
- Reproduccion determinista de experimentos: fijando `seed` se obtiene siempre el mismo chunk para la misma observacion, lo que facilita la depuracion y la comparacion entre configuraciones.
- Docencia y formacion en politicas de accion: el modelo sirve para explicar como un world action model desruidiza video y acciones conjuntamente a partir de latentes Wan2.2 y flow matching UniPC.
- Integracion en pipelines de investigacion con Tenstorrent: el servidor HTTP en el puerto 20000 permite que scripts de evaluacion consuman el modelo mediante peticiones JSON, con cliente de referencia en `code/tt_cosmos3_policy/server/client.py`.
- Pruebas de portabilidad de pesos: al no modificar los pesos originales, el paquete sirve para validar el empaquetado de `tt-model-manager` frente al checkpoint de NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona el benchmark RoboLab pero remite a la ficha original de `nvidia/Cosmos3-Edge-Policy-DROID` para las cifras de evaluacion. Los unicos datos de rendimiento aportados son cualitativos: la primera puesta en marcha compila kernels para el dispositivo y tarda varios minutos, y la decodificacion del video de `/rollout` en CPU tarda decenas de segundos. El entorno de pruebas declarado es un PC con AMD Ryzen 7 9700X, ASRock B850M, 64 GB DDR5, Tenstorrent p150a por PCIe Gen5 x16, Ubuntu 24.04.5 y tt-metal 18b718f8.

## Requisitos de hardware

- Acelerador obligatorio: Tenstorrent p150 (malla P150). No se documenta ejecucion en GPU NVIDIA ni AMD.
- Memoria: no disponible la VRAM equivalente; el paquete ocupa 1.0 GB en el repositorio y descarga los pesos originales de `nvidia/Cosmos3-Edge-Policy-DROID` en el cache de Hugging Face.
- No cabe en GPU de consumo: el modelo depende de tt-metal y del hardware p150.
- Despliegue: `tt serve 1c99/cosmos3-edge-policy-p150` con Tenstorrent CLI (`uv tool install tenstorrent`) y Docker, o bien `tt-model serve 1c99/cosmos3-edge-policy-p150` sin tt-cli.
- Servidor: HTTP propio en el puerto 20000 (o el siguiente libre), listo cuando el log muestra `Application startup complete`.
- Latencia y throughput: no disponibles de forma numerica; la respuesta incluye un campo `timing_ms` con `model_call` y `total`, y el codigo de estado 503 indica que el modelo sigue cargando.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 1c99/cosmos3-edge-policy-p150 | 2.8B (dos torres de 1.4B) | no disponible | sin benchmarks en la informacion; remite a RoboLab del modelo base | OpenMDW License 1.1 | Tenstorrent p150, servidor HTTP propio |
| nvidia/Cosmos3-Edge-Policy-DROID | 2.8B (dos torres de 1.4B) | no disponible | resultados de RoboLab en su ficha original | OpenMDW License 1.1 | referencia upstream; pesos sin modificar |
| Otros modelos de politica robotica DROID | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion de otros modelos comparables de la misma categoria con datos verificables. La diferencia clave frente al modelo base es solo el entorno de ejecucion: los pesos son identicos y el paquete anade el servidor y los perfiles de servicio para p150.

## Limitaciones y advertencias

- Uso previsto restringido: la model card indica explicitamente que es para investigacion en robotica con observaciones DROID grabadas o simuladas, no para un robot real ni para usos peligrosos.
- Sin soporte de chat ni API compatible con OpenAI: los formatos de peticion y respuesta son propios del modelo y no se puede conectar directamente a clientes estandar.
- Sin benchmarks publicados en este paquete: no hay numeros propios de calidad de accion ni de tiempo de inferencia comparables con otras implementaciones.
- Latencia de arranque elevada: la primera ejecucion compila kernels durante varios minutos y el modelo devuelve 503 mientras carga.
- Coste de `/rollout`: la decodificacion del video de 33 fotogramas se hace en host y tarda decenas de segundos en CPU.
- Dependencia de hardware propietario: requiere Tenstorrent p150, Docker y las utilidades `tt` o `tt-model`; no hay ruta documentada para GPU convencional.
- Restricciones de licencia: OpenMDW License 1.1; deben revisarse los terminos del modelo base `nvidia/Cosmos3-Edge-Policy-DROID` antes de cualquier uso comercial.
- Determinismo limitado por perfil: el perfil `fast` usa exponencial aproximada y rope en bf16, por lo que los resultados pueden diferir del perfil `accurate`.
- Sesgos y alucinaciones: no hay informacion disponible sobre sesgos del modelo; al ser un modelo de accion y video, el riesgo principal documentado es la generacion de un chunk no finito, que el servidor devuelve como error 500.
- Idiomas e idioma de prompts: no se documenta soporte multilingue; el prompt de tarea se asume en ingles por procedencia del dataset DROID.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, actualizado el 2026-12-31: empaquetado reciente y poco validado por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1c99/cosmos3-edge-policy-p150
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Edge-Policy-DROID
- Licencia (referenciada al modelo base): https://huggingface.co/nvidia/Cosmos3-Edge-Policy-DROID
- Framework de cosmos: https://github.com/NVIDIA/cosmos-framework
- Gestor de empaquetado tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Prerequisitos de Tenstorrent CLI: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
- Cliente de ejemplo y muestras: https://huggingface.co/1c99/cosmos3-edge-policy-p150/tree/main/code/tt_cosmos3_policy
