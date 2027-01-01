# 1c99/cosmos-h-dreams-p150

## Resumen

Cosmos-H-Dreams-p150 es un paquete de despliegue del modelo Cosmos-H-Dreams (2.000 millones de parámetros) de NVIDIA, adaptado para ejecutarse en hardware Tenstorrent p150 mediante el ecosistema tt-model-manager 0.1.0. Se trata de un modelo del mundo (world model) condicionado por acciones, entrenado para generar vistas de endoscopio de un robot quirúrgico a partir de un fotograma RGB inicial y de una secuencia de acciones del robot (44 valores por acción, 4 acciones por fotograma latente).

El modelo está destilado de Cosmos-H-Surgical-Simulator para generación causal en pocos pasos: produce vídeo a 512 x 288 píxeles, con 9 fotogramas en el primer paso (incluido el fotograma inicial) y 12 posteriores. Su relevancia radica en que permite simular políticas de aprendizaje robótico en un simulador aprendido sobre hardware Tenstorrent, sin depender de GPUs NVIDIA, y en que expone un servidor HTTP propio con endpoints `/reset`, `/step` y `/health`.

El paquete está publicado por el usuario 1c99 con los pesos sin modificar del modelo original de NVIDIA, bajo licencia NVIDIA Open Model License. El repositorio ocupa unos 5,0 GB y la inferencia requiere aproximadamente 4,4 GB de disco para los pesos más 0,55 GB para los dos ficheros de decodificador que se descargan en el primer arranque.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer de 28 bloques (layout Cosmos-Predict2.5-2B, AdaLN-LoRA, parches 2 x 2 sobre latentes Wan2.1) |
| Parametros totales | 2.000 millones (2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (atencion a una cache del primer fotograma latente y de los 8 fotogramas latentes previos al bloque, mas el propio bloque; 3 fotogramas latentes por paso) |
| Tipos de cuantizacion | bfloat8_b (perfil `fast` en los matmul de los bloques DiT), bf16 (perfil `accurate` por defecto); decodificadores en bf16 |
| Idiomas soportados | no disponible (el modelo no procesa texto: usa un embedding de texto vacío fijo en lugar de codificador de texto) |
| Licencia | NVIDIA Open Model License |
| Formato de pesos | Pesos del modelo base `nvidia/Cosmos-H-Dreams` (commit cd02fd05d56edf0470140a21420dffabef415309) descargados en tiempo de servicio; ficheros de decodificador lighttae y VAE Wan2.1 de lightx2v/Autoencoders; manifiesto de tt-model-manager (schema 5.1) |
| Hardware objetivo | Tenstorrent p150 (mesh P150) |
| Modalidad | Image-to-video (world model condicionado por acciones) |
| Resolucion de salida | 512 x 288 |
| Fotogramas por paso | 9 en el primer paso (incluye el inicial), 12 en los siguientes |
| Pasos de denoising | 4 pasos de flow-matching por paso de generacion |
| Decodificadores | lighttae (por defecto) o VAE Wan2.1 (`COSMOS_DREAMS_DECODER=wan`) |

## Arquitectura y entrenamiento

El núcleo es un diffusion transformer de 28 bloques con la disposición de Cosmos-Predict2.5-2B, con AdaLN-LoRA y parches de 2 x 2 sobre latentes de Wan2.1. En cada paso de generación se denoissan 3 fotogramas latentes en 4 pasos de flow-matching, atendiendo a una cache que incluye el primer fotograma latente, los 8 fotogramas latentes anteriores al bloque y el propio bloque. No hay codificador de texto: se sustituye por un embedding de texto vacío fijo. Los fotogramas se decodifican con lighttae (opción por defecto) o con el VAE de Wan2.1.

El modelo original fue destilado de Cosmos-H-Surgical-Simulator para generación causal en pocos pasos. Según la model card, los detalles de datos de entrenamiento y evaluación deben consultarse en la model card original de `nvidia/Cosmos-H-Dreams`, y el artículo de referencia citado es "World Simulation with Video Foundation Models for Physical AI" (arXiv:2511.00062). La model card no proporciona información sobre número de tokens, composición del dataset ni si se usó RLHF o DPO. En cuanto a la implementación sobre Tenstorrent, hay dos perfiles de servicio: `fast`, con pesos de matmul de los bloques DiT en bfloat8_b, matmuls de pesos en HiFi2 con acumulación fp32 y atención, normas y matmul de RoPE en HiFi4; y `accurate` (por defecto), con pesos en bf16 y todos los matmul y atención en HiFi4 con acumulación fp32 y activaciones en bf16.

## Capacidades

- Generación de vídeo condicionada por acciones: a partir de un fotograma RGB inicial (`POST /reset`) y una secuencia de acciones del robot (`POST /step`), devuelve fotogramas de la vista de endoscopio.
- Generación causal en pocos pasos: 4 pasos de flow-matching por paso, lo que reduce el coste de generación frente a un modelo de difusión no destilado.
- Control por acciones de alta dimensionalidad: 44 valores por acción, con 4 acciones por fotograma latente; las acciones se rellenan con ceros por la derecha hasta 44.
- Rollout multi-paso: la secuencia se avanza paso a paso manteniendo una cache de los fotogramas latentes anteriores.
- API HTTP propia del modelo (no compatible con OpenAI chat): `/reset`, `/step`, `/health` e `/info`, en el puerto 20000 (o el siguiente libre).
- API de Python: `tt_cosmos_dreams.api.CosmosHDreams.from_pretrained(backend="tt")`, con `reset(frame)` y `step(actions)`.
- Selección de decodificador: lighttae (por defecto) o VAE Wan2.1 mediante la variable `COSMOS_DREAMS_DECODER=wan`.
- Reestructuración automática de imágenes de entrada: cualquier tamaño se reescala a 512 x 288.
- Una sola sesión de rollout simultánea: un nuevo `/reset` reemplaza el rollout en curso.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso en texto, visión general ni capacidades multilingües.

## Casos de uso

- Investigación en aprendizaje de robots quirúrgicos: el modelo permite probar políticas sobre un simulador aprendido generando vídeo de endoscopio plausible para una secuencia de acciones, lo que ofrece una alternativa de bajo coste al entrenamiento en entornos reales.
- Validación en hardware Tenstorrent: servir el modelo en p150 mediante `tt serve 1c99/cosmos-h-dreams-p150` permite evaluar la plataforma con un modelo de difusión de vídeo real sin depender de GPUs NVIDIA.
- Simulación acelerada en memoria: con el perfil `fast`, los matmul de los bloques DiT en bfloat8_b y los matmuls de pesos en HiFi2 reducen el coste por paso frente a `accurate`, útil en bucles de experimentación.
- Integración en pipelines de起身 investigación: la API HTTP y la API Python (`CosmosHDreams.from_pretrained`) permiten automatizar episodios desde scripts, cargando el fotograma inicial y las acciones grabadas.
- Exploración de trayectorias de endoscopio: la generación causal con cache de los 8 fotogramas latentes previos mantiene la coherencia temporal en rollouts largos, lo que facilita comparar decisiones de política con el mismo estado inicial.
- Evaluación comparativa de decodificadores: alternar entre lighttae y VAE Wan2.1 con `COSMOS_DREAMS_DECODER=wan` permite medir diferencias de calidad visual y latencia en el mismo conjunto de acciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo incluye un control interno: "Accuracy check v2" sobre la p150 del equipo de pruebas, puntuado el 2026-12-17, con veredicto PASS en el puerto y 6 PASS para el perfil `accurate` y 6 PASS para el perfil `fast`. Esta comprobación mide la concordancia con el mismo modo, pero no se detallan métricas numéricas ni comparaciones con modelos de referencia.

## Requisitos de hardware

- Hardware obligatorio: Tenstorrent p150 (mesh P150). No es compatible con GPUs NVIDIA, AMD ni ejecución en CPU según la información disponible.
- Disco: unos 4,4 GB para los pesos, descargados en tiempo de servicio, más 0,55 GB para los dos ficheros de decodificador que la aplicación descarga en el primer arranque.
- Memoria: la model card no indica la VRAM o memoria necesaria en la p150; no disponible.
- Compilación de kernels: el primer arranque compila kernels para el dispositivo y tarda varios minutos; el servidor está listo cuando registra `Application startup complete`.
- Despliegue: `tt serve 1c99/cosmos-h-dreams-p150` (requiere Tenstorrent CLI, instalable con `uv tool install tenstorrent` y Docker) o `tt-model serve 1c99/cosmos-h-dreams-p150`.
- Perfiles de servicio: `--profile fast` (bfloat8_b en matmuls de los bloques DiT, HiFi2 con acumulación fp32, atención, normas y RoPE en HiFi4) y `--profile accurate` (por defecto; bf16, HiFi4 en todo).
- Latencia y throughput: no disponibles. La respuesta de `/step` incluye temporizaciones (`timing_ms.step` y `timing_ms.encode_png`), pero la model card no publica cifras.
- Concurrencia: un rollout simultáneo; un nuevo `/reset` reemplaza el actual.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada. Como referencia de categoría:

| Modelo | Parametros | Modalidad | Hardware | Licencia | Datos comparativos |
|---|---|---|---|---|---|
| cosmos-h-dreams-p150 (este paquete) | 2B | Image-to-video, condicionado por acciones, 512 x 288 | Tenstorrent p150 | NVIDIA Open Model License | Control interno PASS en `accurate` y `fast`; sin métricas públicas |
| nvidia/Cosmos-H-Dreams | no disponible en la información | Image-to-video, condicionado por acciones | no disponible | NVIDIA Open Model License | Modelo base; el paquete no modifica los pesos |
| Cosmos-H-Surgical-Simulator | no disponible en la información | Simulador quirúrgico (origen de la destilación) | no disponible | no disponible | Mencionado como origen de la destilación; sin datos |

## Limitaciones y advertencias

- Uso previsto restringido: investigación en aprendizaje de robots quirúrgicos (generación de vídeo de endoscopio plausible para probar políticas). La model card indica explícitamente que no es para atención a pacientes ni sustituye a vídeo quirúrgico real.
- Riesgo de alucinación visual: al ser un modelo generativo de vídeo, puede producir contenido plausible pero no fiel a la anatomía real; no debe usarse en contextos clínicos.
- Licencia: NVIDIA Open Model License (etiqueta `other` en Hugging Face). Es necesario revisar sus términos antes de cualquier uso comercial; la model card no detalla restricciones adicionales.
- Dependencia de hardware: solo funciona en Tenstorrent p150; no hay opciones de despliegue en GPU o CPU indicadas.
- Concurrencia limitada: una única sesión de rollout activa; un nuevo `/reset` descarta el estado anterior.
- API no estándar: el servidor HTTP expone la forma de petición y respuesta propia del modelo, no una API compatible con OpenAI; la integración requiere adaptar el cliente.
- Sin entrada de texto: no hay codificador de texto (se usa un embedding vacío fijo), por lo que no es posible condicionar la generación con prompts textuales.
- Contexto temporal limitado: la atención se restringe a la cache del primer fotograma latente y de los 8 fotogramas latentes previos al bloque; no se documenta el comportamiento más allá de ese horizonte.
- Pesos descargados en tiempo de servicio: el paquete no incluye los pesos en la imagen Docker; el despliegue requiere acceso a Hugging Face y al commit concreto `cd02fd05d56edf0470140a21420dffabef415309`.
- Primer arranque lento: la compilación de kernels tarda varios minutos y el servidor no está disponible hasta completarla.
- Tamaño de entrada: cualquier imagen se reescala a 512 x 288, lo que puede degradar detalles en entradas de mayor resolución.
- Sin datos de benchmarks públicos ni de sesgos: no se han publicado evaluaciones independientes en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/1c99/cosmos-h-dreams-p150
- Modelo base: https://huggingface.co/nvidia/Cosmos-H-Dreams
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Runtime de Cosmos-H-Dreams: https://github.com/isaac-for-healthcare/Cosmos-H-Dreams
- Decodificadores (VAE Wan2.1 y lighttae): https://huggingface.co/lightx2v/Autoencoders
- Artículo "World Simulation with Video Foundation Models for Physical AI": https://arxiv.org/abs/2511.00062
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Prerrequisitos de Tenstorrent CLI: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
- Muestras del paquete: https://huggingface.co/1c99/cosmos-h-dreams-p150/resolve/main/code/tt_cosmos_dreams/samples
