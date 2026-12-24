# 1c99/cosmos-h-dreams-p150

## Resumen

Cosmos-H-Dreams es un modelo difusor de vídeo de 2.000 millones de parámetros desarrollado por NVIDIA, presentado como un world model condicionado por acciones para la vista de endoscopio de un robot quirúrgico. Predice fotogramas RGB futuros a partir de un fotograma inicial y de la secuencia de acciones del robot, lo que permite simular rollouts de políticas en un entorno aprendido. Se destila para generación causal en pocos pasos a partir de Cosmos-H-Surgical-Simulator.

Esta ficha cubre el paquete `1c99/cosmos-h-dreams-p150`, una distribución de terceros que empaqueta los pesos sin modificar de `nvidia/Cosmos-H-Dreams` junto con el runtime de NVIDIA para ejecutarlo en hardware Tenstorrent p150. La publicación se ha realizado con `tt-model-manager` 0.1.0 y expone no una API de chat compatible con OpenAI, sino el servidor HTTP propio del modelo en el puerto 20000.

Su relevancia radica en la combinación de tres factores: un modelo generativo de vídeo especializado en robótica quirúrgica con condicionamiento por acción, una licencia de modelo abierta de NVIDIA y un empaquetado que permite desplegarlo en aceleradores Tenstorrent mediante un único comando (`tt serve`), con perfiles de servicio seleccionables (`accurate` y `fast`). El repositorio ocupa 4,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer de 28 bloques (layout Cosmos-Predict2.5-2B, AdaLN-LoRA, parches 2x2 sobre latentes Wan2.1), con decodificador lighttae o VAE de Wan2.1 |
| Parametros totales | 2B (2.000 millones) |
| Parametros activos | No aplica: no es un modelo MoE |
| Longitud de contexto | No disponible en terminos de tokens; el condicionamiento espaciotemporal atiende a una cache del primer fotograma latente y de los 8 fotogramas latentes anteriores al bloque, mas el propio bloque |
| Tipos de cuantizacion | Perfil `accurate`: pesos bf16 y bfloat8_b en matmuls de bloques DiT; perfil `fast`: bfloat8_b en matmuls de bloques DiT, HiFi2 con acumulacion fp32; decodificadores en bf16 |
| Idiomas soportados | No disponible (el modelo no consume texto: usa un embedding de texto vacio fijo en lugar del codificador de texto) |
| Licencia | NVIDIA Open Model License |
| Formato de pesos | Safetensors (manifiesto de tt-model-manager, schema 5.1); el runtime descarga ademas los pesos del VAE de Wan2.1 y del decodificador lighttae desde lightx2v/Autoencoders |

## Arquitectura y entrenamiento

El modelo es un diffusion transformer de 28 bloques con la disposición de capas de Cosmos-Predict2.5-2B, modulacion AdaLN-LoRA y parches 2x2 aplicados sobre latentes de Wan2.1. Cada paso de generacion elimina el ruido de 3 fotogramas latentes en 4 pasos de flow matching. La atencion se aplica sobre una cache compuesta por el primer fotograma latente, los 8 fotogramas latentes previos al bloque actual y el propio bloque, lo que da al modelo una ventana causal de contexto espaciotemporal. El condicionamiento textual se sustituye por un embedding de texto vacio fijo, de modo que el control de la generacion proviene exclusivamente del fotograma inicial y de las acciones del robot.

Segun la model card, los pesos son los originales de `nvidia/Cosmos-H-Dreams` sin modificar, y han sido destilados para generacion causal en pocos pasos a partir de Cosmos-H-Surgical-Simulator. Cada accion consta de 44 valores y se aplican 4 acciones por fotograma latente. La salida se decodifica por defecto con lighttae (puede cambiarse al VAE de Wan2.1 mediante `COSMOS_DREAMS_DECODER=wan`). Los detalles de datos de entrenamiento, composicion del dataset y proceso de alineacion se remiten a la model card original de NVIDIA. El paper citado en la model card original es "World Simulation with Video Foundation Models for Physical AI" (arXiv:2511.00062).

## Capacidades

- Generacion de video condicionada por acciones: a partir de un fotograma RGB inicial y una secuencia de acciones del robot genera los fotogramas siguientes a 512 x 288 píxeles.
- Rollout causal por pasos: 9 fotogramas en el primer paso (incluido el fotograma inicial) y 12 fotogramas en los pasos posteriores.
- Generacion en pocos pasos: 4 pasos de flow matching por bloque de 3 fotogramas latentes.
- API HTTP propia del modelo con los endpoints `POST /reset`, `POST /step`, `GET /health` y `GET /info`; no expone una API de chat compatible con OpenAI.
- API de Python mediante `tt_cosmos_dreams.api.CosmosHDreams.from_pretrained(backend="tt")`, con metodos `reset(frame)` y `step(actions)`.
- Seleccion de decodificador en tiempo de servicio: lighttae por defecto o VAE de Wan2.1.
- Perfiles de precision seleccionables con `--profile`: `fast` y `accurate` (por defecto).
- Reajuste automatico de imagenes de entrada de otros tamanos a 512 x 288.
- Soporte de una sola rollout activa a la vez; un nuevo `/reset` sustituye la anterior.
- No dispone de capacidades de texto, codigo, matematicas, tool calling, agentes ni vision de proposito general.

## Casos de uso

- Simulacion de politicas en robotica quirurgica: dado un fotograma real del endoscopio y una secuencia de acciones candidatas del robot, el modelo genera el video correspondiente para evaluar la politica en un simulador aprendido antes de ejecutarla en el dispositivo real.
- Aumento de datos para entrenamiento de politicas: generar rollouts sinteticos plausibles a partir de fotogramas iniciales y acciones registradas permite ampliar la cobertura del dataset de aprendizaje sin grabar nuevas intervenciones.
- Investigacion en modelos del mundo fisicos: el condicionamiento por accion y la generacion causal permiten estudiar la fidelidad de la dinamica aprendida comparando la prediccion con el video real del mismo episodio.
- Validacion de pipelines de control robotico: usando `POST /reset` y `POST /step` en bucle, un investigador puede cerrar el lazo entre un controlador y el modelo para detectar estados de fallo en simulacion.
- Evaluacion comparativa de perfiles de precision: los perfiles `accurate` y `fast` permiten medir el compromiso entre fidelidad numerica (acumulacion fp32 y HiFi4) y latencia sobre el mismo hardware p150.
- Despliegue en aceleradores Tenstorrent para prototipado: el empaquetado con `tt serve` y los contenedores de tt-model-manager facilitan llevar el modelo a un entorno p150 sin construir manualmente el runtime de NVIDIA.
- Docencia y demostraciones de world models: el servidor HTTP sencillo y los ejemplos incluidos (`/reset` con una PNG en base64, `/step` con acciones) permiten montar demos reproducibles del modelo en pocos comandos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica referencia de evaluacion encontrada en la model card es la "accuracy check v2" sobre WAVEFIVE p150a, puntuada el 2026-12-17, con veredicto PASS para el port y 6 PASS tanto en el perfil `accurate` como en `fast`; esta prueba mide la concordancia con el mismo modelo en fp32 sobre CPU, no la calidad de los fotogramas generados.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent p150 (el paquete esta empaquetado para el perfil P150 y la malla P150).
- VRAM o memoria del dispositivo: no se publica un valor explicito de memoria; se indica que los pesos ocupan aproximadamente 4,4 GB de disco y que el runtime descarga otros 0,55 GB para los dos archivos de decodificador.
- GPU NVIDIA: no disponible en la informacion proporcionada; el empaquetado descrito esta orientado a Tenstorrent p150, no a CUDA.
- La primera puesta en marcha compila kernels para el dispositivo, un proceso de varios minutos; el servidor esta listo cuando registra `Application startup complete`.
- Opciones de despliegue: `tt serve 1c99/cosmos-h-dreams-p150` (con Tenstorrent CLI) o `tt-model serve 1c99/cosmos-h-dreams-p150`; servidor HTTP en el puerto 20000 o el siguiente libre.
- Latencia y throughput: el modelo devuelve campos `timing_ms` con los tiempos de `step` y `encode_png` en cada respuesta, pero no se publican cifras de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| 1c99/cosmos-h-dreams-p150 | 2B | No aplica (contexto de 9+ latentes en cache) | NVIDIA Open Model License | Hugging Face, paquete para Tenstorrent p150 | Pesos de NVIDIA sin modificar empaquetados para p150 |
| nvidia/Cosmos-H-Dreams | 2B (segun la model card del paquete) | No disponible | No disponible | Hugging Face | Modelo base original; el paquete de 1c99 declara que usa sus pesos sin modificar |
| Cosmos-Predict2.5-2B | No disponible | No disponible | No disponible | Referenciado en la ficha como layout de capas | No es un modelo de esta misma tarea; se menciona como base arquitectonica del layout del diffusion transformer |

No se dispone de datos de rendimiento que permitan comparar numericamente con alternativas de la misma categoria.

## Limitaciones y advertencias

- Uso previsto restringido a investigacion en aprendizaje de robots quirurgicos; la model card indica explicitamente que no es para atencion al paciente ni sustituye a video quirurgico real.
- Riesgo de alucinacion visual: el modelo genera video plausible, no observacion fisica real; las predicciones no deben usarse como si fueran medidas del tejido o del entorno.
- Sin condicionamiento textual: no es posible controlar la generacion con instrucciones en lenguaje natural; depende completamente del fotograma inicial y de las acciones.
- Las acciones tienen un formato estricto: hasta 44 valores por accion, rellenos con ceros por la derecha, 8 acciones en el primer paso y 12 en los siguientes; los pasos se rechazan si el numero de acciones no coincide.
- Una sola rollout concurrente por servidor; un nuevo `/reset` descarta la anterior.
- Resolucion fija de 512 x 288; las imagenes de otras dimensiones se reescalan.
- No expone una API compatible con OpenAI, por lo que las integraciones de chat habituales no sirven directamente.
- La licencia es la NVIDIA Open Model License, no Apache-2.0 ni MIT; deben revisarse sus condiciones de uso comercial antes de desplegar en produccion.
- La model card menciona un archivo de notas del autor sobre el payload esperado y un `PYTHON.md`, pero no se proporciona su enlace.
- El paquete declara pesos sin modificar; cualquier cambio de comportamiento por perfil (`fast` frente a `accurate`) procede de la precision de las operaciones, no del modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1c99/cosmos-h-dreams-p150
- Modelo base: https://huggingface.co/nvidia/Cosmos-H-Dreams
- Paper citado: https://arxiv.org/abs/2511.00062
- Runtime de NVIDIA: https://github.com/isaac-for-healthcare/Cosmos-H-Dreams
- Decodificadores (VAE Wan2.1 y lighttae): https://huggingface.co/lightx2v/Autoencoders
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Tenstorrent CLI (requisitos previos): https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
