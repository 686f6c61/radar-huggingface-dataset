# hiroshiya/MiMo-V2.6-Flash-MOPD-HYPERFLARE-GB10-TP2

## Resumen

MiMo-V2.6-Flash-MOPD HYPERFLARE GB10 TP2 es un paquete de despliegue preparado para servir el modelo base XiaomiMiMo/MiMo-V2.6-Flash-MOPD mediante Hyperflare, el runtime de inferencia open source de NVIDIA escrito en Rust. No se trata de un modelo nuevo, sino de una exportación precompilada del checkpoint base (revision a4e75e0) optimizada para ejecutarse en dos nodos DGX Spark con GPU GB10 (arquitectura SM121) conectados por ConnectX-7 a 200 GbE mediante RoCE, sin necesidad de CUDA runtime ni NCCL en el servicio.

El paquete resuelve un problema de ingeniería concreto: desplegar un modelo multimodal image-text-to-text de gran tamano con una ventana de contexto de 1.048.576 tokens y aproximadamente 4,1 millones de tokens KV en hardware de escritorio de NVIDIA, usando paralelismo tensorial de 2 rangos y kernels precompilados con grafos de ejecución capturados. Incluye soporte de visión, decodificación especulativa con anchos 1 y 8, y una API compatible con OpenAI.

Es relevante para desarrolladores e investigadores que quieran evaluar MiMo-V2.6-Flash-MOPD en un entorno local de dos DGX Spark sin montar un stack Python de inferencia. El repositorio ocupa 175,7 GB y la licencia es MIT. El paquete se publicó en diciembre de 2026 y, en el momento de redactar esta ficha, no registra descargas ni likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); paquete compilado para sm_121 (GB10) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | no disponible (el paquete se sirve con pesos preparados por Hyperflare; no se documentan formatos de cuantizacion) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Paquete propietario de Hyperflare exportado con `ignition` (no safetensors ni GGUF); rama `gb10` del repositorio |
| Modelo base | XiaomiMiMo/MiMo-V2.6-Flash-MOPD (revision a4e75e0) |
| Vocabulario | 152.576 tokens |
| Chunk de prefill | 4.096 tokens |
| Concurrencia | 4 peticiones, 2 rangos |
| Decodificacion especulativa | anchos 1 y 8 |
| Tamano del repositorio | 175,7 GB |
| Hardware objetivo | 2 x DGX Spark (GB10 / SM121), ConnectX-7, driver NVIDIA R580 o superior |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de tipo image-text-to-text de XiaomiMiMo, del que esta ficha no dispone de detalles sobre numero de parametros, composicion del dataset ni proceso de alineacion (RLHF/DPO). El paquete HYPERFLARE no modifica los pesos: es una exportacion del checkpoint realizada con la herramienta `ignition`, configurada con 2 rangos, concurrencia maxima de 4 y 7 tokens de borrador para decodificacion especulativa (MTP). El runtime Hyperflare ejecuta kernels precompilados y grafos de ejecucion capturados directamente en la GPU, sin Python ni compilacion en tiempo de ejecucion.

La innovacion tecnica principal esta en el runtime: paralelismo tensorial entre dos hosts mediante Orbit sobre RoCE, verificacion de firmas del publicador antes de cargar el paquete, cache de historiales con estado de continuacion y key-value paginado, y limites de salida por defecto iguales al contexto restante. El paquete no admite TP=4; para esa configuracion habria que exportar un paquete propio. No se dispone de informacion sobre el entrenamiento del modelo base en la documentacion proporcionada.

## Capacidades

- Generacion de texto e inferencia multimodal image-text-to-text con soporte de vision en el servicio.
- Contexto largo real de hasta 1.048.576 tokens, con aproximadamente 4,1 millones de tokens KV en cache.
- Decodificacion especulativa con anchos de 1 y 8 para reducir latencia en generacion.
- Servicio concurrente de hasta 4 peticiones sobre 2 rangos.
- API compatible con OpenAI, lo que facilita la integracion con clientes y frameworks existentes.
- Cache de estado de continuacion y key-value paginado para conversaciones multi-turno largas.
- Soporte de tool calling y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos con imagenes: el modelo puede procesar contratos, informes o expedientes de cientos de miles de tokens junto con sus figuras y tablas, gracias a la ventana de 1.048.576 tokens y al soporte de vision del servicio.
- Investigacion academica sobre contexto largo: util para experimentos de recuperacion de informacion, resumen jerarquico y razonamiento sobre corpus completos sin troceado previo.
- Despliegue local en laboratorio con dos DGX Spark: permite servir un modelo multimodal grande en hardware de sobremesa de NVIDIA, sin CUDA runtime ni NCCL, simplificando el mantenimiento del stack.
- Procesamiento por lotes de imagenes y texto: la concurrencia de 4 peticiones y los grafos de ejecucion capturados permiten pipelines de extraccion de informacion de capturas, formularios o documentacion escaneada.
- Evaluacion comparativa de runtimes de inferencia: sirve como banco de pruebas para medir throughput y latencia de Hyperflare frente a vLLM o llama.cpp en el mismo modelo base.
- Prototipado de asistentes con memoria larga: la cache de estado de continuacion y el key-value paginado facilitan conversaciones multi-turno que acumulan mucho historial sin reiniciar el contexto.
- Integracion en herramientas internas mediante API compatible con OpenAI: permite conectar el servicio a interfaces de chat, orquestadores de agentes o sistemas de documentacion existentes sin adaptadores propios.

## Benchmarks y rendimiento

La model card remite a un archivo BENCH.md con resultados de `llama-benchy` generados en una configuracion de dos Asus GX10, pero no se incluyen cifras en la informacion proporcionada. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Dos nodos DGX Spark (GB10 / SM121) conectados mediante cable QSFP-56 y ConnectX-7 a 200 GbE, con configuracion RoCE operativa.
- Driver NVIDIA R580 o superior en ambos nodos.
- Al menos 180 GiB de almacenamiento disponible: unos 10 GiB para compilar `flare` y aproximadamente 177 GiB para el paquete.
- No se requiere CUDA runtime ni NCCL para servir; el paralelismo entre nodos funciona directamente sobre RoCE.
- El paquete esta preparado para TP=2; no admite TP=4 sin exportar uno propio con `ignition`.
- Opciones de despliegue: ejecutable `flare` compilado desde fuente (revision bad1fa34) o imagen de contenedor; descarga mediante `hf` CLI o el comando `flare download`.
- VRAM estimada por nodo: no disponible de forma explicita; el paquete se distribuye entre dos GB10 con los pesos en la rama `rank-1` para el nodo trabajador.
- Latencia y throughput: no disponibles en la informacion proporcionada (se remite a BENCH.md).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| MiMo-V2.6-Flash-MOPD HYPERFLARE GB10 TP2 | no disponible | 1.048.576 tokens | MIT | Hyperflare, 2 x DGX Spark, TP=2 | Paquete precompilado con vision y decodificacion especulativa |
| XiaomiMiMo/MiMo-V2.6-Flash-MOPD (base) | no disponible | no disponible | MIT | Requiere stack de inferencia propio | Checkpoint original del que deriva este paquete |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- El repositorio no contiene el modelo en la rama `main`; es obligatorio descargar la revision `gb10` con `--revision` o mediante `flare download`.
- El paquete esta atado a hardware GB10/SM121 y a TP=2; no es portable a otras GPU ni a configuraciones TP=4 sin reexportar.
- Hyperflare evoluciona rapidamente y puede introducir cambios incompatibles entre releases; se recomienda fijar la revision bad1fa34.
- `flare` no copia `publisher.json` entre nodos; hay que copiarlo manualmente si no se usa almacenamiento compartido.
- La licencia MIT del paquete no exime de verificar las condiciones del modelo base y de los datos con los que fue entrenado.
- Riesgo de alucinacion, sesgos y limitaciones idiomaticas del modelo base: no documentados en la informacion proporcionada.
- No se documentan cuantizaciones alternativas ni requisitos de VRAM por nodo, lo que dificulta planificar despliegues fuera del hardware objetivo.
- El rendimiento real depende de la configuracion RoCE y del cableado ConnectX-7; una red mal configurada degrada el paralelismo tensorial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hiroshiya/MiMo-V2.6-Flash-MOPD-HYPERFLARE-GB10-TP2
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-MOPD
- Repositorio GitHub del paquete: https://github.com/hiroshi-ya/MiMo-V2.6-Flash-MOPD-HYPERFLARE-GB10-TP2
- Hyperflare (runtime de NVIDIA): https://github.com/NVIDIA/hyperflare-inference
- Hyperflare (antes Flare): https://github.com/NVIDIA/flare-local-inference
- Releases de Hyperflare: https://github.com/NVIDIA/hyperflare-inference/releases
- Herramienta de benchmark llama-benchy: https://github.com/eugr/llama-benchy
- Guia de conexion de multiples DGX Spark: https://build.nvidia.com/spark/connect-multiple-sparks/overview
