# 1c99/cosmos-h-dreams-p150

## Resumen

`1c99/cosmos-h-dreams-p150` es un paquete de despliegue para hardware Tenstorrent p150 del modelo **Cosmos-H-Dreams** de NVIDIA, un modelo del mundo (*world model*) de 2.000 millones de parametros condicionado por acciones que genera video de la vista de un endoscopio de un robot quirurgico. Los pesos son los originales de `nvidia/Cosmos-H-Dreams`, sin modificar; lo que aporta este repositorio es el empaquetado, los perfiles de servicio y el servidor HTTP para ejecutar el modelo sobre la arquitectura p150 mediante `tt-model-manager`.

El modelo parte de una unica imagen RGB como fotograma inicial y, a continuacion, cada paso consume las siguientes acciones del robot (44 valores por accion, 4 acciones por fotograma latente) y devuelve nuevos fotogramas de video a 512 x 288: 9 fotogramas en el primer paso (incluido el inicial) y 12 en los posteriores. Internamente es un transformer de difusion de 28 bloques con layout de Cosmos-Predict2.5-2B, AdaLN-LoRA y parches de 2 x 2 sobre latentes de Wan2.1, destilado para generacion causal en pocos pasos.

Su relevancia es de nicho pero clara: permite probar politicas de control de robots quirurgicos dentro de un simulador aprendido sobre aceleradores Tenstorrent, sin GPU NVIDIA. El repositorio tiene 5,0 GB, 0 descargas y 0 likes en el momento de la consulta, y se publico el 17 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) de 28 bloques, layout Cosmos-Predict2.5-2B, AdaLN-LoRA, parches de 2 x 2 sobre latentes de Wan2.1, generacion causal |
| Parametros totales | 2B (segun la model card del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (atencion a una cache del primer fotograma latente, los 8 fotogramas latentes anteriores al chunk y el propio chunk; 3 fotogramas latentes por paso) |
| Tipos de cuantizacion | Perfil `fast`: pesos de matmul de bloques DiT en bfloat8_b; perfil `accurate`: bf16. Decodificadores en bf16 |
| Idiomas soportados | No disponible (se usa un embedding de texto vacio fijo en lugar de un codificador de texto) |
| Licencia | NVIDIA Open Model License |
| Formato de pesos | No disponible (descargados en tiempo de servicio desde `nvidia/Cosmos-H-Dreams` en el commit `cd02fd05d56edf0470140a21420dffabef415309`; unos 4,4 GB de pesos) |
| Hardware objetivo | Tenstorrent p150 (mesh P150) |
| Resolucion de salida | 512 x 288 |
| Fotogramas por paso | 9 en el primer paso, 12 en los siguientes |
| Pasos de muestreo | 4 pasos de flow matching por chunk de 3 fotogramas latentes |
| Decodificadores | lighttae (por defecto) o VAE de Wan2.1 (`COSMOS_DREAMS_DECODER=wan`), 0,55 GB adicionales |

## Arquitectura y entrenamiento

El nucleo es un transformer de difusion de 28 bloques con la disposicion de Cosmos-Predict2.5-2B, modulacion AdaLN-LoRA y tokenizacion en parches de 2 x 2 sobre los latentes del VAE de Wan2.1. En cada paso desruidiza 3 fotogramas latentes en 4 pasos de flow matching, atendiendo a una cache compuesta por el primer fotograma latente, los 8 fotogramas latentes previos al chunk y el chunk en curso. No hay codificador de texto: se sustituye por un embedding de texto vacio fijo, de modo que toda la condicion viene de la imagen inicial y de la secuencia de acciones del robot (44 valores por accion, 4 acciones por fotograma latente). La salida se decodifica con lighttae por defecto o con el VAE de Wan2.1.

El modelo base es Cosmos-H-Dreams, derivado de Cosmos-H-Surgical-Simulator y destilado para generacion causal en pocos pasos. La model card remite a la del modelo original para los datos de entrenamiento y la evaluacion, y cita el articulo "World Simulation with Video Foundation Models for Physical AI" (arXiv:2511.00062). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Este paquete en concreto no modifica los pesos: aporta dos perfiles de servicio sobre p150, `accurate` (por defecto, pesos bf16, todas las matmuls y la atencion en HiFi4 con acumulacion fp32, activaciones bf16) y `fast` (pesos de matmul de bloques DiT en bfloat8_b, matmuls de pesos en HiFi2 con acumulacion fp32, atencion, normas y la matmul de RoPE en HiFi4, decodificadores en bf16).

## Capacidades

- Generacion de video imagen-a-video condicionada por acciones, a 512 x 288 píxeles.
- Rollout causal por pasos: cada peticion `/step` avanza la simulacion con las acciones del robot y devuelve los fotogramas nuevos en PNG codificado en base64.
- Control preciso mediante acciones: hasta 44 valores por accion, con 8 acciones en el primer paso y 12 en los siguientes, rellenadas con ceros por la derecha.
- Reproducibilidad mediante semilla en el arranque del rollout (`/reset` con `image` y `seed`).
- Dos perfiles de calidad/rendimiento conmutables (`fast` y `accurate`) y dos decodificadores seleccionables (lighttae o VAE de Wan2.1).
- Servidor HTTP propio del modelo en el puerto 20000 con endpoints `/reset`, `/step`, `/health` e `/info`; no expone una API compatible con OpenAI.
- API de Python: `tt_cosmos_dreams.api.CosmosHDreams.from_pretrained(backend="tt")` con metodos `reset(frame)` y `step(actions)`.
- No dispone de generacion de texto, tool calling, agentes, capacidades multilingues ni vision general: el uso esta restringido a simulacion de video condicionada por acciones.

## Casos de uso

- Evaluacion de politicas de control quirurgico en simulacion: se lanza un rollout desde el fotograma real inicial de una endoscopia y se alimenta al modelo con las acciones propuestas por una politica para observar el video resultante, lo que permite comparar trayectorias sin tocar hardware quirurgico.
- Generacion de datos sinteticos para entrenamiento: a partir de un fotograma y una secuencia de acciones registrada se producen fotogramas plausibles que amplian el conjunto de entrenamiento de modelos de percepcion o de control.
- Investigacion en modelos del mundo fisicos: el modelo permite estudiar la fidelidad de simuladores aprendidos frente a secuencias reales de video quirurgico, usando los dos perfiles (`fast` y `accurate`) para medir el impacto de la precision numerica.
- Pruebas de robustez de politicas ante variaciones: cambiando la semilla en `/reset` se obtienen rollouts distintos para el mismo fotograma inicial, lo que sirve para analizar la sensibilidad de una politica a variaciones del entorno.
- Validacion de despliegues sobre Tenstorrent: el paquete sirve para verificar el rendimiento y la correccion de la pila `tt-model-manager`, el servidor `tt-dit-server` y la cache de modelos en hardware p150.
- Integracion en pipelines de investigacion en Python: la API `CosmosHDreams.from_pretrained(backend="tt")` permite encadenar rollouts dentro de scripts de experimentacion sin levantar el servidor HTTP.
- Demostraciones de simulacion quirurgica para prototipado: el endpoint HTTP y las muestras incluidas (`episode_001866_frame0.png` y `episode_001866.reference.json`) facilitan montar una demo reproducible en pocos comandos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no es de texto. La model card solo reporta una comprobacion de precision interna: "accuracy check v2" sobre la p150a del equipo de pruebas, puntuada el 2026-12-17, con veredicto PASS para el puerto y 6 PASS en el perfil `accurate` y 6 PASS en el perfil `fast`, midiendo la concordancia con el mismo modo.

| Comprobacion | Resultado |
|---|---|
| Accuracy check v2, veredicto de puerto (p150a, 2026-12-17) | PASS |
| Accuracy check v2, perfil `accurate` | 6 PASS |
| Accuracy check v2, perfil `fast` | 6 PASS |

## Requisitos de hardware

- Hardware obligatorio: Tenstorrent p150 (mesh P150); no se describe ejecucion en GPU NVIDIA ni en CPU.
- Almacenamiento: unos 4,4 GB libres para los pesos, descargados en tiempo de servicio, mas 0,55 GB para los dos archivos de decodificador que la aplicacion descarga en el primer arranque.
- El repositorio ocupa 5,0 GB; la imagen Docker se descarga ademas con `tt serve`.
- Perfiles de memoria y precision: `accurate` (bf16, HiFi4, fp32 en acumulacion) y `fast` (bfloat8_b en matmuls de bloques DiT, HiFi2, HiFi4 en atencion, normas y RoPE).
- No cabe en GPU de consumo: el paquete esta construido especificamente para p150.
- Despliegue: CLI de Tenstorrent (`uv tool install tenstorrent` y `tt serve 1c99/cosmos-h-dreams-p150`), o bien `tt-model serve 1c99/cosmos-h-dreams-p150` sin tt-cli; requiere Docker. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- La primera ejecucion compila kernels para el dispositivo y tarda varios minutos; el servidor esta listo cuando registra `Application startup complete`.
- Latencia y throughput: no se publican valores numericos. La respuesta del endpoint `/step` incluye un campo `timing_ms` con tiempos de `step` y `encode_png`, pero no se dan cifras en la model card. Solo se indica que se atiende un rollout cada vez y que un nuevo `/reset` reemplaza el anterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / modalidad | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `1c99/cosmos-h-dreams-p150` | 2B | Video imagen-a-video condicionado por acciones, 512 x 288 | Tenstorrent p150 | NVIDIA Open Model License | Hugging Face (0 descargas, 0 likes) |
| `nvidia/Cosmos-H-Dreams` | 2B | Mismo modelo, pesos originales | No especificado en la informacion disponible | NVIDIA Open Model License | Hugging Face |
| Cosmos-H-Surgical-Simulator | No disponible | Modelo del que se destila Cosmos-H-Dreams | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Uso previsto restringido: investigacion en aprendizaje de robots quirurgicos; explicitamente no apto para atencion al paciente ni como sustituto de video quirurgico real.
- La licencia NVIDIA Open Model License impone condiciones adicionales al uso comercial; deben revisarse antes de cualquier despliegue productivo.
- El servidor expone la API propia del modelo, no una API compatible con OpenAI; las formas de peticion y respuesta son especificas (`/reset` y `/step`).
- Solo se atiende un rollout simultaneo; un nuevo `/reset` descarta el estado anterior.
- Las imagenes de entrada de tamanos distintos se redimensionan a 512 x 288, lo que puede alterar la fidelidad respecto al video original.
- El modelo carece de entrada de texto: no admite instrucciones en lenguaje natural, solo imagen inicial y acciones numericas.
- Las acciones deben rellenarse con ceros por la derecha hasta 44 valores y el numero de acciones por paso es fijo (8 en el primer paso, 12 en los siguientes); un payload incorrecto puede degradar o romper el rollout.
- El rendimiento numerico depende del perfil elegido (`fast` reduce precision en las matmuls de bloques DiT frente a `accurate`).
- El arranque inicial requiere compilacion de kernels de varios minutos y descargas de red (pesos e imagen Docker).
- Riesgo de alucinacion visual: al ser un modelo generativo de video, puede producir fotogramas plausibles pero no fieles a la realidad fisica; no debe interpretarse como evidencia clinica.
- No se detallan sesgos, composicion del dataset de entrenamiento ni evaluaciones clinicas en la informacion disponible; la model card remite a la del modelo base para esos datos.
- Estado del repositorio: 0 descargas y 0 likes, publicado el 17 de diciembre de 2026 y actualizado el 25 de diciembre de 2026; soporte comunitario no acreditado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1c99/cosmos-h-dreams-p150
- Modelo base: https://huggingface.co/nvidia/Cosmos-H-Dreams
- Articulo citado: https://arxiv.org/abs/2511.00062
- Runtime de NVIDIA Cosmos-H-Dreams: https://github.com/isaac-for-healthcare/Cosmos-H-Dreams
- Autoencoders (Wan2.1 VAE y lighttae): https://huggingface.co/lightx2v/Autoencoders
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- CLI de Tenstorrent, prerrequisitos: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
