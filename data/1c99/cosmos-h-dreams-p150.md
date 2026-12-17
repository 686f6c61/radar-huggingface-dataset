# 1c99/cosmos-h-dreams-p150

## Resumen

Cosmos-H-Dreams P150 es un paquete de despliegue para hardware Tenstorrent p150 del modelo Cosmos-H-Dreams de NVIDIA, un modelo del mundo (world model) de 2.000 millones de parámetros que genera vídeo de endoscopio quirúrgico condicionado por las acciones de un robot. Los pesos son los originales de NVIDIA, sin modificar, empaquetados por el usuario 1c99 mediante tt-model-manager 0.1.0 para ejecutarse sobre la arquitectura Tenstorrent p150 con su propio servidor HTTP.

El modelo parte de una única imagen RGB y, en cada paso, recibe las acciones del robot (44 valores por acción, 4 acciones por fotograma latente) para devolver los siguientes fotogramas de vídeo a 512 x 288 píxeles: 9 fotogramas en el primer paso (incluido el inicial) y 12 en los posteriores. Internamente es un diffusion transformer de 28 bloques con diseño Cosmos-Predict2.5-2B, AdaLN-LoRA y parches 2 x 2 de latentes Wan2.1, destilado para generación causal en pocos pasos (4 pasos de flow matching).

Su relevancia radica en que permite ejecutar un modelo de simulación quirúrgica sobre aceleradores Tenstorrent, una alternativa a GPU, con perfiles de servicio configurables (`fast` y `accurate`) y decodificadores intercambiables (lighttae o VAE de Wan2.1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer de 28 bloques (layout Cosmos-Predict2.5-2B, AdaLN-LoRA, parches 2 x 2 de latentes Wan2.1) |
| Parametros totales | 2B (2.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (atencion a cache del primer latente y de los 8 latentes previos al chunk, mas el chunk actual) |
| Tipos de cuantizacion | bfloat8_b (perfil `fast`), bf16 (perfil `accurate`); decodificadores en bf16 |
| Idiomas soportados | No disponible (no usa codificador de texto; emplea un embedding de texto vacio fijo) |
| Licencia | NVIDIA Open Model License |
| Formato de pesos | Pesos de nvidia/Cosmos-H-Dreams empaquetados como contenedor tt-model; decodificadores lighttae y Wan2.1 VAE descargados en tiempo de ejecucion |

## Arquitectura y entrenamiento

El modelo es un diffusion transformer de 28 bloques con la disposicion de Cosmos-Predict2.5-2B, modulacion AdaLN-LoRA y tokenizacion en parches de 2 x 2 sobre latentes Wan2.1. En cada paso desruidifica 3 fotogramas latentes en 4 pasos de flow matching, atendiendo a una cache del primer fotograma latente y de los 8 fotogramas latentes anteriores al chunk, ademas del propio chunk. Un embedding de texto vacio fijo sustituye al codificador de texto, por lo que el modelo no procesa prompts textuales. La salida se decodifica con el decodificador lighttae (por defecto) o con el VAE de Wan2.1.

El modelo fue destilado para generacion causal en pocos pasos a partir de Cosmos-H-Surgical-Simulator, un modelo del mundo de NVIDIA especializado en vista de endoscopio de robot quirurgico. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card original de NVIDIA (arxiv:2511.00062) es la referencia para datos de entrenamiento y evaluacion.

## Capacidades

- Generacion de video imagen-a-video condicionada por acciones de robot: parte de un fotograma RGB y produce los fotogramas siguientes a 512 x 288.
- Generacion causal por pasos: 9 fotogramas en el primer paso y 12 en los posteriores, con 4 acciones por fotograma latente y hasta 44 valores por accion (rellenados con ceros por la derecha).
- Destilacion para pocos pasos: 4 pasos de flow matching por chunk.
- Interfaz HTTP propia del modelo (no compatible con API de chat de OpenAI): endpoints `/reset`, `/step`, `/health` e `/info`, con un rollout activo a la vez.
- API Python mediante `tt_cosmos_dreams.api.CosmosHDreams.from_pretrained(backend="tt")` con metodos `reset(frame)` y `step(actions)`.
- Perfiles de servicio seleccionables: `fast` (pesos bfloat8_b en matmuls de bloques DiT, HiFi2 con acumulacion fp32, atencion/normas/RoPE en HiFi4) y `accurate` (bf16, HiFi4 con acumulacion fp32).
- Decodificador configurable via variable de entorno `COSMOS_DREAMS_DECODER=wan`.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso textual ni capacidades multilingues.

## Casos de uso

- Simulacion de politicas de robot quirurgico: el modelo genera video de endoscopio plausible para una secuencia de acciones, permitiendo probar politicas en un simulador aprendido antes de llevarlas a un robot real.
- Investigacion en aprendizaje por refuerzo: como entorno simulado para entrenar o evaluar agentes que operan sobre vistas de endoscopio, gracias a la generacion causal por pasos que devuelve 12 fotogramas por accion.
- Validacion de trayectorias quirurgicas: introducir una secuencia de acciones grabada y comparar el video generado con el video real para detectar desviaciones en la planificacion.
- Generacion de datos sinteticos de endoscopio: producir clips etiquetados con las acciones correspondientes para aumentar datasets de entrenamiento de modelos de vision quirurgica.
- Pruebas de integracion en hardware Tenstorrent: validar pipelines de inferencia sobre p150 con los perfiles `fast` y `accurate`, midiendo tiempos por paso (`timing_ms`) y comparando precision frente a la ejecucion en fp32 sobre CPU.
- Demostraciones interactivas de world models: servir el modelo via HTTP en un entorno de investigacion para explorar rollouts a partir de un fotograma semilla y acciones de referencia.
- Evaluacion de decodificadores: comparar la calidad y latencia del decodificador lighttae frente al VAE de Wan2.1 en el mismo flujo de generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica evaluacion mencionada es la comprobacion de precision "Accuracy check v2" sobre WAVEFIVE p150a (puntuada el 2026-12-17), que reporta veredicto PASS para el port y 6 PASS tanto en el perfil `accurate` como en `fast`. Esta prueba mide la concordancia con el mismo modelo en fp32 sobre CPU, no la precision clinica.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent p150 (mesh P150). No se indica soporte para GPU.
- Almacenamiento: aproximadamente 4,4 GB libres para los pesos (descargados en tiempo de servicio) mas 0,55 GB para los dos archivos de decodificador que la aplicacion descarga en el primer arranque.
- Software: Tenstorrent CLI (`uv tool install tenstorrent`) o `tt-model`, y Docker.
- Despliegue: `tt serve 1c99/cosmos-h-dreams-p150` o `tt-model serve 1c99/cosmos-h-dreams-p150`. El servidor escucha en el puerto 20000 (o el siguiente libre).
- Primer arranque: compila kernels para el dispositivo, lo que tarda varios minutos; el servidor esta listo cuando registra `Application startup complete`.
- Latencia y throughput: no disponibles como cifras; la respuesta de `/step` incluye `timing_ms` con los tiempos de paso y de codificacion PNG.
- No cabe en GPU de consumo: el paquete esta orientado exclusivamente a Tenstorrent p150.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cosmos-H-Dreams P150 (este) | 2B | No disponible (cache de latentes) | Imagen-a-video condicionado por acciones sobre Tenstorrent p150 | NVIDIA Open Model License | Hugging Face (1c99/cosmos-h-dreams-p150) |
| nvidia/Cosmos-H-Dreams | 2B | No disponible | Imagen-a-video condicionado por acciones | NVIDIA Open Model License | Hugging Face (modelo base) |
| Cosmos-H-Surgical-Simulator | No disponible | No disponible | Simulacion quirurgica (modelo del que se destila) | No disponible | No disponible |

Los pesos de este paquete son identicos a los de nvidia/Cosmos-H-Dreams; la diferencia es el empaquetado y el runtime para Tenstorrent p150. No se dispone de datos de rendimiento comparativo entre ambos.

## Limitaciones y advertencias

- Uso previsto exclusivamente de investigacion en aprendizaje de robots quirurgicos; no apto para atencion al paciente ni como sustituto de video quirurgico real.
- La comprobacion de precision mide concordancia con fp32 en CPU, no exactitud clinica.
- No procesa texto: usa un embedding de texto vacio fijo, por lo que no admite prompts ni instrucciones en lenguaje natural.
- Un solo rollout activo a la vez; un nuevo `/reset` reemplaza el anterior.
- La API HTTP no es compatible con OpenAI; requiere el formato de peticion y respuesta propio del modelo.
- Las imagenes de entrada de tamano distinto se redimensionan a 512 x 288.
- Las acciones deben tener hasta 44 valores y rellenarse con ceros por la derecha; el numero de acciones es 8 en el primer paso y 12 en los siguientes.
- Licencia NVIDIA Open Model License: revisar sus terminos antes de cualquier uso comercial.
- El primer arranque requiere compilar kernels (varios minutos) y descargar pesos y decodificadores, lo que anade dependencia de red.
- Riesgo de alucinacion visual: al ser un modelo generativo, puede producir fotogramas plausibles pero no fieles a la realidad fisica de la escena.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/1c99/cosmos-h-dreams-p150
- Modelo base: https://huggingface.co/nvidia/Cosmos-H-Dreams
- Paper citado: https://arxiv.org/abs/2511.00062
- Runtime Cosmos-H-Dreams: https://github.com/isaac-for-healthcare/Cosmos-H-Dreams
- Decodificadores (lighttae y Wan2.1 VAE): https://huggingface.co/lightx2v/Autoencoders
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Tenstorrent CLI (prerequisitos): https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
