# hiroshiya/MiMo-V2.6-Flash-MOPD-HYPERFLARE-GB10-TP2

## Resumen

MiMo-V2.6-Flash-MOPD HYPERFLARE GB10 TP2 es un paquete de despliegue preparado por el usuario hiroshiya para servir el modelo multimodal XiaomiMiMo/MiMo-V2.6-Flash-MOPD mediante Hyperflare, el runtime de inferencia en Rust de NVIDIA para sistemas DGX y GPU locales. No se trata de un modelo nuevo, sino de un empaquetado optimizado del checkpoint base de Xiaomi (revision a4e75e0) con kernels precompilados y grafos de ejecución capturados para arquitectura SM121 (GB10), orientado a servir en paralelo de tensores (TP=2) sobre dos DGX Sparks conectados por ConnectX-7.

El paquete habilita el pipeline image-text-to-text con soporte de visión, una ventana de contexto completa de 1.048.576 tokens y aproximadamente 4,1 millones de tokens de caché KV. El repositorio ocupa 175,7 GB y se distribuye bajo licencia MIT, con los pesos reales alojados en la rama `gb10` (la rama `main` no contiene el modelo). Su relevancia radica en demostrar un flujo de despliegue reproducible y sin Python para un modelo multimodal de contexto extremo en hardware de escritorio de gama alta (DGX Spark / GB10), con API compatible con OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base MiMo-V2.6-Flash-MOPD; paquete compilado para sm_121 / GB10) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Paquete Hyperflare (core exportado con `ignition`); no se indica safetensors ni GGUF |
| Vocabulario | 152.576 tokens |
| Chunk de prefill | 4.096 tokens |
| Concurrencia | 4 peticiones por 2 ranks |
| Decodificacion especulativa | Si, anchuras 1 y 8 (mtp-draft-tokens 7) |
| Cache KV | ~4,1 millones de tokens, paginada con estado de continuacion |

## Arquitectura y entrenamiento

El modelo subyacente es MiMo-V2.6-Flash-MOPD de XiaomiMiMo, del que este repositorio es un fine-tune/empaquetado. La informacion disponible no detalla la arquitectura interna del transformer (numero de capas, dimensiones, atencion, si es MoE o denso), ni los datos de entrenamiento, numero de tokens o tecnicas de alineacion (RLHF/DPO). Lo unico documentado es el pipeline image-text-to-text, lo que confirma capacidades multimodales de entrada de imagen y texto.

La innovacion tecnica relevante esta en el runtime: Hyperflare (antes Flare) es un motor de inferencia en Rust que sirve paquetes firmados directamente en GPU con kernels precompilados y grafos de ejecucion capturados, sin Python ni compilacion en tiempo de ejecucion. Soporta paralelismo de tensores entre GPUs y hosts mediante Orbit, verifica firmas del publicador antes de cargar y expone una API compatible con OpenAI. El paquete se exporto con `ignition export` configurando 2 ranks, concurrencia 4 y 7 tokens de borrador MTP para decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text) con soporte de vision.
- Contexto largo de hasta 1.048.576 tokens, con chunk de prefill de 4.096 tokens.
- Decodificacion especulativa con anchuras 1 y 8 para reducir latencia.
- Servicio concurrente de hasta 4 peticiones por 2 ranks.
- API compatible con OpenAI, lo que facilita integracion con clientes existentes.
- Cache KV paginada con estado de continuacion (continuation state), adecuada para conversaciones multi-turno largas.
- Capacidades de tool calling, agentes y multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos con imagenes: el modelo puede procesar contratos, informes o articulos de cientos de miles de tokens junto con figuras y tablas escaneadas, gracias a la ventana de 1.048.576 tokens y al soporte de vision.
- Atencion al cliente multimodal multi-turno: la cache KV paginada con estado de continuacion permite mantener conversaciones largas con historial persistente y hasta 4 peticiones concurrentes por par de nodos.
- Procesamiento de historiales clinicos o legales: la combinacion de contexto extremo y entrada de imagen permite ingerir expedientes completos con radiografias o formularios escaneados en una sola pasada.
- Generacion asistida de codigo a partir de capturas o diagramas: el pipeline image-text-to-text permite convertir mockups o esquemas en codigo, siempre que el modelo base tenga capacidad de codigo (no confirmada en la informacion disponible).
- Despliegue local en infraestructura DGX Spark: el paquete firmado y el runtime en Rust sin Python simplifican la puesta en produccion en entornos con dos DGX Sparks conectados por ConnectX-7, con API compatible con OpenAI.
- Evaluacion de rendimiento y benchmarking: el repositorio incluye resultados de `llama-benchy` en BENCH.md generados en un par de Asus GX10, utiles para dimensionar throughput y latencia antes de adoptar el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio remite a BENCH.md para mediciones de `llama-benchy` en un par de Asus GX10, pero los valores concretos no estan incluidos en los datos proporcionados.

## Requisitos de hardware

- VRAM: no disponible de forma explicita; el paquete ocupa 175,7 GB y requiere al menos ~180 GiB de almacenamiento libre (unos 10 GiB para compilar `flare` y unos 177 GiB para el paquete).
- GPU: dos DGX Sparks (GB10 / SM121) conectados mediante ConnectX-7 con cable QSFP-56 para 200 GbE; driver NVIDIA R580 o superior en ambos nodos.
- Tensor parallel: TP=2 obligatorio en este paquete; TP=4 no esta soportado y requeriria exportar un paquete propio con `ignition`.
- Cabe en GPU consumer: no disponible; el diseno apunta a hardware DGX Spark / GB10, no a GPUs consumer convencionales.
- Despliegue: Hyperflare (`flare`), compilado desde fuente (checkout `bad1fa34`) o instalado via repositorio APT firmado; tambien disponible como imagen de contenedor. CUDA runtime y NCCL no son necesarios para servir.
- Latencia y throughput: no disponibles en los datos proporcionados; se remite a BENCH.md.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- La rama `main` del repositorio no contiene el modelo; es obligatorio descargar la revision `gb10`.
- El paquete esta compilado especificamente para SM121 (GB10) y TP=2; no es portable a otras arquitecturas de GPU sin reexportar.
- Requiere dos nodos DGX Spark con ConnectX-7 configurado en RoCE; la puesta en marcha depende de la configuracion de red.
- Hyperflare evoluciona rapidamente y puede introducir cambios incompatibles entre releases; se recomienda fijar el commit `bad1fa34`.
- `flare` no copia `publisher.json` entre nodos; hay que copiarlo manualmente si no se comparte almacenamiento.
- Los datos de arquitectura, parametros, cuantizacion, idiomas y benchmarks del modelo base no estan disponibles en la informacion proporcionada.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base XiaomiMiMo/MiMo-V2.6-Flash-MOPD.

## Enlaces

- Hugging Face: https://huggingface.co/hiroshiya/MiMo-V2.6-Flash-MOPD-HYPERFLARE-GB10-TP2
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-MOPD
- Repositorio GitHub del paquete: https://github.com/hiroshi-ya/MiMo-V2.6-Flash-MOPD-HYPERFLARE-GB10-TP2
- Hyperflare (NVIDIA): https://github.com/NVIDIA/hyperflare-inference
- Hyperflare (anteriormente Flare): https://github.com/NVIDIA/flare-local-inference
- Releases de Hyperflare: https://github.com/NVIDIA/hyperflare-inference/releases
- Guia de conexion de multiples DGX Sparks: https://build.nvidia.com/spark/connect-multiple-sparks/overview
- llama-benchy: https://github.com/eugr/llama-benchy
